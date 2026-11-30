# PENGEMBANGAN GAME PETUALANGAN 2D BERBASIS DATA UNTUK PEMBELAJARAN KOSAKATA BAHASA DAWAN DENGAN VALIDASI PENUTUR ASLI

[[NAMA PENULIS 1]]\*1, [[NAMA PENULIS 2]]2, [[NAMA PENULIS 3]]3, [[NAMA PENULIS 4]]4, [[NAMA PENULIS 5]]5

1,2,3,4,5[[Nama Program Studi, Fakultas, Universitas]], [[Kota]], Indonesia
Email: 1[[email1]], 2[[email2]], 3[[email3]], 4[[email4]], 5[[email5]]
\*Penulis Korespondensi

(Naskah masuk: —, diterima untuk diterbitkan: —)

> **Catatan kerja (hapus sebelum submit).**
> Penanda `[ISI DATA: …]` diisi setelah rekap lembar siswa.
> Penanda `[SITASI: …]` diisi setelah referensi diverifikasi (jangan dikarang).
> Angka pada Subbab 3.1–3.2 dan 3.4 sudah sesuai kondisi aplikasi di repositori.
> Template acuan: JTIIK, Harvard style, 12 halaman.

## Abstrak

Bahasa Dawan merupakan bahasa daerah yang dituturkan masyarakat Timor Tengah Utara dan menghadapi penurunan jumlah penutur muda. Media pembelajaran yang tersedia umumnya berupa daftar kosakata dan buku teks, sehingga kurang melibatkan siswa secara aktif. Penelitian ini mengembangkan game petualangan dua dimensi berbasis data untuk pembelajaran kosakata bahasa Dawan serta mengevaluasi kelayakannya secara terbatas. Pengembangan mengikuti tahapan Multimedia Development Life Cycle (MDLC) yang terdiri atas konsep, perancangan, pengumpulan bahan, pembuatan, pengujian, dan distribusi. Produk memuat satu peta kampung, tiga lokasi belajar (Dapur, Rumah, dan Kebun), 32 objek kosakata, dan 124 soal, serta berjalan luring tanpa akun pada perangkat Android. Validasi materi dilakukan oleh penutur asli dan menghasilkan 31 objek berstatus valid serta 1 objek berstatus draf. Validasi media oleh satu ahli menghasilkan nilai Aiken V rata-rata `[ISI DATA: …]` dengan kategori `[ISI DATA: …]`. Pengujian fungsional menjalankan 264 assertion dengan 0 kegagalan dan tidak menemukan fatal exception pada perangkat uji. Uji coba terbatas kepada 10 siswa kelas VIII A menunjukkan rata-rata skor kosakata meningkat dari `[ISI DATA: …]` menjadi `[ISI DATA: …]` dari skala 3 dengan N-gain `[ISI DATA: …]` (kategori `[ISI DATA: …]`), serta skor pengalaman pengguna `[ISI DATA: …]` dari 100. Temuan ini menunjukkan bahwa game yang dirancang dengan data terpisah, validasi penutur asli, dan dukungan luring berpotensi menjadi media pendukung pembelajaran bahasa Dawan, dengan catatan ukuran sampel yang terbatas.

**Kata kunci:** bahasa Dawan, game edukasi, MDLC, validasi penutur asli, pembelajaran bahasa daerah

## DEVELOPMENT OF A DATA-DRIVEN 2D ADVENTURE GAME FOR DAWAN VOCABULARY LEARNING WITH NATIVE-SPEAKER VALIDATION

## Abstract

Dawan is a regional language spoken in North Central Timor that faces a declining number of young speakers. Most available learning media are vocabulary lists and textbooks, which offer limited active involvement. This study develops a data-driven two-dimensional adventure game for Dawan vocabulary learning and evaluates its feasibility on a limited scale. The development follows the Multimedia Development Life Cycle (MDLC), covering concept, design, material collection, assembly, testing, and distribution. The product contains one village map, three learning locations (kitchen, house, and garden), 32 vocabulary objects, and 124 questions, and runs offline without an account on Android devices. Material validation by a native speaker resulted in 31 valid objects and one draft object. Media validation by one expert produced an average Aiken V of `[ISI DATA: …]`, categorized as `[ISI DATA: …]`. Functional testing executed 264 assertions with zero failures and found no fatal exceptions on the test device. A limited trial with 10 eighth-grade students showed that the average vocabulary score increased from `[ISI DATA: …]` to `[ISI DATA: …]` on a 3-point scale, with an N-gain of `[ISI DATA: …]` (`[ISI DATA: …]` category), and a user experience score of `[ISI DATA: …]` out of 100. These findings suggest that a game with separated content data, native-speaker validation, and offline support can serve as a supplementary medium for Dawan language learning, while acknowledging the limited sample size.

**Keywords:** Dawan language, educational game, MDLC, native-speaker validation, regional language learning

## 1. PENDAHULUAN

Bahasa daerah di Indonesia menghadapi tekanan yang semakin nyata seiring pergeseran penggunaan bahasa di ranah keluarga dan sekolah. `[SITASI: data jumlah bahasa daerah / bahasa terancam di Indonesia]` menunjukkan bahwa sebagian bahasa daerah memiliki jumlah penutur muda yang terus menurun. Bahasa Dawan atau Uab Meto, yang dituturkan masyarakat Timor Tengah Utara (TTU), Nusa Tenggara Timur, termasuk bahasa yang perlu mendapat perhatian karena pewarisannya bergantung pada penggunaan sehari-hari di komunitas `[SITASI: kajian bahasa Dawan/TTU]`.

Sekolah telah menyediakan ruang bagi bahasa daerah melalui muatan lokal, tetapi pelaksanaannya menghadapi keterbatasan bahan ajar, waktu, dan media `[SITASI: pembelajaran muatan lokal bahasa daerah]`. Pembelajaran kosakata umumnya disampaikan melalui daftar kata dan hafalan, sehingga siswa mengenal bentuk kata tanpa pengalaman menggunakan dalam konteks. Padahal, kosakata lebih mudah melekat ketika dipelajari melalui aktivitas yang melibatkan penglihatan, pendengaran, dan tindakan `[SITASI: teori pemerolehan kosakata/multimedia learning]`.

Game edukasi menawarkan kemungkinan tersebut. Melalui mekanisme tantangan, umpan balik langsung, dan penghargaan, game dapat mempertahankan keterlibatan pemain dalam waktu yang lebih lama dibandingkan media statis `[SITASI: serious game/gamifikasi]`. Berbagai studi melaporkan dampak positif game terhadap motivasi dan hasil belajar kosakata `[SITASI: meta-analisis game pembelajaran bahasa]`. Namun, sebagian besar produk yang dikembangkan untuk bahasa daerah di Indonesia masih berfokus pada satu jenis permainan sederhana, seperti kuis atau tebak kata `[SITASI: penelitian game bahasa daerah di Indonesia]`.

Kesenjangan yang ingin dijawab penelitian ini terletak pada empat hal. Pertama, konten bahasa daerah sering dimasukkan langsung ke dalam kode atau disusun tanpa mekanisme validasi, sehingga sulit diperiksa penutur asli dan sulit diperbarui `[SITASI: pentingnya validasi konten bahasa daerah]`. Kedua, banyak aplikasi pembelajaran bergantung pada koneksi internet dan akun pengguna, sementara tidak semua sekolah memiliki jaringan yang memadai `[SITASI: kesenjangan akses digital sekolah]`. Ketiga, perangkat yang tersedia di sekolah sering berspesifikasi rendah dan masih menggunakan arsitektur 32-bit, sehingga aplikasi perlu dirancang agar tetap berjalan pada perangkat tersebut `[SITASI: karakteristik perangkat Android Indonesia]`. Keempat, evaluasi pengembangan sering berhenti pada uji fungsional, tanpa melibatkan pengguna akhir dan ahli media.

Penelitian ini mengajukan game petualangan dua dimensi yang menempatkan kosakata sebagai data terpisah dari logika permainan, memisahkan status validasi setiap objek, menyediakan audio pelafalan, dan berjalan luring pada perangkat Android. Kontribusi yang ditawarkan bersifat teknologis dan metodologis: (1) rancangan arsitektur data-driven untuk konten bahasa daerah yang dapat divalidasi bertahap; (2) mekanisme pelabelan status validasi yang tampil kepada pengguna; (3) implementasi luring yang mendukung perangkat 64-bit dan 32-bit; serta (4) evaluasi berlapis yang menggabungkan validasi penutur asli, validasi ahli media, pengujian fungsional, dan uji coba terbatas kepada siswa.

Tujuan penelitian ini adalah mengembangkan game petualangan dua dimensi untuk pembelajaran kosakata bahasa Dawan dan mengevaluasi kelayakannya melalui validasi ahli, pengujian fungsional, serta uji coba terbatas di kelas VIII A. Evaluasi diarahkan pada kelayakan media dan perubahan awal pemahaman kosakata, bukan pada pembuktian efektivitas melalui eksperimen terkontrol.

## 2. METODE PENELITIAN

### 2.1 Desain Penelitian

Penelitian ini menggunakan pendekatan penelitian dan pengembangan (research and development) dengan model Multimedia Development Life Cycle (MDLC) yang terdiri atas enam tahap: concept, design, material collecting, assembly, testing, dan distribution `[SITASI: MDLC Luther–Sutopo]`. Model ini dipilih karena tahapannya sesuai untuk produk multimedia yang menggabungkan aset visual, audio, dan interaksi, serta menempatkan pengujian sebagai tahap tersendiri sebelum distribusi. Alur penelitian disajikan pada Gambar 1.

`[GAMBAR 1: diagram alur MDLC — concept → design → material collecting → assembly → testing → distribution]`

### 2.2 Responden dan Lokasi

Uji coba dilaksanakan di kelas VIII A sebuah SMP di Kabupaten Timor Tengah Utara. Populasi kelas berjumlah 29 siswa, sedangkan responden yang dianalisis berjumlah 10 siswa karena hanya lembar pre-test dan post-test mereka yang terisi lengkap dan dapat dipasangkan berdasarkan kode siswa. Pemilihan responden bersifat purposif berdasarkan kelengkapan data, bukan acak, sehingga hasil tidak digeneralisasi ke seluruh populasi kelas.

Validasi materi dilakukan oleh satu penutur asli bahasa Dawan yang memahami variasi TTU. Validasi media dilakukan oleh satu dosen bidang teknologi informasi menggunakan instrumen 20 butir.

### 2.3 Instrumen Penelitian

Instrumen yang digunakan diringkas pada Tabel 1.

**Tabel 1. Instrumen penelitian dan teknik analisis**

| Instrumen | Sasaran | Bentuk | Analisis |
|---|---|---|---|
| Lembar validasi materi | Penutur asli | Daftar 32 objek dan status validasi | Deskriptif (valid/draf) |
| Lembar validasi media | Dosen ahli | 20 butir, skala Likert 1–5, 5 aspek | Aiken V dan rata-rata skor |
| Uji fungsional (black-box) | Sistem | 264 assertion otomatis | Persentase lulus |
| Tes kosakata | Siswa | 3 butir pilihan ganda | Skor 0–3, N-gain, Wilcoxon |
| Kuesioner pengalaman | Siswa | 10 butir pilihan + nilai 1–10 | Distribusi dan persentase |

Tes kosakata menggunakan tiga butir yang mewakili kosakata yang dipelajari di dalam game, yaitu jagung (Pena), sumur (Oe mata), dan tikar (Na'he). Setiap butir diberi skor 1 bila benar dan 0 bila salah atau memilih "belum tahu". Kuesioner pengalaman menggunakan skala empat pilihan (A–D) dengan lima butir bernada positif yang dianalisis sebagai skor 1–4, ditambah satu butir nilai keseluruhan 1–10.

### 2.4 Prosedur Pengumpulan Data

Prosedur pengumpulan data mengikuti urutan berikut: (1) pengembangan produk dan validasi materi oleh penutur asli; (2) validasi media oleh ahli; (3) pengujian fungsional otomatis dan pengujian pada perangkat Android; (4) pemberian pre-test sebelum siswa melihat aplikasi; (5) sesi bermain dan demonstrasi; (6) pemberian post-test dan kuesioner setelah siswa mencoba aplikasi. Kode siswa digunakan untuk memasangkan jawaban pre-test dan post-test.

### 2.5 Analisis Data

Validasi media dianalisis dengan koefisien Aiken V:

```
V = Σs / [n(c − 1)],  s = r − 1
```

dengan `r` skor validator, `n` jumlah validator, dan `c` nilai skala tertinggi (5). Nilai V dikategorikan tinggi (≥ 0,80), sedang (0,60–0,79), dan rendah (< 0,60) `[SITASI: Aiken 1985]`.

Perubahan hasil belajar dianalisis melalui N-gain Hake:

```
N-gain = (skor post − skor pre) / (skor maksimal − skor pre)
```

dengan kategori tinggi (≥ 0,70), sedang (0,30–0,69), dan rendah (< 0,30) `[SITASI: Hake 1998]`. Karena jumlah responden kecil (n = 10) dan sebaran data tidak diasumsikan normal, perbedaan pre-test dan post-test diuji dengan Wilcoxon signed-rank pada taraf 0,05, dilengkapi effect size r = |Z|/√n. Perubahan tiap butir diuji dengan McNemar exact. Data kuesioner disajikan dalam bentuk frekuensi dan persentase.

## 3. HASIL DAN PEMBAHASAN

### 3.1 Produk yang Dikembangkan

Produk berupa game petualangan dua dimensi yang menempatkan pemain sebagai seorang anak yang menjelajahi kampung dan mempelajari nama benda dalam bahasa Indonesia dan bahasa Dawan. Spesifikasi produk disajikan pada Tabel 2.

**Tabel 2. Spesifikasi produk**

| Aspek | Keterangan |
|---|---|
| Platform | Android, minSdk 26 (Android 8.0) |
| Teknologi | Unity 6 (6000.6.0f1), IL2CPP |
| Arsitektur | arm64-v8a dan armeabi-v7a (APK universal) |
| Ukuran pemasangan | ± 97 MB |
| Mode | Luring, tanpa akun dan tanpa login |
| Lokasi | 1 peta kampung, 3 lokasi belajar (Dapur, Rumah, Kebun) |
| Konten | 32 objek kosakata, 124 soal, 12 topik kurikulum |
| Penyimpanan | `save.json` versi 5, salinan cadangan, migrasi versi |
| Perangkat uji | OPPO A3s (Android 8.1, arm64) |

Arsitektur aplikasi memisahkan data konten dari logika permainan. Setiap objek belajar disimpan sebagai aset data yang memuat nama Indonesia, nama Dawan, cara baca, penjelasan, gambar, audio, dan daftar soal. Pemisahan ini memungkinkan penambahan atau pembaruan kosakata tanpa mengubah kode tampilan, sekaligus memungkinkan setiap objek memiliki status validasi tersendiri (Gambar 2).

`[GAMBAR 2: arsitektur runtime — bootstrap, layanan save/pengaturan/progres, pemuat kurikulum, router scene, UI]`

Peta kampung menjadi pusat navigasi menuju tiga lokasi. Dapur dan Kebun terbuka sejak awal, sedangkan Rumah terbuka setelah pemain lulus kuis Dapur. Alur ini dirancang agar pemain mengenal kosakata dasar terlebih dahulu sebelum menerapkannya pada konteks yang lebih luas (Gambar 3).

`[GAMBAR 3: peta kampung dan alur scene]`

### 3.2 Validasi Materi

Validasi materi dilakukan oleh penutur asli bahasa Dawan pada 19 November 2026. Dari 32 objek, 31 objek dinyatakan valid dan satu objek berstatus draf karena bentuk dan katanya sama dengan objek lain (Tabel 3). Objek draf tetap dapat dilihat, tetapi audio dan soal kata barunya dinonaktifkan sampai divalidasi ulang.

**Tabel 3. Hasil validasi materi**

| Status | Jumlah | Perlakuan dalam aplikasi |
|---|---:|---|
| Valid | 31 | Audio dan soal kata aktif, badge TERVALIDASI |
| Draf | 1 | Audio dan soal kata nonaktif, badge DRAF |
| **Total** | **32** | — |

### 3.3 Validasi Media

Hasil validasi media oleh satu dosen ahli disajikan pada Tabel 4. `[ISI DATA: rata-rata skor dan Aiken V per aspek dari Validasi_Media.csv]`

**Tabel 4. Hasil validasi media per aspek**

| Aspek | Rata-rata skor (1–5) | Aiken V | Kategori |
|---|---:|---:|---|
| A. Tampilan dan desain visual | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |
| B. Navigasi dan kemudahan penggunaan | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |
| C. Kinerja dan stabilitas | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |
| D. Audio dan pelafalan | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |
| E. Konten dan aksesibilitas | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |
| **Keseluruhan** | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |

`[ISI DATA: kutipan saran validator dan tindak lanjut perbaikan]`

### 3.4 Pengujian Fungsional

Pengujian fungsional dijalankan melalui assertion otomatis pada tahap pengembangan dan dilanjutkan dengan pengujian pada perangkat Android. Hasilnya disajikan pada Tabel 5.

**Tabel 5. Hasil pengujian fungsional**

| Komponen uji | Jumlah / hasil |
|---|---|
| Assertion otomatis | 264 assertion, 0 gagal |
| Pemasangan APK | Berhasil |
| Peluncuran aplikasi | Berhasil |
| Perpindahan scene | 1 peta + 3 lokasi berfungsi |
| Penyimpanan progres | Bertahan setelah aplikasi ditutup dan dibuka kembali |
| Mode luring | Berfungsi tanpa koneksi |
| Fatal exception | 0 |

### 3.5 Hasil Belajar Kosakata

Skor pre-test dan post-test 10 responden disajikan pada Tabel 6 dan Gambar 4. `[ISI DATA: skor per siswa dari Hasil_Analisis.md]`

**Tabel 6. Statistik deskriptif skor kosakata**

| Data | n | Rata-rata | SD | Min | Maks |
|---|---:|---:|---:|---:|---:|
| Pre-test (0–3) | 10 | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |
| Post-test (0–3) | 10 | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` | `[ISI DATA]` |

`[GAMBAR 4: grafik rata-rata pre-test dan post-test atau sebaran N-gain]`

`[ISI DATA: hasil Wilcoxon — W, p, effect size r; sebaran kategori N-gain; hasil McNemar per butir]`

### 3.6 Pengalaman Pengguna

`[ISI DATA: distribusi jawaban 10 butir, skor pengalaman 0–100, rata-rata nilai 1–10, kutipan saran siswa]`

**Tabel 7. Ringkasan kuesioner pengalaman**

| Aspek | Butir | Hasil |
|---|---|---|
| Tampilan | A1 | `[ISI DATA]` |
| Pemahaman tujuan | A2 | `[ISI DATA]` |
| Kemudahan tombol/menu | A3 | `[ISI DATA]` |
| Kontrol | A4 | `[ISI DATA]` |
| Kepuasan keseluruhan | A7 | `[ISI DATA]` |
| Persepsi belajar kosakata | A8 | `[ISI DATA]` |
| Keinginan bermain lagi | A9 | `[ISI DATA]` |
| Rekomendasi | A10 | `[ISI DATA]` |
| Nilai keseluruhan (1–10) | C11 | `[ISI DATA]` |

### 3.7 Pembahasan

`[ISI DATA: setelah angka tersedia]`

Pembahasan akan menghubungkan tiga temuan. Pertama, pemisahan data konten dari logika permainan memungkinkan validasi per objek dan pembaruan kosakata tanpa membangun ulang aplikasi, sejalan dengan prinsip arsitektur data-driven pada pengembangan media pembelajaran `[SITASI: data-driven learning content]`. Kedua, dukungan luring dan kompatibilitas 32-bit memperluas jangkauan aplikasi pada perangkat yang tersedia di sekolah `[SITASI: offline mobile learning]`. Ketiga, peningkatan skor kosakata perlu dibaca sebagai indikasi awal karena jumlah responden dan butir tes terbatas `[SITASI: keterbatasan uji coba skala kecil]`.

Perbandingan dengan penelitian game bahasa daerah lain `[SITASI: …]` akan digunakan untuk menunjukkan posisi kontribusi, khususnya pada aspek validasi penutur asli dan transparansi status validasi konten.

## 4. PENUTUP

Penelitian ini menghasilkan game petualangan dua dimensi untuk pembelajaran kosakata bahasa Dawan yang dibangun melalui tahapan MDLC, memisahkan data konten dari logika permainan, dan berjalan luring pada perangkat Android. Validasi penutur asli menetapkan 31 dari 32 objek sebagai valid, sedangkan pengujian fungsional menjalankan 264 assertion tanpa kegagalan dan tidak menemukan fatal exception pada perangkat uji. Uji coba terbatas kepada 10 siswa kelas VIII A menunjukkan `[ISI DATA: arah perubahan skor]` dengan N-gain `[ISI DATA]`, serta skor pengalaman pengguna `[ISI DATA]`.

Kontribusi penelitian ini terletak pada rancangan arsitektur konten yang dapat divalidasi bertahap, mekanisme pelabelan status validasi yang tampil kepada pengguna, serta implementasi luring yang mendukung perangkat 64-bit dan 32-bit. Kontribusi tersebut relevan bagi pengembang media bahasa daerah yang perlu menjaga akurasi konten sekaligus keterjangkauan perangkat.

Penelitian ini memiliki beberapa keterbatasan. Responden berjumlah 10 siswa dari 29 siswa kelas VIII A dan dipilih berdasarkan kelengkapan data, sehingga hasil tidak dapat digeneralisasi. Tes kosakata hanya terdiri atas tiga butir dan belum mencakup seluruh materi. Penelitian juga tidak menggunakan kelompok kontrol, sehingga tidak dapat menyimpulkan efektivitas dibandingkan metode lain. Validasi media dilakukan oleh satu validator, sehingga belum mencerminkan kesepakatan antar-penilai.

Penelitian selanjutnya disarankan memperluas jumlah responden dan sekolah, menambah butir tes kosakata yang setara, melibatkan lebih dari satu validator media, serta menguji perangkat 32-bit secara langsung. Pengembangan lanjutan juga dapat menambahkan topik kurikulum yang belum tersedia setelah divalidasi penutur.

## 5. DAFTAR PUSTAKA

> **Catatan kerja (hapus sebelum submit).** Daftar pustaka belum diisi karena setiap entri harus
> diverifikasi (penulis, tahun, judul, DOI). Tidak ada entri yang dikarang. Isi 25–30 referensi
> dengan sebaran: 80% jurnal, terbit ≤ 10 tahun, minimal 5 referensi internasional.
> Gaya: Harvard, nama penulis KAPITAL, sertakan DOI dan tanggal akses untuk sumber daring.

Slot referensi yang harus diisi:

1. `[SITASI: jumlah/status bahasa daerah di Indonesia]`
2. `[SITASI: kajian bahasa Dawan dan variasi TTU]`
3. `[SITASI: pembelajaran muatan lokal bahasa daerah]`
4. `[SITASI: teori pemerolehan kosakata / multimedia learning]`
5. `[SITASI: serious game dan gamifikasi]`
6. `[SITASI: meta-analisis game pembelajaran bahasa]`
7. `[SITASI: penelitian game bahasa daerah di Indonesia]`
8. `[SITASI: validasi konten bahasa daerah oleh penutur asli]`
9. `[SITASI: kesenjangan akses digital sekolah]`
10. `[SITASI: karakteristik perangkat Android di Indonesia]`
11. `[SITASI: MDLC Luther–Sutopo]`
12. `[SITASI: Aiken 1985 — koefisien validitas isi]`
13. `[SITASI: Hake 1998 — N-gain]`
14. `[SITASI: Wilcoxon signed-rank / statistik nonparametrik]`
15. `[SITASI: data-driven learning content]`
16. `[SITASI: offline mobile learning]`
17. `[SITASI: keterbatasan uji coba skala kecil]`
18. `[SITASI: penelitian game bahasa daerah lain untuk pembahasan]`
