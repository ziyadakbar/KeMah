PROJECT KE MAH - STARTER FRONTEND + BACKEND

Teknologi:
- HTML, CSS, Bootstrap 5
- Python Flask
- SQLite

CARA MENJALANKAN (Windows):
1. Ekstrak folder kemah_project.
2. Buka folder tersebut di Visual Studio Code.
3. Buka Terminal > New Terminal.
4. Buat virtual environment:
   py -m venv venv
5. Aktifkan:
   venv\Scripts\activate
6. Install Flask:
   pip install -r requirements.txt
7. Jalankan:
   python app.py
8. Buka browser:
   http://127.0.0.1:5000

Fitur awal:
- Daftar akun dan login.
- Dashboard ringkasan saldo.
- Tambah pemasukan.
- Tambah pengeluaran.
- Simpan transaksi ke SQLite.
- Riwayat transaksi terbaru.

Catatan:
- Database kemah.db dibuat otomatis saat aplikasi pertama dijalankan.
- Untuk penggunaan sungguhan, ganti app.secret_key dengan nilai rahasia yang kuat.
- Tampilan merupakan implementasi awal berdasarkan screenshot referensi. Detail ukuran, ikon, dan teks bisa disesuaikan lagi dengan file Figma asli.
