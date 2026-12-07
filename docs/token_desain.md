# Token desain

Satu sumber kebenaran ada di `core/theme.py`. `.streamlit/config.toml` menyalin nilai yang dibutuhkan tema Streamlit,
dan `core/viz.py` memakai template Plotly `skripsi` dari modul yang sama.

Design Read: dashboard akademik untuk penguji dan peneliti, bahasa visual dokumen skripsi, dial ENERGY 1 / RHYTHM 2 /
MOTION 1. Tenang dan mudah dibaca. Setiap blok diberi tag nomor tabel/gambar agar bisa dicocokkan dengan naskah.

## Warna

Keluarga teal diambil dari arsiran Tabel 3.1 (Waktu Penelitian) di `SKRIPSI.docx`. Kontras dihitung terhadap putih
dengan rumus WCAG 2.1.

| Token | Nilai | Kontras di atas putih | Dipakai untuk |
|---|---|---|---|
| `TEAL[50]` | `#DAEEF3` | 1,20:1 | latar kotak info (`blueBackgroundColor`; teksnya `TEAL[800]`, 10,61:1) |
| `TEAL[100]` | `#B6DDE8` | 1,45:1 | garis tepi panel nilai ringkas, input, garis judul bagian |
| `TEAL[200]` | `#92CDDC` | 1,75:1 | **warna utama skripsi**: sorotan baris/sel terpilih, isian batang Gambar 4.1, cincin "pengaturan aktif". Tidak pernah untuk teks |
| `TEAL[500]` | `#31849B` | 4,28:1 | garis tepi batang, bingkai tooltip. Hanya grafik dan teks besar (≥ 3:1) |
| `TEAL[700]` | `#215868` | 7,89:1 (7,24:1 di atas sidebar) | `primaryColor`: tombol, tautan, slider, nomor tabel di judul bagian, ikon kotak info (`blueColor`), status "sama dengan skripsi" |
| `TEAL[800]` | `#143740` | 12,73:1 | teks judul kolom tabel (`dataframeHeaderTextColor`, di atas `surface_alt`) dan teks kotak info |
| `TEAL[900]` | `#0F282F` | 15,39:1 | `textColor`, tanda X "tidak valid" |
| `surface` | `#FFFFFF` | - | latar halaman dan grafik |
| `surface_alt` | `#EDF7F9` | - | latar sidebar, `secondaryBackgroundColor`, latar judul kolom tabel, jalur batang kata kunci (turunan: TEAL 50 + putih 50%) |
| `grid` | `#E3F1F5` | - | garis kisi grafik |
| `text_muted` | `#41595F` | 7,45:1 (6,84:1 di atas sidebar) | keterangan, label metrik |
| `neutral_line` | `#7A8B91` | 3,54:1 | garis dendrogram di atas titik potong (dashboard dan notebook) |
| teks status "berbeda" | `#8A4B08` | 6,79:1 (6,24:1 di atas sidebar) | penanda di sidebar bila pengaturan menyimpang dari skripsi |

Kotak info Streamlit (`st.info`) dipetakan ke keluarga teal lewat `blueColor`, `blueBackgroundColor`, dan
`blueTextColor`, jadi tidak ada biru bawaan yang keluar dari palet.

Teks di atas `TEAL[200]` memakai `TEAL[900]` (8,78:1), jadi baris yang disorot tetap terbaca.

### Warna kategori cluster (`CLUSTER`)

Satu palet untuk dashboard dan `clustering.ipynb` (`WARNA_CLUSTER`), sehingga Gambar 4.3 di skripsi dan di dashboard
sama persis. Warna mengikuti nomor cluster (1 = anggota terbanyak), bukan urutan kiri ke kanan seperti bawaan scipy.
Cabang di atas garis potong memakai `neutral_line`. Cluster yang hanya satu simpul pada pangkasan diberi batang berwarna
sampai garis potong agar tidak tampak abu-abu.

Arah palet: teal skripsi (`TEAL[500]`) untuk cluster terbesar, dipasangkan dengan keluarga terakota dan cokelat
(komplementer teal) serta biru tua dan anggur. Semua redup dengan kecerahan mirip, jadi tidak ada satu cluster yang
berteriak. Susunannya dipilih dengan pencarian otomatis dari kumpulan warna redup: memaksimalkan jarak warna (ΔE CIELAB)
antar semua cluster dan terutama antar cluster yang bersebelahan di dendrogram (urutan 3, 6, 10, 2, 8, 5, 4, 7, 9, 1),
juga pada simulasi buta warna deutan dan protan (Machado dkk., 2009).

| Cluster | Warna | Kontras |
|---|---|---|
| 1 | `#31849B` teal | 4,28:1 |
| 2 | `#C4613F` terakota | 4,09:1 |
| 3 | `#5C4033` cokelat tua | 9,39:1 |
| 4 | `#7D2E4F` anggur | 8,84:1 |
| 5 | `#B5475B` mawar | 5,23:1 |
| 6 | `#1F5F6E` teal tua | 7,19:1 |
| 7 | `#B5651D` jingga bakar | 4,34:1 |
| 8 | `#2E4A7D` biru tua | 8,78:1 |
| 9 | `#8A5A3C` cokelat | 5,82:1 |
| 10 | `#5A6FB0` biru batu | 4,84:1 |

| Ukuran | Normal | Deutan | Protan | Palet Tol sebelumnya (deutan / protan) |
|---|---|---|---|---|
| ΔE minimum, semua pasangan | 15,3 | 11,2 | 10,7 | 5,5 / 5,0 |
| ΔE minimum, cluster bersebelahan | 21,8 | 21,4 | 17,3 | 9,6 / 5,0 |

Batasannya: dengan 10 kategori, tidak ada palet yang sepenuhnya aman bagi semua jenis buta warna (pasangan terdekat
adalah 1 dan 6, sama-sama teal dengan kecerahan berbeda; keduanya tidak bersebelahan di dendrogram). Karena itu setiap
titik dan simpul dendrogram juga diberi label "Cluster n" di tooltip dan legenda, jadi warna bukan satu-satunya
pembeda.

Gambar 4.2 memakai lima warna konfigurasi di `CONFIG_STYLE`, masing-masing dengan bentuk penanda berbeda (lingkaran,
persegi, belah ketupat, segitiga atas, segitiga bawah) agar tetap terbedakan tanpa warna.

## Tipografi

| Token | Nilai | Alasan |
|---|---|---|
| Judul | Source Serif (bawaan Streamlit, `headingFont = "serif"`) | Memberi suara naskah akademik dan menggemakan judul cetak skripsi, tanpa memuat fon dari luar |
| Isi dan grafik | Source Sans (`font = "sans-serif"`) | Terbaca pada ukuran kecil dan angka tabular |
| Skala (px) | keterangan 13, label 14, grafik 13 (judul grafik 17), isi 16 (`baseFontSize = 16`), h3 20, h2 24, h1 32 (28 di layar ≤ 800 px, 24 di ≤ 420 px), nilai ringkas 32 (28 di ≤ 800 px, 24 di ≤ 420 px) | Ukuran bawaan peramban (16 px) agar halaman dan grafik muat di HP, tablet, dan desktop tanpa diperkecil manual; isi tabel ikut `baseFontSize` |
| Bobot judul | 600 (`headingFontWeights`) | Serif tebal penuh terlalu berat untuk layar |
| Angka | `font-variant-numeric: tabular-nums` pada nilai ringkas dan nomor tabel | Angka dalam kolom sejajar |

Format angka mengikuti skripsi: koma desimal dan titik ribuan (`ui.idn`). Grafik ikut lewat `separators=",."` di
template Plotly, jadi sumbu dan tooltip juga memakai koma. Nilai asli di tabel tetap numerik agar bisa diurutkan;
berkas unduhan CSV/XLSX memakai angka mentah.

## Jarak, radius, elevasi

| Token | Nilai |
|---|---|
| `SPACE` | 4, 8, 12, 16, 24, 32, 48 px |
| `RADIUS.sm` | 4 px: input, tag, tabel (`baseRadius = "small"`) |
| `RADIUS.md` | 8 px: deret nilai ringkas |
| Bayangan | tidak dipakai; pemisah memakai garis `TEAL[100]` |
| Gerak | hanya transisi bawaan Streamlit; dimatikan di `prefers-reduced-motion` |

## Komponen

| Komponen | Letak | Isi |
|---|---|---|
| Halaman | `app.py`, `.block-container` | Lebar isi maksimal 1180 px agar baris teks dan tabel tidak melar di layar lebar. Sidebar `initial_sidebar_state="auto"`: terbuka di desktop, tertutup di layar sempit agar tidak menutupi isi |
| Judul bagian | `ui.header(ref, judul)` | Garis tipis `TEAL[100]` di atas, judul serif lalu nomor "Tabel 4.15" sejajar garis dasar judul. Mengembalikan wadah aksi di kanan baris yang sama; aksi turun ke baris berikutnya bila tidak muat |
| Baris alat | `ui.toolbar(teks)` | Pola sama tanpa judul: teks hitungan ("57 dari 2.105 ulasan") di kiri, aksi di kanan |
| Aksi | `st.popover(..., type="tertiary")` di wadah aksi | **Atur tampilan** (ikon tune) dan **Unduh** (ikon download) berupa tombol teks tanpa bingkai, tinggi ≥ 44 px di layar sentuh. Pengaturan disembunyikan sampai diminta sehingga grafik dan tabel langsung terlihat |
| Nilai ringkas | `ui.stats([(label, nilai, keterangan)])` | Satu panel bergaris tepi dengan sel dipisah garis 1 px, keterangan di dalam sel. 1 sampai 5 kolom (flex-wrap); 2 kolom di ≤ 800 px, sel sisa melebar mengisi baris tanpa sel kosong |
| Batang kata kunci | `ui.bars([(kata, bobot)])` | Daftar berurutan (`<ol>` tanpa angka) dua kolom yang dibaca menurun per kolom; batang `TEAL[200]` di jalur `surface_alt`, panjang relatif terhadap kata teratas, nilai di kanan. Satu kolom di ≤ 800 px |
| Tabel | `ui.table(..., actions=wadah)` | Sorotan baris atau sel `TEAL[200]`, urutan lewat klik judul kolom, popover **Unduh** (CSV, XLSX) di baris judul. Kolom angka rata kanan. `wrap=True` untuk teks panjang |
| Grafik | `ui.fig_options` + `ui.show_figure(..., actions=wadah)` | Di dalam popover Atur tampilan: kontrol grafik, tinggi, sakelar "Judul di dalam gambar" (mati bawaan karena judul bagian sudah ada di halaman; nyalakan untuk gambar unduhan), format PNG/SVG untuk ikon kamera Plotly. **Unduh** memberi data grafik (CSV) |
| Keterangan | `ui.note` | Satu baris di bawah blok; diawali "Pengaturan aktif berbeda dari skripsi" bila perlu |
| Status sidebar | `sidebar.render` | Konfigurasi dan k di atas; "Sama dengan pengaturan skripsi" atau daftar yang berbeda plus tombol reset; sisanya di expander Lanjutan |
