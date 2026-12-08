# Inventaris skripsi dan audit aplikasi lama

Sumber: `dokskripsi/SKRIPSI.docx` (versi 2 Desember 2026), notebook di `code/tfidf/tfidf/` dan
`code/clustering/clustering/`. Isi `clustering.zip` dan `tfidf.zip` adalah versi lama (tanpa SVD, `max_df = 0,4`)
dan tidak dipakai.

## Tahap 1: Inventaris

### Dataset
| Butir | Isi |
|---|---|
| Sumber | Google Play, `com.alodokter.android`, bahasa Indonesia, ulasan 2024–2025, diambil 20 November 2026 |
| Observasi | 5.041 mentah → 3.843 setelah penyaringan awal → 2.105 data akhir |
| Atribut (Tabel 4.1) | `reviewId` (teks), `content` (teks), `score` (1–5), `at` (tanggal-waktu) |

### Praproses
| Tahap | Isi |
|---|---|
| Penyaringan awal | Ulasan kosong, duplikat teks (tanpa membedakan huruf besar-kecil), dan didominasi bahasa Inggris dibuang |
| Enam tahap (Tabel 4.4–4.9) | cleaning, case folding, normalizing, tokenizing (kata ulang, negasi digabung), stopword removal (negasi dipertahankan), stemming Sastrawi |
| Penyaringan akhir | ≥ 3 token, bukan pujian generik, bukan pertanyaan medis, teks bag-of-words unik |

### Ekstraksi fitur
TF-IDF dengan idf smoothing, `min_df = 3`, normalisasi L2, tanpa `max_df`, unigram dipisah spasi. TruncatedSVD 100
komponen (`random_state = 42`) lalu normalisasi L2 ulang. Pembanding: TF-IDF murni, SVD 20, SVD 50.

### Uji asumsi
Tidak ada (bukan data numerik; tidak ada KMO, multikolinearitas, atau standardisasi z-score/min-max).

### Clustering
AHC dengan lima konfigurasi: Euclidean + Ward/Complete/Average dan Cosine + Complete/Average. Ward hanya dengan
Euclidean. k = 2 sampai 10. Terpilih Euclidean + Ward, k = 10.

### Penentuan k dan validasi
Silhouette rata-rata dengan metrik yang sama. Tidak valid bila cluster terkecil < 2% atau terbesar > 90%. Seleksi
pada k ≥ 4. Skala Kaufman & Rousseeuw. Pendukung: celah tinggi dendrogram dan ARI pada 15 subsampel 80%. Tidak ada
korelasi cophenetic, elbow, atau Davies-Bouldin.

### Interpretasi
Top 10 kata kunci TF-IDF per cluster, 5 ulasan terdekat centroid (ruang SVD), distribusi rating sebagai konteks.
Pengodean TAM (30 ulasan per cluster, 3 pengkode, Fleiss' kappa, suara terbanyak) direncanakan
di Bab III; hasilnya ada di Tabel 4.23 (Fleiss' kappa 0,748, substansial) dan Tabel 4.24 (konstruk dominan per cluster).

### Daftar visual
| No | Jenis | Isi | Fungsi | Di aplikasi |
|---|---|---|---|---|
| Gbr 2.1, 2.2; Tbl 2.2–2.6, 3.1, 3.2 | ilustrasi dan teori | contoh dendrogram, SDLC, simbol UML, jadwal | landasan | tidak |
| Gbr 3.1 | diagram | kerangka penelitian | alur metode | Tentang |
| Tbl 2.1 | tabel | konstruk, definisi, contoh, literatur | skema TAM | Pemetaan TAM |
| Tbl 2.7 | tabel | 7 fase | model konseptual | Tentang |
| Tbl 4.1, 4.2, 4.3, 4.10, 4.11 | tabel | atribut, sampel, rating, penyaringan | deskripsi data | Data ulasan |
| Tbl 4.4–4.9 | tabel | 5 sampel × 6 tahap | jejak praproses | Praproses teks |
| Tbl 4.12, 4.13, 4.14; Gbr 4.1 | tabel, bar horizontal | matriks, 20 term, varians SVD | ruang fitur | Fitur TF-IDF |
| Tbl 4.15, 4.16, 4.17; Gbr 4.2 | tabel, grafik garis | Silhouette, sensitivitas, 5 teratas | evaluasi, Hipotesis 1 | Evaluasi konfigurasi |
| Gbr 4.3; Tbl 4.18 | dendrogram, tabel | Ward Euclidean lastp 30; celah | pilihan k | Dendrogram |
| Tbl 4.19, 4.20, 4.21 | tabel | kata kunci, ulasan representatif, rating | profil, Hipotesis 2 | Profil cluster |

Angka kunci untuk verifikasi ada di `core/thesis.py` dan hasil pembandingannya di `docs/verifikasi.md`.

## Tahap 2: Audit aplikasi lama

| Elemen lama | Padanan skripsi | Label | Tindakan |
|---|---|---|---|
| Data contoh *dummy* sebagai default | data 2.105 | PERBAIKI | default data skripsi di `data/` |
| Pilih kolom, batas periode | Bab III | PERTAHANKAN | tetap untuk unggahan |
| Hapus duplikat, minimal 3 kata | penyaringan akhir | PERBAIKI | penyaringan dilakukan di luar aplikasi, sesuai Bab III |
| `max_features` 1500, `max_df` 0,9, bigram, pola token bawaan | tidak ada | HAPUS | TF-IDF mengikuti Bab III |
| Sampel acak maks. 2.000 ulasan | tidak ada | HAPUS | seluruh 2.105 ulasan dipakai |
| Clustering langsung pada TF-IDF | SVD 100 + L2 | PERBAIKI | penyebab utama angka lama berbeda |
| Ambang hanya terkecil ≥ 2% | 2% dan 90%, seleksi k ≥ 4 | PERBAIKI | |
| Corong penyaringan | Tbl 4.10 | PERBAIKI | |
| Contoh pembersihan teks | Tbl 4.4–4.9 | PERBAIKI | dari kolom tahap di `praproses.csv` |
| Sebaran rating | Tbl 4.3, 4.11 | PERBAIKI | tabel, bukan grafik |
| Histogram panjang, tren bulanan, ulasan bernegasi | hanya teks | HAPUS | angka dalam paragraf |
| Kata berbobot TF-IDF | Tbl 4.13, Gbr 4.1 | PERBAIKI | |
| Grafik Silhouette | Gbr 4.2 | PERBAIKI | |
| Heatmap Silhouette | Tbl 4.15 | PERBAIKI | tabel bertanda * |
| Skala Silhouette | Bab III | PERTAHANKAN | ambang dengan pembulatan dua desimal |
| Dendrogram, tabel celah | Gbr 4.3, Tbl 4.18 | PERBAIKI | lastp 30, tinggi bawah dan atas |
| Treemap, scatter SVD 2D/3D, Silhouette per ulasan | tidak ada | HAPUS | |
| Bar ukuran cluster, stacked bar rating | Tbl 4.19, 4.21 | PERBAIKI | tabel |
| Leksikon TAM otomatis, Sankey, radar, lift, heatmap konstruk, rekomendasi | tidak ada | HAPUS | |
| Skema Tabel 2.1 | Tbl 2.1 | PERTAHANKAN | |
| Cohen's kappa dua pengkode | Fleiss' kappa 3 pengkode | PERBAIKI | |
| Tabel hasil ulasan | RM 3 | PERTAHANKAN | |
| Tab Tentang | Tbl 2.7, Gbr 3.1 | PERBAIKI | |
| Palet Tableau 10 dan aksen `#0F766E` | Tbl 3.1 | PERBAIKI | `docs/token_desain.md` |
| - | Tbl 4.1, 4.2, 4.12, 4.14, 4.16, 4.17, 4.20, ARI, kartu ringkasan, halaman Verifikasi | TAMBAHKAN | |

## Keputusan yang disetujui

1. Halaman TAM menampilkan Tabel 2.1 dan menghitung kesepakatan dari lembar yang diunggah. Teks rekomendasi tidak
   dibuat sampai Bab IV menuliskannya.
2. Lima konfigurasi skripsi menjadi default. Ukuran jarak dan linkage lain ada di mode eksplorasi berlabel.
3. Hanya Gambar 4.1, 4.2, dan 4.3 yang menjadi grafik; selebihnya tabel.
4. Tema terang saja, mengikuti dokumen skripsi.
5. Revisi kedua (permintaan: lebih sederhana): 11 halaman diringkas menjadi 7. Tabel 4.1, 4.2, 4.3, 4.4–4.9, 4.12–4.14, 4.16, 4.17, Gambar 3.1, Tabel 2.7, dan halaman Verifikasi tidak lagi tampil di web; Tabel 4.18 dipindah ke expander. Pengaturan selain konfigurasi dan k dipindah ke expander Lanjutan. Verifikasi tetap tersedia lewat `scripts/buat_verifikasi.py` dan `docs/verifikasi.md`.
