# WS05 — User Story & Acceptance Criteria

**Tim / kelas:** Petarung Handal / B\
**Mitra:** Kafe Basabasi cabang Kragilan\
**Solusi:** Presensi Basa Basi\
**Learning Moment:** Define (Minggu 3–4)\
**Phase Lead:** Diza Gadiza El-Said\
**Related Deliverable:** D2 — System & Solution Design\
**Related Module:** M03, M04\
**Tanggal penyusunan draf:** 25 November 2026\
**Status:** draf kebutuhan untuk ditinjau tim dan PJ cabang; belum disahkan per kriteria.

## 1. Dasar Kebutuhan

Kebutuhan disusun dari fokus presensi dan batasan pada [WS04](ws04-problem-scope.md), serta rancangan yang sudah ada pada [WS07](WS07-Simple-Solution-Design.md). Bukti wawancara khusus presensi masih perlu dilengkapi di [hasil WS03](ws03-field-observation-hasil.md). Dokumen ini menyatakan perilaku yang diusulkan, bukan fitur yang sudah terbukti berjalan atau hasil persetujuan mitra.

Pengguna utama adalah pegawai yang mengajukan presensi dan PJ cabang yang memeriksa bukti serta membuat rekap. Solusi hanya mencakup satu cabang, tanpa biometrik, penggajian, penjualan, atau pengelolaan stok.

## 2. User Story dan Kriteria Penerimaan

| ID | User story | Kriteria penerimaan yang diusulkan | Divalidasi PJ/mitra? |
|---|---|---|---|
| US-01 | Sebagai pegawai, saya ingin login dan mengambil selfie langsung agar bukti presensi terhubung dengan akun saya dan diambil saat pengajuan. | Akun tidak valid tidak dapat mengajukan presensi. Foto diambil melalui kamera pada alur pengajuan, tanpa pilihan unggah galeri. Kamera/foto tidak tersedia menghasilkan pesan kegagalan dan tidak menyimpan presensi sebagai berhasil. Identitas tersimpan mengikuti akun login. | Belum terdokumentasi. |
| US-02 | Sebagai PJ cabang, saya ingin lokasi pengajuan diperiksa terhadap radius kafe agar bukti presensi memiliki informasi lokasi yang dapat ditinjau. | Dengan akun dan foto valid, koordinat pada jarak ≤ radius memenuhi pemeriksaan lokasi; jarak > radius tidak memenuhi. GPS tidak tersedia tidak menghasilkan pengajuan berhasil. Pesan menjelaskan kendala dan menyediakan pilihan mencoba kembali atau membatalkan. Seluruh skenario uji aturan tersebut harus sesuai hasil yang diharapkan. | Belum terdokumentasi; radius perlu uji lapangan. |
| US-03 | Sebagai pegawai, saya ingin waktu presensi dicatat otomatis dan mendapat konfirmasi penyimpanan agar mengetahui apakah pengajuan saya tercatat. | Setiap pengajuan yang berhasil disimpan memuat identitas, foto, koordinat, waktu server, dan status Menunggu Verifikasi. Waktu tidak diisi manual oleh pegawai. Jika penyimpanan gagal, sistem tidak menampilkan pesan berhasil. Target kelengkapan seluruh catatan berhasil adalah 100%. | Belum terdokumentasi. |
| US-04 | Sebagai PJ cabang, saya ingin memeriksa bukti dan mencatat hasil klarifikasi agar status presensi dapat ditelusuri. | PJ dapat melihat bukti dan menetapkan Terverifikasi atau Bermasalah. Status Bermasalah wajib disertai alasan. Hasil klarifikasi dan perubahan status mencatat pemeriksa serta waktu perubahan. Akun pegawai tidak dapat menetapkan status verifikasi. | Belum terdokumentasi. |
| US-05 | Sebagai PJ cabang, saya ingin melihat dan mencetak rekap harian serta bulanan agar tidak perlu menyusun ulang bukti satu per satu. | Rekap hanya memuat periode yang dipilih dan membedakan Menunggu Verifikasi, Terverifikasi, serta Bermasalah. Isi/jumlah catatan sesuai data uji. Periode tidak valid ditolak; periode tanpa data menampilkan keterangan kosong. Target usulan: rekap siap dilihat dan dicetak dalam ≤5 menit sejak periode dipilih; jumlah data uji dicatat. | Belum terdokumentasi; target waktu perlu disepakati. |

## 3. Rencana Verifikasi Kriteria

| Kebutuhan | Skenario yang perlu diuji | Bukti hasil uji yang perlu disimpan |
|---|---|---|
| US-01 | Akun benar/salah, kamera tersedia/tidak diizinkan, upaya unggah foto lama melalui antarmuka. | Hasil tiap skenario dan keterkaitan identitas dengan akun. |
| US-02 | Koordinat di dalam, tepat pada batas, dan di luar radius; GPS tidak tersedia; pengguna membatalkan. | Radius dan koordinat uji, hasil yang diharapkan, serta hasil aktual. Uji GPS nyata dilakukan terpisah untuk menilai penyimpangan lokasi. |
| US-03 | Data lengkap, waktu server, penyimpanan berhasil/gagal. | Kelengkapan catatan, status, dan pesan yang tampil. |
| US-04 | PJ memverifikasi, menandai masalah, mencatat klarifikasi; pegawai mencoba mengubah status verifikasi. | Catatan pemeriksaan, alasan, riwayat perubahan, dan hasil pembatasan akses. |
| US-05 | Rekap harian/bulanan, periode kosong/tidak valid, dan data dengan beragam status. | Perbandingan rekap dengan data uji, volume data, dan durasi sampai siap dicetak. |

Jika prototipe awal berupa CLI, kamera/GPS dapat disimulasikan untuk menguji logika. Simulasi tidak membuktikan pengambilan foto atau pembacaan lokasi nyata sudah berfungsi. Tandai kriteria integrasi yang belum diuji.

## 4. Validasi dengan Mitra

**Feedback PJ/pemilik usaha:** belum ada umpan balik per kriteria yang terdokumentasi.\
**Tanggal dan pihak yang memvalidasi:** belum tercatat.\
**Keputusan per US-01–US-05:** menunggu pembahasan; catat diterima, direvisi, atau ditolak beserta alasan.

Hal yang perlu dikonfirmasi:

- Alur presensi lama, contoh masalah, dan baseline rekap kehadiran melalui WS03.
- Radius yang sesuai berdasarkan uji GPS di lokasi kafe dan prosedur saat perangkat gagal.
- Kewenangan pemeriksaan, klarifikasi, serta informasi wajib pada rekap.
- Kelayakan target rekap ≤5 menit dengan volume data harian/bulanan yang mewakili kebutuhan mitra.

## 5. Refleksi Penyusunan Draf

**Kebutuhan mana yang paling sulit dibuat terukur?**\
Validasi lokasi perlu membedakan ketepatan aturan perhitungan radius dengan penyimpangan pembacaan GPS nyata. Target waktu rekap juga membutuhkan volume data uji yang jelas dan baseline proses lama agar perbandingan bermakna.

**Apa yang berubah setelah validasi dengan pemilik?**\
Belum dapat disimpulkan karena validasi per kriteria belum terdokumentasi. Isi bagian ini setelah pembahasan dengan mitra; jangan menyatakan usulan sebagai hasil persetujuan.

## 6. Checklist

- [x] Lima kebutuhan awal ditulis sebagai user story.
- [x] Setiap kebutuhan memiliki draf kriteria penerimaan yang dapat diuji.
- [ ] Bukti wawancara dan baseline presensi dilengkapi pada WS03.
- [ ] Radius, target waktu, dan kriteria disepakati dengan mitra.
- [ ] Validasi dan perubahan kebutuhan terdokumentasi.
- [ ] Kebutuhan yang disepakati dimasukkan ke D2 dan dijadikan acuan metrik WS06.
