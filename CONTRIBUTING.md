# Menambah Ekstensi

1. Kode dan paket ekstensi tetap di repo pembuat; repo ini hanya
   registry: katalog per aplikasi di `apps/`, standar di `standards/`.
2. Daftarkan ekstensi di `apps/<app>/index.json` tiap aplikasi tujuan
   (`target-apps`). Ekstensi multi-aplikasi: entri yang sama persis di
   tiap katalognya. Tidak ada index akar atau berkas katalog lain.
3. Dokumentasi Markdown dan gambar preview tinggal di repo pembuat;
   katalog merujuk URL README dan preview-nya.
4. Nyatakan standar per aplikasi dan versinya, izin, URL download
   HTTPS, checksum SHA-256, ukuran, dan tanda tangan Ed25519 — sesuai
   `standards/core.md` dan standar aplikasinya.
5. Jalankan `python3 validate.py` sebelum membuka pull request.
6. Ekstensi bawaan aplikasi tidak bisa dihapus user, hanya
   dinonaktifkan; ekstensi registry bisa dihapus, dipin versi,
   update, dan rollback.
