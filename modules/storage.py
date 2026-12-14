"""
Modul Penyimpanan Berkas Lokal ReproGuide
Mengelola tempat penyimpanan permanen untuk:
1. File PDF Guide Penggunaan Website & E-Guide Ringkasan 5 Topik (assets/guides/)
2. Gambar Kode QRIS DANA (assets/qris/)
3. Catatan & bukti pembayaran pelanggan (assets/bukti_bayar/)
"""

import json
import os
import re
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES_ROOT_DIR = os.path.join(BASE_DIR, "assets", "guides")
WEBSITE_GUIDE_DIR = os.path.join(GUIDES_ROOT_DIR, "website_guide")
EGUIDE_MATERI_DIR = os.path.join(GUIDES_ROOT_DIR, "eguide_materi")
QRIS_DIR = os.path.join(BASE_DIR, "assets", "qris")
BUKTI_BAYAR_DIR = os.path.join(BASE_DIR, "assets", "bukti_bayar")
PAYMENT_CONFIG_PATH = os.path.join(QRIS_DIR, "payment_config.json")
PAYMENT_LOG_PATH = os.path.join(BUKTI_BAYAR_DIR, "riwayat_pembayaran.json")

ALLOWED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
ALLOWED_PROOF_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".pdf"}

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
    """Memastikan seluruh direktori penyimpanan PDF, QRIS, dan bukti bayar tersedia."""
    for folder in [GUIDES_ROOT_DIR, WEBSITE_GUIDE_DIR, EGUIDE_MATERI_DIR, QRIS_DIR, BUKTI_BAYAR_DIR]:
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
        # Juga dukung file .pdf yang ditaruh langsung oleh pemilik di root assets/guides/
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
    # Bersihkan gambar QRIS sebelumnya agar selalu ada 1 QRIS aktif yang tampil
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
