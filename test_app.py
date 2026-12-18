"""
Skrip Pengujian Otomatis Komprehensif untuk ReproGuide (Dua Zona & 6 Rentang Usia)
Menguji seluruh modul, bank soal 120 butir, dataset, Decision Tree, rekomendasi,
storage PDF/QRIS, pemisahan admin, serta integritas kode aplikasi.
"""

import ast
import json
import os
import sys
import tempfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from modules.profiles import AGE_RANGE_KEYS, TOPIC_KEYS, ZONA_REMAJA, ZONA_DEWASA, get_profile_config
from modules.learning_materials import get_all_topics, get_topic_by_id
from modules.quiz import BANK_SOAL_BY_AGE_RANGE, calculate_topic_score
from modules.data_loader import load_dataset, get_dataset_summary, KOLOM_FITUR, KOLOM_TARGET
from modules.machine_learning import ReproGuideClassifier
from modules.recommendation import analyze_learning_profile, get_recommendation_for_score
from modules.storage import (
    list_pdf_guides,
    save_pdf_guide,
    delete_pdf_guide,
    get_qris_image_path,
    save_qris_image,
    delete_qris_image,
    seed_demo_accounts,
    load_users,
    register_user,
    authenticate_user,
    save_user_quiz_score,
)


def test_1_materi_pembelajaran():
    print("\n--- [PENGUJIAN 1]: Modul Materi Pembelajaran (2 Zona x 6 Rentang Usia) ---")
    for age_key in AGE_RANGE_KEYS:
        topics = get_all_topics(age_key)
        assert len(topics) == 4, f"Jumlah pilar topik untuk {age_key} harus 4, ditemukan: {len(topics)}"
        for t_id in TOPIC_KEYS:
            t_data = get_topic_by_id(t_id, age_key)
            assert t_data is not None, f"Topik {t_id} pada {age_key} tidak ditemukan!"
            for key in ("judul", "pengantar", "materi_dasar", "tujuan", "penjelasan", "poin_penting", "ringkasan", "layanan_rujukan", "referensi"):
                assert key in t_data and len(t_data[key]) > 0, f"Field '{key}' kosong pada {age_key}/{t_id}"
    print("✓ Seluruh 24 modul materi (6 rentang usia x 4 pilar) valid & lengkap.")


def test_2_bank_soal_kuis():
    print("\n--- [PENGUJIAN 2]: Bank Soal dan Logika Kuis (120 Soal) ---")
    assert len(BANK_SOAL_BY_AGE_RANGE) == 6
    total_soal = 0
    for age_key in AGE_RANGE_KEYS:
        for t_id in TOPIC_KEYS:
            soal_list = BANK_SOAL_BY_AGE_RANGE[age_key][t_id]
            assert len(soal_list) == 5, f"{age_key}/{t_id} harus memiliki 5 soal"
            total_soal += len(soal_list)
            for soal in soal_list:
                assert len(soal["pilihan"]) == 4
                assert soal["jawaban_benar"] in [0, 1, 2, 3]
                assert len(soal["penjelasan"]) > 10
    assert total_soal == 120, f"Total soal harus 120, ditemukan: {total_soal}"

    ans_5 = {i: BANK_SOAL_BY_AGE_RANGE["Remaja_Awal"]["topik_1"][i]["jawaban_benar"] for i in range(5)}
    res_100 = calculate_topic_score("topik_1", ans_5, "Remaja_Awal")
    assert res_100["skor"] == 100 and res_100["kategori"] == "Sudah Memahami"

    res_0 = calculate_topic_score("topik_1", {}, "Remaja_Awal")
    assert res_0["skor"] == 0 and res_0["kategori"] == "Perlu Belajar Lagi"
    print("✓ Total 120 soal (6 rentang usia x 4 pilar x 5 soal) & logika skoring terverifikasi.")


def test_3_dataset_simulasi():
    print("\n--- [PENGUJIAN 3]: Dataset Simulasi (dataset_simulasi.csv) ---")
    df = load_dataset()
    assert len(df) >= 200
    for col in KOLOM_FITUR + [KOLOM_TARGET]:
        assert col in df.columns
    target_counts = df[KOLOM_TARGET].value_counts().to_dict()
    assert "Rendah" in target_counts and "Sedang" in target_counts and "Tinggi" in target_counts
    summary = get_dataset_summary(df)
    assert summary["total_baris"] == len(df)
    print(f"✓ Dataset {len(df)} baris (2 Zona x 6 Rentang Usia) valid.")


def test_4_machine_learning():
    print("\n--- [PENGUJIAN 4]: Machine Learning Decision Tree (CART) ---")
    clf = ReproGuideClassifier(criterion="gini", max_depth=4, random_state=42)
    metrics = clf.train()
    assert clf.is_trained
    assert metrics["accuracy"] >= 80.0

    pred_tinggi = clf.predict({
        "zona_pengguna": ZONA_REMAJA, "rentang_usia": "Remaja_Awal",
        "skor_topik_1": 100, "skor_topik_2": 80, "skor_topik_3": 100, "skor_topik_4": 100
    })
    assert pred_tinggi["kategori_prediksi"] == "Tinggi"

    pred_rendah = clf.predict({
        "zona_pengguna": ZONA_DEWASA, "rentang_usia": "Dewasa_Akhir",
        "skor_topik_1": 20, "skor_topik_2": 40, "skor_topik_3": 20, "skor_topik_4": 20
    })
    assert pred_rendah["kategori_prediksi"] == "Rendah"
    print(f"✓ Model Decision Tree terlatih (Accuracy={metrics['accuracy']}%, F1-Macro={metrics['f1_macro']}%).")


def test_5_rekomendasi_pembelajaran():
    print("\n--- [PENGUJIAN 5]: Sistem Rekomendasi Adaptif (Outcome A & B) ---")
    assert get_recommendation_for_score(40)["status"] == "Perlu Belajar Lagi"
    assert get_recommendation_for_score(60)["status"] == "Cukup Memahami"
    assert get_recommendation_for_score(100)["status"] == "Sudah Memahami"

    prof_a = analyze_learning_profile(
        {"topik_1": 100, "topik_2": 100, "topik_3": 100, "topik_4": 100},
        {"kategori_prediksi": "Tinggi", "decision_path": []},
        age_range_key="Dewasa_Muda",
        all_quiz_perfect=True,
    )
    assert prof_a["outcome_type"] == "Outcome_A"

    prof_b = analyze_learning_profile(
        {"topik_1": 100, "topik_2": 80, "topik_3": 100, "topik_4": 100},
        {"kategori_prediksi": "Tinggi", "decision_path": []},
        age_range_key="Dewasa_Madya",
        all_quiz_perfect=False,
    )
    assert prof_b["outcome_type"] == "Outcome_B"
    print("✓ Logika Outcome A, Outcome B, dan prioritas adaptif terverifikasi.")


def test_6_sintaks_dan_modul_app():
    print("\n--- [PENGUJIAN 6]: Integritas dan Sintaks app.py ---")
    app_file = os.path.join(BASE_DIR, "app.py")
    with open(app_file, "r", encoding="utf-8") as f:
        source_code = f.read()

    parsed_tree = ast.parse(source_code)
    func_names = [node.name for node in ast.walk(parsed_tree) if isinstance(node, ast.FunctionDef)]
    for fn in ["main", "init_session_state", "render_sidebar", "render_auth_page", "render_beranda", "render_materi", "render_kuis", "render_hasil", "render_panduan_qris", "render_admin_panel", "render_tentang"]:
        assert fn in func_names, f"Fungsi '{fn}' tidak ditemukan di app.py!"
    assert ".content-card h4" in source_code and "color: #0F172A" in source_code
    print("✓ Sintaks app.py, seluruh fungsi halaman, dan CSS kontras gelap terverifikasi.")


def test_7_penyimpanan_dan_pemisahan_admin():
    print("\n--- [PENGUJIAN 7]: Penyimpanan PDF/QRIS & Pemisahan Halaman Admin ---")
    saved_pdf_path = save_pdf_guide("uji_sementara_reproguide.pdf", b"%PDF-1.4 test", category="website_guide")
    try:
        assert any(i["name"] == "uji_sementara_reproguide.pdf" for i in list_pdf_guides("website_guide"))
    finally:
        delete_pdf_guide(saved_pdf_path)

    prev_qris = get_qris_image_path()
    prev_bytes = open(prev_qris, "rb").read() if prev_qris and os.path.isfile(prev_qris) else None
    prev_name = os.path.basename(prev_qris) if prev_qris else None

    saved_qris = save_qris_image("uji_qris.png", b"\x89PNG\r\n\x1a\n")
    try:
        assert get_qris_image_path() == saved_qris
    finally:
        delete_qris_image()
        if prev_bytes is not None and prev_name is not None:
            save_qris_image(prev_name, prev_bytes)

    from streamlit.testing.v1 import AppTest
    prev_env_pw = os.environ.get("REPROGUIDE_ADMIN_PASSWORD")
    os.environ["REPROGUIDE_ADMIN_PASSWORD"] = "uji_admin_pw"
    try:
        at_cust = AppTest.from_file(os.path.join(BASE_DIR, "app.py"), default_timeout=30).run()
        assert at_cust.session_state["user_authenticated"] is False
        assert len(at_cust.sidebar.radio) == 0, "Sidebar utama tidak boleh tampil sebelum login!"
        for age_key in AGE_RANGE_KEYS:
            assert get_profile_config(age_key)["label"]

        at_adm = AppTest.from_file(os.path.join(BASE_DIR, "app.py"), default_timeout=30)
        at_adm.query_params["admin"] = "1"
        at_adm.run()
        assert "Panel Admin" in at_adm.sidebar.radio[1].options
        assert at_adm.session_state["admin_authenticated"] is False

        at_adm.text_input[0].set_value("uji_admin_pw").run()
        at_adm.button[0].click().run()
        assert at_adm.session_state["admin_authenticated"] is True
    finally:
        if prev_env_pw is None:
            os.environ.pop("REPROGUIDE_ADMIN_PASSWORD", None)
        else:
            os.environ["REPROGUIDE_ADMIN_PASSWORD"] = prev_env_pw
    print("✓ Penyimpanan PDF/QRIS & pemisahan akses Admin (?admin=1) terverifikasi.")


def test_8_sistem_akun_pengguna():
    print("\n--- [PENGUJIAN 8]: Sistem Akun Pengguna (Seed, Validasi, Hash, Kuis, & AppTest) ---")
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_users = os.path.join(tmp_dir, "users.json")

        # 1. Seed demo accounts & cek tidak ada plain text password
        seeded = seed_demo_accounts(users_file=tmp_users)
        assert len(seeded) == 2
        emails = {u["email"] for u in seeded}
        assert "johndoe@reproguide.id" in emails
        assert "janedoe@reproguide.id" in emails

        with open(tmp_users, "r", encoding="utf-8") as f:
            raw_json = json.load(f)
        for rec in raw_json:
            assert "password" not in rec
            assert len(rec["password_hash"]) == 64
            assert len(rec["salt"]) == 32

        # 2. Validasi input dummy/lemah harus ditolak
        bad_cases = [
            ("ASDF", "johndoe@reproguide.id", "ReproPass#2026", "ReproPass#2026"),
            ("Ab", "budi.santoso@email.com", "ReproPass#2026", "ReproPass#2026"),
            ("Budi Santoso", "user@gmail.com", "ReproPass#2026", "ReproPass#2026"),
            ("Budi Santoso", "test@test.com", "ReproPass#2026", "ReproPass#2026"),
            ("Budi Santoso", "budi.santoso@email.com", "123456", "123456"),
            ("Budi Santoso", "budi.santoso@email.com", "ReproBudi#2026", "TidakCocok#2026"),
        ]
        for nm, em, pw, cpw in bad_cases:
            raised = False
            try:
                register_user(nm, em, pw, ZONA_REMAJA, "Remaja_Awal", confirm_password=cpw, users_file=tmp_users)
            except ValueError:
                raised = True
            assert raised, f"Seharusnya gagal validasi untuk ({nm}, {em})"

        # 3. Register -> Authenticate -> Save quiz score -> Re-authenticate
        reg = register_user(
            "Melati Hutabarat",
            "Melati.Hutabarat@email.com",
            "ReproMelati#2026",
            ZONA_DEWASA,
            "Dewasa_Muda",
            confirm_password="ReproMelati#2026",
            users_file=tmp_users,
        )
        assert reg["email"] == "melati.hutabarat@email.com"
        assert reg["user_id"] == "USR-003"

        # Duplikat email ditolak
        dup_raised = False
        try:
            register_user("Melati Lain", "melati.hutabarat@email.com", "ReproMelati#2026", ZONA_DEWASA, "Dewasa_Muda", confirm_password="ReproMelati#2026", users_file=tmp_users)
        except ValueError:
            dup_raised = True
        assert dup_raised

        assert authenticate_user("melati.hutabarat@email.com", "SalahSandi#2026", users_file=tmp_users) is None
        authed = authenticate_user("melati.hutabarat@email.com", "ReproMelati#2026", users_file=tmp_users)
        assert authed is not None and authed["nama_lengkap"] == "Melati Hutabarat"

        updated = save_user_quiz_score(
            user_identifier=authed["user_id"],
            age_range_key="Dewasa_Muda",
            topic_id="topik_1",
            skor=80,
            detail_hasil={"benar": 4, "total": 5, "kategori": "Sudah Memahami"},
            all_scores_for_age={"topik_1": 80, "topik_2": 0, "topik_3": 0, "topik_4": 0},
            submitted_for_age={"topik_1": True, "topik_2": False, "topik_3": False, "topik_4": False},
            answers_for_topic={0: 0, 1: 0, 2: 0, 3: 0, 4: 1},
            users_file=tmp_users,
        )
        assert updated is not None
        re_authed = authenticate_user("melati.hutabarat@email.com", "ReproMelati#2026", users_file=tmp_users)
        assert re_authed["riwayat_kuis"]["Dewasa_Muda"]["skor_per_topik"]["topik_1"] == 80
        assert re_authed["riwayat_kuis"]["Dewasa_Muda"]["jawaban_per_topik"]["topik_1"]["0"] == 0
        assert len(load_users(users_file=tmp_users)) == 3

    # 4. Uji AppTest alur Login -> Auto profil -> Pre-fill QRIS -> Logout
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(os.path.join(BASE_DIR, "app.py"), default_timeout=30).run()
    assert at.session_state["user_authenticated"] is False

    at.text_input[0].set_value("johndoe@reproguide.id").run()
    at.text_input[1].set_value("ReproJohn#2026").run()
    at.button[0].click().run()
    assert at.session_state["user_authenticated"] is True
    assert at.session_state["selected_zona"] == ZONA_DEWASA
    assert at.session_state["selected_age_range"] == "Dewasa_Madya"
    assert at.session_state["current_user"]["nama_lengkap"] == "John Doe"

    # Cek pre-fill di Panduan PDF & QRIS
    at.sidebar.radio[1].set_value("Panduan PDF & QRIS").run()
    assert at.text_input[0].value == "John Doe"
    assert "Dewasa Madya" in at.selectbox[0].value

    # Cek Logout
    logout_btn = [b for b in at.sidebar.button if "Logout" in b.label][0]
    logout_btn.click().run()
    assert at.session_state["user_authenticated"] is False
    assert at.session_state["current_user"] is None
    print("✓ Sistem akun pengguna (seed, validasi, PBKDF2, riwayat kuis, & AppTest login/logout) terverifikasi.")


if __name__ == "__main__":
    print("=" * 65)
    print("MEMULAI PENGUJIAN OTOMATIS REPROGUIDE (DUA ZONA & 6 RENTANG USIA)")
    print("=" * 65)
    try:
        test_1_materi_pembelajaran()
        test_2_bank_soal_kuis()
        test_3_dataset_simulasi()
        test_4_machine_learning()
        test_5_rekomendasi_pembelajaran()
        test_6_sintaks_dan_modul_app()
        test_7_penyimpanan_dan_pemisahan_admin()
        test_8_sistem_akun_pengguna()
        print("\n" + "=" * 65)
        print("SEMUA PENGUJIAN (8/8 SUITE) TELAH LULUS DENGAN SEMPURNA! 🎉")
        print("=" * 65)
    except AssertionError as ae:
        print(f"\n❌ PENGUJIAN GAGAL: {ae}")
        sys.exit(1)
