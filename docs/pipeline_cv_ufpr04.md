# Pipeline dan parameter UFPR04

[parking.py](../parking.py) menjadi acuan inferensi klasik pada uji proposal, sementara [batch_ufpr04.py](../batch_ufpr04.py) menggunakan fungsi yang sama untuk 28 petak. Konfigurasi tersimpan di [parameter.json](../results/parameter.json).

1. Konversi citra dan acuan ke grayscale. Pada skenario yang memakai normalisasi, hitung P5 dan P95 dari gabungan ROI pada masing-masing citra.
2. Ubah selisih absolut citra terhadap acuan menjadi mask perubahan. Pada skenario Canny, gunakan ambang 50 dan 150, singkirkan tepi uji dalam jarak satu piksel dari tepi acuan, lalu dilasi 3 × 3.
3. Gabungkan mask selisih dan tepi dengan OR. Pada skenario morfologi, lakukan opening dan closing dengan kernel 3 × 3.
4. Hitung rasio piksel aktif dalam setiap poligon. Nilai yang mencapai ambang okupansi diprediksi terisi.

| Skenario | Ambang selisih | Ambang okupansi | Macro-F1 pengembangan |
|---|---:|---:|---:|
| Baseline | 35 | 30% | 0,9041 |
| Usulan | 15 | 10% | 0,4146 |
| Tiga ablasi | 15 | 10% | Menggunakan konfigurasi usulan |

[Grid pengembangan](../results/penalaan_dev.csv) berisi sembilan kombinasi per metode yang ditelaah. Nilai pengembangan usulan sama pada sembilan kombinasi, sehingga konfigurasi memilih kombinasi pertama sesuai urutan pencarian. HOG + SVM memakai model yang dilatih pada petak 1–4.

Pada 36 foto dan empat petak, baseline memperoleh Macro-F1 0,9552. Usulan dan ketiga ablasi memperoleh 0,3793. Semua 56 petak kosong pada uji proposal melewati ambang usulan. Pada foto hujan `2012-12-14_07_35_02.jpg`, rasio aktif usulan berada pada 70,1–93,9%, sedangkan baseline berada pada 3,5–19,0%. Perbedaan tahap dapat mengubah mask tanpa mengubah kelas bila rasio tetap di sisi ambang yang sama.

Untuk mode lengkap, poligon dan acuan dipilih per profil. Persentil dihitung pada 28 ROI. Baseline dan HOG + SVM cocok dengan prediksi lama saat dibandingkan pada petak 1–4 dari 36 foto yang sama. Pada tanggal baru, Macro-F1 baseline dan usulan adalah 0,8987 dan 0,3076. [Metrik lengkap](../results/ufpr04_lengkap/metrik_ufpr04.csv)
