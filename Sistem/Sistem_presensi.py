anggota = {
    "001": {"nama" : "Asep", "role" : "pj"},
    "002": {"nama" : "Tono", "role" : "pegawai"},
    "003": {"nama" : "Dedi", "role" : "pegawai"},
    "004": {"nama" : "Bob", "role" : "pegawai"},
    "005": {"nama" : "Joko", "role" : "pegawai"}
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
            presensi_data_presensi(id_pegawai)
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

def presensi_data_presensi(id_pegawai):
    nama = anggota[id_pegawai]["nama"]
        
    print(f"nama : {nama}")
    print("status: Hadir")
    konfirmasi = input("Apakah Anda ingin melakukan presensi? (y/n): ").lower()
    if konfirmasi == "y":
        append_presensi(id_pegawai, "Hadir")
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
    