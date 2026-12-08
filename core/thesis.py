"""Angka dan tabel acuan yang disalin dari skripsi (Bab II dan Bab IV).

Dipakai sebagai kolom "Skripsi" pada halaman Verifikasi. Aplikasi tidak pernah menampilkan angka ini
sebagai hasil hitungan; hasil selalu dihitung ulang dari data.
"""

DEFAULTS = {
    "space": "SVD 100",
    "min_df": 3,
    "explore": False,
    "metric": "euclidean",
    "method": "ward",
    "p": 3.0,
    "cut_mode": "k",
    "k": 10,
    "min_pct": 2.0,
    "max_pct": 90.0,
}
K_RANGE = range(2, 11)
K_MIN_SELECTION = 4
SEED = 42
N_STABILITY, STABILITY_FRACTION = 15, 0.80
DENDRO_P = 30

SAMPLE_IDS = [
    "cbe0e123-6ec8-41bf-a05a-e26a5857f49b",
    "dbe6fa86-192a-4290-9bb8-abb49bbcc0cf",
    "4b078019-759e-42fb-8dc1-7ddfcc005c08",
    "e6692bd2-03ec-4d60-b59b-9b1020af830a",
    "0d537796-f39a-4067-b8a2-595812cd5bc3",
]

TAM_CODES = [
    ("PU", "Perceived usefulness (PU)", "Konstruk inti",
     "Aplikasi dinilai membantu memenuhi kebutuhan kesehatan pengguna",
     "Konsultasi membantu, jawaban dokter berguna, fitur obat atau janji temu bermanfaat",
     "Sakti & Malau (2025); Adnan et al. (2025)"),
    ("PEOU", "Perceived ease of use (PEOU)", "Konstruk inti",
     "Aplikasi dinilai mudah dipakai",
     "Navigasi, alur pendaftaran, kejelasan menu, tampilan",
     "Sakti & Malau (2025); Eriyandi et al. (2026)"),
    ("TEK", "Faktor aplikasi dan keandalan teknis", "Perluasan",
     "Stabilitas dan fungsi aplikasi",
     "Error, aplikasi keluar sendiri, gagal masuk, lambat",
     "Adnan et al. (2025); Kidman et al. (2024)"),
    ("LAY", "Kualitas interaksi layanan", "Perluasan",
     "Ketanggapan dan empati dokter atau admin",
     "Dokter lambat membalas, ramah, jawaban jelas",
     "Ching-Lin & Sukirthanandan (2025)"),
    ("PRV", "Kepercayaan dan privasi", "Perluasan",
     "Keyakinan pada keamanan data dan keandalan layanan",
     "Keamanan data, kredibilitas dokter",
     "Adnan et al. (2025); A. Putri et al. (2025); Kidman et al. (2024)"),
    ("HRG", "Biaya dan nilai harga", "Perluasan",
     "Persepsi tarif dan nilai yang diterima",
     "Tarif konsultasi, langganan, harga obat",
     "Kurniawan & Bernarto (2026); Kidman et al. (2024)"),
    ("LAIN", "Lainnya", "Di luar kerangka",
     "Tidak masuk kategori di atas", "Dilaporkan terpisah", "-"),
]

MODEL_KONSEPTUAL = [
    ("1. Pengumpulan data", "Ulasan Alodokter di Google Play (bahasa Indonesia, 2024–2025)",
     "google-play-scraper (com.alodokter.android, lang id); ulasan disimpan apa adanya",
     "Korpus ulasan mentah (5.041 ulasan)"),
    ("2. Text preprocessing", "Korpus ulasan mentah",
     "Penyaringan awal; cleaning; case folding; normalizing; tokenizing; stopword removal; stemming "
     "Sastrawi; penyaringan akhir (minimal 3 token, bukan pujian generik, bukan pertanyaan medis, teks unik)",
     "Data teks bersih (2.105 ulasan)"),
    ("3. Ekstraksi fitur", "Data teks bersih",
     "TF-IDF (min_df = 3, normalisasi L2); TruncatedSVD 100 komponen dan normalisasi L2 ulang",
     "Matriks TF-IDF (690 fitur) dan vektor SVD"),
    ("4. Pemodelan", "Vektor hasil SVD",
     "AHC lima konfigurasi: Euclidean (Average, Complete, Ward) dan Cosine (Average, Complete), k = 2–10; "
     "TF-IDF tanpa reduksi serta SVD 20 dan 50 sebagai pembanding",
     "Dendrogram dan calon cluster"),
    ("5. Evaluasi", "Hasil lima konfigurasi",
     "Silhouette rata-rata; cluster < 2% atau > 90% tidak valid; pemilihan pada k = 4–10; "
     "stabilitas dengan Adjusted Rand Index; pembacaan dendrogram",
     "Konfigurasi dan jumlah cluster terpilih"),
    ("6. Interpretasi", "Cluster terpilih",
     "Kata kunci TF-IDF, ulasan representatif, distribusi rating; 30 ulasan per cluster dikode ke "
     "Tabel 2.1 oleh tiga pengkode (Fleiss' kappa, suara terbanyak)",
     "Profil cluster dan faktor kepuasan"),
    ("7. Penyajian hasil", "Profil cluster, dendrogram, distribusi rating",
     "Dashboard Streamlit (SDLC waterfall, pengujian black box)", "Dashboard web"),
]

_CFG = [("euclidean", "ward"), ("euclidean", "complete"), ("euclidean", "average"),
        ("cosine", "complete"), ("cosine", "average")]
_SIL_ROWS = {
    2: [(0.028, 0), (0.010, 1), (0.018, 1), (0.017, 1), (0.055, 0)],
    3: [(0.017, 0), (0.004, 1), (0.025, 1), (0.006, 1), (0.044, 0)],
    4: [(0.014, 0), (0.005, 0), (0.026, 1), (0.006, 0), (0.035, 1)],
    5: [(0.011, 0), (0.006, 0), (0.023, 1), (0.009, 0), (0.031, 1)],
    6: [(0.012, 0), (0.003, 0), (0.022, 1), (0.003, 0), (0.035, 1)],
    7: [(0.015, 0), (0.004, 0), (0.018, 1), (0.004, 0), (0.032, 1)],
    8: [(0.018, 0), (0.001, 1), (0.021, 1), (-0.002, 1), (0.031, 1)],
    9: [(0.018, 0), (0.002, 1), (0.021, 1), (0.000, 1), (0.036, 1)],
    10: [(0.020, 0), (-0.000, 1), (0.020, 1), (-0.005, 1), (0.035, 1)],
}
SILHOUETTE = {(cfg, k): v for k, row in _SIL_ROWS.items() for cfg, (v, _) in zip(_CFG, row)}
INVALID = {(cfg, k) for k, row in _SIL_ROWS.items() for cfg, (_, bad) in zip(_CFG, row) if bad}

REF = {
    "n_mentah": 5041, "n_unik": 3881, "n_awal": 3843, "n_akhir": 2105,
    "dup_teks": 159, "dup_ulasan": 1319,
    "tahun": {2024: 2936, 2025: 2105},
    "kata_median": 4, "kata_rata": 8.94, "kata_maks": 90, "kurang_3": 1584, "satu_kata": 700,
    "rating_mentah": [724, 132, 160, 310, 3715], "rata_mentah": 4.22,
    "rating_bersih": [617, 104, 98, 111, 1175], "rata_bersih": 3.53,
    "vocab_sebelum": 1491, "n_fitur": 690, "fitur_per_ulasan": 6.95, "sparsity": 98.99,
    "df_teratas": ("cepat", 360),
    "top20": [("cepat", 0.0583, 360), ("terimakasih", 0.0537, 359), ("respon", 0.0526, 341),
              ("baik", 0.0507, 329), ("penjelasan", 0.0478, 276), ("ramah", 0.0436, 239),
              ("bantu", 0.0435, 276), ("konsultasi", 0.0375, 306), ("bayar", 0.0356, 290),
              ("obat", 0.0331, 255), ("bagus", 0.0312, 172), ("chat", 0.0308, 248),
              ("jelas", 0.0286, 143), ("detail", 0.0281, 127), ("mudah", 0.0279, 145),
              ("layanan", 0.0257, 170), ("tidak", 0.0249, 227), ("puas", 0.0244, 104),
              ("tidak_bisa", 0.0216, 180), ("jawaban", 0.0200, 108)],
    "svd_varians": {20: 29.0, 50: 45.8, 100: 60.9},
    "n_valid": 19, "n_seleksi": 15,
    "sil_terpilih": 0.020, "sil_mentah": (0.055, ("cosine", "average"), 2),
    "top5": [(("euclidean", "ward"), 10, 0.020, 2.42, 30.40), (("euclidean", "ward"), 9, 0.018, 2.66, 30.40),
             (("euclidean", "ward"), 8, 0.018, 4.56, 33.06), (("euclidean", "ward"), 7, 0.015, 4.56, 37.77),
             (("euclidean", "ward"), 4, 0.014, 4.56, 53.87)],
    "sensitivitas": {
        "TF-IDF murni": {"mentah": 0.038, "valid_k4": 0.006, "n_valid": 11},
        "SVD 20": {"mentah": 0.203, "valid_k4": 0.203, "n_valid": 45},
        "SVD 50": {"mentah": 0.080, "valid_k4": 0.060, "n_valid": 19},
        "SVD 100": {"mentah": 0.055, "valid_k4": 0.020, "n_valid": 19},
    },
    "celah": {2: (7.717, 9.990, 2.273), 3: (7.218, 7.717, 0.499), 4: (7.035, 7.218, 0.182),
              5: (6.802, 7.035, 0.233), 6: (6.696, 6.802, 0.106), 7: (6.522, 6.696, 0.174),
              8: (6.420, 6.522, 0.102), 9: (6.228, 6.420, 0.192), 10: (6.064, 6.228, 0.164)},
    "ari": {"rata": 0.403, "sd": 0.054, "min": 0.331, "maks": 0.496},
    "cluster": {
        1: (640, 30.4, ["terimakasih", "baik", "bantu", "konsultasi", "ramah", "cepat", "layanan", "respon",
                        "penjelasan", "kesehatan"], [105, 16, 22, 36, 461], 4.14),
        2: (442, 21.0, ["tidak", "sakit", "tidak_bisa", "tanya", "bayar", "rumah", "obat", "buka", "bantu",
                        "pakai"], [227, 35, 35, 19, 126], 2.51),
        3: (234, 11.1, ["bayar", "chat", "gratis", "lama", "balas", "konsultasi", "tidak_ada", "tunggu", "jam",
                        "menit"], [149, 24, 15, 19, 27], 1.94),
        4: (183, 8.7, ["penjelasan", "detail", "jelas", "jawab", "sehat", "pertanyaan", "terimakasih", "sabar",
                       "baik", "ramah"], [8, 3, 3, 7, 162], 4.70),
        5: (156, 7.4, ["cepat", "respon", "terimakasih", "ramah", "sembuh", "mantap", "tanggap", "baik", "bantu",
                       "jelas"], [2, 3, 3, 4, 144], 4.83),
        6: (148, 7.0, ["obat", "resep", "cocok", "beli", "apotek", "pesan", "cepat", "tebus", "respon", "lama"],
            [73, 11, 10, 10, 44], 2.60),
        7: (99, 4.7, ["puas", "jawaban", "cepat", "terimakasih", "respon", "penjelasan", "baik", "jelas", "layanan",
                      "ramah"], [18, 5, 0, 5, 71], 4.07),
        8: (96, 4.6, ["mudah", "paham", "penjelasan", "mengerti", "ramah", "jelas", "respon", "cepat", "detail",
                      "terimakasih"], [0, 0, 2, 5, 89], 4.91),
        9: (56, 2.7, ["bagus", "cepat", "penjelasan", "detail", "bantu", "tanggap", "respon", "pekerjaan", "ramah",
                      "terimakasih"], [2, 0, 1, 4, 49], 4.75),
        10: (51, 2.4, ["masuk", "kode", "tidak_bisa", "otp", "verifikasi", "nomor", "susah", "email", "masukan",
                       "daftar"], [33, 7, 7, 2, 2], 1.69),
    },
}


# Tabel 4.38: rekomendasi bagi pengembang layanan, diturunkan dari kata kunci dan ulasan representatif
# (Tabel 4.19 dan 4.20). Nomor cluster mengikuti segmentasi skripsi (Euclidean + Ward, k = 10).
_REK_APRESIASI = ("Penjelasan dokter, kecepatan respons, kepuasan atas jawaban",
                  "Mempertahankan standar penjelasan yang rinci dan mudah dipahami serta waktu respons, "
                  "dan memakainya sebagai indikator mutu layanan dokter")
_REK_UMUM = ("Apresiasi umum", "Tidak memerlukan tindakan khusus; dipantau sebagai pembanding bagi segmen keluhan")
REKOMENDASI = {
    1: _REK_UMUM,
    2: ("Keluhan beragam: janji dibatalkan, dosis tidak dapat dilihat, dokter tidak terhubung",
        "Menjaga janji yang sudah dibayar, membuat dosis dan resep tetap dapat dilihat setelah chat berakhir, "
        "dan mempercepat penyambungan ke dokter"),
    3: ("Konsultasi berbayar tidak dibalas; chat yang dulu gratis",
        "Menampilkan status dokter yang akurat sebelum pembayaran, menetapkan batas waktu balasan dengan "
        "pengembalian dana otomatis, dan menjelaskan biaya sejak awal"),
    4: _REK_APRESIASI,
    5: _REK_APRESIASI,
    6: ("Obat dan resep",
        "Menampilkan ketersediaan stok apotek sebelum pembayaran, pelacakan pengiriman obat, dan proses "
        "pengembalian dana yang lebih cepat"),
    7: _REK_APRESIASI,
    8: _REK_APRESIASI,
    9: _REK_UMUM,
    10: ("Gagal masuk dan kode OTP",
         "Memperbaiki alur verifikasi: kode OTP yang dapat dikirim ulang, tombol lanjut setelah OTP dimasukkan, "
         "dan dukungan nomor luar negeri"),
}

# Konstruk TAM dominan per cluster dari kode akhir tiga pengkode (Tabel 4.24; Fleiss' kappa 0,748).
# Bila dikosongkan, dashboard memakai hasil unggahan di halaman Pemetaan TAM.
KONSTRUK_DOMINAN: dict[int, str] = {
    1: "PU", 2: "PU", 3: "LAY", 4: "LAY", 5: "LAY",
    6: "PU", 7: "LAY", 8: "LAY", 9: "LAY", 10: "TEK",
}

# Kode akhir hasil diskusi tiga pengkode untuk ulasan yang ketiga kodenya berbeda (nomor ulasan pada lembar pengkode;
# berkas diskusi_tanpa_mayoritas.csv, Bab IV). Dipakai hanya bila ulasan tanpa mayoritas pada lembar yang diunggah
# sama persis dengan ulasan ini, sehingga lembar uji lain tidak ikut terpengaruh.
KODE_DISKUSI: dict[int, str] = {46: "PEOU", 99: "PRV", 149: "PU"}
