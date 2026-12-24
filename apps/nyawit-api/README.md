# Sekat Katalog Nyawit API

Katalog: `index.json` di folder ini — satu-satunya katalog aplikasi ini.
Aplikasi Nyawit API hanya mengunduh shard ini dan hanya menampilkan/
memasang ekstensi yang `target-apps`-nya memuat `nyawit-api`.
Standar: `nyawit-api` 0.2/0.3 (kompatibel mundur dengan paket `0.1.0`),
resmi di `standard.md` di folder ini.
Kunci publik tanda tangan katalog: `signing-key.pub` (Ed25519, DER hex).

Versi API host yang diterima validator CI (`validate.py`):
- `0.1.x` — legacy core-WASM (`wasm32-unknown-unknown`)
- `0.2.x` — WebAssembly Component Model (`wasm32-wasip2`, mendukung `capabilities` multi-kapabilitas serta contribution points `[[commands]]`, `[[settings]]`, `[[views]]`)
- `0.3.x` — Component Model lanjutan (`storage`, `http` allowlist, scoped `collections`, dan `audit`)

Pengemasan, inspeksi, dan penandatanganan paket dapat dilakukan lewat CLI `nyawit-ext-cli` (`new`, `build`, `validate`, `package`, `inspect`, `keygen`, `sign`) di repo `nyawit-api-rust`.

Ekstensi nyata yang bisa dipasang ada di `extensions/<id>/`, masing-masing
berisi `extension.toml`, payload, `README.md` dengan preview, dan paket
`.nyawit-ext` yang checksum SHA-256 dan tanda tangannya ada di katalog:

- `dev.nyawit.theme-hutan` — tema gelap hutan (data)
- `dev.nyawit.theme-siang` — tema terang (data)
- `dev.nyawit.icons-dasar` — paket ikon dasar (data)
- `dev.nyawit.snippets-dasar` — paket snippet dasar (data)
- `nyawit.example-auth` — auth WASM, izin `auth.sign` + `variables.read`

Paket siap uji (Component Model `api-version = "0.2.0"`, menunggu tanda tangan resmi `nyawit-dev-2026` sebelum masuk `index.json` — sudah tersedia juga di dev store terpisah [`dev-store/`](dev-store/README.md) dengan Ed25519 pinned key):

- `extensions/dev.nyawit.themes-dasar/` — gabungan tema **Hutan** + **Siang**
- `extensions/dev.nyawit.component-style-pack/` — `component_style_pack.wasm` + dua preset `components.json` (**Rounded Pill** & **Compact Sharp**) + slot `status.badge`
- `extensions/dev.nyawit.ui-dashboard/` — `ui_dashboard.wasm` + 13-node `UiTree` (`card`, `canvas` 2D, `table`, `progress`, `select`, `input`, `switch`, `checkbox`, `tooltip`, `button`) + `[[views]]` workspace mandiri

Contoh template sumber (belum masuk katalog bertanda tangan) ada di `examples/`:

- `examples/component-style-pack/` — contoh ekstensi `component` (`api-version = "0.2.0"`) dengan dua preset `components.json` dan slot `status.badge`
- `examples/ui-dashboard/` — contoh ekstensi `ui` (`api-version = "0.2.0"`) dengan widget `UiTree` lengkap, `canvas` 2D, dan `[[views]]` workspace mandiri
