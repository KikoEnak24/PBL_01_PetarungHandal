from datetime import datetime


anggota = {
    "001": {"nama" : "Jakara", "role" : "pj"},
    "002": {"nama" : "Hilman", "role" : "pegawai"},
    "003": {"nama" : "Taufik", "role" : "pegawai"},
    "004": {"nama" : "Fuad", "role" : "pegawai"},
    "005": {"nama" : "Riza", "role" : "pegawai"},
    "006": {"nama" : "Abidzar", "role" : "pegawai"},
    "007": {"nama" : "Adit", "role" : "pegawai"},
}
data_presensi = []

def append_presensi(id_pegawai, status, keterangan=""):
    data_presensi.append({
        "id": id_pegawai,
        "nama": anggota[id_pegawai]["nama"],
        "status": status,
        "keterangan": keterangan
    })

def menu_pegawai(id_pegawai):
    while True:
        print("=== Menu Pegawai ===")
        print("1. Melakukan presensi")
        print("2. Melakukan Izin kerja")
        print("3. Kembali ke Menu Utama")
        pilihan = input("Pilih menu: ")
        
        if pilihan == "1":
            jam_kerja(id_pegawai)
        elif pilihan == "2":
            izin_kerja_data_presensi(id_pegawai)
        elif pilihan == "3":
            return
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
            menu_pegawai(id_pegawai)

def menu_pj():
    print("=== Menu Pj ===")
    print("1. Melihat data presensi")
    print("2. Kembali ke Menu Utama")
    pilihan = input("Pilih menu: ")
    
    if pilihan == "1":
        lihat_data_presensi()
    elif pilihan == "2":
        return
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")
        menu_pj()

def jam_kerja(id_pegawai):
    while True:
        print("=== Jam Kerja ===")
        print("1. Shift 1 (08.50 - 16.00)")
        print("2. Shift 2 (11.50 - 19.00)")
        print("3. Shift 3 (15.50 - 23.00)")
        print("4. Shift 4 (18.50 - 02.00)")
        print("5. Kembali ke Menu Utama")
        pilihan = input("Pilih shift: ")

        if pilihan == "1":
            print("Anda memilih Shift 1")
            presensi_data_presensi(id_pegawai)
        elif pilihan == "2":
            print("Anda memilih Shift 2")
            presensi_data_presensi(id_pegawai)
        elif pilihan == "3":
            print("Anda memilih Shift 3")
            presensi_data_presensi(id_pegawai)
        elif pilihan == "4":
            print("Anda memilih Shift 4")
            presensi_data_presensi(id_pegawai)
        elif pilihan == "5":
            return
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

def presensi_data_presensi(id_pegawai):
    nama = anggota[id_pegawai]["nama"]
        
    print(f"nama : {nama}")
    print("status: Hadir")
    print("Waktu Presensi: ", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    konfirmasi = input("Apakah Anda ingin melakukan presensi? (y/n): ").lower()
    if konfirmasi == "y":
        append_presensi(id_pegawai, "Hadir", datetime.now().strftime("%Y-%m-%d %H:%M"))
        print("Presensi berhasil dilakukan.")
    else:
        print("Presensi dibatalkan.")

def izin_kerja_data_presensi(id_pegawai):
    nama = anggota[id_pegawai]["nama"]

    print(f"nama : {nama}")
    print("status: Izin")
    alasan = input("Masukkan alasan izin: ")
    konfirmasi = input("Apakah Anda ingin mengajukan izin? (y/n): ").lower()
    if konfirmasi == "y":
        append_presensi(id_pegawai, "Izin", alasan)
        print("Izin berhasil diajukan.")
    else:
        print("Izin dibatalkan.")

def lihat_data_presensi():
    print("=== Data Presensi ===")
    if not data_presensi:
        print("Belum ada data presensi.")
        return

    for presensi in data_presensi:
        print(f"ID: {presensi['id']}, Nama: {presensi['nama']}, Status: {presensi['status']}, Keterangan: {presensi['keterangan']}")
    print("1. Kembali ke Menu Utama")
    pilihan = input("Pilih opsi: ")
    if pilihan == "1":
        return

# --- Program Utama --- #
while True:
    id_anggota = input("Masukkan ID anggota: ")
    if id_anggota not in anggota:
        print("ID anggota tidak valid. Silakan coba lagi.")
        continue

    role = anggota[id_anggota]["role"]
    
    if role == "pegawai":
        menu_pegawai(id_pegawai=id_anggota)
    elif role == "pj":
        menu_pj()
    