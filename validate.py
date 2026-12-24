#!/usr/bin/env python3
"""Pemeriksa katalog registry ekstensi Nyawit (schema v1).

Struktur repo minimal: untuk sekarang hanya satu aplikasi,
apps/nyawit-api/ berisi index.json, standard.md, dan README.md;
standar inti bersama core-standard.md di akar. Pemeriksa memastikan
tidak ada folder aplikasi lain, target-apps hanya nyawit-api,
standar per versi konsisten, latest-stable benar, URL download
HTTPS, checksum berbentuk SHA-256, dan README lokal yang dirujuk
ada. Tanda tangan placeholder adalah peringatan, bukan kelulusan:
katalog contoh ini bukan store live.
"""
import glob
import hashlib
import json
import os
import re
import sys
try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None

SUPPORTED_API_RE = re.compile(r"^0\.[123]\.\d+$")
KNOWN_KINDS = {
    "theme", "icons", "snippets", "dynamic-variable", "auth", "transform",
    "importer", "exporter", "codegen", "integration", "ui", "protocol",
    "component",
}
SETTING_TYPES = {"string", "bool", "number", "select"}

ROOT = os.path.dirname(os.path.abspath(__file__))
errors, warnings = [], []


def check(cond, msg):
    if not cond:
        errors.append(msg)


def semver_key(v):
    core, _, pre = v.partition("-")
    nums = tuple(int(x) for x in core.split("."))
    return (nums, 0 if pre else 1, pre)


catalogs = sorted(glob.glob(os.path.join(ROOT, "apps", "*", "index.json")))
check(bool(catalogs), "tidak ada katalog apps/*/index.json")
app_dirs = sorted(os.path.basename(p) for p in
                  glob.glob(os.path.join(ROOT, "apps", "*"))
                  if os.path.isdir(p))
check(app_dirs == ["nyawit-api"],
      f"apps/ hanya boleh berisi nyawit-api untuk sekarang, "
      f"ditemukan: {app_dirs}")
check(os.path.isfile(os.path.join(ROOT, "core-standard.md")),
      "core-standard.md di akar tidak ada")
check(not os.path.isdir(os.path.join(ROOT, "standards")),
      "folder standards/ terpisah tidak boleh ada; standar tinggal "
      "di apps/<app>/standard.md")

by_id = {}
total_versions = 0
for path in catalogs:
    app = os.path.basename(os.path.dirname(path))
    for name in ("standard.md", "README.md"):
        check(os.path.isfile(os.path.join(os.path.dirname(path), name)),
              f"{app}: {name} tidak ada di folder aplikasi")
    data = json.load(open(path))
    check(data["schema-version"] == 1, f"{app}: schema-version bukan 1")
    check(data["app"] == app, f"{app}: field app salah")
    check(data["extension-count"] == len(data["extensions"]),
          f"{app}: extension-count salah")
    if "expires-at-unix" in data:
        check(isinstance(data["expires-at-unix"], int) and data["expires-at-unix"] > 0,
              f"{app}: expires-at-unix harus integer positif")
    revoked_keys = data.get("revoked-keys", [])
    check(isinstance(revoked_keys, list) and all(isinstance(k, str) for k in revoked_keys),
          f"{app}: revoked-keys harus array string")
    revoked_keys_set = set(revoked_keys) if isinstance(revoked_keys, list) else set()
    seen = set()
    for ext in data["extensions"]:
        tag0 = f"{app}/{ext['id']}"
        check(ext["id"] not in seen, f"{tag0}: id duplikat di katalog")
        seen.add(ext["id"])
        check(ext["target-apps"] == ["nyawit-api"],
              f"{tag0}: target-apps harus hanya ['nyawit-api'] "
              f"untuk sekarang, ditemukan: {ext['target-apps']}")
        if ext["id"] in by_id:
            check(by_id[ext["id"]] == ext,
                  f"{tag0}: entri multi-aplikasi tidak identik antar katalog")
        else:
            by_id[ext["id"]] = ext
            total_versions += len(ext["versions"])
        readme = ext["readme"]
        if not readme.startswith("https://"):
            check(os.path.isfile(os.path.join(ROOT, readme)),
                  f"{tag0}: readme dirujuk tidak ada: {readme}")
        check(ext["preview"].startswith("https://"),
              f"{tag0}: preview wajib URL HTTPS")
        versions = ext["versions"]
        keys = [semver_key(v["version"]) for v in versions]
        check(keys == sorted(keys, reverse=True),
              f"{tag0}: versions tidak terurut terbaru dulu")
        stable = [v["version"] for v in versions
                  if v["channel"] == "stable" and not v["yanked"]]
        check(ext["latest-stable"] == (stable[0] if stable else None),
              f"{tag0}: latest-stable salah")
        for v in versions:
            tag = f"{tag0} {v['version']}"
            std_apps = [s["app"] for s in v["standards"]]
            check(std_apps == ext["target-apps"],
                  f"{tag}: standards {std_apps} != target-apps")
            check(sorted(v["min-app-versions"]) == sorted(ext["target-apps"]),
                  f"{tag}: min-app-versions tidak mencakup semua target-apps")
            check(len(v["permissions"]) == len(set(v["permissions"])),
                  f"{tag}: izin duplikat")
            check(SUPPORTED_API_RE.match(str(v.get("api-version", ""))) is not None,
                  f"{tag}: api-version {v.get('api-version')!r} di luar 0.1.x/0.2.x/0.3.x")
            if v["yanked"]:
                check(bool(v.get("yanked-reason")),
                      f"{tag}: yanked tanpa alasan")
            dl = v["download"]
            check(dl["url"].startswith("https://"),
                  f"{tag}: download url wajib HTTPS")
            check(re.fullmatch(r"[0-9a-f]{64}", dl["sha256"]) is not None,
                  f"{tag}: sha256 bukan hex 64")
            check(isinstance(dl["size"], int) and dl["size"] > 0,
                  f"{tag}: size tidak positif")
            sig = dl.get("signature")
            if sig is None:
                warnings.append(f"{ext['id']} {v['version']}: belum bertanda tangan (mode dev)")
            else:
                check(sig["algorithm"] == "ed25519",
                      f"{tag}: algoritma tanda tangan")
                check(sig.get("key-id") not in revoked_keys_set,
                      f"{tag}: ditandatangani oleh key yang dicabut: {sig.get('key-id')}")
                if "PLACEHOLDER" in sig["value"] and app == ext["target-apps"][0]:
                    warnings.append(f"{ext['id']} {v['version']}: "
                                    "tanda tangan placeholder (tidak valid)")
            local_ext_dir = os.path.join(os.path.dirname(path), "extensions", ext["id"])
            local_pkg = os.path.join(local_ext_dir, f"{ext['id']}-{v['version']}.nyawit-ext")
            if os.path.isfile(local_pkg):
                with open(local_pkg, "rb") as f:
                    raw = f.read()
                actual_sha = hashlib.sha256(raw).hexdigest()
                check(actual_sha == dl["sha256"],
                      f"{tag}: sha256 arsip lokal tidak cocok dengan index.json")
                check(len(raw) == dl["size"],
                      f"{tag}: size arsip lokal ({len(raw)}) != index.json ({dl['size']})")

    if tomllib is not None:
        ext_root = os.path.join(os.path.dirname(path), "extensions")
        for manifest_path in sorted(glob.glob(os.path.join(ext_root, "*", "extension.toml"))):
            rel = os.path.relpath(manifest_path, ROOT)
            with open(manifest_path, "rb") as f:
                m = tomllib.load(f)
            api_ver = str(m.get("api-version", m.get("api_version", "")))
            check(SUPPORTED_API_RE.match(api_ver) is not None,
                  f"{rel}: api-version {api_ver!r} di luar 0.1.x/0.2.x/0.3.x")
            caps = m.get("capabilities", [])
            check(isinstance(caps, list) and all(c in KNOWN_KINDS for c in caps),
                  f"{rel}: capabilities tidak dikenal: {caps}")
            check(len(caps) == len(set(caps)), f"{rel}: capabilities duplikat")
            cmds = m.get("commands", [])
            cmd_ids = [c.get("id", "") for c in cmds]
            check(all(bool(c.get("id")) and bool(c.get("title")) for c in cmds),
                  f"{rel}: commands wajib id & title")
            check(len(cmd_ids) == len(set(cmd_ids)), f"{rel}: command id duplikat")
            settings = m.get("settings", [])
            skeys = [s.get("key", "") for s in settings]
            check(all(bool(s.get("key")) and bool(s.get("title"))
                      and s.get("type", "string") in SETTING_TYPES for s in settings),
                  f"{rel}: settings wajib key, title, dan type valid")
            check(len(skeys) == len(set(skeys)), f"{rel}: setting key duplikat")
            views = m.get("views", [])
            vids = [vw.get("id", "") for vw in views]
            check(all(bool(vw.get("id")) and bool(vw.get("title")) for vw in views),
                  f"{rel}: views wajib id & title")
            check(len(vids) == len(set(vids)), f"{rel}: view id duplikat")

for w in warnings:
    print(f"PERINGATAN: {w}")
if errors:
    for e in errors:
        print(f"GAGAL: {e}")
    sys.exit(1)
print(f"LULUS: {len(by_id)} ekstensi, {total_versions} versi, "
      f"{len(catalogs)} katalog aplikasi; "
      f"{len(warnings)} peringatan tanda tangan placeholder.")
