"""
MAIN - Program utama tim
PBL Level 1 | BERKAS INI DIISI OLEH MAHASISWA

Cara menjalankan (Python 3.10+):
    python src/main.py

Tiga hal yang kalian kerjakan di berkas ini:
    1. Daftarkan tabel data (nama tabel dan kolom) sesuai desain D2/WS07.
    2. Tulis fungsi fitur kalian sendiri (logika yang menjawab masalah mitra).
    3. Daftarkan fitur ke menu.

Yang TIDAK perlu kalian kerjakan:
    - Membuat berkas CSV, judul kolom, id otomatis  -> sudah di datastore.py
    - Membuat tampilan tabel, input angka, menu     -> sudah di ui.py
Baca PANDUAN.md untuk daftar fungsi dan contoh pemakaiannya.

Setiap anggota harus bisa menjelaskan seluruh isi berkas ini (dan apa yang
dilakukan tiap fungsi dari datastore.py/ui.py yang dipanggil) pada Gate 2.
Catat pemakaian template dan bantuan AI pada TPL-07.
"""

import datastore as ds
import ui
from datetime import datetime


# ===========================================================================
# 1. DAFTARKAN TABEL DATA                                   <- TODO TIM
# ===========================================================================
# Satu baris per tabel. Kolom pertama WAJIB "id".
# Contoh di bawah hanya penanda tempat. Ganti sesuai desain kalian.

ds.siapkan_tabel("data_pegawai", ["id", "nama", "role"])
ds.siapkan_tabel("data_kehadiran", ["id", "nama","hadir", "role", "tanggal", "jam"])
ds.siapkan_tabel("data_izin", ["id", "nama","role", "alasan", "tanggal"])
ds.siapkan_tabel("data_pulang", ["id", "nama","role", "mulai", "selesai"])
ds.siapkan_tabel("data_shift", ["id", "Shift", "jam"])

def isi_data_pegawai():
    if not ds.semua("data_pegawai"):
        ds.tambah("data_pegawai", { "nama": "Jakara", "role": "pj"})
        ds.tambah("data_pegawai", { "nama": "Hilman", "role": "Pegawai"})
        ds.tambah("data_pegawai", { "nama": "Taufik", "role": "Pegawai"})
        ds.tambah("data_pegawai", { "nama": "Fuad", "role": "Pegawai"})
        ds.tambah("data_pegawai", { "nama": "Riza", "role": "Pegawai"})
        ds.tambah("data_pegawai", { "nama": "Abidzar", "role": "Pegawai"})
        ds.tambah("data_pegawai", { "nama": "Adit", "role": "Pegawai"})
isi_data_pegawai()

def isi_data_shift():
    if not ds.semua("data_shift"):
        ds.tambah("data_shift", { "Shift": "Shift 1", "jam": "08.50 - 16.00" })
        ds.tambah("data_shift", { "Shift": "Shift 2", "jam": "11.50 - 19.00" })
        ds.tambah("data_shift", { "Shift": "Shift 3", "jam": "15.50 - 23.00" })
        ds.tambah("data_shift", { "Shift": "Shift 4", "jam": "18.50 - 02.00" })
isi_data_shift()

# ds.siapkan_tabel("tabel_kedua", ["id", "...", "..."])     # tambah bila perlu


# ===========================================================================
# 2. FUNGSI FITUR KALIAN                                    <- TODO TIM
# ===========================================================================
# Satu user story = satu fitur = satu fungsi.
# Kerangka isi fungsi (lihat PANDUAN.md bagian 5):
#   a. Input     : minta data dari pengguna        (ui.input_...)
#   b. Validasi  : cek kondisi error (Control)     (if ... : ui.galat(...); return)
#   c. Proses    : hitung / olah data              (if, for, sum, dsb.)
#   d. Simpan    : tulis ke CSV                    (ds.tambah / ds.ubah / ds.hapus)
#   e. Output    : tampilkan hasil                 (ui.sukses / ui.tampilkan_tabel)

def fitur_presensi():
    ui.judul("PRESENSI")
    ui.tampilkan_tabel(ds.semua("data_shift"), ["id", "Shift", "jam"])

    id_shift = ui.input_angka("Pilih shift (id): ")









# ===========================================================================
# 3. SUSUN MENU                                             <- TODO TIM
# ===========================================================================

def susun_menu_pegawai(data_pegawai):
    # Lihat/Tambah/Cari/Ubah/Hapus siap pakai untuk satu tabel.
    # kolom_angka = kolom yang isinya bilangan bulat (otomatis divalidasi).
    menu = {}
    menu["Melakukan Presensi"] = fitur_presensi
    menu["Melakukan Izin Kerja"] = fitur_izin_kerja
    menu["Kembali ke Menu Utama"] = fitur_kembali
    menu.update(ui.buat_menu_crud("data_pegawai", kolom_angka=["jumlah"]))
    return menu

def susun_menu_pj(data_pegawai):
    menu = {}
    menu["Melihat Data Presensi"] = fitur_lihat_data_presensi
    menu["Melihat Data Izin Kerja"] = fitur_lihat_data_izin_kerja
    menu["Kembali ke Menu Utama"] = lambda: None
    return menu

# ===========================================================================
# PROGRAM UTAMA (perlu diubah)
# ===========================================================================

while True:
    id_pegawai = input("Masukkan ID pegawai: ")
    if id_pegawai not in data_pegawai:
        print("ID pegawai tidak valid. Silakan coba lagi.")
        continue

    role = data_pegawai[id_pegawai]["role"]
    
    if role == "pegawai":
        susun_menu_pegawai(id_pegawai=id_pegawai)
    elif role == "pj":
        susun_menu_pj(id_pegawai=id_pegawai)


if __name__ == "__main__":
    main()
