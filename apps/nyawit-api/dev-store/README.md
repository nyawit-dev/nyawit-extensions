# Nyawit Dev Preview Store

Store uji terpisah untuk mencoba paket yang sama dengan katalog
resmi (`../index.json`) lewat jalur **Add Store**, tanpa menyentuh
katalog resmi. Isinya tiga ekstensi non-bawaan
(`dev.nyawit.themes-dasar`, `dev.nyawit.component-style-pack`,
`dev.nyawit.ui-dashboard`), versi terbaru **0.2.0** dengan
`api-version = "0.4.0"` (kontrak WIT v0.4.0, satu-satunya yang
diterima host sekarang); versi 0.1.0 lama tetap terdaftar untuk
host lama dan ditandai tidak kompatibel di host sekarang.

Sejak penyesuaian v0.4, paket di store ini ditandatangani kunci
resmi yang sama dengan katalog resmi (`nyawit-dev-2026`), jadi
pinned key di bawah adalah kunci publik resmi. Payload tanda
tangan tetap memakai store-id store ini (`nyawit-dev-preview`),
sehingga nilai tanda tangannya berbeda dari katalog resmi.

## Tambahkan di Aplikasi Nyawit

Buka **Extensions → Stores → Add Store**:

- **Name:** `Nyawit Dev Preview`
- **URL:** `https://raw.githubusercontent.com/nyawit-dev/nyawit-extensions/main/apps/nyawit-api/dev-store/index.json`
- **Pinned Ed25519 public key (base64):** `W1AcPd92TFtYbimWEoidvuT6vXJoQj0NQun6HJUB68I=`

Kunci privat penandatangan **tidak** di-commit ke git.
