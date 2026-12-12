# Fiveclock — Deteksi Status Petak Parkir

Tugas besar Pengolahan Citra Digital, kelas RA, Institut Teknologi Sumatera. Fiveclock mendeteksi petak kosong atau terisi dari foto statis kamera PKLot UFPR04.

Repositori pengumpulan: [Kaizenix/TubesFIveclock](https://github.com/Kaizenix/TubesFIveclock).

Repositori ini dirakit dari lima paket peran. Petunjuk berjalan setelah PR Data, CV, Aplikasi, dan QA masuk. Laporan dan bukti koordinasi masuk dari PR PM.

| Lokasi | Isi |
|---|---|
| `data/` | Foto dan XML, manifest, pembagian tanggal, dan lisensi |
| `parking.py` | Pipeline pengolahan dan evaluasi proposal |
| `batch_ufpr04.py` | Batch untuk 28 petak pada seluruh UFPR04 |
| `app.py` | Aplikasi web lokal |
| `results/` | Metrik proposal, model, CSV, dan hasil UFPR04 lengkap |
| `tests/` | Uji Python dan Chromium |
| `docs/` dan `progres/` | Laporan, slide, demo, QA, serta riwayat proyek |

## Menjalankan proyek

```powershell
py -m pip install -r requirements.txt
py app.py
```

Mode proposal membuka 36 foto × 4 petak. Untuk mode tambahan, unduh [arsip resmi PKLot](https://web.inf.ufpr.br/vri/databases/parking-lot-database/) dan ekstrak folder UFPR04. Sesuaikan jalur dengan komputer yang digunakan.

```powershell
py app.py --dataset-ufpr04 ".\dataset\UFPR04"
```

| Bukti | Berkas |
|---|---|
| Pembagian data dan lisensi | [Panduan data](data/README.md) |
| Laporan lima bab | [Word](docs/Fiveclock_Laporan_Akhir_Lengkap.docx) dan [PDF](docs/Fiveclock_Laporan_Akhir_Lengkap.pdf) |
| Metrik proposal | [Metrik 36 foto × 4 petak](results/metrik.csv) |
| Metrik tambahan | [Hasil 3.791 citra × 28 petak](results/ufpr04_lengkap/README.md) |
| Demo dan verifikasi | [Panduan demo](docs/panduan_demo.md) dan [QA](docs/qa.md) |

Sumber snapshot proyek [Kaizenix/FIveclock](https://github.com/Kaizenix/FIveclock/tree/42e065012820258430f02e62d73c776f28fd6a32). Foto dan anotasi PKLot digunakan dengan lisensi CC BY 4.0 sebagaimana dirinci dalam panduan data.
