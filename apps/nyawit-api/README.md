# Sekat Katalog Nyawit API

Katalog: `index.json` di folder ini — satu-satunya katalog resmi
aplikasi ini. Aplikasi Nyawit API hanya mengunduh shard ini dan
hanya menampilkan/memasang ekstensi yang `target-apps`-nya memuat
`nyawit-api`. Standar: `nyawit-api` **0.4**, resmi di
`standard.md` di folder ini. Kunci publik tanda tangan katalog:
`signing-key.pub` (Ed25519, DER hex; key-id `nyawit-dev-2026`,
terpaku juga di aplikasi).

## Kontrak host sekarang: WIT v0.4.0 saja

Sejak `feature-experimental` nyawit-api-rust menegakkan kontrak
tunggal **WIT v0.4.0** (`api-version = "0.4.0"`, paket
`nyawit:extensions@0.4.0`, definisi di
`crates/nyawit-extensions/wit/since_v0.4.0/nyawit.wit` repo
aplikasi), kontrak lama `0.1.x`–`0.3.x` **dihapus dari host**:
paket lama ditampilkan tidak kompatibel dan tidak bisa dipasang
di host sekarang. Karena itu:

- Versi terbaru (`latest-stable`) semua ekstensi di katalog ini
  adalah **0.2.0** dengan `api-version 0.4.0`, standar `0.4`.
- Versi 0.1.0 lama tetap terdaftar untuk rollback di host lama;
  aplikasi sekarang menandainya tidak kompatibel.
- Guest WASM adalah **komponen** Component Model v0.4 (world per
  kategori: `extension` untuk auth, `ui-extension`,
  `component-extension`, dst., plus world layar `v04-extension`).
  Tidak ada SDK Nyawit: binding dibuat dari WIT terbuka dengan
  tooling bahasa masing-masing (Rust: `wit-bindgen`), contohnya
  di `examples/`.
- Semua versi di katalog resmi **bertanda tangan Ed25519**
  `nyawit-dev-2026`; host menolak katalog resmi yang ada versi
  tanpa tanda tangan (`REQUIRE_OFFICIAL_SIGNATURE`).

Pengemasan, inspeksi, dan penandatanganan paket dapat dilakukan
lewat CLI `nyawit-ext-cli` (`new`, `build`, `validate`, `package`,
`inspect`, `keygen`, `sign`) di repo `nyawit-api-rust`.

## Ekstensi di katalog

Ekstensi nyata yang bisa dipasang ada di `extensions/<id>/`,
masing-masing berisi `extension.toml`, payload, `README.md`,
`LICENSE`, dan paket `.nyawit-ext` per versi yang checksum
SHA-256 dan tanda tangannya ada di katalog:

- `dev.nyawit.theme-hutan` — tema gelap hutan (data, bawaan)
- `dev.nyawit.theme-siang` — tema terang (data, bawaan)
- `dev.nyawit.icons-dasar` — paket ikon dasar 4 varian gaya: Dasar, Bulat, Tegas, Daun (data, bawaan)
- `dev.nyawit.snippets-dasar` — paket snippet dasar (data, bawaan)
- `nyawit.example-auth` — auth komponen v0.4, izin `auth.sign` +
  `variables.read` (bawaan)
- `dev.nyawit.themes-dasar` — gabungan tema **Hutan** + **Siang**
- `dev.nyawit.component-style-pack` — `component_style_pack.wasm`
  komponen v0.4 + dua preset `components.json` (**Rounded Pill** &
  **Compact Sharp**) + slot `status.badge` (view id `status.badge`,
  location `sidebar`)
- `dev.nyawit.ui-dashboard` — `ui_dashboard.wasm` komponen v0.4 +
  `UiTree` (`card`, `canvas` 2D, `table`, `progress`, `select`,
  `input`, `switch`, `checkbox`, `tooltip`, `button`) +
  `[[views]]` workspace mandiri

Lima yang pertama adalah ekstensi bawaan yang diunduh aplikasi
secara default dari katalog ini.

Contoh template sumber ada di `examples/` (keduanya
`api-version = "0.4.0"`, tanpa SDK, WIT disertakan):

- `examples/component-style-pack/` — contoh ekstensi `component`
- `examples/ui-dashboard/` — contoh ekstensi `ui`

Store uji terpisah ada di [`dev-store/`](dev-store/README.md);
isinya cermin tiga paket non-bawaan yang sama, ditandatangani
kunci resmi yang sama.
