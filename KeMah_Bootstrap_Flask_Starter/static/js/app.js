// File ini disiapkan untuk interaksi tambahan di sisi browser.
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll('input[type="number"]').forEach((input) => {
    input.addEventListener("input", () => {
      if (Number(input.value) < 0) input.value = "";
    });
  });
});
