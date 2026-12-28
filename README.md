# Nyawit Extensions — Registry Ekstensi Nyawit

Repo ini **registry** ekstensi Nyawit. Untuk sekarang hanya ada satu
aplikasi: **Nyawit API** (`apps/nyawit-api/` berisi katalog dan
standarnya). Aplikasi lain ditambah nanti sebagai folder sendiri bila
sudah waktunya. Ekstensi resmi Nyawit Dev tinggal di repo ini juga
(`apps/nyawit-api/extensions/<id>/` beserta paket `.nyawit-ext`-nya);
ekstensi pihak ketiga tetap di repo pembuatnya, katalog hanya
merujuk arsipnya.

Status: **store resmi live.** Katalog di `apps/nyawit-api/index.json`
adalah katalog yang diunduh aplikasi; semua versi bertanda tangan
Ed25519 `nyawit-dev-2026` dan checksum SHA-256-nya cocok dengan
arsip di repo ini. Kontrak host sekarang **WIT v0.4.0 saja**
(`api-version = "0.4.0"`); versi paket lama 0.1.0 tetap terdaftar
untuk rollback di host lama dan ditandai tidak kompatibel di host
sekarang.

## Struktur

```text
apps/
  nyawit-api/     # satu-satunya aplikasi untuk sekarang
    index.json    # katalog Nyawit API
    standard.md   # standar resmi Nyawit API 0.4
    README.md     # penjelasan sekat ini
core-standard.md  # standar inti bersama
README.md         # berkas ini
CONTRIBUTING.md   # cara mendaftarkan ekstensi
validate.py       # pemeriksa katalog: python3 validate.py
.github/workflows/validate.yml   # CI menjalankan validate.py
```

Satu aplikasi = satu folder: katalog, standar, dan penjelasan
aplikasi itu tinggal bersama di `apps/<app>/`, tidak ada folder
standar terpisah.

Tidak ada index akar, cermin TOML, folder paket, atau folder aset:
satu aplikasi = satu `apps/<app>/index.json`. Aplikasi hanya mengunduh
katalog aplikasinya sendiri dan arsip ekstensi yang dipilih user —
repo registry dan ekstensi lain tidak ikut tertarik.

## Sekat dan standar per aplikasi

| Aplikasi | Katalog | Standar | Status |
| --- | --- | --- | --- |
| `nyawit-api` | `apps/nyawit-api/index.json` | `nyawit-api` 0.4 | Resmi: `apps/nyawit-api/standard.md` |

Standar dibuat per aplikasi di atas inti bersama
(`core-standard.md`): manifest, izin, sandbox WASM, secret tidak
keluar, checksum/tanda tangan, dan siklus hidup sama untuk semua;
kategori, hook, dan izin khas beda per aplikasi. Perubahan standar
yang mematahkan ekstensi terbit wajib versi standar baru; versi lama
didukung minimal dua rilis aplikasi.

Ekstensi menyatakan aplikasi tujuannya di `target-apps`; untuk
sekarang isinya hanya `["nyawit-api"]`. Bila aplikasi lain ditambah
nanti, ekstensi multi-aplikasi muncul di katalog tiap aplikasi
tujuannya dengan entri yang sama persis.

## Katalog (schema v1)

Tiap `apps/<app>/index.json` memuat `schema-version`, `store-id`,
`app`, `generated-at`, `extension-count`, dan `extensions[]`. Tiap
ekstensi memuat `id`, `name`, `kind`, `target-apps`, `description`,
`publisher` (termasuk `verified`/`official`), `license`, `repository`,
`readme`, `preview`, `installs` (agregat, tanpa data pribadi),
`latest-stable`, dan `versions[]` terurut terbaru dulu. Tiap versi
memuat:

- `version` (SemVer), `channel` (`stable`/`beta`), `yanked` +
  `yanked-reason`, `released-at`, `changelog`;
- `api-version`, `standards[]` per aplikasi, `min-app-versions` per
  aplikasi, `permissions[]`;
- `download`: `url` HTTPS di repo/host pembuat, `sha256`, `size`, dan
  `signature` Ed25519 (`key-id`, nilai, payload yang ditandatangani:
  store-id + extension-id + version + sha256 + target-apps).

Katalog nyata saat ini memuat 8 ekstensi resmi Nyawit Dev, semua
`latest-stable` 0.2.0 (`api-version 0.4.0`) plus versi 0.1.0 lama
untuk rollback host lama.

## Add Store

Store resmi bawaan aplikasi. User boleh menambah store sendiri
(**Add Store**) dari URL HTTPS `apps/<app>/index.json` store itu atau
file/folder lokal. Aplikasi menampilkan nama store, publisher, dan
fingerprint kunci, lalu user mengonfirmasi kepercayaan secara
eksplisit — store tidak pernah ditambah diam-diam. Store kustom belum
terverifikasi secara default walau tanda tangannya valid; label
terverifikasi hanya untuk store resmi berkunci terpaku di aplikasi
atau fingerprint yang user cocokkan sendiri. Menghapus store
menghentikan update dari store itu, tidak menghapus ekstensi yang
sudah terpasang.

## Pilih versi, pin, update, rollback, uninstall

- Halaman detail menampilkan pemilih versi; default `latest-stable`
  yang kompatibel, versi beta/lama bisa dipilih eksplisit (mis. pasang
  v1 saat v2 ada). Versi tidak kompatibel ditampilkan nonaktif dengan
  alasan; versi yanked tidak bisa dipasang baru.
- Sebelum Install wajib tampil: versi, changelog, izin dan selisihnya
  terhadap versi terpasang, kompatibilitas, ukuran, checksum, status
  tanda tangan, publisher, store asal. Install bukan versi terbaru
  berarti ekstensi **terpin** ke versi itu.
- Instalasi: unduh ke folder sementara → periksa ukuran dan SHA-256 →
  verifikasi tanda tangan → cocokkan manifest paket dengan katalog →
  persetujuan izin → ekstrak staging → pindah atomik. Gagal di langkah
  mana pun: tidak ada instalasi sebagian, versi lama tidak tersentuh.
- Update otomatis hanya bila store dan publisher sama, izin tidak
  bertambah, channel sama, tidak terpin, checksum + tanda tangan
  lulus. Rollback memakai versi sebelumnya yang disimpan di disk,
  tanpa jaringan; sesudah rollback ekstensi terpin.
- Uninstall menghapus arsip, aset, cache, dan data ekstensi itu saja.
  Ekstensi bawaan aplikasi tidak bisa dihapus, hanya dinonaktifkan.

Checksum, tanda tangan, dan label terverifikasi adalah tiga hal
berbeda: checksum membuktikan file sama dengan katalog, tanda tangan
membuktikan pemegang kunci, label terverifikasi adalah keputusan
kepercayaan. Offline: ekstensi terpasang tetap jalan, katalog terakhir
tetap bisa dilihat bertanda basi. Mode aman menonaktifkan semua
ekstensi pihak ketiga sekaligus.

## Memeriksa katalog

```sh
python3 validate.py
```

Memastikan hanya `apps/nyawit-api/` yang ada dan katalognya valid
(katalog resmi dan `dev-store/`): `target-apps` hanya `nyawit-api`,
standar per versi konsisten, `latest-stable` benar dan wajib
`api-version 0.4.x`, URL download HTTPS, checksum berbentuk SHA-256
dan cocok dengan arsip lokal, tanda tangan Ed25519 wajib ada di
semua versi, manifest paket saat ini wajib `api-version 0.4.x`, dan
README yang dirujuk ada.
