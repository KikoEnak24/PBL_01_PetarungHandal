# WS06 — Success Metrics & Component Mapping

**Nama kelompok:** Petarung Handal

**Mitra:** Kafe Basabasi cabang Kragilan

**Nama solusi:** Presensi Basa Basi

**Phase Lead:** Diza Gadiza El-Said

**Status:** Draf rancangan. Baseline yang belum tersedia ditulis belum diukur; target merupakan usulan untuk dibahas dengan PJ cabang.

## Tujuan

Menentukan ukuran keberhasilan sistem Presensi Basa Basi dan memetakan komponen sistem yang membantu pegawai mencatat kehadiran serta membantu PJ cabang memeriksa bukti dan membuat rekap.

## 1. Success Metrics

| Metrik | Nilai Awal / Baseline | Target Usulan | Cara Mengukur |
|---|---|---|---|
| **Kelengkapan bukti presensi** | Persentase kelengkapan bukti pada proses lama belum diukur. | 100% pengajuan yang berhasil disimpan memiliki identitas pegawai, foto langsung, koordinat GPS, waktu server, dan status pemeriksaan. | Memeriksa kelengkapan setiap catatan hasil pengujian. Persentase dihitung dari jumlah catatan lengkap dibagi seluruh catatan yang berhasil disimpan. |
| **Ketepatan aturan validasi lokasi** | Mekanisme pemeriksaan lokasi pada proses lama perlu dikonfirmasi. | Semua skenario pengujian di dalam dan di luar radius menghasilkan keputusan sesuai aturan. GPS yang tidak tersedia tidak menghasilkan pengajuan berhasil. | Menguji koordinat di dalam, tepat pada batas, dan di luar radius, serta kondisi GPS tidak tersedia. Membandingkan hasil aktual dengan hasil yang diharapkan. |
| **Waktu penyusunan rekap kehadiran** | Durasi rekap presensi harian dan bulanan belum diukur. | Rekap dapat ditampilkan dan disiapkan untuk dicetak dalam waktu ≤5 menit sejak periode dipilih. | Mencatat waktu dari pemilihan periode sampai rekap siap dicetak, beserta jumlah pegawai dan catatan yang digunakan. Pengujian harian dan bulanan dilakukan terpisah. |

**Catatan:** Target tersebut perlu dibahas dengan PJ cabang. Radius ditentukan setelah pengujian GPS di lokasi kafe. Persentase penghematan waktu belum dapat dihitung sebelum baseline presensi tersedia.

## 2. Peta Komponen Sistem Informasi

| Komponen | Rancangan Sistem |
|---|---|
| **User** | Pegawai mengajukan presensi. PJ cabang memeriksa bukti, menangani klarifikasi, serta melihat dan mencetak rekap. |
| **Input** | Akun pegawai, foto selfie langsung dari kamera, koordinat GPS, konfigurasi lokasi dan radius kafe, hasil pemeriksaan PJ, serta periode rekap. |
| **Proses** | Memvalidasi akun, memeriksa kelengkapan foto dan lokasi, menghitung jarak terhadap lokasi kafe, mencatat waktu server, menyimpan pengajuan, memeriksa bukti, dan menyusun rekap. |
| **Output** | Konfirmasi pengajuan tersimpan atau pesan kegagalan, status pemeriksaan presensi, catatan klarifikasi, serta rekap kehadiran harian dan bulanan. |
| **Data/Penyimpanan** | Data pegawai, konfigurasi lokasi kafe, foto dan koordinat pengajuan, waktu server, status pemeriksaan, serta riwayat pemeriksaan dan klarifikasi. |

Alur hubungan komponennya:

**Pegawai → foto dan GPS → validasi sistem → penyimpanan pengajuan → pemeriksaan PJ → rekap kehadiran.**

## 3. Keterkaitan dengan D2

Peta komponen menjadi dasar penyusunan IPO, flowchart, pseudocode, dan rancangan penyimpanan pada D2. Success metrics menjadi acuan untuk menguji kelengkapan bukti, aturan validasi lokasi, dan waktu penyusunan rekap.

## 4. Refleksi — Draf Jawaban Tim

**Metrik mana yang paling dapat diukur dari data nyata?**

Kelengkapan bukti presensi paling mudah diukur karena setiap catatan dapat diperiksa langsung. Kami dapat menghitung berapa catatan yang memiliki identitas pegawai, foto, GPS, waktu server, dan status pemeriksaan. Pengukuran waktu rekap juga dapat dilakukan, tetapi baseline proses lama perlu dikumpulkan terlebih dahulu.

**Bagian mana dari komponen SI yang paling sulit dipetakan?**

Bagian yang paling sulit adalah hubungan antara validasi lokasi otomatis dan pemeriksaan bukti oleh PJ cabang. Lokasi yang memenuhi radius belum berarti seluruh bukti kehadiran sudah sesuai. Karena itu, pengajuan yang lolos validasi sistem tetap berstatus Menunggu Verifikasi sampai diperiksa oleh PJ cabang.

## 5. Checklist

- [x] Tiga usulan success metrics disusun.
- [ ] Baseline presensi dikumpulkan dan dicatat.
- [x] Draf peta komponen sistem disusun.
- [ ] Target dan aturan lokasi disepakati dengan PJ cabang.
- [ ] Hasil yang disepakati dimasukkan ke D2.
