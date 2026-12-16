from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from functools import wraps
from datetime import date

app = Flask(__name__)
app.secret_key = "ganti-dengan-secret-key-acak"
DB_NAME = "kemah.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            kind TEXT NOT NULL,
            amount INTEGER NOT NULL,
            category TEXT,
            note TEXT,
            transaction_date TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )""")

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/")
def index():
    return redirect(url_for("dashboard" if "user_id" in session else "login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Lengkapi data. Kata sandi minimal 6 karakter.")
            return render_template("register.html")
        try:
            with get_db() as db:
                cur = db.execute("INSERT INTO users(name,email,password) VALUES(?,?,?)",
                                 (name, email, generate_password_hash(password)))
                session["user_id"] = cur.lastrowid
                session["user_name"] = name
            return redirect(url_for("dashboard"))
        except sqlite3.IntegrityError:
            flash("Email sudah terdaftar.")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        with get_db() as db:
            user = db.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            return redirect(url_for("dashboard"))
        flash("Email atau kata sandi belum sesuai.")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    with get_db() as db:
        rows = db.execute("SELECT * FROM transactions WHERE user_id=? ORDER BY transaction_date DESC, id DESC",
                          (session["user_id"],)).fetchall()
    income = sum(r["amount"] for r in rows if r["kind"] == "income")
    expense = sum(r["amount"] for r in rows if r["kind"] == "expense")
    return render_template("dashboard.html", rows=rows, income=income, expense=expense,
                           balance=income-expense, today=date.today().strftime("%A, %d %B %Y"))

@app.route("/transaction/<kind>", methods=["GET", "POST"])
@login_required
def transaction(kind):
    if kind not in ("income", "expense"):
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        try:
            amount = int(request.form.get("amount", "0"))
        except ValueError:
            amount = 0
        category = request.form.get("category", "").strip()
        note = request.form.get("note", "").strip()
        tx_date = request.form.get("transaction_date") or date.today().isoformat()
        if amount <= 0:
            flash("Nominal harus lebih dari 0.")
        else:
            with get_db() as db:
                db.execute("""INSERT INTO transactions
                    (user_id,kind,amount,category,note,transaction_date)
                    VALUES(?,?,?,?,?,?)""",
                    (session["user_id"], kind, amount, category, note, tx_date))
            flash("Transaksi berhasil disimpan.")
            return redirect(url_for("dashboard"))
    return render_template("transaction.html", kind=kind, today=date.today().isoformat())

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
