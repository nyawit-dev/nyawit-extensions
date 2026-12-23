# Nyawit Extensions — Registry Ekstensi Nyawit

Repo ini **registry** ekstensi Nyawit: katalog per aplikasi dan standar
per aplikasi. Kode dan paket tiap ekstensi tetap di repo pembuatnya;
repo ini tidak menyimpan paket, gambar, atau salinan katalog.

Status: **contoh format, bukan store live.** URL `example.invalid`,
tanda tangan, dan checksum di katalog adalah placeholder — ekstensi
contoh di sini tidak bisa dipasang dan tidak boleh dipercaya untuk
instalasi sungguhan.

## Struktur

```text
apps/
  nyawit-api/
    index.json    # katalog Nyawit API (satu-satunya)
    standard.md   # standar resmi Nyawit API 0.1
    README.md     # penjelasan sekat ini
  editor/
    index.json    # katalog editor
    standard.md   # draf standar editor
    README.md
  launcher/
    index.json    # katalog launcher
    standard.md   # draf standar launcher
    README.md
core-standard.md  # standar inti bersama semua aplikasi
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
| `nyawit-api` | `apps/nyawit-api/index.json` | `nyawit-api` 0.1 | Resmi: `apps/nyawit-api/standard.md` |
| `editor` | `apps/editor/index.json` | `nyawit-editor` 0.1 | Draf: `apps/editor/standard.md` |
| `launcher` | `apps/launcher/index.json` | `nyawit-launcher` 0.1 | Draf: `apps/launcher/standard.md` |

Standar dibuat per aplikasi di atas inti bersama
(`core-standard.md`): manifest, izin, sandbox WASM, secret tidak
keluar, checksum/tanda tangan, dan siklus hidup sama untuk semua;
kategori, hook, dan izin khas beda per aplikasi. Perubahan standar
yang mematahkan ekstensi terbit wajib versi standar baru; versi lama
didukung minimal dua rilis aplikasi.

Ekstensi menyatakan aplikasi tujuannya di `target-apps`. Ekstensi
multi-aplikasi (contoh: `nyawit.hutan-icons`) muncul di katalog tiap
aplikasi tujuannya dengan entri yang sama persis.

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

Contoh yang sengaja ditunjukkan: versi beta
(`nyawit.example-auth 0.3.0-beta.1`, tidak jadi default), versi yanked
(`contoh.faker-indonesia 1.0.0`, tidak bisa dipasang baru), publisher
belum terverifikasi (`contoh.*`), dan ekstensi multi-aplikasi
(`nyawit.hutan-icons`).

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

Memastikan tiap `apps/<app>/index.json` valid: sekat dan standar per
versi konsisten, entri multi-aplikasi identik antar katalog,
`latest-stable` benar, URL download HTTPS, checksum berbentuk SHA-256,
dan README yang dirujuk ada. Tanda tangan placeholder dilaporkan
sebagai peringatan, bukan kelulusan.
