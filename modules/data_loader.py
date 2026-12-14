"""
Modul Pemuat Data ReproGuide
Bertanggung jawab membaca, memvalidasi, dan menyediakan statistik ringkasan
dari dataset simulasi Dua Zona & 6 Rentang Usia (dataset_simulasi.csv).
"""

import os
import pandas as pd

KOLOM_FITUR_KATEGORIKAL = [
    "zona_pengguna",
    "rentang_usia",
]

KOLOM_FITUR_NUMERIK = [
    "skor_topik_1",
    "skor_topik_2",
    "skor_topik_3",
    "skor_topik_4",
    "skor_rata_rata",
]

KOLOM_FITUR = KOLOM_FITUR_KATEGORIKAL + KOLOM_FITUR_NUMERIK
KOLOM_TARGET = "tingkat_pengetahuan"
KOLOM_WAJIB = KOLOM_FITUR + [KOLOM_TARGET]


def get_default_dataset_path():
    """Mengembalikan jalur default file dataset_simulasi.csv."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "dataset_simulasi.csv")


def load_dataset(file_path=None):
    """
    Membaca dataset simulasi menggunakan Pandas.
    Mengembalikan DataFrame jika valid.
    """
    if file_path is None:
        file_path = get_default_dataset_path()

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"File dataset simulasi tidak ditemukan di lokasi: {file_path}. "
            "Pastikan file dataset_simulasi.csv berada di direktori utama proyek."
        )

    df = pd.read_csv(file_path)

    missing_cols = [col for col in KOLOM_WAJIB if col not in df.columns]
    if missing_cols:
        raise ValueError(
            f"Dataset tidak memiliki kolom wajib berikut: {', '.join(missing_cols)}"
        )

    if len(df) < 200:
        raise ValueError(
            f"Dataset hanya memiliki {len(df)} baris. "
            "Persyaratan minimum adalah 200 baris data simulasi."
        )

    return df


def get_dataset_summary(df):
    """Menghasilkan ringkasan statistik dataset simulasi Dua Zona & 6 Rentang Usia."""
    total_baris = len(df)
    distribusi_kategori = df[KOLOM_TARGET].value_counts().to_dict()
    distribusi_zona = df["zona_pengguna"].value_counts().to_dict()
    distribusi_usia = df["rentang_usia"].value_counts().to_dict()

    rata_rata_skor = {
        "Pilar Topik 1": round(df["skor_topik_1"].mean(), 1),
        "Pilar Topik 2": round(df["skor_topik_2"].mean(), 1),
        "Pilar Topik 3": round(df["skor_topik_3"].mean(), 1),
        "Pilar Topik 4": round(df["skor_topik_4"].mean(), 1),
        "Skor Rata-rata": round(df["skor_rata_rata"].mean(), 1),
    }

    return {
        "total_baris": total_baris,
        "distribusi_kategori": distribusi_kategori,
        "distribusi_zona": distribusi_zona,
        "distribusi_usia": distribusi_usia,
        "rata_rata_skor": rata_rata_skor,
        "deskripsi": (
            "Dataset simulasi sintetis Dua Zona (Zona Remaja & Zona Dewasa) yang mencakup 6 rentang usia "
            "(Remaja Awal hingga Dewasa Akhir/Lanjut Usia) dengan 4 pilar skor kuis diagnostik dan "
            "atribut turunan skor rata-rata untuk pelatihan model Decision Tree."
        ),
    }
