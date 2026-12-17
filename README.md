# Dashboard Statistik Kota Depok

Dashboard statis (HTML + JS murni, tanpa dependensi) tentang Kota Depok: kependudukan,
kepadatan per kecamatan, IPM, kemiskinan, pengangguran, dan pertumbuhan ekonomi.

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

Semua angka ada di `data/depok.json`. Untuk mengambil data resmi lewat WebAPI BPS:

```bash
export BPS_KEY=api_key_anda
python scripts/fetch_bps.py cari "penduduk"
python scripts/fetch_bps.py ambil <var_id>
```

## Isi dashboard

- Ringkasan: penduduk, luas, kepadatan, IPM, % penduduk miskin, TPT, laju pertumbuhan ekonomi
- Tren jumlah penduduk 2020–2024
- Penduduk, kepadatan, dan luas wilayah per kecamatan (11 kecamatan)
- Tren IPM, kemiskinan, pengangguran terbuka, dan pertumbuhan PDRB
- Tombol tabel (tampilan data) dan mode gelap/terang
