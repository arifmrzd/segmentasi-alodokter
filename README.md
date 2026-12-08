# Segmentasi Ulasan Pengguna Alodokter (dashboard Streamlit)

Dashboard untuk skripsi "Segmentasi Ulasan Pengguna Alodokter Menggunakan Hierarchical Clustering untuk Analisis
Faktor Kepuasan Layanan Kesehatan Digital". Semua angka dihitung ulang dari data; dengan pengaturan bawaan hasilnya
sama dengan Bab IV (160 dari 160 angka kunci, lihat `docs/verifikasi.md`).

Versi online: https://segmentasi-alodokter.streamlit.app (Streamlit Community Cloud, Python 3.12).

## Menjalankan

```bash
python -m venv .venv
.venv\Scripts\activate            # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Versi library dipin di `requirements.txt`; scikit-learn dan scipy memengaruhi hasil SVD dan urutan penggabungan AHC.

## Halaman

| Halaman | Isi |
|---|---|
| Ringkasan | Ulasan dianalisis, jumlah cluster, Silhouette, stabilitas ARI, tabel ringkas semua cluster, temuan utama |
| Data dan fitur | Alur penyaringan (Tabel 4.10), distribusi rating (Tabel 4.11), term TF-IDF teratas (Gambar 4.1) |
| Evaluasi | Gambar 4.2 dan Tabel 4.15, dengan pembagian terpilih ditandai |
| Dendrogram | Gambar 4.3; Tabel 4.18 di dalam expander |
| Profil cluster | Pilih satu cluster: anggota, rating, rekomendasi faktor kepuasan (Tabel 4.38), kata kunci (Tabel 4.19), distribusi rating (Tabel 4.21), ulasan representatif (Tabel 4.20), rekomendasi semua cluster |
| Pemetaan TAM | Tabel 2.1, Fleiss' kappa dari tiga lembar pengkode yang diunggah, serta proporsi dan konstruk dominan per cluster (Tabel 4.24) bila kunci peneliti diunggah |
| Hasil ulasan | Semua ulasan dengan cluster, saringan, dan unduhan |
| Tentang | Informasi penelitian, data dan metode, isi setiap halaman, dan tautan aplikasi |

## Kontrol di sidebar

| Kontrol | Fungsi | Nilai skripsi |
|---|---|---|
| Konfigurasi AHC | Salah satu dari lima konfigurasi skripsi | Euclidean + Ward |
| Jumlah cluster (k) | 2–20 | 10 |
| Kembalikan ke pengaturan skripsi | Muncul bila ada pengaturan yang berbeda dari skripsi | - |
| Lanjutan › Sumber data | Data skripsi atau unggah CSV/XLSX berisi teks yang sudah dipraproses | Data skripsi |
| Lanjutan › Ruang fitur, min_df | SVD 100/50/20 atau TF-IDF murni; batas minimal dokumen per term | SVD 100, 3 |
| Lanjutan › Potong dendrogram | Berdasarkan jumlah cluster atau tinggi potong | Jumlah cluster |
| Lanjutan › Jarak dan linkage di luar skripsi | Menambah Manhattan, Minkowski (dengan p), Chebyshev, Correlation dan Single, Weighted, Centroid, Median ke pilihan konfigurasi. Ward, centroid, dan median hanya dengan Euclidean | Mati |

Grafik punya expander **Atur tampilan** (judul, tinggi, format PNG/SVG, dan pilihan khusus grafik). Gambar diunduh
lewat ikon kamera di pojok grafik. Tabel dan data grafik diunduh lewat tombol **Unduh** (CSV/XLSX). Urutan tabel
diubah dengan mengklik judul kolom.

## Struktur

```
app.py              navigasi dan sidebar
views/              satu berkas per halaman
core/               theme, thesis (angka acuan), clustering, pipeline (cache), sidebar, viz, ui, tam, verify
data/               ulasan_bersih.csv (2.105), ulasan_mentah.csv (5.041), praproses.csv (3.843)
docs/               inventaris dan audit, token desain, verifikasi, uji kombinasi, screenshot
scripts/            buat_verifikasi.py, uji_kombinasi.py, ambil_screenshot.ps1
```

## Rekomendasi faktor kepuasan

Tema dan rekomendasi setiap cluster disimpan di `core/thesis.py` (`REKOMENDASI`, sama dengan Tabel 4.38) dan hanya
ditampilkan pada segmentasi skripsi (Euclidean + Ward, k = 10). Kolom konstruk TAM dominan diambil dari
`KONSTRUK_DOMINAN`, yang berisi konstruk dominan Tabel 4.24 dari kode akhir tiga pengkode (Fleiss' kappa 0,748).
Bila dikosongkan, nilainya dihitung dari lembar pengkode dan kunci yang diunggah di halaman Pemetaan TAM.
Kode hasil diskusi untuk tiga ulasan yang ketiga kodenya berbeda disimpan di `KODE_DISKUSI` (nomor 46, 99, dan 149)
dan dipakai pada proporsi konstruk bila lembar yang diunggah memuat ulasan tanpa mayoritas yang sama.

## Verifikasi

```bash
python scripts/buat_verifikasi.py      # menulis docs/verifikasi.md
python scripts/uji_kombinasi.py        # semua jarak × linkage × ruang fitur, k = 2–20
```

## Catatan

- Aplikasi tidak mengklasifikasikan sentimen; rating hanya konteks.
- Lembar pengkode dan kunci yang diunggah di halaman Pemetaan TAM disimpan di `.simpanan/` saat dibuka lewat localhost,
  jadi tetap ada setelah refresh. Di versi online berkas hanya bertahan selama sesi agar tidak terlihat pengunjung lain.
- Pohon linkage dibangun dari `pdist` pada vektor, sama seperti `AgglomerativeClustering` di notebook skripsi, agar
  pembagian pada jarak yang sama persis tetap identik.
