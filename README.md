# Dashboard Statistik Kota Depok

Dashboard statis (HTML + JS murni, tanpa dependensi) tentang Kota Depok: peta interaktif 11 kecamatan,
kependudukan, kepadatan, IPM, kemiskinan, pengangguran, dan pertumbuhan ekonomi.

Disusun oleh **Bagas Marendra** ([@bagasmarendra](https://github.com/bagasmarendra)).

**Sumber data:** BPS Kota Depok ([depokkota.bps.go.id](https://depokkota.bps.go.id)),
terutama publikasi *Kota Depok Dalam Angka*.

> ⚠️ Angka di `data/depok.json` dimasukkan manual dari publikasi BPS Kota Depok karena situs BPS
> tidak bisa diakses otomatis saat dashboard dibuat. Cocokkan dengan tabel resmi BPS sebelum dipakai
> untuk keperluan resmi.

## Menjalankan

```bash
python -m http.server 8000
```

Buka http://localhost:8000. Bisa juga dipublikasikan lewat **GitHub Pages**
(Settings → Pages → Deploy from branch `main`, folder `/`).

## Memperbarui data

Angka per kecamatan untuk tiap tema ada di `data/depok.json`, bagian `tema_kecamatan[].nilai`:

```json
{ "id": "kesehatan", "nilai": { "Beji": { "puskesmas": 2, "posyandu": 90 } } }
```

Total kota dihitung otomatis bila ke-11 kecamatan terisi.

Semua angka ada di `data/depok.json`. Untuk mengambil data resmi lewat WebAPI BPS:

```bash
export BPS_KEY=api_key_anda
python scripts/fetch_bps.py cari "penduduk"
python scripts/fetch_bps.py ambil <var_id>
```

## Isi dashboard

- **Filter kecamatan**: lewat menu, chip, klik peta, atau klik peringkat; semua bagian ikut berubah dan URL bisa dibagikan (mis. `index.html#sukmajaya`)
- Profil kecamatan: penduduk, luas, kepadatan vs rata-rata kota, daftar kelurahan
- Pendidikan per kecamatan: jumlah PAUD, TK, SD, SMP, SMA, SMK (Kemendikdasmen); peta bisa diwarnai menurut jumlah sekolah
- Kesehatan per kecamatan: kerangka sudah ada, angka belum tersedia

- Peta kecamatan yang bisa diwarnai menurut kepadatan, jumlah penduduk, atau luas

- Ringkasan: penduduk, luas, kepadatan, IPM, % penduduk miskin, TPT, laju pertumbuhan ekonomi
- Tren jumlah penduduk 2020–2024
- Penduduk, kepadatan, dan luas wilayah per kecamatan (11 kecamatan)
- Tren IPM, kemiskinan, pengangguran terbuka, dan pertumbuhan PDRB
- Tombol tabel data; tampilan gelap/terang mengikuti pengaturan perangkat

## Sumber data lain

- **Pendidikan**: [Kemendikdasmen, Data Referensi Pendidikan](https://referensi.data.kemendikdasmen.go.id/satpen/dikdas/026600/2), Kota Depok (kode 026600), diakses 17 Desember 2026.
- **Kesehatan**: belum tersedia. Satu Data Kota Depok, Open Data Jawa Barat, dan Satu Data Indonesia menolak akses dari server pembuat dashboard.

## Sumber peta

`data/depok-kecamatan.geojson` diambil dari batas kecamatan Kemendagri 2020
([Alf-Anas/batas-administrasi-indonesia](https://github.com/Alf-Anas/batas-administrasi-indonesia)),
hanya 11 kecamatan Kota Depok (kode 3276), lalu disederhanakan.
