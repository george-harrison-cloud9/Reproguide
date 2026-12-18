"""
ReproGuide - Sistem Rekomendasi Konten Edukasi Kesehatan Reproduksi Dua Zona
Aplikasi Edukasi Kesehatan Reproduksi Adaptif Berbasis Streamlit & Decision Tree (CART)
Mendukung Zona Remaja (Remaja Awal, Pertengahan, Akhir) dan Zona Dewasa (Dewasa Muda, Madya, Akhir/Lansia).
"""

import base64
import hmac
import os
import sys

# Memastikan direktori proyek terdaftar dalam sys.path agar modul lokal selalu ditemukan
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from modules.profiles import (
    ZONA_REMAJA,
    ZONA_DEWASA,
    ZONA_LIST,
    ZONA_CONFIG,
    AGE_RANGE_KEYS,
    TOPIC_KEYS,
    get_zona_for_age_range,
    get_age_ranges_by_zona,
    get_profile_config,
    format_age_range_label,
)
from modules.learning_materials import get_all_topics, get_topic_by_id
from modules.quiz import BANK_SOAL_BY_AGE_RANGE, calculate_topic_score, get_quiz_by_topic
from modules.machine_learning import ReproGuideClassifier
from modules.recommendation import analyze_learning_profile, get_recommendation_for_score
from modules.storage import (
    WEBSITE_GUIDE_DIR,
    EGUIDE_MATERI_DIR,
    QRIS_DIR,
    DEMO_ACCOUNTS_SPEC,
    EMAIL_REGEX,
    list_pdf_guides,
    save_pdf_guide,
    delete_pdf_guide,
    get_qris_image_path,
    save_qris_image,
    delete_qris_image,
    load_payment_config,
    save_payment_config,
    save_payment_submission,
    load_payment_submissions,
    clear_payment_submissions,
    register_user,
    authenticate_user,
    load_users,
    save_user_quiz_score,
    seed_demo_accounts,
)


def build_custom_css(zona_key=ZONA_REMAJA, large_text=False):
    """Menghasilkan CSS kustom yang beradaptasi dengan tema Zona dan aksesibilitas ukuran huruf."""
    zona_cfg = ZONA_CONFIG.get(zona_key, ZONA_CONFIG[ZONA_REMAJA])
    primary = zona_cfg["primary_color"]
    secondary = zona_cfg["secondary_color"]
    accent_bg = zona_cfg["accent_bg"]
    accent_border = zona_cfg["accent_border"]
    base_font = "1.08rem" if large_text else "0.98rem"
    card_p_font = "1.05rem" if large_text else "0.94rem"

    return f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: {base_font};
        }}

        /* Header & Hero Card adaptif per Zona */
        .hero-card {{
            background: linear-gradient(135deg, {primary} 0%, {secondary} 100%);
            color: white;
            padding: 2.1rem;
            border-radius: 16px;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.18);
            margin-bottom: 1.5rem;
        }}

        .hero-title {{
            font-size: 2.1rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: #FFFFFF;
        }}

        .hero-subtitle {{
            font-size: 1.1rem;
            opacity: 0.96;
            line-height: 1.6;
            color: #F8FAFC;
        }}

        /* Kartu Konten - Warna teks gelap eksplisit agar tetap terbaca pada tema gelap (Dark Mode) */
        .content-card {{
            background-color: #FFFFFF;
            color: #1E293B;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 1.4rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }}

        .content-card h1,
        .content-card h2,
        .content-card h3,
        .content-card h4 {{
            color: #0F172A !important;
        }}

        .content-card p,
        .content-card li,
        .content-card b,
        .content-card strong,
        .content-card span:not(.badge) {{
            color: #1E293B;
            font-size: {card_p_font};
        }}

        .content-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
        }}

        /* Kotak Fokus Profil Adaptif */
        .profile-banner {{
            background: linear-gradient(135deg, {accent_bg} 0%, #F8FAFC 100%);
            color: #0F172A;
            border: 1px solid {accent_border};
            border-left: 6px solid {primary};
            border-radius: 12px;
            padding: 1.15rem 1.35rem;
            margin-bottom: 1.25rem;
        }}

        .profile-banner h4,
        .profile-banner p,
        .profile-banner b {{
            color: #0F172A;
            font-size: {card_p_font};
        }}

        /* Kartu QRIS */
        .qris-card {{
            background-color: #FFFFFF;
            color: #0F172A;
            border: 1px solid #CBD5E1;
            border-radius: 16px;
            padding: 1.5rem;
            text-align: center;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.08);
            margin-bottom: 1rem;
        }}

        .qris-card h4,
        .qris-card p,
        .qris-card b,
        .qris-card span:not(.badge) {{
            color: #0F172A !important;
        }}

        /* Badge Status */
        .badge {{
            display: inline-block;
            padding: 0.35rem 0.75rem;
            font-size: 0.85rem;
            font-weight: 600;
            border-radius: 9999px;
        }}

        .badge-success {{
            background-color: #E8F5E9;
            color: #2E7D32;
            border: 1px solid #C8E6C9;
        }}

        .badge-warning {{
            background-color: #FFF3E0;
            color: #E65100;
            border: 1px solid #FFE0B2;
        }}

        .badge-danger {{
            background-color: #FFEBEE;
            color: #C62828;
            border: 1px solid #FFCDD2;
        }}

        .badge-info {{
            background-color: #E3F2FD;
            color: #1565C0;
            border: 1px solid #BBDEFB;
        }}

        /* Poin Penting Box */
        .highlight-box {{
            background-color: #F0F9FF;
            border-left: 4px solid #0284C7;
            padding: 1rem 1.25rem;
            border-radius: 8px;
            margin: 1rem 0;
            color: #0369A1;
        }}

        /* Disclaimer Box */
        .disclaimer-box {{
            background-color: #FFFBEB;
            border-left: 4px solid #F59E0B;
            padding: 1rem 1.25rem;
            border-radius: 8px;
            margin: 1.25rem 0;
            color: #92400E;
            font-size: 0.92rem;
        }}

        /* Tombol Utama Streamlit */
        div.stButton > button {{
            background-color: {primary};
            color: white;
            font-weight: 600;
            border-radius: 10px;
            padding: 0.6rem 1.3rem;
            border: none;
            transition: all 0.2s ease;
        }}

        div.stButton > button:hover {{
            background-color: {secondary};
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.22);
            transform: translateY(-1px);
        }}

        /* Metrik Dashboard */
        .metric-container {{
            background-color: #F8FAFC;
            color: #0F172A;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 1.15rem;
            text-align: center;
        }}

        .metric-value {{
            font-size: 1.75rem;
            font-weight: 700;
            color: {primary};
        }}

        .metric-label {{
            font-size: 0.88rem;
            color: #64748B;
            margin-top: 0.25rem;
        }}

        @media (max-width: 768px) {{
            .hero-title {{ font-size: 1.55rem !important; }}
            .hero-subtitle {{ font-size: 0.95rem !important; line-height: 1.5 !important; }}
            .hero-card {{ padding: 1.25rem !important; border-radius: 12px !important; }}
            .content-card {{ padding: 1rem !important; border-radius: 10px !important; }}
            .metric-value {{ font-size: 1.35rem !important; }}
            .metric-label {{ font-size: 0.8rem !important; }}
            div.stButton > button {{ padding: 0.5rem 1rem !important; font-size: 0.9rem !important; }}
        }}
    </style>
    """


# ==============================================================================
# HELPER AKSES PENGELOLA (ADMIN) TERPISAH DARI TAMPILAN PELANGGAN
# ==============================================================================
def is_admin_route_active():
    """Mengecek apakah URL menyertakan parameter akses admin (?admin=1 / ?admin=true)."""
    try:
        flag = str(st.query_params.get("admin", "")).strip().lower()
    except Exception:
        flag = ""
    return flag in {"1", "true", "yes"}


def get_configured_admin_password():
    """Mengambil kata sandi admin dari environment variable atau st.secrets."""
    env_pw = os.environ.get("REPROGUIDE_ADMIN_PASSWORD", "").strip()
    if env_pw:
        return env_pw
    try:
        secret_pw = str(st.secrets.get("admin_password", "")).strip()
        if secret_pw:
            return secret_pw
    except Exception:
        pass
    return ""


# ==============================================================================
# INISIALISASI SESSION STATE
# ==============================================================================
def _reset_quiz_session_state():
    """Mengatur ulang seluruh progres dan skor kuis dalam sesi saat ini."""
    st.session_state["quiz_answers_by_age"] = {
        age: {t: {} for t in TOPIC_KEYS} for age in AGE_RANGE_KEYS
    }
    st.session_state["quiz_current_q_by_age"] = {
        age: {t: 0 for t in TOPIC_KEYS} for age in AGE_RANGE_KEYS
    }
    st.session_state["quiz_scores_by_age"] = {
        age: {t: 0 for t in TOPIC_KEYS} for age in AGE_RANGE_KEYS
    }
    st.session_state["quiz_submitted_by_age"] = {
        age: {t: False for t in TOPIC_KEYS} for age in AGE_RANGE_KEYS
    }


def _apply_authenticated_user(user_dict):
    """Menerapkan profil akun yang berhasil login beserta riwayat kuis tersimpannya."""
    st.session_state["user_authenticated"] = True
    st.session_state["current_user"] = user_dict

    zona_default = user_dict.get("zona_default", ZONA_REMAJA)
    if zona_default not in ZONA_LIST:
        zona_default = ZONA_REMAJA
    age_default = user_dict.get("rentang_usia_default", "Remaja_Awal")
    if age_default not in AGE_RANGE_KEYS:
        age_default = get_age_ranges_by_zona(zona_default)[0]

    _select_zone_and_age(zona_default, age_default)
    _reset_quiz_session_state()

    riwayat_kuis = user_dict.get("riwayat_kuis", {})
    if isinstance(riwayat_kuis, dict):
        for age_key, age_entry in riwayat_kuis.items():
            if age_key in AGE_RANGE_KEYS and isinstance(age_entry, dict):
                skor_map = age_entry.get("skor_per_topik", {})
                sub_map = age_entry.get("submitted_topics", {})
                jawaban_map = age_entry.get("jawaban_per_topik", {})
                for t in TOPIC_KEYS:
                    if t in skor_map:
                        st.session_state["quiz_scores_by_age"][age_key][t] = int(skor_map[t])
                    if t in sub_map:
                        st.session_state["quiz_submitted_by_age"][age_key][t] = bool(sub_map[t])
                    if isinstance(jawaban_map, dict) and isinstance(jawaban_map.get(t), dict):
                        st.session_state["quiz_answers_by_age"][age_key][t] = {
                            int(q_idx): int(ans_idx) for q_idx, ans_idx in jawaban_map[t].items()
                        }

    st.session_state["nav_page"] = "Beranda"


def _logout_user():
    """Mengakhiri sesi pengguna dan membersihkan data sesi aktif."""
    st.session_state["user_authenticated"] = False
    st.session_state["current_user"] = None
    st.session_state["auth_mode"] = "Login"
    st.session_state["nav_page"] = "Beranda"
    st.session_state["large_text_mode"] = False
    _select_zone_and_age(ZONA_REMAJA, "Remaja_Awal")
    _reset_quiz_session_state()


def init_session_state():
    """Menginisialisasi seluruh variabel session state untuk 2 Zona dan 6 Rentang Usia."""
    if "users_seeded" not in st.session_state:
        seed_demo_accounts()
        st.session_state["users_seeded"] = True

    if "user_authenticated" not in st.session_state:
        st.session_state["user_authenticated"] = False

    if "current_user" not in st.session_state:
        st.session_state["current_user"] = None

    if "auth_mode" not in st.session_state or st.session_state["auth_mode"] not in ("Login", "Daftar"):
        st.session_state["auth_mode"] = "Login"

    if "auth_flash_message" not in st.session_state:
        st.session_state["auth_flash_message"] = ""

    if "nav_page" not in st.session_state:
        st.session_state["nav_page"] = "Beranda"

    if "selected_age_range" not in st.session_state or st.session_state["selected_age_range"] not in AGE_RANGE_KEYS:
        st.session_state["selected_age_range"] = "Remaja_Awal"

    if "selected_zona" not in st.session_state or st.session_state["selected_zona"] not in ZONA_LIST:
        st.session_state["selected_zona"] = get_zona_for_age_range(st.session_state["selected_age_range"])

    if "large_text_mode" not in st.session_state:
        st.session_state["large_text_mode"] = False

    if "selected_topic_material" not in st.session_state or st.session_state["selected_topic_material"] not in TOPIC_KEYS:
        st.session_state["selected_topic_material"] = "topik_1"

    if "selected_topic_quiz" not in st.session_state or st.session_state["selected_topic_quiz"] not in TOPIC_KEYS:
        st.session_state["selected_topic_quiz"] = "topik_1"

    # State kuis disimpan terpisah per rentang usia agar progres tidak tercampur
    if "quiz_answers_by_age" not in st.session_state:
        _reset_quiz_session_state()

    if "admin_authenticated" not in st.session_state:
        st.session_state["admin_authenticated"] = False

    if "admin_route_visited" not in st.session_state:
        st.session_state["admin_route_visited"] = False

    if is_admin_route_active() and not st.session_state["admin_route_visited"]:
        st.session_state["admin_route_visited"] = True
        st.session_state["nav_page"] = "Panel Admin"

    if "ml_classifier" not in st.session_state:
        try:
            clf = ReproGuideClassifier(criterion="gini", max_depth=4, random_state=42)
            clf.train()
            st.session_state["ml_classifier"] = clf
            st.session_state["ml_ready"] = True
        except Exception as e:
            st.session_state["ml_classifier"] = None
            st.session_state["ml_ready"] = False
            st.session_state["ml_error"] = str(e)


def _select_zone_and_age(zona_key, age_range_key=None):
    """Mengubah zona dan rentang usia aktif secara sinkron."""
    st.session_state["selected_zona"] = zona_key
    valid_ages = get_age_ranges_by_zona(zona_key)
    if age_range_key in valid_ages:
        st.session_state["selected_age_range"] = age_range_key
    elif st.session_state["selected_age_range"] not in valid_ages:
        st.session_state["selected_age_range"] = valid_ages[0]


# ==============================================================================
# SIDEBAR / NAVIGASI UTAMA
# ==============================================================================
def render_sidebar():
    """Menampilkan panel navigasi samping, pemilih Dua Zona & 6 Rentang Usia."""
    with st.sidebar:
        logo_path = os.path.join(BASE_DIR, "assets", "logo.png")
        if os.path.exists(logo_path):
            st.image(logo_path, width=85)
        else:
            st.markdown("### 🩺 ReproGuide")

        st.markdown("### **ReproGuide**")
        st.caption("Platform Edukasi Kesehatan Reproduksi Dua Zona (Remaja & Dewasa)")
        st.markdown("---")

        if st.session_state.get("user_authenticated") and st.session_state.get("current_user"):
            u = st.session_state["current_user"]
            st.markdown(f"**👋 {u['nama_lengkap']}**")
            st.caption(f"📧 {u['email']}")
            if st.button("🚪 Keluar (Logout)", key="btn_user_logout", use_container_width=True):
                _logout_user()
                st.rerun()
            st.markdown("---")

        # Pemilih Zona & Rentang Usia
        st.markdown("##### 👤 Zona & Rentang Usia")
        chosen_zona = st.radio(
            "Pilih Zona:",
            options=ZONA_LIST,
            index=ZONA_LIST.index(st.session_state["selected_zona"]),
            format_func=lambda z: f"{ZONA_CONFIG[z]['ikon']} {ZONA_CONFIG[z]['label']}",
            horizontal=True,
        )
        if chosen_zona != st.session_state["selected_zona"]:
            _select_zone_and_age(chosen_zona)
            st.rerun()

        age_options = get_age_ranges_by_zona(st.session_state["selected_zona"])
        current_age = st.session_state["selected_age_range"]
        if current_age not in age_options:
            current_age = age_options[0]
            st.session_state["selected_age_range"] = current_age

        chosen_age = st.selectbox(
            "Pilih Rentang Usia:",
            options=age_options,
            index=age_options.index(current_age),
            format_func=format_age_range_label,
        )
        if chosen_age != st.session_state["selected_age_range"]:
            st.session_state["selected_age_range"] = chosen_age
            st.rerun()

        profil_cfg = get_profile_config(st.session_state["selected_age_range"])
        st.caption(f"🎯 **Fokus:** {profil_cfg['fokus_utama']}")

        # Kontrol ukuran teks untuk aksesibilitas (khususnya Zona Dewasa / Lansia)
        st.session_state["large_text_mode"] = st.checkbox(
            "🔍 Ukuran Teks Nyaman (Besar)",
            value=st.session_state["large_text_mode"],
            help="Memperbesar ukuran huruf agar lebih nyaman dibaca.",
        )

        st.markdown("---")

        # Menu Navigasi Radio
        st.markdown("##### 🧭 Navigasi Menu")
        menu_options = [
            "Beranda",
            "Materi Pembelajaran",
            "Kuis",
            "Hasil Pembelajaran",
            "Panduan PDF & QRIS",
            "Tentang ReproGuide",
        ]
        if is_admin_route_active() or st.session_state.get("admin_authenticated", False):
            menu_options.append("Panel Admin")

        current_index = menu_options.index(st.session_state["nav_page"]) if st.session_state["nav_page"] in menu_options else 0
        selected_menu = st.radio(
            "Pilih Menu:",
            options=menu_options,
            index=current_index,
            label_visibility="collapsed",
        )

        if selected_menu != st.session_state["nav_page"]:
            st.session_state["nav_page"] = selected_menu
            st.rerun()

        st.markdown("---")
        age_key = st.session_state["selected_age_range"]
        submitted_map = st.session_state["quiz_submitted_by_age"][age_key]
        selesai_count = sum(1 for v in submitted_map.values() if v)
        st.markdown(f"**Progres Kuis ({profil_cfg['short_label']}):** {selesai_count} dari 4 Pilar")
        st.progress(selesai_count / 4.0)

        st.markdown("<br>", unsafe_allow_html=True)
        with st.expander("🧪 Tombol Pengujian Demo", expanded=False):
            st.caption("Isi skor simulasi pada 4 pilar untuk menguji klasifikasi Decision Tree.")
            col_d1, col_d2 = st.columns(2)
            with col_d1:
                if st.button("Nilai Bagus", use_container_width=True):
                    st.session_state["quiz_scores_by_age"][age_key] = {
                        "topik_1": 100, "topik_2": 80, "topik_3": 100, "topik_4": 80
                    }
                    for t in TOPIC_KEYS:
                        st.session_state["quiz_submitted_by_age"][age_key][t] = True
                    st.success("Nilai tinggi terisi!")
                    st.rerun()
            with col_d2:
                if st.button("Nilai Cukup", use_container_width=True):
                    st.session_state["quiz_scores_by_age"][age_key] = {
                        "topik_1": 60, "topik_2": 60, "topik_3": 40, "topik_4": 60
                    }
                    for t in TOPIC_KEYS:
                        st.session_state["quiz_submitted_by_age"][age_key][t] = True
                    st.info("Nilai sedang terisi!")
                    st.rerun()

            if st.button("Atur Ulang Semua Nilai", use_container_width=True):
                for t in TOPIC_KEYS:
                    st.session_state["quiz_scores_by_age"][age_key][t] = 0
                    st.session_state["quiz_submitted_by_age"][age_key][t] = False
                    st.session_state["quiz_answers_by_age"][age_key][t] = {}
                    st.session_state["quiz_current_q_by_age"][age_key][t] = 0
                st.warning("Semua nilai diatur ulang ke 0.")
                st.rerun()


# ==============================================================================
# HALAMAN 1: BERANDA (SISTEM DUA ZONA & 6 RENTANG USIA)
# ==============================================================================
def render_beranda():
    """Menampilkan beranda dua zona, pemilihan cepat 6 rentang usia, dan 4 pilar topik."""
    age_key = st.session_state["selected_age_range"]
    zona_key = st.session_state["selected_zona"]
    profil_cfg = get_profile_config(age_key)
    zona_cfg = ZONA_CONFIG[zona_key]

    st.markdown(f"""
    <div class="hero-card">
        <div class="hero-title">🩺 Selamat Datang di ReproGuide</div>
        <div class="hero-subtitle">
            {zona_cfg['ikon']} <b>{zona_cfg['label']}</b> — {zona_cfg['tagline']}.<br>
            Sistem Rekomendasi Konten Edukasi Kesehatan Reproduksi Adaptif Berbasis Decision Tree.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Banner Profil Rentang Usia Aktif
    st.markdown(f"""
    <div class="profile-banner">
        <div style="font-size: 0.85rem; font-weight: 700; color: {zona_cfg['secondary_color']}; text-transform: uppercase;">
            👤 Profil Aktif: {profil_cfg['label']} &bull; {profil_cfg['zona_label']}
        </div>
        <h4 style="margin: 0.35rem 0 0.4rem 0;">🎯 Fokus Edukasi: {profil_cfg['fokus_utama']}</h4>
        <p style="margin: 0; line-height: 1.5;">{profil_cfg['deskripsi_profil']}</p>
    </div>
    """, unsafe_allow_html=True)

    # Pemilihan Cepat Dua Zona & 6 Rentang Usia (Sesuai Rancangan Gambar 3.8 Proposal)
    st.markdown("### 🧭 Pilih Zona & Rentang Usia Anda")
    col_z1, col_z2 = st.columns(2)

    with col_z1:
        zr = ZONA_CONFIG[ZONA_REMAJA]
        st.markdown(f"""
        <div class="content-card" style="border-top: 5px solid {zr['primary_color']};">
            <h4>{zr['ikon']} {zr['label']}</h4>
            <p style="font-size: 0.9rem; color: #475569;">{zr['deskripsi']}</p>
        </div>
        """, unsafe_allow_html=True)
        for u_key in zr["rentang_usia"]:
            u_cfg = get_profile_config(u_key)
            prefix = "✅ " if u_key == age_key else ""
            if st.button(f"{prefix}{u_cfg['label']}", key=f"home_pick_{u_key}", use_container_width=True):
                _select_zone_and_age(ZONA_REMAJA, u_key)
                st.rerun()

    with col_z2:
        zd = ZONA_CONFIG[ZONA_DEWASA]
        st.markdown(f"""
        <div class="content-card" style="border-top: 5px solid {zd['primary_color']};">
            <h4>{zd['ikon']} {zd['label']}</h4>
            <p style="font-size: 0.9rem; color: #475569;">{zd['deskripsi']}</p>
        </div>
        """, unsafe_allow_html=True)
        for u_key in zd["rentang_usia"]:
            u_cfg = get_profile_config(u_key)
            prefix = "✅ " if u_key == age_key else ""
            if st.button(f"{prefix}{u_cfg['label']}", key=f"home_pick_{u_key}", use_container_width=True):
                _select_zone_and_age(ZONA_DEWASA, u_key)
                st.rerun()

    st.markdown("---")

    # Status Belajar & Tombol Aksi
    col_intro1, col_intro2 = st.columns([3, 2])
    with col_intro1:
        st.markdown("### Mengapa Edukasi Kesehatan Reproduksi Adaptif Itu Penting?")
        st.write(
            "Kebutuhan informasi kesehatan reproduksi berbeda di setiap tahap kehidupan—mulai dari pubertas "
            "pada remaja awal hingga kesehatan prakonsepsi, menopause, dan usia lanjut. "
            "**ReproGuide** memetakan pemahaman Anda melalui kuis diagnostik 4 pilar dan algoritma "
            "**Decision Tree** agar Anda langsung menerima materi yang paling relevan."
        )
        col_b1, col_b2, col_b3 = st.columns(3)
        with col_b1:
            if st.button("📖 Mulai Baca Materi", use_container_width=True):
                st.session_state["nav_page"] = "Materi Pembelajaran"
                st.rerun()
        with col_b2:
            if st.button("✏️ Kerjakan Kuis Diagnostik", use_container_width=True):
                st.session_state["nav_page"] = "Kuis"
                st.rerun()
        with col_b3:
            if st.button("📄 Panduan PDF & QRIS", use_container_width=True):
                st.session_state["nav_page"] = "Panduan PDF & QRIS"
                st.rerun()

    with col_intro2:
        st.markdown("### 📊 Status Profil Aktif")
        scores_map = st.session_state["quiz_scores_by_age"][age_key]
        submitted_map = st.session_state["quiz_submitted_by_age"][age_key]
        selesai_count = sum(1 for v in submitted_map.values() if v)
        rata_rata = sum(scores_map.values()) / 4.0 if selesai_count > 0 else 0.0

        st.metric(label="Pilar Kuis Selesai", value=f"{selesai_count} / 4 Pilar")
        st.metric(label="Rata-rata Skor Diagnostik", value=f"{rata_rata:.1f} Poin")
        if selesai_count > 0:
            if st.button("Lihat Dasbor Rekomendasi", use_container_width=True):
                st.session_state["nav_page"] = "Hasil Pembelajaran"
                st.rerun()

    st.markdown("---")

    # 4 Pilar Topik Edukasi untuk Rentang Usia Terpilih
    st.markdown(f"### 📚 4 Pilar Materi Inti — {profil_cfg['label']}")
    topics = get_all_topics(age_key)
    cols = st.columns(len(topics))

    for idx, topic in enumerate(topics):
        with cols[idx]:
            topic_score = st.session_state["quiz_scores_by_age"][age_key].get(topic["id"], 0)
            is_done = st.session_state["quiz_submitted_by_age"][age_key].get(topic["id"], False)

            status_badge = (
                f"<span class='badge badge-success'>Skor: {topic_score}</span>"
                if is_done
                else "<span class='badge badge-info'>Belum Tes</span>"
            )

            st.markdown(f"""
            <div class="content-card" style="min-height: 255px;">
                <div style="font-weight: 700; font-size: 0.95rem; color: {zona_cfg['primary_color']}; margin-bottom: 0.25rem;">
                    {topic['kode']} &bull; Pilar {topic['nomor']}
                </div>
                <div style="font-weight: 600; font-size: 1rem; margin-bottom: 0.5rem; color: #0F172A;">
                    {topic['judul']}
                </div>
                <div style="font-size: 0.85rem; color: #64748B; margin-bottom: 0.85rem; line-height: 1.4;">
                    {topic['pengantar'][:105]}...
                </div>
                <div>{status_badge}</div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"Baca {topic['kode']}", key=f"btn_read_{topic['id']}", use_container_width=True):
                st.session_state["selected_topic_material"] = topic["id"]
                st.session_state["nav_page"] = "Materi Pembelajaran"
                st.rerun()


# ==============================================================================
# HALAMAN 2: MATERI PEMBELAJARAN
# ==============================================================================
def render_materi():
    """Menampilkan modul 4 pilar materi pembelajaran sesuai zona & rentang usia aktif."""
    age_key = st.session_state["selected_age_range"]
    profil_cfg = get_profile_config(age_key)
    topics = get_all_topics(age_key)

    st.markdown(f"## 📖 Materi Pembelajaran — {profil_cfg['label']}")
    st.caption(f"{profil_cfg['zona_label']} &bull; {profil_cfg['fokus_utama']}")

    topic_keys = [t["id"] for t in topics]
    topic_labels = [f"{t['kode']}: {t['judul']}" for t in topics]

    active_idx = topic_keys.index(st.session_state["selected_topic_material"]) if st.session_state["selected_topic_material"] in topic_keys else 0
    selected_label = st.radio(
        "Pilih Pilar Topik:",
        options=topic_labels,
        index=active_idx,
        horizontal=True,
    )
    chosen_topic_id = topic_keys[topic_labels.index(selected_label)]
    st.session_state["selected_topic_material"] = chosen_topic_id

    topic_data = get_topic_by_id(chosen_topic_id, age_key)

    st.markdown("---")
    st.markdown(f"### 📘 {topic_data['kode']} — {topic_data['judul']}")
    st.info(f"💡 **Pengantar:** {topic_data['pengantar']}")

    st.markdown(f"""
    <div class="profile-banner">
        <div style="font-weight: 700; margin-bottom: 0.2rem;">📌 Konsep Dasar & Prasyarat</div>
        <p style="margin: 0;">{topic_data['materi_dasar']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 🎯 Tujuan Pembelajaran")
    for tujuan in topic_data["tujuan"]:
        st.markdown(f"- {tujuan}")

    st.markdown("#### 📝 Penjelasan Materi Lengkap")
    for section in topic_data["penjelasan"]:
        with st.expander(f"📌 {section['subjudul']}", expanded=True):
            st.markdown(section["isi"])

    st.markdown("#### ⭐ Poin-Poin Penting")
    poin_html = "<ul>" + "".join([f"<li>{p}</li>" for p in topic_data["poin_penting"]]) + "</ul>"
    st.markdown(f"""<div class="highlight-box">{poin_html}</div>""", unsafe_allow_html=True)

    st.markdown("#### 📋 Ringkasan Topik")
    st.success(topic_data["ringkasan"])

    st.markdown(f"**🏥 Rujukan Layanan Kesehatan Resmi:** {topic_data['layanan_rujukan']}")
    st.markdown("#### 📚 Sumber Referensi")
    for ref in topic_data["referensi"]:
        st.caption(f"✓ {ref}")

    st.markdown("---")
    col_k1, col_k2 = st.columns([2, 1])
    with col_k1:
        st.write(f"Sudah memahami pilar {topic_data['kode']}? Uji pemahaman Anda melalui kuis diagnostik!")
    with col_k2:
        if st.button(f"✏️ Kerjakan Kuis {topic_data['kode']}", use_container_width=True):
            st.session_state["selected_topic_quiz"] = chosen_topic_id
            st.session_state["nav_page"] = "Kuis"
            st.rerun()


# ==============================================================================
# HALAMAN 3: MODUL KUIS DIAGNOSTIK (4 PILAR x 5 SOAL = 20 SOAL)
# ==============================================================================
def render_kuis():
    """Menampilkan kuis diagnostik per pilar (5 soal/pilar) sesuai rentang usia aktif."""
    age_key = st.session_state["selected_age_range"]
    profil_cfg = get_profile_config(age_key)
    topics = get_all_topics(age_key)

    st.markdown(f"## ✏️ Kuis Diagnostik — {profil_cfg['label']}")
    st.info(f"👤 **{profil_cfg['zona_label']}** — {profil_cfg['saran_kuis']}")

    topic_keys = [t["id"] for t in topics]
    topic_labels = [f"{t['kode']}: {t['judul']}" for t in topics]

    active_idx = topic_keys.index(st.session_state["selected_topic_quiz"]) if st.session_state["selected_topic_quiz"] in topic_keys else 0
    selected_label = st.radio(
        "Pilih Pilar Kuis:",
        options=topic_labels,
        index=active_idx,
        horizontal=True,
    )
    topic_id = topic_keys[topic_labels.index(selected_label)]
    st.session_state["selected_topic_quiz"] = topic_id

    soal_list = get_quiz_by_topic(topic_id, age_key)
    total_soal = len(soal_list)

    answers_map = st.session_state["quiz_answers_by_age"][age_key][topic_id]
    is_submitted = st.session_state["quiz_submitted_by_age"][age_key].get(topic_id, False)

    st.markdown("---")

    if is_submitted:
        if answers_map:
            hasil = calculate_topic_score(topic_id, answers_map, age_key)
        else:
            skor_tersimpan = int(st.session_state["quiz_scores_by_age"][age_key].get(topic_id, 0))
            kategori_tersimpan = (
                "Perlu Belajar Lagi" if skor_tersimpan <= 50 else "Cukup Memahami" if skor_tersimpan <= 75 else "Sudah Memahami"
            )
            hasil = {
                "skor": skor_tersimpan,
                "benar": skor_tersimpan // 20,
                "salah": max(0, total_soal - (skor_tersimpan // 20)),
                "total": total_soal,
                "kategori": kategori_tersimpan,
                "detail": [],
            }

        st.markdown(f"### 🎉 Hasil Kuis: {profil_cfg['topik_titles'].get(topic_id, topic_id)}")

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.metric("Nilai Akhir", f"{hasil['skor']} / 100")
        with c2:
            st.metric("Jawaban Benar", f"{hasil['benar']} Soal")
        with c3:
            st.metric("Jawaban Salah", f"{hasil['salah']} Soal")
        with c4:
            st.metric("Kategori", hasil["kategori"])

        rec = get_recommendation_for_score(hasil["skor"])
        st.info(f"💡 **Saran Belajar ({rec['prioritas']}):** {rec['pesan']}")

        if hasil["detail"]:
            st.markdown("#### 📖 Pembahasan Lengkap Setiap Soal")
            for idx, d in enumerate(hasil["detail"]):
                status_simbol = "✅ Benar" if d["is_correct"] else "❌ Kurang Tepat"
                with st.expander(f"Soal {idx+1}: {d['pertanyaan'][:70]}... — ({status_simbol})", expanded=(not d["is_correct"])):
                    st.markdown(f"**Pertanyaan:** {d['pertanyaan']}")
                    j_idx = d["jawaban_pengguna"]
                    j_txt = d["pilihan"][j_idx] if j_idx is not None else "Tidak dijawab"
                    b_txt = d["pilihan"][d["jawaban_benar"]]
                    st.write(f"👉 **Jawaban Anda:** {j_txt}")
                    st.write(f"🎯 **Jawaban Benar:** {b_txt}")
                    st.markdown(f"💡 **Penjelasan:** {d['penjelasan']}")
        else:
            st.caption("Skor tersimpan dari simulasi atau sesi sebelumnya. Tekan 'Ulangi Kuis Pilar Ini' untuk mengerjakan ulang per soal.")

        st.markdown("---")
        col_act1, col_act2 = st.columns(2)
        with col_act1:
            if st.button("🔄 Ulangi Kuis Pilar Ini", use_container_width=True):
                st.session_state["quiz_submitted_by_age"][age_key][topic_id] = False
                st.session_state["quiz_answers_by_age"][age_key][topic_id] = {}
                st.session_state["quiz_current_q_by_age"][age_key][topic_id] = 0
                st.rerun()
        with col_act2:
            if st.button("📊 Lihat Dasbor Rekomendasi", use_container_width=True):
                st.session_state["nav_page"] = "Hasil Pembelajaran"
                st.rerun()
        return

    curr_q_idx = st.session_state["quiz_current_q_by_age"][age_key].get(topic_id, 0)
    if curr_q_idx >= total_soal:
        curr_q_idx = total_soal - 1
        st.session_state["quiz_current_q_by_age"][age_key][topic_id] = curr_q_idx

    soal = soal_list[curr_q_idx]
    st.markdown(f"#### Soal {curr_q_idx + 1} dari {total_soal}")
    st.progress((curr_q_idx + 1) / total_soal)

    st.markdown(f"""
    <div class="content-card">
        <h4 style="color: #0F172A; line-height: 1.5; margin-bottom: 0.5rem;">
            {curr_q_idx + 1}. {soal['pertanyaan']}
        </h4>
    </div>
    """, unsafe_allow_html=True)

    existing_ans = answers_map.get(curr_q_idx, None)
    pilihan_terpilih = st.radio(
        "Pilih satu jawaban yang paling tepat:",
        options=list(range(len(soal["pilihan"]))),
        format_func=lambda i: soal["pilihan"][i],
        index=existing_ans,
        key=f"radio_{age_key}_{topic_id}_{curr_q_idx}",
    )
    if pilihan_terpilih is not None:
        st.session_state["quiz_answers_by_age"][age_key][topic_id][curr_q_idx] = pilihan_terpilih

    col_nav1, _, col_nav3 = st.columns([1, 2, 1])
    with col_nav1:
        if curr_q_idx > 0:
            if st.button("⬅️ Soal Sebelumnya", use_container_width=True):
                st.session_state["quiz_current_q_by_age"][age_key][topic_id] -= 1
                st.rerun()
    with col_nav3:
        if curr_q_idx < total_soal - 1:
            if st.button("Soal Berikutnya ➡️", use_container_width=True):
                if st.session_state["quiz_answers_by_age"][age_key][topic_id].get(curr_q_idx) is None:
                    st.warning("⚠️ Silakan pilih salah satu jawaban terlebih dahulu!")
                else:
                    st.session_state["quiz_current_q_by_age"][age_key][topic_id] += 1
                    st.rerun()
        else:
            if st.button("✅ Selesai & Kirim Jawaban", use_container_width=True):
                if st.session_state["quiz_answers_by_age"][age_key][topic_id].get(curr_q_idx) is None:
                    st.warning("⚠️ Silakan pilih salah satu jawaban terlebih dahulu!")
                else:
                    topic_answers = st.session_state["quiz_answers_by_age"][age_key][topic_id]
                    hasil = calculate_topic_score(topic_id, topic_answers, age_key)
                    st.session_state["quiz_scores_by_age"][age_key][topic_id] = hasil["skor"]
                    st.session_state["quiz_submitted_by_age"][age_key][topic_id] = True

                    if st.session_state.get("user_authenticated") and st.session_state.get("current_user"):
                        updated_user = save_user_quiz_score(
                            user_identifier=st.session_state["current_user"]["user_id"],
                            age_range_key=age_key,
                            topic_id=topic_id,
                            skor=hasil["skor"],
                            detail_hasil=hasil,
                            all_scores_for_age=st.session_state["quiz_scores_by_age"][age_key],
                            submitted_for_age=st.session_state["quiz_submitted_by_age"][age_key],
                            answers_for_topic=topic_answers,
                        )
                        if updated_user:
                            st.session_state["current_user"] = updated_user

                    st.success("Jawaban berhasil dikirim! Menampilkan pembahasan...")
                    st.rerun()


# ==============================================================================
# HALAMAN 4: HASIL PEMBELAJARAN & PREDIKSI DECISION TREE
# ==============================================================================
def render_hasil():
    """Menampilkan dasbor hasil kuis 4 pilar, klasifikasi Decision Tree, dan rekomendasi adaptif."""
    age_key = st.session_state["selected_age_range"]
    zona_key = st.session_state["selected_zona"]
    profil_cfg = get_profile_config(age_key)
    scores_dict = st.session_state["quiz_scores_by_age"][age_key]

    st.markdown(f"## 📊 Dasbor Hasil & Rekomendasi — {profil_cfg['label']}")
    st.write(
        "Halaman ini merangkum capaian kuis diagnostik 4 pilar, mengklasifikasikan tingkat pengetahuan "
        "menggunakan algoritma **Decision Tree**, serta menyajikan rekomendasi materi beserta alasan aturannya."
    )

    avg_score = round(sum(scores_dict.values()) / 4.0, 1)
    ml_pred = None
    if st.session_state.get("ml_ready", False) and st.session_state.get("ml_classifier"):
        clf = st.session_state["ml_classifier"]
        fitur_input = {
            "zona_pengguna": zona_key,
            "rentang_usia": age_key,
            "skor_topik_1": scores_dict.get("topik_1", 0),
            "skor_topik_2": scores_dict.get("topik_2", 0),
            "skor_topik_3": scores_dict.get("topik_3", 0),
            "skor_topik_4": scores_dict.get("topik_4", 0),
            "skor_rata_rata": avg_score,
        }
        ml_pred = clf.predict(fitur_input)

    profil = analyze_learning_profile(scores_dict, ml_pred, age_key)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-value" style="font-size: 1.3rem;">{profil_cfg['short_label']}</div>
            <div class="metric-label">{profil_cfg['zona_label']}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-value">{profil['rata_rata']}</div>
            <div class="metric-label">Rata-rata Skor 4 Pilar</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        top_name = profil["topik_tertinggi"]["judul"].split(":")[0] if profil["topik_tertinggi"] else "-"
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-value" style="font-size: 1.3rem; color: #2E7D32;">{top_name}</div>
            <div class="metric-label">Pilar Paling Dikuasai</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        low_name = profil["topik_terendah"]["judul"].split(":")[0] if profil["topik_terendah"] else "-"
        st.markdown(f"""
        <div class="metric-container">
            <div class="metric-value" style="font-size: 1.3rem; color: #E65100;">{low_name}</div>
            <div class="metric-label">Pilar Prioritas Perbaikan</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class="profile-banner">
        <div style="font-weight: 700; margin-bottom: 0.25rem;">
            🎯 {profil['prioritas_utama']}
        </div>
        <p style="margin: 0;">{profil['pesan_umum']}</p>
    </div>
    """, unsafe_allow_html=True)

    # Grafik 4 Pilar
    st.markdown("### 📈 Grafik Perbandingan Nilai 4 Pilar Topik")
    col_chart1, col_chart2 = st.columns([3, 2])
    with col_chart1:
        chart_data = pd.DataFrame([
            {"Pilar": t["judul"].split(":")[0], "Skor": t["skor"], "Status": t["status"]}
            for t in profil["detail_per_topik"]
        ])
        fig_bar = px.bar(
            chart_data,
            x="Pilar",
            y="Skor",
            color="Skor",
            color_continuous_scale=["#EF5350", "#FFA726", "#66BB6A"],
            range_y=[0, 105],
            text="Skor",
            title="Nilai Kuis Setiap Pilar Topik",
        )
        fig_bar.update_layout(font=dict(family="Plus Jakarta Sans", size=12), margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_chart2:
        categories = [t["judul"].split(":")[0] for t in profil["detail_per_topik"]]
        r_values = [t["skor"] for t in profil["detail_per_topik"]]
        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=r_values + [r_values[0]],
            theta=categories + [categories[0]],
            fill="toself",
            fillcolor="rgba(30, 136, 229, 0.25)",
            line=dict(color="#1E88E5", width=2),
            name="Profil Pengetahuan",
        ))
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            title="Radar Kompetensi 4 Pilar",
            font=dict(family="Plus Jakarta Sans", size=11),
            margin=dict(l=30, r=30, t=40, b=30),
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    st.markdown("---")
    st.markdown("### 🤖 Klasifikasi Tingkat Pengetahuan (Decision Tree)")
    if ml_pred:
        kategori_pred = ml_pred["kategori_prediksi"]
        prob = ml_pred.get("probabilitas", {})
        pred_badge_class = (
            "badge-success" if kategori_pred == "Tinggi" else "badge-warning" if kategori_pred == "Sedang" else "badge-danger"
        )
        st.markdown(f"""
        <div class="content-card" style="border-left: 6px solid #1E88E5;">
            <h4>Hasil Prediksi Decision Tree: <span class="badge {pred_badge_class}">{kategori_pred}</span></h4>
            <p style="margin-top: 0.4rem;">{profil['ml_info']}</p>
            <p style="font-size: 0.88rem; color: #475569; margin-bottom: 0;"><b>🔍 Alasan Rekomendasi:</b> {profil['alasan_aturan']}</p>
        </div>
        """, unsafe_allow_html=True)

        cols_prob = st.columns(3)
        for idx, (cat_name, p_val) in enumerate(prob.items()):
            with cols_prob[idx]:
                st.metric(f"Peluang {cat_name}", f"{p_val}%")
                st.progress(p_val / 100.0)

        with st.expander("🔍 Lihat Evaluasi Teknis Model (Confusion Matrix & Aturan IF–THEN)", expanded=False):
            info = st.session_state["ml_classifier"].get_model_info()
            met = info["metrik"]
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Accuracy", f"{met.get('accuracy', 0)}%")
            m2.metric("Precision (Macro)", f"{met.get('precision_macro', 0)}%")
            m3.metric("Recall (Macro)", f"{met.get('recall_macro', 0)}%")
            m4.metric("F1-Score (Macro)", f"{met.get('f1_macro', 0)}%")
            st.caption(
                f"5-Fold Cross-Validation Accuracy: {met.get('cv_mean', 0)}% (±{met.get('cv_std', 0)}%) | "
                f"Data Latih: {met.get('total_latih', 0)} | Data Uji: {met.get('total_uji', 0)}"
            )
            st.markdown("##### Aturan Percabangan Decision Tree (IF–THEN):")
            st.code(info.get("aturan_pohon", ""), language="text")

    st.markdown("""
    <div class="disclaimer-box">
        <b>⚠️ Penafian Edukatif (Non-Medis):</b><br>
        Sistem ini bersifat murni edukatif dan menggunakan model Decision Tree yang dilatih pada dataset simulasi.
        Hasil klasifikasi merupakan panduan belajar dan <b>bukan diagnosis medis klinis</b>.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 💡 Rekomendasi Modul Per Pilar Topik")
    for item in profil["detail_per_topik"]:
        badge_class = (
            "badge-success" if item["skor"] >= 76 else "badge-warning" if item["skor"] >= 51 else "badge-danger"
        )
        st.markdown(f"""
        <div class="content-card" style="border-left: 5px solid {item['warna']};">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.5rem;">
                <h4 style="margin: 0;">{item['judul']}</h4>
                <div>
                    <span class="badge badge-info" style="margin-right: 0.4rem;">{item['prioritas']}</span>
                    <span class="badge {badge_class}">Skor: {item['skor']} / 100 — {item['status']}</span>
                </div>
            </div>
            <p style="margin: 0.5rem 0; line-height: 1.5;">{item['pesan']}</p>
            <div style="background-color: #F8FAFC; padding: 0.6rem 0.8rem; border-radius: 6px; font-size: 0.9rem; color: #475569;">
                <b>Langkah Disarankan:</b> {item['tindakan']} &bull; <i>{item['fokus']}</i>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==============================================================================
# HALAMAN 5: PANDUAN PDF, E-GUIDE & PEMBAYARAN QRIS (KHUSUS PELANGGAN)
# ==============================================================================
def _build_image_data_uri(image_path):
    """Membaca file gambar lokal menjadi data URI base64 untuk tampilan kartu QRIS."""
    ext = os.path.splitext(image_path)[1].lower().lstrip(".")
    mime_map = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}
    mime_type = mime_map.get(ext, "image/png")
    with open(image_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded}"


def _render_pdf_slot_customer(title, description, category, empty_message):
    """Menampilkan daftar file PDF siap unduh dan pratinjau opsional untuk pengguna."""
    st.markdown(f"""
    <div class="content-card">
        <h4 style="margin-bottom: 0.35rem;">{title}</h4>
        <p style="font-size: 0.92rem; color: #475569; margin-bottom: 0;">{description}</p>
    </div>
    """, unsafe_allow_html=True)

    pdf_items = list_pdf_guides(category)
    if not pdf_items:
        st.info(empty_message)
        return

    for idx, item in enumerate(pdf_items):
        with open(item["path"], "rb") as f:
            pdf_bytes = f.read()

        st.markdown(f"**📄 {item['name']}** ({item['size_label']})")
        st.download_button(
            label=f"⬇️ Unduh PDF: {item['name']}",
            data=pdf_bytes,
            file_name=item["name"],
            mime="application/pdf",
            key=f"dl_pdf_{category}_{idx}_{item['name']}",
            use_container_width=True,
        )

        if len(pdf_bytes) <= 8 * 1024 * 1024:
            with st.expander(f"👁️ Pratinjau {item['name']} di Browser", expanded=False):
                b64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")
                st.markdown(
                    f'<iframe src="data:application/pdf;base64,{b64_pdf}" width="100%" height="420" '
                    f'style="border: 1px solid #CBD5E1; border-radius: 8px;"></iframe>',
                    unsafe_allow_html=True,
                )
                st.caption("Jika pratinjau tidak muncul di browser Anda, gunakan tombol Unduh PDF di atas.")


def _render_pdf_slot_admin(title, category, folder_path, uploader_key, save_button_key):
    """Menampilkan kontrol upload dan hapus PDF khusus pada Panel Admin."""
    st.markdown(f"#### {title}")
    st.caption(f"Folder penyimpanan langsung: `{folder_path}`")

    uploaded_pdfs = st.file_uploader(
        f"Pilih satu atau beberapa file PDF ({title})",
        type=["pdf"],
        accept_multiple_files=True,
        key=uploader_key,
    )
    if st.button(f"💾 Simpan {title}", key=save_button_key):
        if not uploaded_pdfs:
            st.warning("⚠️ Silakan pilih minimal satu file `.pdf` terlebih dahulu sebelum menyimpan.")
        else:
            saved_names = []
            for up_file in uploaded_pdfs:
                save_pdf_guide(up_file.name, up_file.getvalue(), category=category)
                saved_names.append(up_file.name)
            st.success(f"✅ Berhasil menyimpan {len(saved_names)} file PDF: {', '.join(saved_names)}")
            st.rerun()

    existing = list_pdf_guides(category)
    if existing:
        st.write("**File PDF tersimpan saat ini:**")
        for idx, item in enumerate(existing):
            c_name, c_del = st.columns([4, 1])
            with c_name:
                st.write(f"• `{item['name']}` ({item['size_label']})")
            with c_del:
                if st.button("🗑️ Hapus", key=f"del_pdf_{category}_{idx}_{item['name']}", use_container_width=True):
                    delete_pdf_guide(item["path"])
                    st.info(f"File `{item['name']}` dihapus.")
                    st.rerun()
    else:
        st.caption("Belum ada file `.pdf` di folder ini.")


def render_panduan_qris():
    """Menampilkan pusat unduhan PDF Panduan & E-Guide serta pembayaran QRIS khusus pelanggan."""
    st.markdown("## 📄 Panduan PDF, E-Guide & 💳 Pembayaran QRIS")
    st.write(
        "Halaman terpadu ReproGuide untuk mengunduh panduan penggunaan website, "
        "E-Guide ringkasan materi PDF, serta melakukan pembayaran QRIS DANA dan unggah bukti bayar dalam satu halaman."
    )

    st.markdown("### 📚 Pusat Unduhan Panduan & E-Guide (PDF)")
    col_pdf1, col_pdf2 = st.columns(2)
    with col_pdf1:
        _render_pdf_slot_customer(
            title="📘 PDF Guide Penggunaan Website",
            description="Panduan langkah demi langkah cara menggunakan fitur ReproGuide pada Zona Remaja dan Zona Dewasa.",
            category="website_guide",
            empty_message="Dokumen PDF Guide Penggunaan Website belum tersedia saat ini. Silakan periksa kembali secara berkala atau hubungi admin.",
        )
    with col_pdf2:
        _render_pdf_slot_customer(
            title="📑 E-Guide Ringkasan Materi ReproGuide",
            description="Ringkasan cetak/PDF topik edukasi kesehatan reproduksi sebagai pelengkap akses belajar.",
            category="eguide_materi",
            empty_message="Dokumen E-Guide Ringkasan Materi belum tersedia saat ini. Silakan periksa kembali secara berkala atau hubungi admin.",
        )

    st.markdown("---")
    st.markdown("### 💳 Pembayaran QRIS DANA & Konfirmasi Satu Halaman")
    payment_cfg = load_payment_config()
    qris_path = get_qris_image_path()

    col_qris, col_order = st.columns([1, 1])
    with col_qris:
        if qris_path and os.path.isfile(qris_path):
            qris_uri = _build_image_data_uri(qris_path)
            st.markdown(f"""
            <div class="qris-card">
                <h4 style="margin-top: 0; margin-bottom: 0.4rem;">📲 Kode QRIS Pembayaran — {payment_cfg['nama_merchant']}</h4>
                <p style="font-size: 0.9rem; color: #475569 !important; margin-bottom: 1rem;">
                    Pindai kode QRIS di bawah ini lewat DANA, GoPay, OVO, ShopeePay, atau Mobile Banking.
                </p>
                <img src="{qris_uri}" alt="Kode QRIS DANA ReproGuide" style="max-width: 280px; width: 100%; border-radius: 10px; border: 1px solid #E2E8F0;" />
                <p style="font-size: 0.85rem; color: #334155 !important; margin-top: 0.9rem; margin-bottom: 0;">
                    {payment_cfg['catatan_pembayaran']}
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="qris-card">
                <h4 style="margin-top: 0;">📷 Kode QRIS DANA</h4>
                <p style="font-size: 0.92rem; color: #475569 !important; margin-bottom: 0;">
                    Kode QRIS sedang disiapkan oleh pengelola. Silakan hubungi admin apabila membutuhkan bantuan pembayaran.
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="content-card" style="border-left: 5px solid #1E88E5;">
            <h4>🏷️ Informasi Paket & Promo ReproGuide</h4>
            <ul style="margin-bottom: 0; padding-left: 1.2rem;">
                <li><b>Paket Pembelian Pertama:</b> Rp {payment_cfg['harga_normal']:,} (Akses penuh Zona Remaja & Zona Dewasa + Decision Tree + E-Guide PDF).</li>
                <li><b>Promo Repeat Order / Referral Teman (Diskon 50%):</b> Rp {payment_cfg['harga_diskon']:,} — gunakan kode <b>{payment_cfg['kode_promo']}</b> atau cantumkan nama teman perujuk.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        if payment_cfg.get("whatsapp_admin") or payment_cfg.get("google_form_url"):
            st.caption("Tautan bantuan & konfirmasi alternatif:")
            if payment_cfg.get("whatsapp_admin"):
                st.write(f"📱 **WhatsApp Admin:** {payment_cfg['whatsapp_admin']}")
            if payment_cfg.get("google_form_url"):
                st.write(f"📝 **Google Form Pemesanan:** {payment_cfg['google_form_url']}")

    with col_order:
        st.markdown("""
        <div class="content-card">
            <h4 style="margin-top: 0; margin-bottom: 0.35rem;">🧾 Formulir Konfirmasi & Unggah Bukti Bayar</h4>
            <p style="font-size: 0.9rem; color: #475569; margin-bottom: 0;">
                Selesaikan pemindaian QRIS lalu unggah bukti pembayaran Anda langsung di halaman ini tanpa perlu meminta QRIS lewat chat.
            </p>
        </div>
        """, unsafe_allow_html=True)

        active_user = st.session_state.get("current_user") if st.session_state.get("user_authenticated") else None
        prefill_nama = active_user.get("nama_lengkap", "") if isinstance(active_user, dict) else ""
        default_age_key = (
            active_user.get("rentang_usia_default", st.session_state["selected_age_range"])
            if isinstance(active_user, dict)
            else st.session_state["selected_age_range"]
        )
        if default_age_key not in AGE_RANGE_KEYS:
            default_age_key = st.session_state["selected_age_range"]
        default_age_idx = AGE_RANGE_KEYS.index(default_age_key)

        with st.form("form_konfirmasi_qris", clear_on_submit=False):
            nama_pembeli = st.text_input(
                "Nama Pembeli / Inisial *",
                value=prefill_nama,
                placeholder="Contoh: John Doe",
            )
            profil_pembeli = st.selectbox(
                "Kategori Rentang Usia *",
                options=[format_age_range_label(k) for k in AGE_RANGE_KEYS],
                index=default_age_idx,
            )
            jenis_paket = st.radio(
                "Pilihan Tarif Pembayaran *",
                options=[
                    f"Pembelian Pertama — Rp {payment_cfg['harga_normal']:,}",
                    f"Repeat Order / Referral Teman (Diskon 50%) — Rp {payment_cfg['harga_diskon']:,}",
                ],
            )
            kode_referral = st.text_input(
                "Kode Voucher / Nama Teman Perujuk (Opsional)",
                placeholder=f"Contoh: {payment_cfg['kode_promo']} atau nama teman",
            )
            bukti_file = st.file_uploader(
                "Unggah Bukti Pembayaran QRIS (PNG/JPG/PDF) *",
                type=["png", "jpg", "jpeg", "webp", "pdf"],
            )
            kirim_bukti = st.form_submit_button("✅ Kirim Konfirmasi & Bukti Pembayaran", use_container_width=True)

        if kirim_bukti:
            if not nama_pembeli.strip():
                st.warning("⚠️ Mohon isi nama pembeli atau inisial terlebih dahulu.")
            elif bukti_file is None:
                st.warning("⚠️ Mohon unggah file bukti pembayaran QRIS terlebih dahulu.")
            else:
                saved = save_payment_submission(
                    nama_pembeli=nama_pembeli,
                    profil_pengguna=profil_pembeli,
                    jenis_paket=jenis_paket,
                    kode_referral=kode_referral,
                    proof_filename=bukti_file.name,
                    proof_bytes=bukti_file.getvalue(),
                )
                st.success(
                    f"🎉 Terima kasih, **{saved['nama_pembeli']}**! Bukti pembayaran untuk "
                    f"**{saved['jenis_paket']}** telah tersimpan pada `{saved['waktu']}`."
                )


# ==============================================================================
# HALAMAN KHUSUS PENGELOLA (ADMIN): TERPISAH & TERLINDUNGI KATA SANDI
# ==============================================================================
def render_admin_panel():
    """Menampilkan halaman khusus admin yang terpisah dari pelanggan dan dilindungi kata sandi."""
    st.markdown("## 🔐 Panel Pengelola (Admin) ReproGuide")

    if not st.session_state.get("admin_authenticated", False):
        st.write("Halaman ini khusus untuk pengelola guna mengunggah PDF panduan, gambar QRIS, dan mengecek bukti bayar.")
        configured_pw = get_configured_admin_password()
        if not configured_pw:
            st.error(
                "⚠️ Kata sandi admin belum dikonfigurasi. Tambahkan `admin_password` di file "
                "`.streamlit/secrets.toml` atau variabel lingkungan `REPROGUIDE_ADMIN_PASSWORD`."
            )
            return

        with st.form("form_login_admin"):
            input_pw = st.text_input("Kata Sandi Admin", type="password", placeholder="Masukkan kata sandi pengelola")
            btn_login = st.form_submit_button("🔓 Masuk ke Panel Admin", use_container_width=True)

        if btn_login:
            if input_pw and hmac.compare_digest(input_pw, configured_pw):
                st.session_state["admin_authenticated"] = True
                st.success("✅ Login admin berhasil!")
                st.rerun()
            else:
                st.error("❌ Kata sandi admin tidak sesuai.")
        return

    col_hdr1, col_hdr2 = st.columns([4, 1])
    with col_hdr1:
        st.info(
            "Anda sedang berada di **Mode Pengelola (Admin)**. Seluruh PDF dan gambar QRIS yang diunggah "
            "di sini tersimpan permanen di folder `assets/` dan otomatis tampil pada halaman pelanggan."
        )
    with col_hdr2:
        if st.button("🚪 Keluar Mode Admin", key="btn_admin_logout", use_container_width=True):
            st.session_state["admin_authenticated"] = False
            st.session_state["admin_route_visited"] = False
            st.session_state["nav_page"] = "Beranda"
            try:
                st.query_params.clear()
            except Exception:
                pass
            st.rerun()

    col_adm1, col_adm2 = st.columns(2)
    with col_adm1:
        _render_pdf_slot_admin(
            title="PDF Guide Penggunaan Website",
            category="website_guide",
            folder_path=os.path.relpath(WEBSITE_GUIDE_DIR, BASE_DIR),
            uploader_key="admin_up_web_pdf",
            save_button_key="btn_save_web_pdf",
        )
    with col_adm2:
        _render_pdf_slot_admin(
            title="E-Guide Ringkasan Materi (PDF)",
            category="eguide_materi",
            folder_path=os.path.relpath(EGUIDE_MATERI_DIR, BASE_DIR),
            uploader_key="admin_up_eguide_pdf",
            save_button_key="btn_save_eguide_pdf",
        )

    st.markdown("---")
    st.markdown("#### 💳 Upload Gambar QRIS DANA")
    st.caption(f"Folder penyimpanan langsung: `{os.path.relpath(QRIS_DIR, BASE_DIR)}`")

    col_q_up, col_q_prev = st.columns([3, 2])
    with col_q_up:
        uploaded_qris = st.file_uploader(
            "Pilih gambar kode QRIS DANA Anda (.png / .jpg / .jpeg / .webp)",
            type=["png", "jpg", "jpeg", "webp"],
            key="admin_up_qris",
        )
        if uploaded_qris is not None:
            st.image(uploaded_qris, caption="Pratinjau QRIS yang akan disimpan", width=220)

        col_qbtn1, col_qbtn2 = st.columns(2)
        with col_qbtn1:
            if st.button("💾 Simpan Gambar QRIS", key="btn_save_qris", use_container_width=True):
                if uploaded_qris is None:
                    st.warning("⚠️ Silakan pilih file gambar QRIS terlebih dahulu.")
                else:
                    save_qris_image(uploaded_qris.name, uploaded_qris.getvalue())
                    st.success("✅ Gambar QRIS berhasil disimpan dan langsung aktif di halaman pembayaran!")
                    st.rerun()
        with col_qbtn2:
            if st.button("🗑️ Hapus Gambar QRIS", key="btn_del_qris", use_container_width=True):
                if delete_qris_image():
                    st.info("Gambar QRIS aktif telah dihapus.")
                    st.rerun()
                else:
                    st.caption("Tidak ada gambar QRIS aktif untuk dihapus.")

    with col_q_prev:
        active_qris = get_qris_image_path()
        if active_qris and os.path.isfile(active_qris):
            st.write(f"**QRIS Aktif Saat Ini:** `{os.path.basename(active_qris)}`")
            st.image(active_qris, width=220)
        else:
            st.caption("Belum ada gambar QRIS yang diunggah.")

    st.markdown("---")
    with st.expander("🛠️ Pengaturan Keterangan Pembayaran & Kontak (Opsional)", expanded=False):
        payment_cfg = load_payment_config()
        with st.form("form_pengaturan_qris"):
            nama_merchant = st.text_input("Nama Merchant / Pemilik QRIS", value=payment_cfg["nama_merchant"])
            c_p1, c_p2, c_p3 = st.columns(3)
            with c_p1:
                harga_normal = st.number_input("Harga Normal (Rp)", min_value=0, step=500, value=int(payment_cfg["harga_normal"]))
            with c_p2:
                harga_diskon = st.number_input("Harga Diskon 50% (Rp)", min_value=0, step=500, value=int(payment_cfg["harga_diskon"]))
            with c_p3:
                kode_promo = st.text_input("Kode Promo Repeat/Referral", value=payment_cfg["kode_promo"])
            wa_admin = st.text_input("Nomor WhatsApp Admin (Opsional)", value=payment_cfg["whatsapp_admin"])
            gform_url = st.text_input("Tautan Google Form (Opsional)", value=payment_cfg["google_form_url"])
            catatan_bayar = st.text_area("Catatan Instruksi Pembayaran", value=payment_cfg["catatan_pembayaran"])
            save_cfg_btn = st.form_submit_button("💾 Simpan Pengaturan Pembayaran")

        if save_cfg_btn:
            save_payment_config({
                "nama_merchant": nama_merchant.strip() or "ReproGuide DANA",
                "harga_normal": int(harga_normal),
                "harga_diskon": int(harga_diskon),
                "kode_promo": kode_promo.strip() or "REPEAT50",
                "whatsapp_admin": wa_admin.strip(),
                "google_form_url": gform_url.strip(),
                "catatan_pembayaran": catatan_bayar.strip(),
            })
            st.success("✅ Pengaturan pembayaran berhasil diperbarui.")
            st.rerun()

    with st.expander("🧾 Riwayat Bukti Pembayaran Masuk", expanded=False):
        submissions = load_payment_submissions()
        if not submissions:
            st.caption("Belum ada bukti pembayaran yang dikirim melalui formulir.")
        else:
            for idx, rec in enumerate(submissions):
                st.write(
                    f"**{idx + 1}. {rec['nama_pembeli']}** ({rec['profil_pengguna']}) — "
                    f"{rec['jenis_paket']} | Kode: `{rec['kode_referral'] or '-'}` | Waktu: {rec['waktu']}"
                )
                proof_path = rec.get("bukti_path", "")
                if proof_path and os.path.isfile(proof_path):
                    with open(proof_path, "rb") as f_proof:
                        st.download_button(
                            label=f"⬇️ Unduh Bukti ({rec['bukti_file']})",
                            data=f_proof.read(),
                            file_name=rec["bukti_file"],
                            key=f"dl_proof_adm_{idx}_{rec['bukti_file']}",
                        )
            if st.button("🗑️ Bersihkan Riwayat Bukti Bayar", key="btn_clear_submissions"):
                clear_payment_submissions()
                st.info("Seluruh riwayat dan file bukti pembayaran telah dibersihkan.")
                st.rerun()


# ==============================================================================
# HALAMAN 6: TENTANG REPROGUIDE & DOKUMENTASI SISTEM
# ==============================================================================
def render_tentang():
    """Menampilkan informasi lengkap mengenai aplikasi ReproGuide Dua Zona & metodologi."""
    st.markdown("## ℹ️ Tentang ReproGuide")
    st.caption("Sistem Rekomendasi Konten Edukasi Kesehatan Reproduksi Dua Zona Berbasis Decision Tree")

    col_t1, col_t2 = st.columns([3, 2])
    with col_t1:
        st.markdown("### 🎯 Visi & Tujuan")
        st.write(
            "**ReproGuide** adalah platform edukasi kesehatan seksual dan reproduksi adaptif lintas rentang usia "
            "yang dirancang ke dalam **Dua Zona Tematik**: **Zona Remaja** (Remaja Awal 10–14 tahun, Remaja "
            "Pertengahan 15–17 tahun, Remaja Akhir 18–21 tahun) dan **Zona Dewasa** (Dewasa Muda 21–39 tahun, "
            "Dewasa Madya / Paruh Baya 40–59 tahun, dan Dewasa Akhir / Lanjut Usia ≥60 tahun)."
        )
        st.write(
            "Dengan mengintegrasikan kuis diagnostik 4 pilar topik dan algoritma **Decision Tree (CART)**, "
            "sistem ini mengatasi pendekatan *one-size-fits-all* serta *cold-start* dengan menyajikan "
            "rekomendasi materi yang sesuai tingkat pengetahuan pengguna beserta penjelasan aturan keputusannya."
        )

    with col_t2:
        st.markdown("""
        <div class="content-card">
            <h4 style="color: #0F172A;">📌 Identitas Sistem</h4>
            <p style="color: #1E293B;"><b>Nama Platform:</b> ReproGuide</p>
            <p style="color: #1E293B;"><b>Arsitektur:</b> Sistem Edukasi Dua Zona (6 Rentang Usia)</p>
            <p style="color: #1E293B;"><b>Zona Remaja:</b> Remaja Awal, Pertengahan, Akhir</p>
            <p style="color: #1E293B;"><b>Zona Dewasa:</b> Dewasa Muda, Madya, Akhir / Lansia</p>
            <p style="color: #1E293B;"><b>Algoritma:</b> Decision Tree (CART / Gini Impurity)</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🏛️ Landasan Pedoman Edukatif & Medis")
    col_s1, col_s2, col_s3 = st.columns(3)
    with col_s1:
        st.markdown("""
        <div class="content-card">
            <h4>🇮🇩 Kemenkes RI & BKKBN</h4>
            <p style="font-size: 0.9rem; color: #475569;">
                Pedoman PKPR, Buku KIA, Layanan Santun Lansia, serta Program Perencanaan Keluarga BKKBN.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col_s2:
        st.markdown("""
        <div class="content-card">
            <h4>🌐 WHO</h4>
            <p style="font-size: 0.9rem; color: #475569;">
                World Health Organization Guidelines on Sexual & Reproductive Health Across the Life Course.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col_s3:
        st.markdown("""
        <div class="content-card">
            <h4>🤝 UNICEF & KemenPPPA</h4>
            <p style="font-size: 0.9rem; color: #475569;">
                Panduan Manajemen Kebersihan Menstruasi serta Perlindungan Kekerasan Seksual (UU TPKS No. 12/2022).
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==============================================================================
# HALAMAN AUTENTIKASI PENGGUNA (MASUK / DAFTAR AKUN)
# ==============================================================================
def render_auth_page():
    """Menampilkan halaman Masuk / Daftar Akun ReproGuide bagi pengguna yang belum login."""
    st.markdown("""
    <div class="hero-card">
        <div class="hero-title">🩺 Selamat Datang di ReproGuide</div>
        <div class="hero-subtitle">
            Platform Edukasi Kesehatan Reproduksi Dua Zona (Zona Remaja &amp; Zona Dewasa) Berbasis Decision Tree.<br>
            Masuk atau daftarkan akun Anda agar profil rentang usia dan riwayat hasil kuis tersimpan otomatis.
        </div>
    </div>
    """, unsafe_allow_html=True)

    _, col_center, _ = st.columns([1, 2.2, 1])
    with col_center:
        flash_msg = st.session_state.get("auth_flash_message", "")
        if flash_msg:
            st.success(flash_msg)
            st.session_state["auth_flash_message"] = ""

        auth_options = ["Login", "Daftar"]
        current_mode = st.session_state.get("auth_mode", "Login")
        if current_mode not in auth_options:
            current_mode = "Login"

        selected_mode = st.radio(
            "Pilih Mode Akun:",
            options=auth_options,
            index=auth_options.index(current_mode),
            format_func=lambda m: "🔐 Masuk (Login)" if m == "Login" else "📝 Daftar Akun Baru (Register)",
            horizontal=True,
            label_visibility="collapsed",
        )
        if selected_mode != st.session_state["auth_mode"]:
            st.session_state["auth_mode"] = selected_mode
            st.rerun()

        if st.session_state["auth_mode"] == "Login":
            st.markdown("""
            <div class="content-card">
                <h4 style="margin-top: 0; margin-bottom: 0.3rem;">🔐 Masuk ke Akun ReproGuide</h4>
                <p style="font-size: 0.92rem; color: #475569; margin-bottom: 0;">
                    Gunakan email dan kata sandi yang terdaftar untuk melanjutkan pembelajaran dan melihat riwayat kuis Anda.
                </p>
            </div>
            """, unsafe_allow_html=True)

            with st.form("form_login_user"):
                email_login = st.text_input(
                    "Email *",
                    value=st.session_state.get("auth_prefill_email", ""),
                    placeholder="nama.lengkap@email.com",
                )
                password_login = st.text_input(
                    "Kata Sandi *",
                    type="password",
                    placeholder="Masukkan kata sandi Anda (min. 8 karakter)",
                )
                btn_login = st.form_submit_button("🔓 Masuk ke ReproGuide", use_container_width=True)

            if btn_login:
                clean_email = (email_login or "").strip().lower()
                if not clean_email or not EMAIL_REGEX.match(clean_email):
                    st.error("⚠️ Format email tidak valid. Contoh: johndoe@reproguide.id")
                elif len(password_login or "") < 8:
                    st.error("⚠️ Kata sandi minimal terdiri atas 8 karakter.")
                else:
                    user = authenticate_user(clean_email, password_login)
                    if user:
                        st.session_state["auth_prefill_email"] = ""
                        _apply_authenticated_user(user)
                        st.rerun()
                    else:
                        st.error("❌ Email atau kata sandi tidak sesuai. Silakan periksa kembali.")

            with st.expander("ℹ️ Akun Demo untuk Pengujian", expanded=False):
                st.caption("Anda dapat langsung mencoba aplikasi menggunakan salah satu akun demo berikut:")
                for spec in DEMO_ACCOUNTS_SPEC:
                    st.markdown(
                        f"- **{spec['nama_lengkap']}** ({spec['zona_default']} — {format_age_range_label(spec['rentang_usia_default'])})  \n"
                        f"  Email: `{spec['email']}` | Kata Sandi: `{spec['password']}`"
                    )
        else:
            st.markdown("""
            <div class="content-card">
                <h4 style="margin-top: 0; margin-bottom: 0.3rem;">📝 Daftar Akun Baru ReproGuide</h4>
                <p style="font-size: 0.92rem; color: #475569; margin-bottom: 0;">
                    Lengkapi data diri dan pilih Zona serta Rentang Usia default Anda untuk pengalaman belajar yang terpersonalisasi.
                </p>
            </div>
            """, unsafe_allow_html=True)

            reg_zona = st.radio(
                "Zona Pembelajaran Default *",
                options=ZONA_LIST,
                format_func=lambda z: f"{ZONA_CONFIG[z]['ikon']} {ZONA_CONFIG[z]['label']}",
                horizontal=True,
                key="reg_zona",
            )
            reg_age_options = get_age_ranges_by_zona(reg_zona)
            reg_age = st.selectbox(
                "Rentang Usia Default *",
                options=reg_age_options,
                format_func=format_age_range_label,
                key="reg_age",
            )

            with st.form("form_register_user"):
                reg_nama = st.text_input("Nama Lengkap *", placeholder="John Doe")
                reg_email = st.text_input("Email *", placeholder="nama.lengkap@email.com")
                reg_pw = st.text_input(
                    "Kata Sandi *",
                    type="password",
                    placeholder="Minimal 8 karakter (kombinasi huruf, angka, simbol)",
                )
                reg_pw_confirm = st.text_input(
                    "Konfirmasi Kata Sandi *",
                    type="password",
                    placeholder="Ulangi kata sandi Anda",
                )
                btn_register = st.form_submit_button("📝 Daftar Akun Baru", use_container_width=True)

            if btn_register:
                try:
                    new_user = register_user(
                        nama_lengkap=reg_nama,
                        email=reg_email,
                        password=reg_pw,
                        confirm_password=reg_pw_confirm,
                        zona_default=reg_zona,
                        rentang_usia_default=reg_age,
                    )
                except ValueError as err:
                    st.error(f"⚠️ {err}")
                else:
                    st.session_state["auth_prefill_email"] = new_user["email"]
                    st.session_state["auth_mode"] = "Login"
                    st.session_state["auth_flash_message"] = (
                        f"🎉 Akun atas nama **{new_user['nama_lengkap']}** berhasil didaftarkan! "
                        "Silakan masuk menggunakan email dan kata sandi Anda."
                    )
                    st.rerun()


# ==============================================================================
# ROUTER APLIKASI
# ==============================================================================
def main():
    st.set_page_config(
        page_title="ReproGuide - Edukasi Kesehatan Reproduksi Dua Zona",
        page_icon="🩺",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    init_session_state()
    st.markdown(
        build_custom_css(
            zona_key=st.session_state["selected_zona"],
            large_text=st.session_state["large_text_mode"],
        ),
        unsafe_allow_html=True,
    )

    is_admin_access = is_admin_route_active() or st.session_state.get("admin_authenticated", False)
    if not st.session_state.get("user_authenticated", False) and not is_admin_access:
        render_auth_page()
        return

    render_sidebar()

    current_page = st.session_state["nav_page"]
    if current_page == "Beranda":
        render_beranda()
    elif current_page == "Materi Pembelajaran":
        render_materi()
    elif current_page == "Kuis":
        render_kuis()
    elif current_page == "Hasil Pembelajaran":
        render_hasil()
    elif current_page == "Panduan PDF & QRIS":
        render_panduan_qris()
    elif current_page == "Panel Admin":
        if is_admin_route_active() or st.session_state.get("admin_authenticated", False):
            render_admin_panel()
        else:
            render_beranda()
    elif current_page == "Tentang ReproGuide":
        render_tentang()
    else:
        render_beranda()


if __name__ == "__main__":
    main()
