# Sekat Katalog Nyawit API

Katalog: `index.json` di folder ini — satu-satunya katalog aplikasi ini.
Aplikasi Nyawit API hanya mengunduh shard ini dan hanya menampilkan/
memasang ekstensi yang `target-apps`-nya memuat `nyawit-api`.
Standar: `nyawit-api` 0.1, resmi di `standard.md` di folder ini.
Kunci publik tanda tangan katalog: `signing-key.pub` (Ed25519, DER hex).

Ekstensi nyata yang bisa dipasang ada di `extensions/<id>/`, masing-masing
berisi `extension.toml`, payload, `README.md` dengan preview, dan paket
`.nyawit-ext` yang checksum SHA-256 dan tanda tangannya ada di katalog:

- `dev.nyawit.theme-hutan` — tema gelap hutan (data)
- `dev.nyawit.theme-siang` — tema terang (data)
- `dev.nyawit.icons-dasar` — paket ikon dasar (data)
- `dev.nyawit.snippets-dasar` — paket snippet dasar (data)
- `nyawit.example-auth` — auth WASM, izin `auth.sign` + `variables.read`
