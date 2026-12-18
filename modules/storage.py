"""
Modul Penyimpanan Berkas Lokal ReproGuide
Mengelola tempat penyimpanan permanen untuk:
1. File PDF Guide Penggunaan Website & E-Guide Ringkasan Materi (assets/guides/)
2. Gambar Kode QRIS DANA (assets/qris/)
3. Catatan & bukti pembayaran pelanggan (assets/bukti_bayar/)
4. Akun pengguna & riwayat kuis per rentang usia (assets/users/users.json)

Kredensial Akun Demo Bawaan (di-seed otomatis bila users.json masih kosong):
- Akun 1 (Zona Dewasa - Dewasa Madya):
  Email: johndoe@reproguide.id | Kata Sandi: ReproJohn#2026
- Akun 2 (Zona Remaja - Remaja Akhir):
  Email: janedoe@reproguide.id     | Kata Sandi: ReproJane#2026
"""

import hashlib
import hmac
import json
import os
import re
from datetime import datetime

from modules.profiles import (
    AGE_RANGE_KEYS,
    TOPIC_KEYS,
    ZONA_DEWASA,
    ZONA_LIST,
    ZONA_REMAJA,
    get_age_ranges_by_zona,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES_ROOT_DIR = os.path.join(BASE_DIR, "assets", "guides")
WEBSITE_GUIDE_DIR = os.path.join(GUIDES_ROOT_DIR, "website_guide")
EGUIDE_MATERI_DIR = os.path.join(GUIDES_ROOT_DIR, "eguide_materi")
QRIS_DIR = os.path.join(BASE_DIR, "assets", "qris")
BUKTI_BAYAR_DIR = os.path.join(BASE_DIR, "assets", "bukti_bayar")
USERS_DIR = os.path.join(BASE_DIR, "assets", "users")
USERS_FILE_PATH = os.path.join(USERS_DIR, "users.json")
PAYMENT_CONFIG_PATH = os.path.join(QRIS_DIR, "payment_config.json")
PAYMENT_LOG_PATH = os.path.join(BUKTI_BAYAR_DIR, "riwayat_pembayaran.json")

ALLOWED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
ALLOWED_PROOF_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".pdf"}

PBKDF2_ITERATIONS = 200_000
EMAIL_REGEX = re.compile(r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$")
DUMMY_NAMES = {
    "asdf", "asdfg", "qwer", "qwerty", "zxcv", "zxcvb", "test", "testing",
    "user", "admin", "dummy", "abc", "abcd", "1234", "123456", "nama", "anonim",
}
DUMMY_EMAILS = {
    "user@gmail.com", "test@test.com", "test@gmail.com", "admin@admin.com",
    "asdf@asdf.com", "dummy@dummy.com", "sample@email.com", "a@b.com",
    "example@example.com", "nama.lengkap@email.com",
}
WEAK_PASSWORDS = {
    "12345678", "123456789", "1234567890", "password", "password123",
    "qwerty123", "qwertyui", "abcdefgh", "asdfasdf", "11111111", "00000000",
}

DEMO_ACCOUNTS_SPEC = [
    {
        "nama_lengkap": "John Doe",
        "email": "johndoe@reproguide.id",
        "password": "ReproJohn#2026",
        "zona_default": ZONA_DEWASA,
        "rentang_usia_default": "Dewasa_Madya",
    },
    {
        "nama_lengkap": "Jane Doe",
        "email": "janedoe@reproguide.id",
        "password": "ReproJane#2026",
        "zona_default": ZONA_REMAJA,
        "rentang_usia_default": "Remaja_Akhir",
    },
]

DEFAULT_PAYMENT_CONFIG = {
    "nama_merchant": "ReproGuide DANA",
    "harga_normal": 2000,
    "harga_diskon": 1000,
    "kode_promo": "REPEAT50",
    "whatsapp_admin": "",
    "google_form_url": "",
    "catatan_pembayaran": (
        "Pindai QRIS DANA di samping dengan nominal sesuai paket (Rp 2.000 untuk pembelian "
        "pertama, atau Rp 1.000 dengan promo Repeat Order / Referral 50%), lalu unggah bukti bayar di sini."
    ),
}


def ensure_storage_dirs():
    """Memastikan seluruh direktori penyimpanan PDF, QRIS, bukti bayar, dan akun pengguna tersedia."""
    for folder in [GUIDES_ROOT_DIR, WEBSITE_GUIDE_DIR, EGUIDE_MATERI_DIR, QRIS_DIR, BUKTI_BAYAR_DIR, USERS_DIR]:
        os.makedirs(folder, exist_ok=True)


def sanitize_filename(filename, allowed_extensions=None, default_ext=""):
    """Membersihkan nama berkas agar aman disimpan di sistem file lokal."""
    base_name = os.path.basename(filename or "berkas")
    stem, ext = os.path.splitext(base_name)
    ext_lower = ext.lower()
    if allowed_extensions is not None and ext_lower not in allowed_extensions:
        raise ValueError(
            f"Ekstensi file '{ext_lower}' tidak didukung. Gunakan: {', '.join(sorted(allowed_extensions))}"
        )
    clean_stem = re.sub(r"[^A-Za-z0-9._-]+", "_", stem).strip(".-") or "berkas"
    final_ext = ext_lower if ext_lower else default_ext
    return f"{clean_stem}{final_ext}"


def format_file_size(num_bytes):
    """Memformat ukuran berkas ke dalam satuan B, KB, atau MB."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _list_pdfs_in_dir(directory, category):
    """Mengembalikan daftar metadata PDF pada suatu direktori tertentu."""
    if not os.path.isdir(directory):
        return []
    items = []
    for entry in sorted(os.listdir(directory)):
        if entry.lower().endswith(".pdf"):
            full_path = os.path.join(directory, entry)
            if os.path.isfile(full_path):
                stat = os.stat(full_path)
                items.append({
                    "name": entry,
                    "path": full_path,
                    "size_bytes": stat.st_size,
                    "size_label": format_file_size(stat.st_size),
                    "category": category,
                    "modified_at": stat.st_mtime,
                })
    return items


def list_pdf_guides(category="website_guide"):
    """
    Mengembalikan daftar PDF panduan sesuai kategori:
    - 'website_guide': PDF di assets/guides/website_guide/ dan root assets/guides/
    - 'eguide_materi': PDF di assets/guides/eguide_materi/
    """
    ensure_storage_dirs()
    if category == "website_guide":
        items = _list_pdfs_in_dir(WEBSITE_GUIDE_DIR, "website_guide")
        items.extend(_list_pdfs_in_dir(GUIDES_ROOT_DIR, "website_guide"))
        return items
    if category == "eguide_materi":
        return _list_pdfs_in_dir(EGUIDE_MATERI_DIR, "eguide_materi")
    return []


def save_pdf_guide(filename, file_bytes, category="website_guide"):
    """Menyimpan berkas PDF panduan yang diunggah pengelola secara permanen."""
    ensure_storage_dirs()
    safe_name = sanitize_filename(filename, allowed_extensions={".pdf"}, default_ext=".pdf")
    target_dir = WEBSITE_GUIDE_DIR if category == "website_guide" else EGUIDE_MATERI_DIR
    target_path = os.path.join(target_dir, safe_name)
    with open(target_path, "wb") as f:
        f.write(file_bytes)
    return target_path


def delete_pdf_guide(file_path):
    """Menghapus berkas PDF panduan tertentu secara aman bila berada di folder guides."""
    ensure_storage_dirs()
    abs_root = os.path.abspath(GUIDES_ROOT_DIR)
    abs_target = os.path.abspath(file_path)
    if os.path.commonpath([abs_root, abs_target]) != abs_root:
        raise ValueError("Akses hapus ditolak: berkas berada di luar direktori panduan.")
    if os.path.isfile(abs_target):
        os.remove(abs_target)
        return True
    return False


def get_qris_image_path():
    """Mengembalikan path gambar QRIS DANA aktif di assets/qris/, atau None jika belum ada."""
    ensure_storage_dirs()
    candidates = []
    for entry in os.listdir(QRIS_DIR):
        ext = os.path.splitext(entry)[1].lower()
        full_path = os.path.join(QRIS_DIR, entry)
        if ext in ALLOWED_IMAGE_EXTENSIONS and os.path.isfile(full_path):
            candidates.append((os.stat(full_path).st_mtime, full_path))
    if not candidates:
        return None
    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1]


def save_qris_image(filename, file_bytes):
    """Menyimpan gambar QRIS DANA yang diunggah pemilik dan mengganti gambar QRIS lama."""
    ensure_storage_dirs()
    safe_name = sanitize_filename(filename, allowed_extensions=ALLOWED_IMAGE_EXTENSIONS)
    ext = os.path.splitext(safe_name)[1].lower()
    delete_qris_image()
    target_path = os.path.join(QRIS_DIR, f"qris_dana{ext}")
    with open(target_path, "wb") as f:
        f.write(file_bytes)
    return target_path


def delete_qris_image():
    """Menghapus gambar QRIS aktif dari assets/qris/."""
    ensure_storage_dirs()
    removed = False
    for entry in os.listdir(QRIS_DIR):
        ext = os.path.splitext(entry)[1].lower()
        full_path = os.path.join(QRIS_DIR, entry)
        if ext in ALLOWED_IMAGE_EXTENSIONS and os.path.isfile(full_path):
            os.remove(full_path)
            removed = True
    return removed


def load_payment_config():
    """Membaca konfigurasi info pembayaran QRIS milik pengelola."""
    ensure_storage_dirs()
    config = dict(DEFAULT_PAYMENT_CONFIG)
    if os.path.isfile(PAYMENT_CONFIG_PATH):
        try:
            with open(PAYMENT_CONFIG_PATH, "r", encoding="utf-8") as f:
                saved = json.load(f)
            if isinstance(saved, dict):
                config.update(saved)
        except (OSError, json.JSONDecodeError):
            pass
    return config


def save_payment_config(config_updates):
    """Menyimpan pengaturan info pembayaran QRIS milik pengelola."""
    ensure_storage_dirs()
    config = load_payment_config()
    config.update(config_updates)
    with open(PAYMENT_CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
    return config


def save_payment_submission(nama_pembeli, profil_pengguna, jenis_paket, kode_referral, proof_filename, proof_bytes):
    """Menyimpan data pemesanan dan bukti pembayaran dari pembeli dalam satu halaman."""
    ensure_storage_dirs()
    safe_proof = sanitize_filename(proof_filename, allowed_extensions=ALLOWED_PROOF_EXTENSIONS)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    stored_proof_name = f"{timestamp}_{safe_proof}"
    stored_proof_path = os.path.join(BUKTI_BAYAR_DIR, stored_proof_name)
    with open(stored_proof_path, "wb") as f:
        f.write(proof_bytes)

    record = {
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nama_pembeli": nama_pembeli.strip(),
        "profil_pengguna": profil_pengguna,
        "jenis_paket": jenis_paket,
        "kode_referral": kode_referral.strip(),
        "bukti_file": stored_proof_name,
        "bukti_path": stored_proof_path,
    }

    records = load_payment_submissions()
    records.insert(0, record)
    with open(PAYMENT_LOG_PATH, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    return record


def load_payment_submissions():
    """Membaca riwayat bukti pembayaran yang diunggah pembeli."""
    ensure_storage_dirs()
    if not os.path.isfile(PAYMENT_LOG_PATH):
        return []
    try:
        with open(PAYMENT_LOG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def clear_payment_submissions():
    """Menghapus riwayat dan file bukti pembayaran (untuk pembersihan data uji admin)."""
    ensure_storage_dirs()
    for entry in os.listdir(BUKTI_BAYAR_DIR):
        if entry == ".gitkeep":
            continue
        full_path = os.path.join(BUKTI_BAYAR_DIR, entry)
        if os.path.isfile(full_path):
            os.remove(full_path)


# ==============================================================================
# MANAJEMEN AKUN PENGGUNA (REGISTER, LOGIN, HASHING PBKDF2, RIWAYAT KUIS)
# ==============================================================================
def _hash_password(password, salt_bytes=None):
    """Menghasilkan (password_hash_hex, salt_hex) menggunakan PBKDF2-HMAC-SHA256."""
    if salt_bytes is None:
        salt_bytes = os.urandom(16)
    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_bytes, PBKDF2_ITERATIONS)
    return derived.hex(), salt_bytes.hex()


def _verify_password(password, expected_hash_hex, salt_hex):
    """Memverifikasi kata sandi terhadap hash PBKDF2-HMAC-SHA256 secara aman."""
    if not password or not expected_hash_hex or not salt_hex:
        return False
    try:
        salt_bytes = bytes.fromhex(salt_hex)
        derived_hex, _ = _hash_password(password, salt_bytes=salt_bytes)
        return hmac.compare_digest(derived_hex, expected_hash_hex)
    except ValueError:
        return False


def _sanitize_public_user(user_record):
    """Mengembalikan salinan data pengguna tanpa field sensitif password_hash & salt."""
    return {
        "user_id": user_record["user_id"],
        "nama_lengkap": user_record["nama_lengkap"],
        "email": user_record["email"],
        "zona_default": user_record["zona_default"],
        "rentang_usia_default": user_record["rentang_usia_default"],
        "role": user_record.get("role", "user"),
        "created_at": user_record.get("created_at", ""),
        "riwayat_kuis": user_record.get("riwayat_kuis", {}),
    }


def _read_users_raw(users_file=None):
    """Membaca array mentah pengguna dari users.json tanpa memicu seeding otomatis."""
    ensure_storage_dirs()
    target_path = users_file or USERS_FILE_PATH
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    if not os.path.isfile(target_path):
        return []
    try:
        with open(target_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def _write_users_raw(users_list, users_file=None):
    """Menyimpan daftar pengguna ke file JSON secara persisten."""
    ensure_storage_dirs()
    target_path = users_file or USERS_FILE_PATH
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as f:
        json.dump(users_list, f, ensure_ascii=False, indent=2)


def _generate_next_user_id(users_list):
    """Menghasilkan user_id unik berurutan seperti USR-001, USR-002, dst."""
    max_num = 0
    for u in users_list:
        uid = str(u.get("user_id", ""))
        match = re.match(r"^USR-(\d+)$", uid)
        if match:
            max_num = max(max_num, int(match.group(1)))
    return f"USR-{max_num + 1:03d}"


def validate_registration_inputs(
    nama_lengkap,
    email,
    password,
    confirm_password=None,
    zona_default=ZONA_REMAJA,
    rentang_usia_default="Remaja_Awal",
):
    """Memvalidasi masukan registrasi pengguna agar realistis, unik, dan aman."""
    clean_name = " ".join((nama_lengkap or "").strip().split())
    if len(clean_name) < 3:
        raise ValueError("Nama lengkap minimal 3 karakter.")

    letters_only = re.sub(r"[^A-Za-zÀ-ÖØ-öø-ÿ]", "", clean_name)
    if len(letters_only) < 3 or len(set(letters_only.lower())) < 3:
        raise ValueError("Mohon masukkan nama lengkap yang valid dan bukan karakter berulang.")

    if re.search(r"(.)\1{3,}", clean_name.lower()):
        raise ValueError("Nama lengkap tidak boleh berisi pengulangan karakter acak.")

    name_tokens = {tok.lower() for tok in re.split(r"[\s._-]+", clean_name) if tok}
    if clean_name.lower() in DUMMY_NAMES or bool(name_tokens & DUMMY_NAMES):
        raise ValueError("Gunakan nama asli Anda, bukan kata acak atau placeholder uji coba.")

    clean_email = (email or "").strip().lower()
    if not EMAIL_REGEX.match(clean_email):
        raise ValueError("Format email tidak valid. Contoh: john.doe@reproguide.id")

    local_part, _, domain_part = clean_email.partition("@")
    if clean_email in DUMMY_EMAILS or (local_part in DUMMY_NAMES and domain_part in {"test.com", "example.com", "dummy.com"}):
        raise ValueError("Alamat email tersebut termasuk placeholder/dummy. Gunakan email aktif yang valid.")

    raw_pw = password or ""
    if len(raw_pw) < 8:
        raise ValueError("Kata sandi minimal harus terdiri atas 8 karakter.")

    if raw_pw.lower() in WEAK_PASSWORDS or len(set(raw_pw)) <= 2:
        raise ValueError("Kata sandi terlalu lemah. Gunakan kombinasi huruf, angka, atau simbol.")

    if raw_pw.lower() == clean_email or raw_pw.lower() == clean_name.lower():
        raise ValueError("Kata sandi tidak boleh sama dengan nama atau alamat email Anda.")

    if confirm_password is not None and raw_pw != confirm_password:
        raise ValueError("Konfirmasi kata sandi tidak cocok dengan kata sandi.")

    if zona_default not in ZONA_LIST:
        raise ValueError("Zona yang dipilih tidak valid.")

    valid_ages = get_age_ranges_by_zona(zona_default)
    if rentang_usia_default not in AGE_RANGE_KEYS or rentang_usia_default not in valid_ages:
        raise ValueError("Rentang usia tidak sesuai dengan zona yang dipilih.")

    return clean_name, clean_email


def seed_demo_accounts(users_file=None):
    """
    Mengisi akun demo realistis secara otomatis jika file users.json masih kosong atau belum ada.
    """
    existing = _read_users_raw(users_file=users_file)
    if existing:
        return [_sanitize_public_user(u) for u in existing]

    seeded_records = []
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for idx, spec in enumerate(DEMO_ACCOUNTS_SPEC, start=1):
        pw_hash, salt_hex = _hash_password(spec["password"])
        seeded_records.append({
            "user_id": f"USR-{idx:03d}",
            "nama_lengkap": spec["nama_lengkap"],
            "email": spec["email"].lower(),
            "password_hash": pw_hash,
            "salt": salt_hex,
            "zona_default": spec["zona_default"],
            "rentang_usia_default": spec["rentang_usia_default"],
            "role": "user",
            "created_at": now_str,
            "riwayat_kuis": {},
        })

    _write_users_raw(seeded_records, users_file=users_file)
    return [_sanitize_public_user(u) for u in seeded_records]


def load_users(users_file=None, include_secrets=False):
    """
    Membaca seluruh akun pengguna dari assets/users/users.json.
    Memastikan akun demo di-seed otomatis bila file masih kosong.
    """
    raw_users = _read_users_raw(users_file=users_file)
    if not raw_users:
        seed_demo_accounts(users_file=users_file)
        raw_users = _read_users_raw(users_file=users_file)
    if include_secrets:
        return raw_users
    return [_sanitize_public_user(u) for u in raw_users]


def register_user(
    nama_lengkap,
    email,
    password,
    zona_default,
    rentang_usia_default,
    confirm_password=None,
    users_file=None,
):
    """Mendaftarkan akun pengguna baru ke users.json dengan password ter-hash PBKDF2."""
    clean_name, clean_email = validate_registration_inputs(
        nama_lengkap=nama_lengkap,
        email=email,
        password=password,
        confirm_password=confirm_password,
        zona_default=zona_default,
        rentang_usia_default=rentang_usia_default,
    )

    users_raw = load_users(users_file=users_file, include_secrets=True)
    if any(str(u.get("email", "")).lower() == clean_email for u in users_raw):
        raise ValueError(f"Email '{clean_email}' sudah terdaftar. Silakan masuk atau gunakan email lain.")

    pw_hash, salt_hex = _hash_password(password)
    new_record = {
        "user_id": _generate_next_user_id(users_raw),
        "nama_lengkap": clean_name,
        "email": clean_email,
        "password_hash": pw_hash,
        "salt": salt_hex,
        "zona_default": zona_default,
        "rentang_usia_default": rentang_usia_default,
        "role": "user",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "riwayat_kuis": {},
    }

    users_raw.append(new_record)
    _write_users_raw(users_raw, users_file=users_file)
    return _sanitize_public_user(new_record)


def authenticate_user(email, password, users_file=None):
    """Memverifikasi kredensial login pengguna dan mengembalikan profil aman bila cocok."""
    clean_email = (email or "").strip().lower()
    if not clean_email or not password:
        return None

    users_raw = load_users(users_file=users_file, include_secrets=True)
    for user in users_raw:
        if str(user.get("email", "")).lower() == clean_email:
            if _verify_password(password, user.get("password_hash", ""), user.get("salt", "")):
                return _sanitize_public_user(user)
            return None
    return None


def save_user_quiz_score(
    user_identifier,
    age_range_key,
    topic_id,
    skor,
    detail_hasil=None,
    all_scores_for_age=None,
    submitted_for_age=None,
    answers_for_topic=None,
    users_file=None,
):
    """
    Menyimpan skor kuis terbaru & riwayat submit per rentang usia ke riwayat_kuis pengguna di users.json.
    user_identifier: user_id (mis. USR-001) atau email pengguna.
    """
    if age_range_key not in AGE_RANGE_KEYS or topic_id not in TOPIC_KEYS:
        return None

    ident = str(user_identifier or "").strip().lower()
    users_raw = load_users(users_file=users_file, include_secrets=True)
    updated_user = None
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for user in users_raw:
        if str(user.get("user_id", "")).lower() == ident or str(user.get("email", "")).lower() == ident:
            riwayat = user.get("riwayat_kuis")
            if not isinstance(riwayat, dict):
                riwayat = {}

            age_entry = riwayat.get(age_range_key)
            if not isinstance(age_entry, dict):
                age_entry = {
                    "skor_per_topik": {t: 0 for t in TOPIC_KEYS},
                    "submitted_topics": {t: False for t in TOPIC_KEYS},
                    "jawaban_per_topik": {},
                    "rata_rata": 0.0,
                    "terakhir_diperbarui": now_str,
                    "riwayat_submit": [],
                }

            skor_map = dict(age_entry.get("skor_per_topik") or {t: 0 for t in TOPIC_KEYS})
            if isinstance(all_scores_for_age, dict):
                for t in TOPIC_KEYS:
                    if t in all_scores_for_age:
                        skor_map[t] = int(all_scores_for_age[t])
            skor_map[topic_id] = int(skor)

            sub_map = dict(age_entry.get("submitted_topics") or {t: False for t in TOPIC_KEYS})
            if isinstance(submitted_for_age, dict):
                for t in TOPIC_KEYS:
                    if t in submitted_for_age:
                        sub_map[t] = bool(submitted_for_age[t])
            sub_map[topic_id] = True

            jawaban_map = dict(age_entry.get("jawaban_per_topik") or {})
            if isinstance(answers_for_topic, dict):
                jawaban_map[topic_id] = {str(k): int(v) for k, v in answers_for_topic.items()}

            submit_log = list(age_entry.get("riwayat_submit") or [])
            submit_entry = {
                "waktu": now_str,
                "topic_id": topic_id,
                "skor": int(skor),
            }
            if isinstance(detail_hasil, dict):
                submit_entry["benar"] = int(detail_hasil.get("benar", 0))
                submit_entry["total"] = int(detail_hasil.get("total", 0))
                submit_entry["kategori"] = str(detail_hasil.get("kategori", ""))
            submit_log.insert(0, submit_entry)

            age_entry["skor_per_topik"] = skor_map
            age_entry["submitted_topics"] = sub_map
            age_entry["jawaban_per_topik"] = jawaban_map
            age_entry["rata_rata"] = round(sum(skor_map.get(t, 0) for t in TOPIC_KEYS) / len(TOPIC_KEYS), 1)
            age_entry["terakhir_diperbarui"] = now_str
            age_entry["riwayat_submit"] = submit_log

            riwayat[age_range_key] = age_entry
            user["riwayat_kuis"] = riwayat
            updated_user = _sanitize_public_user(user)
            break

    if updated_user is not None:
        _write_users_raw(users_raw, users_file=users_file)

    return updated_user
