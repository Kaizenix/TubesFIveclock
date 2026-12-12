# Validasi cakupan PKLot UFPR04

Penghitungan di bawah menggunakan [CSV per citra](../results/ufpr04_lengkap/prediksi_per_citra.csv). Pemeriksaan paket mencocokkan SHA-256 untuk 61 JPG aktif dengan [manifest proposal](manifest.json) dan memeriksa keberadaan pasangan XML pada klon Git. Verifikasi byte arsip sumber dicatat dalam [laporan QA](../docs/qa.md).

| Profil ROI | Citra | Foto–petak | Label valid | Tanpa label valid | Foto acuan |
|---|---:|---:|---:|---:|---|
| `roi_2012_12_28` | 274 | 7.672 | 7.671 | 1 | `2012-12-28_09_00_04.jpg` |
| `roi_2013_01_15` | 1.251 | 35.028 | 34.937 | 91 | `2013-01-16_09_00_04.jpg` |
| `roi_proposal` | 2.266 | 63.448 | 63.237 | 211 | `2012-12-22_09_40_05.jpg` |

| Total | 3.791 | 106.148 | 105.845 | 303 | |

Uji 36 foto memakai empat petak per foto dengan 144 observasi. Uji tanggal baru memakai 2.633 foto dari 20 tanggal dan 73.531 observasi berlabel. Tanggal kalibrasi final, historis, dan tambahan, pengembangan, serta uji proposal dikeluarkan dari subset tanggal baru. Baris tanpa label tetap tersedia sebagai prediksi dan dikeluarkan dari penskoran.

Unduh arsip resmi PKLot mengikuti [panduan data](README.md) dan ekstrak folder UFPR04 untuk menjalankan mode lengkap. Arsip penuh merupakan dependensi lokal. Letakkan di luar repositori atau pakai folder lokal yang diabaikan Git.
