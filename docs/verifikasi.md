# Verifikasi: Skripsi vs Aplikasi

Kolom Skripsi disalin dari Bab IV. Kolom Aplikasi dihitung ulang dari `data/ulasan_bersih.csv` dengan pengaturan skripsi (scikit-learn 1.7.2, scipy 1.15.3). Dibuat oleh `scripts/buat_verifikasi.py`.

**160 dari 160 butir sama; 0 berbeda.**

| Bagian | Butir | Skripsi | Aplikasi | Status |
|---|---|---|---|---|
| Tabel 4.10 | Korpus mentah | 5.041 | 5.041 | Sama |
| Tabel 4.10 | Setelah penyaringan awal | 3.843 | 3.843 | Sama |
| Tabel 4.10 | Data akhir | 2.105 | 2.105 | Sama |
| Bab IV | Teks unik pada korpus mentah | 3.881 | 3.881 | Sama |
| Tabel 4.3 | Rating 1 (mentah) | 724 | 724 | Sama |
| Tabel 4.11 | Rating 1 (bersih) | 617 | 617 | Sama |
| Tabel 4.3 | Rating 2 (mentah) | 132 | 132 | Sama |
| Tabel 4.11 | Rating 2 (bersih) | 104 | 104 | Sama |
| Tabel 4.3 | Rating 3 (mentah) | 160 | 160 | Sama |
| Tabel 4.11 | Rating 3 (bersih) | 98 | 98 | Sama |
| Tabel 4.3 | Rating 4 (mentah) | 310 | 310 | Sama |
| Tabel 4.11 | Rating 4 (bersih) | 111 | 111 | Sama |
| Tabel 4.3 | Rating 5 (mentah) | 3.715 | 3.715 | Sama |
| Tabel 4.11 | Rating 5 (bersih) | 1.175 | 1.175 | Sama |
| Tabel 4.3 | Rata-rata rating mentah | 4,22 | 4,22 | Sama |
| Tabel 4.11 | Rata-rata rating bersih | 3,53 | 3,53 | Sama |
| Tabel 4.12 | Kosakata sebelum min_df | 1.491 | 1.491 | Sama |
| Tabel 4.12 | Jumlah fitur | 690 | 690 | Sama |
| Tabel 4.12 | Rata-rata fitur per ulasan | 6,95 | 6,95 | Sama |
| Tabel 4.12 | Sparsity (%) | 98,99 | 98,99 | Sama |
| Tabel 4.13 | Term ke-1 | cepat (0,0583) | cepat (0,0583) | Sama |
| Tabel 4.13 | Term ke-2 | terimakasih (0,0537) | terimakasih (0,0537) | Sama |
| Tabel 4.13 | Term ke-3 | respon (0,0526) | respon (0,0526) | Sama |
| Tabel 4.13 | Term ke-4 | baik (0,0507) | baik (0,0507) | Sama |
| Tabel 4.13 | Term ke-5 | penjelasan (0,0478) | penjelasan (0,0478) | Sama |
| Tabel 4.13 | Term ke-6 | ramah (0,0436) | ramah (0,0436) | Sama |
| Tabel 4.13 | Term ke-7 | bantu (0,0435) | bantu (0,0435) | Sama |
| Tabel 4.13 | Term ke-8 | konsultasi (0,0375) | konsultasi (0,0375) | Sama |
| Tabel 4.13 | Term ke-9 | bayar (0,0356) | bayar (0,0356) | Sama |
| Tabel 4.13 | Term ke-10 | obat (0,0331) | obat (0,0331) | Sama |
| Tabel 4.13 | Term ke-11 | bagus (0,0312) | bagus (0,0312) | Sama |
| Tabel 4.13 | Term ke-12 | chat (0,0308) | chat (0,0308) | Sama |
| Tabel 4.13 | Term ke-13 | jelas (0,0286) | jelas (0,0286) | Sama |
| Tabel 4.13 | Term ke-14 | detail (0,0281) | detail (0,0281) | Sama |
| Tabel 4.13 | Term ke-15 | mudah (0,0279) | mudah (0,0279) | Sama |
| Tabel 4.13 | Term ke-16 | layanan (0,0257) | layanan (0,0257) | Sama |
| Tabel 4.13 | Term ke-17 | tidak (0,0249) | tidak (0,0249) | Sama |
| Tabel 4.13 | Term ke-18 | puas (0,0244) | puas (0,0244) | Sama |
| Tabel 4.13 | Term ke-19 | tidak_bisa (0,0216) | tidak_bisa (0,0216) | Sama |
| Tabel 4.13 | Term ke-20 | jawaban (0,0200) | jawaban (0,0200) | Sama |
| Tabel 4.14 | Varians SVD 20 (%) | 29,0 | 29,0 | Sama |
| Tabel 4.14 | Varians SVD 50 (%) | 45,8 | 45,8 | Sama |
| Tabel 4.14 | Varians SVD 100 (%) | 60,9 | 60,9 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 2 | 0,028 | 0,028 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 3 | 0,017 | 0,017 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 4 | 0,014 | 0,014 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 5 | 0,011 | 0,011 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 6 | 0,012 | 0,012 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 7 | 0,015 | 0,015 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 8 | 0,018 | 0,018 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 9 | 0,018 | 0,018 | Sama |
| Tabel 4.15 | Euclidean + Ward, k = 10 | 0,020 | 0,020 | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 2 | 0,010* | 0,010* | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 3 | 0,004* | 0,004* | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 4 | 0,005 | 0,005 | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 5 | 0,006 | 0,006 | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 6 | 0,003 | 0,003 | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 7 | 0,004 | 0,004 | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 8 | 0,001* | 0,001* | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 9 | 0,002* | 0,002* | Sama |
| Tabel 4.15 | Euclidean + Complete, k = 10 | -0,000* | -0,000* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 2 | 0,018* | 0,018* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 3 | 0,025* | 0,025* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 4 | 0,026* | 0,026* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 5 | 0,023* | 0,023* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 6 | 0,022* | 0,022* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 7 | 0,018* | 0,018* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 8 | 0,021* | 0,021* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 9 | 0,021* | 0,021* | Sama |
| Tabel 4.15 | Euclidean + Average, k = 10 | 0,020* | 0,020* | Sama |
| Tabel 4.15 | Cosine + Complete, k = 2 | 0,017* | 0,017* | Sama |
| Tabel 4.15 | Cosine + Complete, k = 3 | 0,006* | 0,006* | Sama |
| Tabel 4.15 | Cosine + Complete, k = 4 | 0,006 | 0,006 | Sama |
| Tabel 4.15 | Cosine + Complete, k = 5 | 0,009 | 0,009 | Sama |
| Tabel 4.15 | Cosine + Complete, k = 6 | 0,003 | 0,003 | Sama |
| Tabel 4.15 | Cosine + Complete, k = 7 | 0,004 | 0,004 | Sama |
| Tabel 4.15 | Cosine + Complete, k = 8 | -0,002* | -0,002* | Sama |
| Tabel 4.15 | Cosine + Complete, k = 9 | 0,000* | 0,000* | Sama |
| Tabel 4.15 | Cosine + Complete, k = 10 | -0,005* | -0,005* | Sama |
| Tabel 4.15 | Cosine + Average, k = 2 | 0,055 | 0,055 | Sama |
| Tabel 4.15 | Cosine + Average, k = 3 | 0,044 | 0,044 | Sama |
| Tabel 4.15 | Cosine + Average, k = 4 | 0,035* | 0,035* | Sama |
| Tabel 4.15 | Cosine + Average, k = 5 | 0,031* | 0,031* | Sama |
| Tabel 4.15 | Cosine + Average, k = 6 | 0,035* | 0,035* | Sama |
| Tabel 4.15 | Cosine + Average, k = 7 | 0,032* | 0,032* | Sama |
| Tabel 4.15 | Cosine + Average, k = 8 | 0,031* | 0,031* | Sama |
| Tabel 4.15 | Cosine + Average, k = 9 | 0,036* | 0,036* | Sama |
| Tabel 4.15 | Cosine + Average, k = 10 | 0,035* | 0,035* | Sama |
| Tabel 4.15 | Pembagian valid | 19 | 19 | Sama |
| Tabel 4.17 | Memenuhi aturan seleksi | 15 | 15 | Sama |
| Tabel 4.16 | TF-IDF murni: tertinggi mentah | 0,038 | 0,038 | Sama |
| Tabel 4.16 | TF-IDF murni: tertinggi valid k ≥ 4 | 0,006 | 0,006 | Sama |
| Tabel 4.16 | TF-IDF murni: kombinasi valid | 11 | 11 | Sama |
| Tabel 4.16 | SVD 20: tertinggi mentah | 0,203 | 0,203 | Sama |
| Tabel 4.16 | SVD 20: tertinggi valid k ≥ 4 | 0,203 | 0,203 | Sama |
| Tabel 4.16 | SVD 20: kombinasi valid | 45 | 45 | Sama |
| Tabel 4.16 | SVD 50: tertinggi mentah | 0,080 | 0,080 | Sama |
| Tabel 4.16 | SVD 50: tertinggi valid k ≥ 4 | 0,060 | 0,060 | Sama |
| Tabel 4.16 | SVD 50: kombinasi valid | 19 | 19 | Sama |
| Tabel 4.16 | SVD 100: tertinggi mentah | 0,055 | 0,055 | Sama |
| Tabel 4.16 | SVD 100: tertinggi valid k ≥ 4 | 0,020 | 0,020 | Sama |
| Tabel 4.16 | SVD 100: kombinasi valid | 19 | 19 | Sama |
| Tabel 4.17 | Peringkat 1 | Euclidean + Ward, k = 10, 0,020, 2,42%–30,40% | Euclidean + Ward, k = 10, 0,020, 2,42%–30,40% | Sama |
| Tabel 4.17 | Peringkat 2 | Euclidean + Ward, k = 9, 0,018, 2,66%–30,40% | Euclidean + Ward, k = 9, 0,018, 2,66%–30,40% | Sama |
| Tabel 4.17 | Peringkat 3 | Euclidean + Ward, k = 8, 0,018, 4,56%–33,06% | Euclidean + Ward, k = 8, 0,018, 4,56%–33,06% | Sama |
| Tabel 4.17 | Peringkat 4 | Euclidean + Ward, k = 7, 0,015, 4,56%–37,77% | Euclidean + Ward, k = 7, 0,015, 4,56%–37,77% | Sama |
| Tabel 4.17 | Peringkat 5 | Euclidean + Ward, k = 4, 0,014, 4,56%–53,87% | Euclidean + Ward, k = 4, 0,014, 4,56%–53,87% | Sama |
| Bab IV | Silhouette model terpilih | 0,020 | 0,020 | Sama |
| Tabel 4.18 | k = 2: bawah / atas / celah | 7,717 / 9,990 / 2,273 | 7,717 / 9,990 / 2,273 | Sama |
| Tabel 4.18 | k = 3: bawah / atas / celah | 7,218 / 7,717 / 0,499 | 7,218 / 7,717 / 0,499 | Sama |
| Tabel 4.18 | k = 4: bawah / atas / celah | 7,035 / 7,218 / 0,182 | 7,035 / 7,218 / 0,182 | Sama |
| Tabel 4.18 | k = 5: bawah / atas / celah | 6,802 / 7,035 / 0,233 | 6,802 / 7,035 / 0,233 | Sama |
| Tabel 4.18 | k = 6: bawah / atas / celah | 6,696 / 6,802 / 0,106 | 6,696 / 6,802 / 0,106 | Sama |
| Tabel 4.18 | k = 7: bawah / atas / celah | 6,522 / 6,696 / 0,174 | 6,522 / 6,696 / 0,174 | Sama |
| Tabel 4.18 | k = 8: bawah / atas / celah | 6,420 / 6,522 / 0,102 | 6,420 / 6,522 / 0,102 | Sama |
| Tabel 4.18 | k = 9: bawah / atas / celah | 6,228 / 6,420 / 0,192 | 6,228 / 6,420 / 0,192 | Sama |
| Tabel 4.18 | k = 10: bawah / atas / celah | 6,064 / 6,228 / 0,164 | 6,064 / 6,228 / 0,164 | Sama |
| Bab IV | ARI rata-rata | 0,403 | 0,403 | Sama |
| Bab IV | ARI simpangan baku | 0,054 | 0,054 | Sama |
| Bab IV | ARI minimum / maksimum | 0,331 / 0,496 | 0,331 / 0,496 | Sama |
| Tabel 4.19 | Cluster 1: anggota (persen) | 640 (30,4%) | 640 (30,4%) | Sama |
| Tabel 4.19 | Cluster 1: 10 kata kunci | terimakasih, baik, bantu, konsultasi, ramah, cepat, layanan, respon, penjelasan, kesehatan | terimakasih, baik, bantu, konsultasi, ramah, cepat, layanan, respon, penjelasan, kesehatan | Sama |
| Tabel 4.21 | Cluster 1: rating 1–5 | 105 / 16 / 22 / 36 / 461 | 105 / 16 / 22 / 36 / 461 | Sama |
| Tabel 4.21 | Cluster 1: rata-rata rating | 4,14 | 4,14 | Sama |
| Tabel 4.19 | Cluster 2: anggota (persen) | 442 (21,0%) | 442 (21,0%) | Sama |
| Tabel 4.19 | Cluster 2: 10 kata kunci | tidak, sakit, tidak_bisa, tanya, bayar, rumah, obat, buka, bantu, pakai | tidak, sakit, tidak_bisa, tanya, bayar, rumah, obat, buka, bantu, pakai | Sama |
| Tabel 4.21 | Cluster 2: rating 1–5 | 227 / 35 / 35 / 19 / 126 | 227 / 35 / 35 / 19 / 126 | Sama |
| Tabel 4.21 | Cluster 2: rata-rata rating | 2,51 | 2,51 | Sama |
| Tabel 4.19 | Cluster 3: anggota (persen) | 234 (11,1%) | 234 (11,1%) | Sama |
| Tabel 4.19 | Cluster 3: 10 kata kunci | bayar, chat, gratis, lama, balas, konsultasi, tidak_ada, tunggu, jam, menit | bayar, chat, gratis, lama, balas, konsultasi, tidak_ada, tunggu, jam, menit | Sama |
| Tabel 4.21 | Cluster 3: rating 1–5 | 149 / 24 / 15 / 19 / 27 | 149 / 24 / 15 / 19 / 27 | Sama |
| Tabel 4.21 | Cluster 3: rata-rata rating | 1,94 | 1,94 | Sama |
| Tabel 4.19 | Cluster 4: anggota (persen) | 183 (8,7%) | 183 (8,7%) | Sama |
| Tabel 4.19 | Cluster 4: 10 kata kunci | penjelasan, detail, jelas, jawab, sehat, pertanyaan, terimakasih, sabar, baik, ramah | penjelasan, detail, jelas, jawab, sehat, pertanyaan, terimakasih, sabar, baik, ramah | Sama |
| Tabel 4.21 | Cluster 4: rating 1–5 | 8 / 3 / 3 / 7 / 162 | 8 / 3 / 3 / 7 / 162 | Sama |
| Tabel 4.21 | Cluster 4: rata-rata rating | 4,70 | 4,70 | Sama |
| Tabel 4.19 | Cluster 5: anggota (persen) | 156 (7,4%) | 156 (7,4%) | Sama |
| Tabel 4.19 | Cluster 5: 10 kata kunci | cepat, respon, terimakasih, ramah, sembuh, mantap, tanggap, baik, bantu, jelas | cepat, respon, terimakasih, ramah, sembuh, mantap, tanggap, baik, bantu, jelas | Sama |
| Tabel 4.21 | Cluster 5: rating 1–5 | 2 / 3 / 3 / 4 / 144 | 2 / 3 / 3 / 4 / 144 | Sama |
| Tabel 4.21 | Cluster 5: rata-rata rating | 4,83 | 4,83 | Sama |
| Tabel 4.19 | Cluster 6: anggota (persen) | 148 (7,0%) | 148 (7,0%) | Sama |
| Tabel 4.19 | Cluster 6: 10 kata kunci | obat, resep, cocok, beli, apotek, pesan, cepat, tebus, respon, lama | obat, resep, cocok, beli, apotek, pesan, cepat, tebus, respon, lama | Sama |
| Tabel 4.21 | Cluster 6: rating 1–5 | 73 / 11 / 10 / 10 / 44 | 73 / 11 / 10 / 10 / 44 | Sama |
| Tabel 4.21 | Cluster 6: rata-rata rating | 2,60 | 2,60 | Sama |
| Tabel 4.19 | Cluster 7: anggota (persen) | 99 (4,7%) | 99 (4,7%) | Sama |
| Tabel 4.19 | Cluster 7: 10 kata kunci | puas, jawaban, cepat, terimakasih, respon, penjelasan, baik, jelas, layanan, ramah | puas, jawaban, cepat, terimakasih, respon, penjelasan, baik, jelas, layanan, ramah | Sama |
| Tabel 4.21 | Cluster 7: rating 1–5 | 18 / 5 / 0 / 5 / 71 | 18 / 5 / 0 / 5 / 71 | Sama |
| Tabel 4.21 | Cluster 7: rata-rata rating | 4,07 | 4,07 | Sama |
| Tabel 4.19 | Cluster 8: anggota (persen) | 96 (4,6%) | 96 (4,6%) | Sama |
| Tabel 4.19 | Cluster 8: 10 kata kunci | mudah, paham, penjelasan, mengerti, ramah, jelas, respon, cepat, detail, terimakasih | mudah, paham, penjelasan, mengerti, ramah, jelas, respon, cepat, detail, terimakasih | Sama |
| Tabel 4.21 | Cluster 8: rating 1–5 | 0 / 0 / 2 / 5 / 89 | 0 / 0 / 2 / 5 / 89 | Sama |
| Tabel 4.21 | Cluster 8: rata-rata rating | 4,91 | 4,91 | Sama |
| Tabel 4.19 | Cluster 9: anggota (persen) | 56 (2,7%) | 56 (2,7%) | Sama |
| Tabel 4.19 | Cluster 9: 10 kata kunci | bagus, cepat, penjelasan, detail, bantu, tanggap, respon, pekerjaan, ramah, terimakasih | bagus, cepat, penjelasan, detail, bantu, tanggap, respon, pekerjaan, ramah, terimakasih | Sama |
| Tabel 4.21 | Cluster 9: rating 1–5 | 2 / 0 / 1 / 4 / 49 | 2 / 0 / 1 / 4 / 49 | Sama |
| Tabel 4.21 | Cluster 9: rata-rata rating | 4,75 | 4,75 | Sama |
| Tabel 4.19 | Cluster 10: anggota (persen) | 51 (2,4%) | 51 (2,4%) | Sama |
| Tabel 4.19 | Cluster 10: 10 kata kunci | masuk, kode, tidak_bisa, otp, verifikasi, nomor, susah, email, masukan, daftar | masuk, kode, tidak_bisa, otp, verifikasi, nomor, susah, email, masukan, daftar | Sama |
| Tabel 4.21 | Cluster 10: rating 1–5 | 33 / 7 / 7 / 2 / 2 | 33 / 7 / 7 / 2 / 2 | Sama |
| Tabel 4.21 | Cluster 10: rata-rata rating | 1,69 | 1,69 | Sama |
