# Menambah Ekstensi

1. Kode ekstensi tetap di repo pembuat; repo ini hanya registry, metadata, dan CI validasi.
2. Daftarkan ekstensi di `index.json` dan `index.toml` (wajib identik), shard `apps/<app>/index.json` sesuai `target-apps`.
3. Sertakan dokumentasi Markdown di repo pembuat dan rujuk README serta gambar preview-nya dari katalog.
4. Nyatakan standar per aplikasi dan versinya, izin, checksum SHA-256, ukuran, dan tanda tangan Ed25519.
5. Jalankan `python3 validate.py` sebelum membuka pull request.
6. Ekstensi bawaan tidak bisa dihapus user, hanya dinonaktifkan; ekstensi registry bisa dihapus, dipin versi, update, dan rollback.
