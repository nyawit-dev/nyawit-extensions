# Menambah Ekstensi

1. Kode dan paket ekstensi tetap di repo pembuat; repo ini hanya
   registry. Untuk sekarang hanya ada satu aplikasi:
   `apps/nyawit-api/` berisi katalog `index.json`, standar
   `standard.md`, dan `README.md`; standar inti bersama di
   `core-standard.md` akar repo.
2. Daftarkan ekstensi di `apps/nyawit-api/index.json` dengan
   `target-apps: ["nyawit-api"]`. Tidak ada index akar atau berkas
   katalog lain.
3. Dokumentasi Markdown dan gambar preview tinggal di repo pembuat;
   katalog merujuk URL README dan preview-nya.
4. Nyatakan standar dan versinya, izin, URL download HTTPS, checksum
   SHA-256, ukuran, dan tanda tangan Ed25519 — sesuai
   `core-standard.md` dan `apps/nyawit-api/standard.md`.
5. Jalankan `python3 validate.py` sebelum membuka pull request.
6. Ekstensi bawaan aplikasi tidak bisa dihapus user, hanya
   dinonaktifkan; ekstensi registry bisa dihapus, dipin versi,
   update, dan rollback.
