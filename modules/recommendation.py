"""
Modul Sistem Rekomendasi Pembelajaran Adaptif ReproGuide
Mengimplementasikan mekanisme pemetaan rekomendasi berbasis hasil Decision Tree
(Prioritas 1: Rendah, Prioritas 2: Sedang, Prioritas 3: Tinggi dengan Outcome A & Outcome B)
beserta penjelasan alasan rekomendasi (explainable AI) untuk 2 Zona dan 6 Rentang Usia.
"""

from modules.profiles import get_profile_config, get_topic_titles_for_profile


def get_recommendation_for_score(score):
    """
    Menghasilkan status, warna, dan saran belajar per pilar topik berdasarkan skor (0–100):
    - 0–50: Perlu Belajar Lagi (Prioritas 1 — Materi Dasar & Prasyarat)
    - 51–75: Cukup Memahami (Prioritas 2 — Materi Penguatan)
    - 76–100: Sudah Memahami (Prioritas 3 — Pengayaan / Pendalaman)
    """
    if score <= 50:
        return {
            "status": "Perlu Belajar Lagi",
            "prioritas": "Prioritas 1 (Wajib)",
            "warna": "#E53935",
            "badge_class": "badge-danger",
            "pesan": (
                "Skor pada pilar ini masih di bawah ambang minimum. Sebaiknya pelajari kembali "
                "materi dasar dan prasyarat dari awal sebelum mengulang kuis."
            ),
            "tindakan": "Pelajari modul dasar & prasyarat",
            "fokus": "Pahami konsep fundamental, poin penting, dan ringkasan pilar ini.",
        }
    elif score <= 75:
        return {
            "status": "Cukup Memahami",
            "prioritas": "Prioritas 2 (Penguatan)",
            "warna": "#FB8C00",
            "badge_class": "badge-warning",
            "pesan": (
                "Pemahaman Anda pada pilar ini sudah cukup baik, namun masih ada subtopik yang perlu "
                "diperkuat. Cermati kembali pembahasan soal yang keliru."
            ),
            "tindakan": "Pelajari materi penguatan subtopik",
            "fokus": "Tinjau pembahasan butir soal yang belum tepat.",
        }
    else:
        return {
            "status": "Sudah Memahami",
            "prioritas": "Prioritas 3 (Lanjutan)",
            "warna": "#43A047",
            "badge_class": "badge-success",
            "pesan": (
                "Sangat baik! Pemahaman Anda pada pilar ini sudah matang. Anda dapat melakukan "
                "pendalaman wawasan atau meninjau layanan kesehatan resmi terkait."
            ),
            "tindakan": "Penguatan lanjutan & rujukan layanan",
            "fokus": "Pertahankan pemahaman dan manfaatkan rujukan layanan resmi bila diperlukan.",
        }


def analyze_learning_profile(scores_dict, ml_prediction=None, age_range_key="Remaja_Awal", all_quiz_perfect=None):
    """
    Menganalisis hasil kuis 4 pilar topik dan hasil prediksi Decision Tree untuk menyusun
    rekomendasi adaptif lengkap (termasuk Outcome A dan Outcome B untuk kategori Tinggi).
    """
    profil_meta = get_profile_config(age_range_key)
    topic_titles = get_topic_titles_for_profile(age_range_key)

    topic_items = []
    for topic_id, score in scores_dict.items():
        title = topic_titles.get(topic_id, topic_id.replace("_", " ").title())
        rec = get_recommendation_for_score(score)
        topic_items.append({
            "topic_id": topic_id,
            "judul": title,
            "skor": score,
            "status": rec["status"],
            "prioritas": rec["prioritas"],
            "warna": rec["warna"],
            "pesan": rec["pesan"],
            "tindakan": rec["tindakan"],
            "fokus": rec["fokus"],
        })

    sorted_desc = sorted(topic_items, key=lambda x: x["skor"], reverse=True)
    sorted_asc = sorted(topic_items, key=lambda x: x["skor"])
    topik_tertinggi = sorted_desc[0] if sorted_desc else None
    topik_terendah = sorted_asc[0] if sorted_asc else None
    perlu_dipelajari_lagi = [t for t in sorted_asc if t["skor"] <= 75]

    rata_rata = round(sum(scores_dict.values()) / max(1, len(scores_dict)), 1)

    if all_quiz_perfect is None:
        all_quiz_perfect = all(v == 100 for v in scores_dict.values()) and len(scores_dict) > 0

    kat_pred = ml_prediction.get("kategori_prediksi") if ml_prediction else (
        "Tinggi" if rata_rata >= 78 else "Sedang" if rata_rata >= 50 else "Rendah"
    )

    # Pemetaan Prioritas & Outcome sesuai Gambar 3.7 Proposal
    if kat_pred == "Rendah":
        prioritas_utama = "Prioritas 1: Materi Dasar & Prasyarat"
        outcome_type = "Prioritas_1"
        ml_info = (
            "Model Decision Tree mengklasifikasikan tingkat pengetahuan Anda ke dalam kategori **Rendah**. "
            f"Sistem memprioritaskan pembelajaran ulang dari **materi dasar & prasyarat** pada pilar dengan skor terendah "
            f"(**{topik_terendah['judul']}**)."
        )
        pesan_umum = (
            f"Profil **{profil_meta['label']}** ({profil_meta['zona_label']}): "
            "Mulailah secara bertahap dari pilar dengan skor terendah agar fondasi pemahaman terbentuk dengan kuat."
        )
    elif kat_pred == "Sedang":
        prioritas_utama = "Prioritas 2: Materi Penguatan Subtopik"
        outcome_type = "Prioritas_2"
        ml_info = (
            "Model Decision Tree mengklasifikasikan tingkat pengetahuan Anda ke dalam kategori **Sedang**. "
            "Anda telah mencapai ambang dasar, sehingga sistem menyarankan **materi penguatan** pada pilar yang "
            "nilainya belum optimal."
        )
        pesan_umum = (
            f"Profil **{profil_meta['label']}** ({profil_meta['zona_label']}): "
            "Pemahaman dasar sudah cukup baik. Fokuskan waktu pada pilar bernilai ≤ 75 dan cermati pembahasan soal yang keliru."
        )
    else:
        if all_quiz_perfect:
            prioritas_utama = "Prioritas 3 — Outcome A: Penguasaan Sempurna"
            outcome_type = "Outcome_A"
            ml_info = (
                "Model Decision Tree mengklasifikasikan tingkat pengetahuan Anda ke dalam kategori **Tinggi (Outcome A)**. "
                "Seluruh soal diagnostik terjawab benar (100%). Belajar ulang bersifat **opsional**; silakan manfaatkan "
                "rujukan layanan kesehatan resmi bila membutuhkan konsultasi lanjutan."
            )
            pesan_umum = (
                f"Selamat! Pada profil **{profil_meta['label']}**, Anda mencapai **penguasaan sempurna** di seluruh 4 pilar topik."
            )
        else:
            prioritas_utama = "Prioritas 3 — Outcome B: Pendalaman Soal Keliru"
            outcome_type = "Outcome_B"
            ml_info = (
                "Model Decision Tree mengklasifikasikan tingkat pengetahuan Anda ke dalam kategori **Tinggi (Outcome B)**. "
                "Penguasaan umum sudah sangat baik, namun masih terdapat beberapa butir soal yang keliru—sistem "
                "menyarankan **pendalaman spesifik** pada pembahasan soal tersebut."
            )
            pesan_umum = (
                f"Profil **{profil_meta['label']}** ({profil_meta['zona_label']}): "
                "Penguasaan Anda sudah tinggi. Tinjau kembali pembahasan pada soal yang masih keliru untuk penyempurnaan."
            )

    decision_path = ml_prediction.get("decision_path", []) if ml_prediction else []
    alasan_aturan = (
        "Aturan Decision Tree yang aktif: " + " -> ".join(decision_path)
        if decision_path
        else f"Berdasarkan rata-rata skor diagnostik ({rata_rata}) pada profil {profil_meta['label']}."
    )

    return {
        "rata_rata": rata_rata,
        "topik_tertinggi": topik_tertinggi,
        "topik_terendah": topik_terendah,
        "perlu_dipelajari_lagi": perlu_dipelajari_lagi,
        "detail_per_topik": topic_items,
        "pesan_umum": pesan_umum,
        "ml_info": ml_info,
        "prioritas_utama": prioritas_utama,
        "outcome_type": outcome_type,
        "alasan_aturan": alasan_aturan,
        "profil_meta": profil_meta,
        "label_profil": profil_meta["label"],
        "zona_label": profil_meta["zona_label"],
        "fokus_profil": profil_meta["fokus_utama"],
    }
