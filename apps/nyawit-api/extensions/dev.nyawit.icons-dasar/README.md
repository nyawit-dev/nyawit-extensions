# Ikon Dasar

![Preview](preview.svg)

Paket ikon bawaan Nyawit (path SVG 24x24) dengan **4 varian gaya
dalam satu ekstensi** — pilih variannya di Nyawit API →
Settings → Appearance sesudah ekstensi terpasang dan aktif:

1. **Dasar** — gaya bawaan semula, sudut membulat ringan.
2. **Bulat** — sudut sangat membulat, bentuk lembut.
3. **Tegas** — sudut tajam dan garis lurus, tanpa lengkung.
4. **Daun** — motif daun hutan menyatu di tiap ikon.

Tiap varian membawa 12 ikon dengan nama yang sama (`folder`,
`file`, `send`, `key`, `globe`, `leaf`, `plus`, `search`,
`settings`, `trash`, `edit`, `check`), jadi berganti varian tidak
menghilangkan ikon apa pun. Varian dinyatakan lewat
`icon-themes = [...]` di `extension.toml`, satu berkas JSON per
varian di folder `icons/`.

- ID: `dev.nyawit.icons-dasar`
- Kind: `icons`
- Version: 0.3.0
- API version: 0.4.0
- License: GPL-3.0-or-later
- Permissions: none

Install from Nyawit API → Extensions → Marketplace, or manually from the `.nyawit-ext` package in this folder.
