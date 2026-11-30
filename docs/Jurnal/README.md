# Jurnal JTIIK — Uab Meto

Folder kerja naskah ilmiah untuk jurnal **Jurnal Teknologi Informasi dan Ilmu Komputer
(JTIIK)**, mengikuti template `ID+11.346.pdf` (Vol. 13 No. 5, 2026).

## Status

| Tahap | Status |
|---|---|
| Kerangka artikel | selesai (isi bagian hasil menunggu data) |
| Template rekap data | selesai, 10 baris responden |
| Lembar validasi ahli media | selesai (Word, 20 butir) |
| Skrip analisis | selesai, sudah diuji dengan data sintetis |
| Rekap 20 lembar siswa | **menunggu** |
| Penilaian Pak Risald | **menunggu** |
| Data penulis (5 nama, afiliasi, email) | **menunggu** |
| Daftar pustaka 25–30 entri | **belum** (perlu verifikasi DOI) |
| Abstrak Inggris | draft ada, menunggu pemeriksaan tim |

## Keputusan penelitian

| Hal | Nilai |
|---|---|
| Desain | Research and Development, MDLC 6 tahap + uji coba terbatas |
| Lokasi | SMP di Kabupaten TTU, kelas VIII A |
| Populasi kelas | 29 siswa |
| Responden | 10 siswa (lembar pre dan post lengkap), berpasangan |
| Tingkat pengembalian | 34,5% |
| Uji statistik | Wilcoxon signed-rank (n = 10), McNemar per butir |
| Validator media | Risald, S.Kom., M.T. (dosen) |
| Validator materi | Penutur asli bahasa Dawan TTU |
| Target jurnal | JTIIK (Sinta 2) |

## Berkas

| Berkas | Fungsi |
|---|---|
| `Artikel_UabMeto_JTIIK.md` | Naskah lengkap; cari `[ISI DATA]` dan `[SITASI]` |
| `Rekap_Data_SMP.csv` | Isian jawaban 10 siswa |
| `Panduan_Rekap_Data.md` | Aturan pengisian dan kunci jawaban |
| `Validasi_Media.csv` | Skor 20 butir dari validator |
| `Lembar_Validasi_Ahli_Media.docx` | Lembar cetak untuk Pak Risald |
| `analisis_data.py` | Hitung N-gain, Wilcoxon, McNemar, persentase, Aiken V |
| `Hasil_Analisis.md` | Terbentuk otomatis setelah data diisi |

## Alur kerja

1. **Rekap lembar siswa** ke `Rekap_Data_SMP.csv` (lihat panduan).
2. **Kirim** `Lembar_Validasi_Ahli_Media.docx` + APK ke Pak Risald; isi hasilnya
   ke `Validasi_Media.csv`.
3. Jalankan:

   ```powershell
   python docs\Jurnal\analisis_data.py
   ```

4. Salin angka dari `Hasil_Analisis.md` ke penanda `[ISI DATA]` di artikel.
5. Isi identitas penulis dan abstrak Inggris final.
6. Lengkapi 25–30 referensi nyata sesuai slot di bagian 5.
7. Ekspor ke `.docx` mengikuti template JTIIK, lalu periksa kemiripan.

## Catatan penting

- **Jangan mengarang data.** Semua angka hasil berasal dari lembar siswa dan
  penilaian validator.
- Jumlah responden kecil (10) dan tes kosakata hanya 3 butir. Klaim dalam artikel
  dibatasi pada "peningkatan awal" dan "uji coba terbatas".
- Tes kosakata hanya mengukur tiga kata; jangan menulis "menguasai seluruh
  kosakata".
- Validasi media baru satu penilai. Bila memungkinkan, tambah validator kedua
  agar Aiken V lebih kuat; jika tidak, sebutkan sebagai batasan.

## Berkas acuan

- Template: `docs/Jurnal/ID+11.346.pdf`
- Data produk: `docs/UAB_METO_IMPLEMENTATION_REPORT.md`,
  `docs/Stage5E_KarakterBaru.md`, `docs/Deployment_SMP_2026-11-24.md`
- Validasi bahasa: `docs/DAWAN_VALIDATION_SHEET.md`
- Instrumen siswa: `docs/instrumen_smp_putri/`
