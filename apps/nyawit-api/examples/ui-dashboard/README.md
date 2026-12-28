# UI Dashboard Example (`dev.nyawit.ui-dashboard`)

Contoh ekstensi `ui` (`api-version = "0.4.0"`) yang menampilkan widget `UiTree` baru (`card`, `input`, `switch`, `checkbox`, `select`, `table`, `progress`, `canvas` 2D, dan `button`) serta `[[views]]` yang bisa dibuka langsung sebagai panel mandiri di area workspace utama lewat tombol **Open 'API Health Dashboard' in workspace**.

## Build (tanpa SDK)

Kontraknya WIT terbuka di `wit/nyawit.wit` (`nyawit:extensions@0.4.0`,
world `ui-extension`); binding Rust dibuat `wit-bindgen`, bukan SDK Nyawit.

```sh
cargo build --release --target wasm32-unknown-unknown
wasm-tools component new \
  target/wasm32-unknown-unknown/release/ui_dashboard.wasm \
  -o ui_dashboard.wasm
```

Hasil komponen itulah `entry` di `extension.toml`; kemas dengan
`nyawit-ext-cli package .` dari repo nyawit-api-rust.
