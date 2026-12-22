# WS05 — User Story & Acceptance Criteria

| Informasi | Keterangan |
|---|---|
| Tim / kelas | Petarung Handal / B |
| Mitra | Kafe Basabasi cabang Kragilan |
| Solusi | Presensi Basa Basi — Prototipe CLI |
| Learning Moment | Define (Minggu 3–4) |
| Phase Lead | Diza Gadiza El-Said |
| Related Deliverable | D2 — System & Solution Design |
| Related Module | M03, M04 |
| Tanggal penyusunan awal | 25 November 2026 |
| Tanggal revisi | 9 Desember 2026 |
| Status | Tiga user story menjadi acuan cakupan CLI berdasarkan pembahasan proyek. Validasi per kriteria dengan PJ/mitra belum terdokumentasi. |

## 1. Dasar Kebutuhan

Capaian semester ini difokuskan pada prototipe presensi berbasis terminal (CLI): pegawai mencatat presensi menggunakan ID, PJ memeriksa dan mengonfirmasi catatan, kemudian PJ melihat rekap harian atau bulanan. Data disimpan dalam file CSV lokal agar tetap tersedia setelah program ditutup.

WS01–WS04 yang sudah dikumpulkan tetap menjadi riwayat pengenalan mitra dan pemilihan masalah. Penyederhanaan ini membatasi implementasi pada pencatatan dan pengolahan data presensi satu cabang. Kamera, GPS, waktu server, YOLO, web/aplikasi mobile, penilaian kinerja, penggajian, serta biometrik tidak termasuk fitur semester ini.

ID terdaftar hanya menghubungkan catatan dengan pegawai; belum membuktikan identitas orang yang memasukkannya atau kehadiran fisiknya. Pemeriksaan dilakukan manual oleh PJ berdasarkan kondisi yang diperiksa di luar program. Menu PJ dalam demonstrasi belum merupakan autentikasi atau pembatasan akses produksi.

## 2. User Story dan Kriteria Penerimaan

### US-01 — Melakukan Presensi

> Sebagai pegawai, saya ingin melakukan presensi melalui terminal menggunakan ID pegawai agar kehadiran saya tercatat beserta tanggal dan waktunya.

Kriteria penerimaan:

- Program meminta ID pegawai dan memeriksanya terhadap daftar pegawai yang telah disiapkan.
- ID terdaftar menampilkan nama pegawai untuk dikonfirmasi. ID kosong atau tidak terdaftar ditolak dengan pesan yang jelas.
- Setelah dikonfirmasi, program mencatat tanggal dan waktu otomatis dari komputer yang menjalankan program.
- Catatan memiliki ID catatan unik, ID pegawai, nama, tanggal, waktu, status awal **Belum Diperiksa**, dan kolom catatan pemeriksaan yang awalnya kosong.
- Data disimpan dalam CSV. Pesan berhasil hanya ditampilkan setelah penyimpanan berhasil; kegagalan penyimpanan menampilkan pesan gagal.
- Catatan yang berhasil disimpan dapat dibaca kembali setelah program ditutup dan dibuka ulang. Penambahan catatan tidak menghapus data sebelumnya.
- Pengguna dapat membatalkan sebelum penyimpanan dan kembali ke menu utama tanpa membuat catatan baru.

### US-02 — Memeriksa Data Presensi

> Sebagai PJ cabang, saya ingin melihat dan mengonfirmasi data presensi pegawai agar pencatatan kehadiran sesuai dengan kondisi yang saya periksa.

Kriteria penerimaan:

- Program menampilkan daftar presensi beserta ID catatan, identitas pegawai, tanggal, waktu, dan status pemeriksaan.
- PJ memilih catatan berdasarkan ID catatan. ID yang tidak ditemukan menampilkan pesan kesalahan tanpa mengubah data.
- PJ dapat menetapkan status **Dikonfirmasi PJ** atau **Perlu Klarifikasi** sesuai hasil pemeriksaan manual.
- Status **Perlu Klarifikasi** wajib disertai alasan yang tidak kosong. Setelah klarifikasi, PJ dapat memperbarui status dan catatan hasil pemeriksaan.
- Pilihan status selain yang disediakan ditolak. Hanya catatan terpilih yang diperbarui.
- Perubahan status dan catatan disimpan ke CSV serta tetap tersedia setelah program dibuka kembali. Jika penyimpanan gagal, program tidak menyatakan perubahan berhasil.

Status Perlu Klarifikasi tidak otomatis berarti pegawai tidak hadir atau mendapat sanksi. Prototipe menyimpan status dan catatan pemeriksaan terbaru; riwayat audit lengkap belum menjadi kebutuhan versi ini.

### US-03 — Melihat Rekap Presensi

> Sebagai PJ cabang, saya ingin melihat rekap presensi harian atau bulanan agar dapat mengetahui catatan kehadiran setiap pegawai pada periode tertentu.

Kriteria penerimaan:

- Program menyediakan pilihan rekap harian dengan format **YYYY-MM-DD** dan bulanan dengan format **YYYY-MM**.
- Tanggal atau bulan harus valid secara kalender. Input salah, seperti tanggal 2026-02-30 atau bulan 13, ditolak dan dapat diperbaiki.
- Rekap ditampilkan di terminal dan hanya memuat catatan sesuai periode yang dipilih.
- Rekap menampilkan rincian presensi serta jumlah catatan per pegawai, dipisahkan menjadi **Belum Diperiksa**, **Dikonfirmasi PJ**, dan **Perlu Klarifikasi**.
- Jumlah setiap status dan total catatan sesuai dengan data sumber. Total catatan tidak otomatis dianggap sebagai jumlah kehadiran yang telah dikonfirmasi.
- Jika tidak ada data pada periode tersebut, program menampilkan pesan **Tidak ada data presensi**.
- Melihat rekap tidak mengubah data presensi yang tersimpan.

Ekspor atau pencetakan laporan tidak menjadi kriteria wajib pada tiga user story ini. Tanpa data jadwal kerja, program belum menghitung alpa, keterlambatan, pemenuhan shift, atau kinerja secara otomatis.

## 3. Rencana Pengujian Kriteria Penerimaan

Pengujian direncanakan untuk memastikan tiga kebutuhan utama dapat dijalankan: pegawai melakukan presensi, PJ memeriksa data presensi, dan PJ melihat rekap pada periode tertentu. Tim menggunakan data pegawai fiktif dan membandingkan hasil program dengan hasil yang diharapkan berdasarkan kriteria pada bagian 2.

| User Story | Skenario Pengujian | Hasil yang Diharapkan |
|---|---|---|
| **US-01 — Melakukan Presensi** | Memasukkan ID terdaftar, ID tidak terdaftar, dan ID kosong; mengonfirmasi atau membatalkan pencatatan; mencoba penyimpanan berhasil dan gagal; membuka kembali program. | ID terdaftar menampilkan nama yang sesuai. Setelah dikonfirmasi, catatan tersimpan dengan ID catatan unik, identitas pegawai, tanggal dan waktu komputer, status Belum Diperiksa, serta catatan pemeriksaan kosong. Input tidak valid atau pembatalan tidak menambah data. Pesan berhasil hanya muncul setelah penyimpanan berhasil. Seluruh catatan lama tetap tersedia saat program dibuka kembali. |
| **US-02 — Memeriksa Data Presensi** | Memilih ID catatan yang tersedia dan tidak tersedia; menetapkan status Dikonfirmasi PJ atau Perlu Klarifikasi; memasukkan status tidak valid atau alasan kosong; memperbarui hasil setelah klarifikasi; mencoba penyimpanan gagal dan membuka kembali program. | Daftar menampilkan identitas, tanggal, waktu, dan status presensi. Hanya catatan terpilih yang diperbarui. ID tidak ditemukan dan status tidak valid ditolak. Status Perlu Klarifikasi wajib disertai alasan. Perubahan yang berhasil disimpan tetap terbaca setelah program dibuka kembali; kegagalan tidak ditampilkan sebagai keberhasilan. |
| **US-03 — Melihat Rekap Presensi** | Memilih rekap harian dan bulanan; memasukkan periode valid, periode tidak valid, dan periode tanpa data; menggunakan catatan dari beberapa pegawai, periode, dan status. | Rekap hanya menampilkan rincian dalam periode yang dipilih. Jumlah catatan per pegawai dan per status sesuai data sumber. Input periode tidak valid ditolak; periode tanpa data menampilkan Tidak ada data presensi. Proses melihat rekap tidak mengubah data sumber. |

**Contoh data pembanding untuk US-03:** tim menyiapkan tiga catatan presensi fiktif milik P001 pada tiga tanggal berbeda dalam bulan yang sama. Masing-masing catatan memiliki status Belum Diperiksa, Dikonfirmasi PJ, dan Perlu Klarifikasi. Rekap bulanan harus menampilkan total tiga catatan, dengan jumlah satu untuk setiap status. Tambahkan catatan dari bulan lain untuk memastikan catatan di luar periode tidak ikut dihitung.

Setiap pengujian dicatat menggunakan kolom: **ID pengujian, user story terkait, input/kondisi awal, hasil yang diharapkan, hasil aktual, dan status lulus/belum lulus**. Bagian ini masih berupa rencana; hasil aktual diisi setelah prototipe diuji.

Sebagai pendukung ketiga kebutuhan, program perlu menangani pilihan menu yang salah dengan pesan yang jelas. File presensi yang belum tersedia dapat dibuat pada penyimpanan pertama. Jika file rusak atau tidak dapat dibaca, program menampilkan kendala dan tidak menimpanya sebagai data kosong.

## 4. Validasi Kebutuhan dengan Mitra

Validasi dilakukan untuk memastikan cara pencatatan, pemeriksaan, dan penyajian rekap sesuai kebutuhan presensi Kafe Basabasi cabang Kragilan. Tim menjelaskan tiga user story kepada PJ cabang, memperlihatkan contoh alur CLI, lalu mencatat masukan dan keputusan untuk setiap kebutuhan.

| User Story | Hal yang Perlu Dikonfirmasi kepada PJ Cabang | Status Validasi |
|---|---|---|
| **US-01 — Melakukan Presensi** | Kesesuaian daftar ID dan nama pegawai; siapa yang mengoperasikan terminal; apakah pencatatan cukup untuk kedatangan atau memerlukan aturan shift/presensi pulang; serta aturan jika pegawai melakukan presensi berulang. | Belum terdokumentasi. |
| **US-02 — Memeriksa Data Presensi** | Dasar yang digunakan PJ untuk mengonfirmasi kehadiran, penggunaan status Belum Diperiksa/Dikonfirmasi PJ/Perlu Klarifikasi, dan cara mencatat hasil klarifikasi. | Belum terdokumentasi. |
| **US-03 — Melihat Rekap Presensi** | Kebutuhan rekap harian dan bulanan, rincian yang perlu ditampilkan, serta kesesuaian pengelompokan jumlah catatan menurut pegawai dan status. | Belum terdokumentasi. |

**Umpan balik PJ cabang:** belum tercatat untuk tiga user story versi CLI.

**Tanggal dan nama pihak yang memvalidasi:** belum tercatat.

**Pencatatan keputusan:** setelah pembahasan, tim mencatat setiap kebutuhan sebagai diterima, perlu revisi, atau ditolak, beserta alasan dan perubahan yang disepakati. Kesesuaian cakupan CLI dengan capaian semester juga dibahas bersama dosen pendamping.

Tiga user story pada WS05 menjadi acuan penyesuaian metrik WS06, desain WS07, D2, dan BPMN. Aturan presensi berulang, shift, atau presensi pulang belum ditetapkan sebelum kebutuhannya dikonfirmasi.

## 5. Refleksi Penyusunan Kebutuhan

**Kebutuhan mana yang paling sulit dibuat terukur?**

Kebutuhan melihat rekap presensi (US-03) membutuhkan pemeriksaan paling rinci karena program harus memilih periode yang tepat dan menghitung catatan setiap pegawai menurut statusnya. Tim perlu membandingkan hasil rekap dengan perhitungan manual dari data uji agar dapat memastikan tidak ada catatan yang terlewat atau ikut dihitung dari periode lain.

**Bagaimana hubungan ketiga user story dalam memenuhi kebutuhan presensi?**

US-01 menghasilkan catatan presensi yang memuat identitas pegawai, tanggal, dan waktu. US-02 membantu PJ memeriksa catatan tersebut serta menyimpan status dan keterangan pemeriksaannya. US-03 menggunakan data yang sama untuk menampilkan rekap harian atau bulanan. Dengan demikian, alur kebutuhan tersusun dari pencatatan, pemeriksaan, hingga penyajian rekap presensi.

**Apa yang berubah setelah penyederhanaan cakupan?**

Kebutuhan semester ini dibatasi pada tiga proses presensi melalui terminal. Program menggunakan ID pegawai, waktu komputer, dan penyimpanan CSV lokal. Pemeriksaan kehadiran tetap dilakukan oleh PJ secara manual. Fokus ini membuat kebutuhan lebih sesuai dengan pembelajaran dasar pemrograman dan tidak memasukkan penilaian kinerja karyawan.

**Apa yang berubah setelah validasi dengan mitra?**

Perubahan berdasarkan validasi mitra belum dapat dijelaskan karena masukan untuk tiga user story versi CLI belum terdokumentasi. Setelah validasi dilakukan, tim akan mencatat kebutuhan yang dipertahankan atau diperbaiki beserta alasan dari PJ cabang.

## 6. Checklist Penyelesaian WS05

- [x] Tiga user story mencakup melakukan presensi, memeriksa data presensi, dan melihat rekap presensi.
- [x] Peran pegawai dan PJ cabang serta manfaat setiap kebutuhan dijelaskan.
- [x] Kriteria penerimaan sesuai dengan cakupan prototipe CLI.
- [x] Skenario pengujian dan hasil yang diharapkan disusun untuk US-01, US-02, dan US-03.
- [x] Hal yang perlu dikonfirmasi kepada PJ cabang diidentifikasi.
- [ ] Kebutuhan dan aturan operasional presensi divalidasi bersama PJ cabang.
- [ ] Umpan balik, tanggal validasi, dan keputusan setiap user story dicatat.
- [ ] Cakupan prototipe CLI dikonfirmasi kepada dosen pendamping.
- [ ] Kebutuhan terbaru dijadikan acuan penyesuaian WS06, WS07, D2, dan BPMN.

Checklist ini menilai penyusunan dan validasi kebutuhan WS05. Pelaksanaan serta hasil pengujian prototipe dicatat pada tahap pembangunan dan pengujian berikutnya.
