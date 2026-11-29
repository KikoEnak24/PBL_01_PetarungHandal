# WS07 — Simple Solution Design

**Nama kelompok:** Petarung Handal

**Mitra:** Kafe Basabasi cabang Kragilan

**Nama solusi:** Presensi Basa Basi

**Phase Lead:** Keyza Nada Afifa

**Status:** Draf rancangan untuk ditinjau tim dan PJ cabang.

## Tujuan

Merancang alur sistem presensi yang membantu pegawai mengirim bukti kehadiran dan membantu PJ cabang memeriksa serta merekapnya.

## 1. Gambaran Alur Sistem

Pegawai login, mengambil selfie langsung melalui kamera, dan memberikan akses lokasi GPS. Sistem memeriksa kelengkapan data dan menghitung jarak pegawai terhadap lokasi kafe.

Jika data tidak lengkap atau lokasi tidak memenuhi radius, sistem menampilkan alasan kegagalan. Pegawai dapat mencoba kembali atau membatalkan pengajuan.

Jika seluruh pemeriksaan otomatis terpenuhi, sistem mencatat waktu server dan menyimpan pengajuan dengan status **Menunggu Verifikasi**. PJ cabang kemudian memeriksa bukti dan menetapkan status **Terverifikasi** atau **Bermasalah**. Pengajuan bermasalah ditindaklanjuti melalui klarifikasi.

Rekap harian dan bulanan menampilkan data sesuai periode serta membedakan setiap status pemeriksaan.

## 2. Pemetaan Arsitektur Empat Lapisan

| Lapisan | Rancangan |
|---|---|
| **Process Layer** | Pengajuan presensi, validasi otomatis, penyimpanan bukti, pemeriksaan PJ, klarifikasi, dan pembuatan rekap. |
| **Data Layer** | Data pegawai, konfigurasi lokasi dan radius kafe, catatan presensi, serta riwayat pemeriksaan dan klarifikasi. |
| **Application Layer** | Modul login, pengambilan selfie dan GPS, validasi radius, penyimpanan presensi, pemeriksaan PJ, serta rekap harian dan bulanan. |
| **Infrastructure Layer** | Smartphone pegawai dengan kamera dan GPS, koneksi internet, perangkat PJ cabang, server aplikasi, dan penyimpanan data. |

## 3. Spesifikasi IPO, Storage, dan Control

### Fitur 1 — Pengajuan Presensi

| Komponen | Rincian |
|---|---|
| **Input** | Identitas dari akun login, selfie langsung melalui kamera, dan koordinat GPS. |
| **Processing** | Memeriksa akun dan kelengkapan bukti, menghitung jarak terhadap lokasi kafe, mencatat waktu server, lalu menyimpan pengajuan. |
| **Output** | Konfirmasi pengajuan tersimpan dengan status Menunggu Verifikasi atau pesan penyebab kegagalan. |
| **Storage** | Identitas pegawai, foto, koordinat, waktu server, dan status pemeriksaan. |
| **Control** | Tidak menyediakan unggah foto dari galeri pada alur presensi. Kamera/GPS yang tidak tersedia atau lokasi di luar radius menyebabkan pengajuan tidak diterima. Jika penyimpanan gagal, sistem tidak menampilkan pesan berhasil. |

### Fitur 2 — Pemeriksaan dan Klarifikasi

| Komponen | Rincian |
|---|---|
| **Input** | Catatan presensi, hasil pemeriksaan PJ, dan keterangan klarifikasi jika diperlukan. |
| **Processing** | PJ memeriksa bukti, menetapkan status, dan mencatat alasan atau hasil klarifikasi. |
| **Output** | Status Terverifikasi atau Bermasalah, disertai keterangan pemeriksaan. |
| **Storage** | Status, identitas pemeriksa, waktu pemeriksaan, alasan, dan riwayat klarifikasi. |
| **Control** | Hanya PJ cabang yang berwenang menetapkan status pemeriksaan. Status Bermasalah harus disertai alasan. Perubahan status dicatat dalam riwayat. |

### Fitur 3 — Rekap Kehadiran

| Komponen | Rincian |
|---|---|
| **Input** | Periode harian atau bulanan dan data presensi tersimpan. |
| **Processing** | Memilih data sesuai periode serta mengelompokkan catatan berdasarkan pegawai dan status pemeriksaan. |
| **Output** | Rekap kehadiran yang dapat dilihat dan dicetak. |
| **Storage** | Menggunakan catatan presensi dan hasil pemeriksaan yang sudah tersimpan. |
| **Control** | Periode tidak valid ditolak. Periode tanpa data menampilkan keterangan kosong. Catatan Menunggu Verifikasi dan Bermasalah tidak dihitung sebagai Terverifikasi. |

## 4. Aturan Utama Sistem

- Pengajuan presensi dilakukan menggunakan akun pegawai.
- Foto diambil langsung saat proses pengajuan.
- Lokasi memenuhi aturan apabila jaraknya **≤ radius kafe** yang ditetapkan.
- Waktu pengajuan yang diterima dicatat menggunakan waktu server.
- Pengajuan tersimpan berstatus **Menunggu Verifikasi**.
- Pemeriksaan foto dilakukan oleh PJ cabang; pengenalan wajah otomatis tidak termasuk rancangan.
- Foto langsung, GPS, dan waktu server membantu pemeriksaan bukti, tetapi tidak menjamin seluruh bentuk kecurangan dapat dicegah.

## 5. Flowchart Pengajuan Presensi

```mermaid
flowchart TD
    A([Mulai]) --> B[Masukkan akun]
    B --> C{Akun valid?}
    C -- Tidak --> D[Tampilkan login gagal]
    D --> Z([Selesai])

    C -- Ya --> E[Ambil selfie langsung dan lokasi GPS]
    E --> F{Foto dan GPS tersedia?}
    F -- Tidak --> G[Tampilkan alasan kegagalan]
    F -- Ya --> H{Jarak memenuhi radius?}
    H -- Tidak --> G

    G --> I{Coba kembali?}
    I -- Ya --> E
    I -- Tidak --> Z

    H -- Ya --> J[Ambil waktu server]
    J --> K[Simpan bukti dengan status Menunggu Verifikasi]
    K --> L{Penyimpanan berhasil?}
    L -- Tidak --> M[Tampilkan pengajuan belum tercatat]
    M --> Z
    L -- Ya --> N[Tampilkan konfirmasi pengajuan tersimpan]
    N --> Z
```

Pemeriksaan PJ dilakukan setelah data tersimpan. Pegawai tidak harus menunggu pemeriksaan tersebut selesai untuk keluar dari aplikasi.

## 6. Pseudocode Pengajuan Presensi

```text
ALGORITMA AJUKAN_PRESENSI

INPUT username, password

IF ValidasiAkun(username, password) = FALSE THEN
    OUTPUT "Login gagal."
    SELESAI
ENDIF

ULANGI
    foto = AmbilFotoDariKamera()
    lokasi = AmbilLokasiGPS()

    IF foto tidak tersedia OR lokasi tidak tersedia THEN
        OUTPUT "Foto dan lokasi wajib tersedia."
    ELSE
        jarak = HitungJarak(lokasi, lokasi_kafe)

        IF jarak <= radius_kafe THEN
            waktu = AmbilWaktuServer()

            berhasil = SimpanPresensi(
                pegawai_login,
                foto,
                lokasi,
                waktu,
                "Menunggu Verifikasi"
            )

            IF berhasil = TRUE THEN
                OUTPUT "Pengajuan tersimpan."
                OUTPUT "Status: Menunggu Verifikasi."
            ELSE
                OUTPUT "Penyimpanan gagal."
                OUTPUT "Pengajuan belum tercatat."
            ENDIF

            SELESAI
        ELSE
            OUTPUT "Lokasi berada di luar radius kafe."
        ENDIF
    ENDIF

    INPUT pilihan_coba_kembali
SAMPAI pilihan_coba_kembali = TIDAK

OUTPUT "Pengajuan dibatalkan."
SELESAI
```

## 7. Pseudocode Pemeriksaan PJ

```text
ALGORITMA PERIKSA_PRESENSI

IF HakAksesPengguna() bukan PJ_CABANG THEN
    OUTPUT "Akses ditolak."
    SELESAI
ENDIF

PILIH catatan_presensi
TAMPILKAN identitas, foto, lokasi, waktu, status

INPUT hasil_pemeriksaan

IF hasil_pemeriksaan = SESUAI THEN
    status_baru = "Terverifikasi"
ELSE
    INPUT alasan
    IF alasan kosong THEN
        OUTPUT "Alasan wajib diisi."
        SELESAI
    ENDIF

    status_baru = "Bermasalah"
ENDIF

SIMPAN status_baru dan keterangan pemeriksaan
CATAT identitas PJ, waktu pemeriksaan, dan perubahan status

OUTPUT hasil penyimpanan pemeriksaan
SELESAI
```

Untuk pengajuan bermasalah, PJ mencatat hasil klarifikasi sebelum menetapkan keputusan selanjutnya. Riwayat pemeriksaan sebelumnya tetap disimpan.

## 8. Refleksi — Draf Jawaban Tim

**Bagaimana rancangan membantu menyelesaikan masalah presensi?**

Rancangan menggabungkan identitas pegawai, foto langsung, lokasi, dan waktu dalam satu catatan. PJ cabang dapat memeriksa bukti serta melihat status pengajuan tanpa menyusun ulang foto dari percakapan. Rekap harian dan bulanan menggunakan catatan tersebut sebagai sumber data.

**Bagian logika apa yang perlu diperhatikan?**

Percabangan diperlukan untuk memeriksa akun, kelengkapan bukti, lokasi, dan keberhasilan penyimpanan. Perulangan digunakan ketika pengambilan foto atau lokasi perlu diulang. Pilihan membatalkan disediakan agar pengguna dapat keluar dari proses ketika kendala belum terselesaikan.

## 9. Checklist

- [x] Draf arsitektur empat lapisan disusun.
- [x] IPO mencakup penyimpanan dan penanganan kesalahan.
- [x] Draf flowchart dan pseudocode pengajuan disusun.
- [x] Pemeriksaan otomatis dibedakan dari verifikasi PJ.
- [ ] Radius dan prosedur kendala dikonfirmasi dengan PJ cabang.
- [ ] Rancangan ditinjau melalui sesi kritik WS08.
- [ ] Dokumen penggunaan AI dan catatan verifikasi dilengkapi.

Jika tahap pembangunan menggunakan **prototipe CLI**, kamera dan GPS dapat disimulasikan untuk menguji logika. Pengujian simulasi tersebut belum membuktikan integrasi kamera dan GPS nyata sudah berjalan.
