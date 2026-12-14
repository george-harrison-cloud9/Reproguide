"""
Modul Definisi Zona dan Rentang Usia ReproGuide
Mengimplementasikan segmentasi Dua Zona (Zona Remaja & Zona Dewasa) dengan
enam kategori rentang usia sesuai rancangan sistem adaptif lintas usia.
"""

ZONA_REMAJA = "Remaja"
ZONA_DEWASA = "Dewasa"

ZONA_LIST = [ZONA_REMAJA, ZONA_DEWASA]

TOPIC_KEYS = ["topik_1", "topik_2", "topik_3", "topik_4"]

AGE_RANGE_KEYS = [
    "Remaja_Awal",
    "Remaja_Pertengahan",
    "Remaja_Akhir",
    "Dewasa_Muda",
    "Dewasa_Madya",
    "Dewasa_Akhir",
]

ZONA_CONFIG = {
    ZONA_REMAJA: {
        "key": ZONA_REMAJA,
        "label": "Zona Remaja",
        "ikon": "🌱",
        "tagline": "Tema Dinamis & Ramah Remaja (Usia 10–21 Tahun)",
        "deskripsi": (
            "Menyajikan edukasi pubertas, kebersihan reproduksi, relasi sehat, pencegahan risiko, "
            "dan hak kesehatan seksual reproduksi remaja dengan bahasa komunikatif dan mudah dipahami."
        ),
        "primary_color": "#1E88E5",
        "secondary_color": "#1565C0",
        "accent_bg": "#EFF6FF",
        "accent_border": "#BFDBFE",
        "rentang_usia": ["Remaja_Awal", "Remaja_Pertengahan", "Remaja_Akhir"],
    },
    ZONA_DEWASA: {
        "key": ZONA_DEWASA,
        "label": "Zona Dewasa",
        "ikon": "🌿",
        "tagline": "Tema Tenang, Profesional & Inklusif (Usia ≥21 Tahun)",
        "deskripsi": (
            "Menyajikan edukasi prakonsepsi, perencanaan kehamilan, kontrasepsi, transisi perimenopause/"
            "menopause, hingga kesehatan seksual usia lanjut dengan tipografi lega dan aksesibilitas tinggi."
        ),
        "primary_color": "#0F766E",
        "secondary_color": "#115E59",
        "accent_bg": "#F0FDFA",
        "accent_border": "#99F6E4",
        "rentang_usia": ["Dewasa_Muda", "Dewasa_Madya", "Dewasa_Akhir"],
    },
}

AGE_RANGE_CONFIG = {
    "Remaja_Awal": {
        "key": "Remaja_Awal",
        "zona": ZONA_REMAJA,
        "zona_label": "Zona Remaja",
        "label": "Remaja Awal (10–14 tahun)",
        "short_label": "Remaja Awal",
        "usia_range": "10–14 tahun",
        "fokus_utama": "Pubertas, Kebersihan Reproduksi, Batasan Diri & Pengenalan Risiko",
        "deskripsi_profil": (
            "Dirancang khusus untuk rentang usia 10–14 tahun guna memahami perubahan pubertas "
            "sejak dini, kebersihan organ reproduksi, batasan sentuhan aman, dan pencegahan risiko dasar."
        ),
        "default_large_text": False,
        "kode_prefix": "T",
        "topik_titles": {
            "topik_1": "T1: Pubertas & Perubahan Tubuh",
            "topik_2": "T2: Kebersihan Reproduksi & Menstruasi/Mimpi Basah",
            "topik_3": "T3: Batasan Diri & Relasi Sehat Dasar",
            "topik_4": "T4: Pengenalan Awal Pencegahan Risiko & Kekerasan",
        },
        "saran_kuis": (
            "Evaluasi 4 pilar dasar Remaja Awal (10–14 tahun). Setiap pilar terdiri atas 5 soal "
            "pilihan ganda untuk memetakan pemahaman awalmu sebelum rekomendasi materi disusun."
        ),
    },
    "Remaja_Pertengahan": {
        "key": "Remaja_Pertengahan",
        "zona": ZONA_REMAJA,
        "zona_label": "Zona Remaja",
        "label": "Remaja Pertengahan (15–17 tahun)",
        "short_label": "Remaja Pertengahan",
        "usia_range": "15–17 tahun",
        "fokus_utama": "Anatomi Reproduksi, Manajemen Menstruasi, Pencegahan Risiko & Literasi Digital",
        "deskripsi_profil": (
            "Disusun untuk rentang usia 15–17 tahun agar memahami fungsi reproduksi, manajemen "
            "kebersihan menstruasi, pencegahan perilaku seksual berisiko, IMS/HIV, serta literasi informasi digital."
        ),
        "default_large_text": False,
        "kode_prefix": "T",
        "topik_titles": {
            "topik_1": "T1: Anatomi & Fungsi Reproduksi Remaja",
            "topik_2": "T2: Kebersihan Reproduksi & Manajemen Menstruasi",
            "topik_3": "T3: Pencegahan Perilaku Seksual Berisiko & Kekerasan Seksual",
            "topik_4": "T4: Pencegahan IMS/HIV & Literasi Informasi Digital",
        },
        "saran_kuis": (
            "Evaluasi 4 pilar Remaja Pertengahan (15–17 tahun). Jawablah 5 soal tiap pilar "
            "dengan cermat untuk mengukur literasi kesehatan reproduksi dan pencegahan risiko."
        ),
    },
    "Remaja_Akhir": {
        "key": "Remaja_Akhir",
        "zona": ZONA_REMAJA,
        "zona_label": "Zona Remaja (Transisi ke Dewasa)",
        "label": "Remaja Akhir (18–21 tahun)",
        "short_label": "Remaja Akhir",
        "usia_range": "18–21 tahun",
        "fokus_utama": "Hak Kesehatan Reproduksi (SRHR), Fertilitas Dasar, Konsen & Skrining IMS",
        "deskripsi_profil": (
            "Jembatan transisi menuju usia dewasa (18–21 tahun) yang berfokus pada hak kesehatan "
            "seksual dan reproduksi (SRHR), fertilitas dasar, persetujuan relasi sehat, serta deteksi dini IMS/HIV."
        ),
        "default_large_text": False,
        "kode_prefix": "T",
        "topik_titles": {
            "topik_1": "T1: Hak Kesehatan Seksual & Reproduksi (SRHR)",
            "topik_2": "T2: Fertilitas Dasar & Kesehatan Reproduksi Mandiri",
            "topik_3": "T3: Hubungan Sehat, Persetujuan & Pengambilan Keputusan",
            "topik_4": "T4: Pencegahan, Deteksi Dini & Skrining IMS/HIV",
        },
        "saran_kuis": (
            "Evaluasi 4 pilar Remaja Akhir (18–21 tahun). Hasil kuis akan memetakan kesiapan "
            "pemahaman kemandirian kesehatan reproduksi menjelang fase dewasa."
        ),
    },
    "Dewasa_Muda": {
        "key": "Dewasa_Muda",
        "zona": ZONA_DEWASA,
        "zona_label": "Zona Dewasa",
        "label": "Dewasa Muda (21–39 tahun)",
        "short_label": "Dewasa Muda",
        "usia_range": "21–39 tahun",
        "fokus_utama": "Prakonsepsi, Perencanaan Kehamilan, Literasi Kontrasepsi & Layanan Kesehatan",
        "deskripsi_profil": (
            "Ditujukan bagi usia reproduktif aktif (21–39 tahun) dengan fokus pada persiapan "
            "prakonsepsi sehat, perencanaan kehamilan, pilihan kontrasepsi pasangan, serta akses layanan medis."
        ),
        "default_large_text": False,
        "kode_prefix": "D",
        "topik_titles": {
            "topik_1": "D1: Persiapan Prakonsepsi & Gaya Hidup Sehat",
            "topik_2": "D2: Perencanaan Kehamilan & Kesehatan Reproduksi Usia Produktif",
            "topik_3": "D3: Literasi Kontrasepsi & Pengambilan Keputusan Pasangan",
            "topik_4": "D4: Pencegahan IMS & Kapan Mengakses Layanan Kesehatan",
        },
        "saran_kuis": (
            "Evaluasi 4 pilar Dewasa Muda (21–39 tahun). Setiap pilar berisi 5 soal diagnostik "
            "untuk membantu memetakan materi prakonsepsi, kehamilan sehat, dan kontrasepsi."
        ),
    },
    "Dewasa_Madya": {
        "key": "Dewasa_Madya",
        "zona": ZONA_DEWASA,
        "zona_label": "Zona Dewasa",
        "label": "Dewasa Madya / Paruh Baya (40–59 tahun)",
        "short_label": "Dewasa Madya",
        "usia_range": "40–59 tahun",
        "fokus_utama": "Perimenopause & Menopause, Gejala & Tanda Bahaya, Perawatan Diri & Skrining",
        "deskripsi_profil": (
            "Dirancang bagi rentang paruh baya (40–59 tahun) untuk memahami transisi perimenopause "
            "dan menopause, mengenali gejala abnormal, perawatan diri (self-management), serta skrining berkala."
        ),
        "default_large_text": False,
        "kode_prefix": "D",
        "topik_titles": {
            "topik_1": "D1: Pemahaman Fisiologis Perimenopause & Menopause",
            "topik_2": "D2: Pengenalan Gejala Fisik, Psikologis & Tanda Bahaya",
            "topik_3": "D3: Perawatan Diri (Self-Management), Nutrisi & Self-Efficacy",
            "topik_4": "D4: Pemeriksaan Kesehatan Berkala & Komunikasi Pasangan",
        },
        "saran_kuis": (
            "Evaluasi 4 pilar Dewasa Madya / Paruh Baya (40–59 tahun). Jawablah 5 soal tiap pilar "
            "untuk memetakan pemahaman transisi menopause dan perawatan kesehatan paruh baya."
        ),
    },
    "Dewasa_Akhir": {
        "key": "Dewasa_Akhir",
        "zona": ZONA_DEWASA,
        "zona_label": "Zona Dewasa (Aksesibilitas Tinggi)",
        "label": "Dewasa Akhir / Lanjut Usia (≥60 tahun)",
        "short_label": "Dewasa Akhir / Lansia",
        "usia_range": "≥60 tahun",
        "fokus_utama": "Perubahan Penuaan, Pencegahan IMS Usia Lanjut, Kesejahteraan & Komunikasi Bebas Stigma",
        "deskripsi_profil": (
            "Didesain ramah usia lanjut (≥60 tahun) dengan kontras tinggi dan pilihan ukuran huruf "
            "nyaman, membahas perubahan fisiologis penuaan, pencegahan IMS, kesejahteraan psikososial, dan komunikasi bebas ageism."
        ),
        "default_large_text": True,
        "kode_prefix": "D",
        "topik_titles": {
            "topik_1": "D1: Perubahan Kesehatan Seksual & Reproduksi Akibat Penuaan",
            "topik_2": "D2: Pencegahan IMS Non-Farmakologis & Persepsi Risiko Usia Lanjut",
            "topik_3": "D3: Kesejahteraan Psikososial & Sexual Self-Efficacy",
            "topik_4": "D4: Komunikasi Sehat Tanpa Stigma (Ageism) & Rujukan Tenaga Medis",
        },
        "saran_kuis": (
            "Evaluasi 4 pilar Dewasa Akhir / Lanjut Usia (≥60 tahun). Kuis dirancang ringkas dan "
            "nyaman dibaca untuk memetakan materi kesehatan reproduksi usia lanjut yang paling relevan."
        ),
    },
}


def get_zona_for_age_range(age_range_key):
    """Mengembalikan key zona ('Remaja' atau 'Dewasa') untuk rentang usia tertentu."""
    return AGE_RANGE_CONFIG.get(age_range_key, AGE_RANGE_CONFIG["Remaja_Awal"])["zona"]


def get_age_ranges_by_zona(zona_key):
    """Mengembalikan daftar key rentang usia di bawah zona tertentu."""
    cfg = ZONA_CONFIG.get(zona_key, ZONA_CONFIG[ZONA_REMAJA])
    return list(cfg["rentang_usia"])


def get_profile_config(age_range_key):
    """Mengembalikan konfigurasi lengkap profil rentang usia (fallback ke Remaja_Awal)."""
    if age_range_key in AGE_RANGE_CONFIG:
        return AGE_RANGE_CONFIG[age_range_key]
    return AGE_RANGE_CONFIG["Remaja_Awal"]


def format_age_range_label(age_range_key):
    """Mengembalikan label tampilan yang rapi untuk rentang usia."""
    return get_profile_config(age_range_key)["label"]


def get_topic_titles_for_profile(age_range_key):
    """Mengembalikan kamus judul 4 pilar topik (topik_1..topik_4) sesuai rentang usia."""
    return get_profile_config(age_range_key)["topik_titles"]
