#!/usr/bin/env python3
"""Ambil data dari WebAPI resmi BPS (https://webapi.bps.go.id) untuk Kota Depok (domain 3276).

Butuh API key gratis dari https://webapi.bps.go.id/developer/ .

Contoh:
  export BPS_KEY=xxxx
  python scripts/fetch_bps.py cari "pengangguran"      # cari ID variabel
  python scripts/fetch_bps.py ambil 123                # unduh data variabel ID 123 ke data/raw/
Lalu salin angka yang dibutuhkan ke data/depok.json.
"""
import json, os, sys, urllib.parse, urllib.request

DOMAIN = "3276"  # Kota Depok
BASE = "https://webapi.bps.go.id/v1/api"


def get(path):
    key = os.environ.get("BPS_KEY")
    if not key:
        sys.exit("Set BPS_KEY terlebih dahulu (API key dari webapi.bps.go.id).")
    url = f"{BASE}/{path}/key/{key}/"
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)


def cari(keyword):
    kw = urllib.parse.quote(keyword)
    res = get(f"list/model/var/lang/ind/domain/{DOMAIN}/keyword/{kw}")
    for v in (res.get("data") or [None, []])[1]:
        print(f'{v["var_id"]:>6}  {v["title"]}  ({v.get("unit", "")})')


def ambil(var_id):
    res = get(f"list/model/data/lang/ind/domain/{DOMAIN}/var/{var_id}")
    os.makedirs("data/raw", exist_ok=True)
    out = f"data/raw/var_{var_id}.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    print("Tersimpan:", out)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("cari", "ambil"):
        sys.exit(__doc__)
    {"cari": cari, "ambil": ambil}[sys.argv[1]](sys.argv[2])
