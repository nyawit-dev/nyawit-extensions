# Component Style Pack (`dev.nyawit.component-style-pack`)

Contoh ekstensi `component` (`api-version = "0.4.0"`) yang menyertakan:

- Dua preset `components.json`: **Rounded Pill** (`styles/rounded.json`) dan **Compact Sharp** (`styles/compact.json`).
- Slot chrome `status.badge` deklaratif.

Install paket ini lalu pilih preset-nya di **Settings → Appearance → Component Style** (*Install ≠ Select*).

## Build (tanpa SDK)

Kontraknya WIT terbuka di `wit/nyawit.wit` (`nyawit:extensions@0.4.0`,
world `component-extension`); binding Rust dibuat `wit-bindgen`, bukan SDK Nyawit.

```sh
cargo build --release --target wasm32-unknown-unknown
wasm-tools component new \
  target/wasm32-unknown-unknown/release/component_style_pack.wasm \
  -o component_style_pack.wasm
```

Hasil komponen itulah `entry` di `extension.toml`; kemas dengan
`nyawit-ext-cli package .` dari repo nyawit-api-rust.
