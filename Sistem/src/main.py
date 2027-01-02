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
ds.siapkan_tabel("data_kehadiran", ["id", "nama", "shift", "status", "role", "tanggal", "jam"])
ds.siapkan_tabel("data_izin", ["id", "nama","role", "alasan", "tanggal"])
ds.siapkan_tabel("data_pulang", ["id", "nama","role", "mulai", "selesai"])
ds.siapkan_tabel("data_shift", ["id", "Shift", "jam"])
ds.siapkan_tabel("data_konfirmasi", ["id", "id_kehadiran", "hasil"])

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

BATAS_TELAT = 10

def cek_status(jam_shift, jam_presensi):
    awal = datetime.strptime(jam_shift.split("-")[0].strip(), "%H.%M")
    hadir = datetime.strptime(jam_presensi, "%H:%M:%S")
    selisih = (hadir.hour * 60 + hadir.minute) - (awal.hour * 60 + awal.minute)

    # shift malam: presensi lewat tengah malam (contoh 00:30 untuk shift 18.50)
    if selisih < -12 * 60:
        selisih += 24 * 60

    if selisih > BATAS_TELAT:
        return "Telat"
    return "Hadir"

def fitur_presensi(pegawai):
    ui.judul("PRESENSI")
    ui.tampilkan_tabel(ds.semua("data_shift"), ["id", "Shift", "jam"])

    id_shift = ui.input_angka("Pilih shift (id): ")

    shift = ds.ambil("data_shift", id_shift)
    if shift is None:
        ui.galat("Shift tidak ditemukan.")
        return

    sekarang = datetime.now()
    tanggal = sekarang.strftime("%d-%m-%Y")
    jam = sekarang.strftime("%H:%M:%S")
    status = cek_status(shift["jam"], jam)
    ds.tambah("data_kehadiran", {
        "nama": pegawai["nama"],
        "shift": shift["Shift"],
        "status": status,
        "role": pegawai["role"],
        "tanggal": tanggal,
        "jam": jam,
    })

    ui.sukses("Presensi berhasil.")
    ui.info(f"Nama        : {pegawai['nama']}")
    ui.info(f"Shift       : {shift['Shift']} ({shift['jam']})")
    ui.info(f"Tanggal     : {tanggal}")
    ui.info(f"Jam presensi: {jam}")
    ui.info(f"Status      : {status}")

def fitur_izin_kerja(pegawai):
    ui.judul("IZIN KERJA")

    ui.info(f"Nama        : {pegawai['nama']}")
    ui.info(f"Tanggal     : {datetime.now().strftime('%d-%m-%Y')}")
    ui.info(f"Jam         : {datetime.now().strftime('%H:%M')}")

    alasan = ui.input_teks("Masukkan alasan izin kerja")
    if not alasan.strip():
        ui.galat("Alasan izin kerja tidak boleh kosong.")
        return

    ds.tambah("data_izin", {
            "nama": pegawai["nama"],
            "role": pegawai["role"],
            "alasan": alasan,
            "tanggal": datetime.now().strftime("%d-%m-%Y"),
        })
    ui.sukses("Izin kerja berhasil dicatat.")

def fitur_lihat_data_presensi():
    ui.judul("DATA PRESENSI")
    print("  [1] Rekap hari ini")
    print("  [2] Data total")
    pilihan = ui.input_angka("Pilih (1/2)", minimum=1, maksimum=2)

    jam_shift = {s["Shift"]: s["jam"] for s in ds.semua("data_shift")}
    konfirmasi = {k["id_kehadiran"]: k["hasil"] for k in ds.semua("data_konfirmasi")}
    rekap = []

    for d in ds.semua("data_kehadiran"):
        rekap.append({
            "nama": d["nama"],
            "tanggal": d["tanggal"],
            "status": d["status"],
            "jam presensi": d["jam"],
            "jam shift": jam_shift.get(d["shift"], "-"),
            "konfirmasi": konfirmasi.get(d["id"], "Belum"),
        })

    if pilihan == 1:
        hari_ini = datetime.now().strftime("%d-%m-%Y")
        rekap = [r for r in rekap if r["tanggal"] == hari_ini]
        judul_tabel = f"Rekap Hari Ini ({hari_ini})"
    else:
        judul_tabel = "Data Total Presensi"

    ui.tampilkan_tabel(rekap, judul_tabel=judul_tabel)

    for status in ["Hadir", "Telat"]:
        jumlah = sum(1 for r in rekap if r["status"] == status)
        ui.info(f"{status}: {jumlah}")

def fitur_konfirmasi_presensi():
    ui.judul("KONFIRMASI PRESENSI")

    sudah = [k["id_kehadiran"] for k in ds.semua("data_konfirmasi")]
    belum = [d for d in ds.semua("data_kehadiran") if d["id"] not in sudah]
    if not belum:
        ui.info("Semua presensi sudah dikonfirmasi.")
        return

    ui.tampilkan_tabel(belum, ["id", "nama", "shift", "status", "tanggal", "jam"])

    id_pilih = ui.input_angka("ID yang mau dikonfirmasi (0 = batal)")
    if id_pilih == 0:
        return
    if str(id_pilih) not in [d["id"] for d in belum]:
        ui.galat("ID tidak ada di daftar.")
        return

    if ui.konfirmasi("Apakah data presensi ini sudah benar?"):
        hasil = "Benar"
    else:
        hasil = "Salah"

    ds.tambah("data_konfirmasi", {"id_kehadiran": id_pilih, "hasil": hasil})
    ui.sukses(f"Presensi ditandai: {hasil}")


def fitur_lihat_data_izin_kerja():
    ui.judul("DATA IZIN KERJA")
    print("  [1] Rekap izin hari ini")
    print("  [2] Data total izin")
    pilihan = ui.input_angka("Pilih (1/2)", minimum=1, maksimum=2)
    
    for d in ds.semua("data izin"):



    if pilihan == 1:
        hari_ini = datetime.now().strftime("%d-%m-%Y")
        rekap = [r for r in rekap if r["tanggal"] == hari_ini]
        judul_tabel = f"Rekap Hari Ini ({hari_ini})"
    else:
        judul_tabel = "Data Total Presensi"
    
    
    ui.tampilkan_tabel(ds.semua("data_izin"), ["nama", "tanggal", "alasan"])

# ===========================================================================
# 3. SUSUN MENU                                             <- TODO TIM
# ===========================================================================

def susun_menu_pegawai(pegawai):
    menu = {}
    menu["Melakukan Presensi"] = lambda: fitur_presensi(pegawai)
    menu["Melakukan Izin Kerja"] = lambda: fitur_izin_kerja(pegawai)
    return menu

def susun_menu_admin():
    menu = {}
    menu["Melihat Data Presensi"] = fitur_lihat_data_presensi
    menu["Konfirmasi presensi pegawai"] = fitur_konfirmasi_presensi
    menu["Melihat Data Izin Kerja"] = fitur_lihat_data_izin_kerja
    return menu

# ===========================================================================
# PROGRAM UTAMA (perlu diubah)
# ===========================================================================

def login():
    while True:
        ui.judul("LOGIN PRESENSI")
        id_pegawai = ui.input_angka("Masukkan ID pegawai")

        pegawai = ds.ambil("data_pegawai", id_pegawai)
        if pegawai is None:
            ui.galat("ID pegawai tidak ditemukan. Silakan coba lagi.")
            continue
        return pegawai

def main():
    while True:
        pegawai = login()
        if pegawai is None:
            break

        role = pegawai["role"].lower()

        if role == "admin":
            ui.jalankan_menu(f"MENU ADMIN - {pegawai['nama']}", susun_menu_admin())
        elif role == "pegawai":
            ui.jalankan_menu(f"MENU PEGAWAI - {pegawai['nama']}", susun_menu_pegawai(pegawai))
        else:
            ui.galat(f"Role '{pegawai['role']}' tidak dikenal.")

if __name__ == "__main__":
    main()
