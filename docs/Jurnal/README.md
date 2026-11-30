# Jurnal JTIIK — Uab Meto

Folder kerja naskah ilmiah untuk **Jurnal Teknologi Informasi dan Ilmu Komputer
(JTIIK)**, mengikuti template `ID+11.346.pdf` (Vol. 13 No. 5, 2026).

## Status

| Tahap | Status |
|---|---|
| Kerangka artikel | selesai; bagian hasil sudah diisi data nyata |
| Rekap lembar siswa | selesai: 9 pasangan + 1 lembar post-only |
| Analisis statistik | selesai: Wilcoxon p = 0,25 (tidak signifikan) |
| Naskah DOCX | selesai: 6 halaman, dua kolom, 7 tabel, 5 gambar |
| Validasi media (Pak Risald) | **menunggu skor** |
| Data penulis (5 nama, afiliasi, email) | **menunggu** |
| Daftar pustaka 25–30 entri | **belum** (18 slot, perlu verifikasi DOI) |
| Konfirmasi 2 pasangan nama panggilan | **menunggu** |

## Keputusan penelitian

| Hal | Nilai |
|---|---|
| Desain | Research and Development, MDLC 6 tahap + uji coba terbatas |
| Lokasi | SMP di Kabupaten TTU, kelas VIII A |
| Populasi kelas | 29 siswa |
| Pasangan pre–post (hasil belajar) | **9** |
| Lembar post (penerimaan pengguna) | **10** |
| Tingkat pengembalian pasangan | 31,0% |
| Uji statistik | Wilcoxon signed-rank (n = 9), McNemar per butir |
| Hasil | pre 2,67 → post 3,00; **p = 0,25**; 6 dari 9 sudah maksimal |
| Kesimpulan hasil belajar | **tidak signifikan; efek langit-langit** |
| Penerimaan pengguna | 88,7/100; nilai 9,2/10 |
| Validator media | Risald, S.Kom., M.T. (dosen) |
| Validator materi | Penutur asli bahasa Dawan TTU |
| Target jurnal | JTIIK (Sinta 2) |

## Berkas

| Berkas | Fungsi |
|---|---|
| `Artikel_UabMeto_JTIIK.md` | Naskah sumber; cari `[ISI DATA]` dan `[SITASI]` |
| `Artikel_UabMeto_JTIIK.docx` | Naskah siap diedit, dua kolom, tabel + gambar |
| `Rekap_Data_SMP.csv` | 10 baris: S01–S09 pasangan, S10 post-only |
| `Catatan_Pencocokan_Data.md` | Dasar pencocokan nama dan pembersihan data |
| `Panduan_Rekap_Data.md` | Aturan pengisian dan kunci jawaban |
| `Validasi_Media.csv` | Skor 20 butir dari validator |
| `Lembar_Validasi_Ahli_Media.docx` | Lembar cetak untuk Pak Risald |
| `analisis_data.py` | N-gain, Wilcoxon, McNemar, distribusi, Aiken V |
| `Hasil_Analisis.md` | Keluaran otomatis analisis |
| `buat_gambar.py` | Gambar MDLC, arsitektur, grafik pre/post |
| `buat_gambar_kolom.py` | Versi gambar untuk kolom DOCX |
| `buat_docx.py` | Pembangun DOCX dari Markdown |
| `figures/` | Gambar PNG untuk naskah |

## Alur kerja

1. Isi skor `Validasi_Media.csv` setelah Pak Risald menilai.
2. Jalankan:

   ```powershell
   python docs\Jurnal\analisis_data.py
   python docs\Jurnal\buat_gambar.py
   python docs\Jurnal\buat_gambar_kolom.py
   python docs\Jurnal\buat_docx.py
   ```

3. Isi identitas penulis dan abstrak Inggris final.
4. Lengkapi 25–30 referensi nyata sesuai slot di bagian 5.
5. Ekspor ulang DOCX, lalu periksa kemiripan dan format.

## Catatan penting

- **Jangan mengklaim peningkatan signifikan.** Data menunjukkan p = 0,25 dan
  efek langit-langit: 6 dari 9 siswa sudah 3/3 pada pre-test.
- Jumlah pasangan kecil (9) dan tes hanya 3 butir. Klaim dibatasi pada
  "studi kelayakan" dan "uji coba terbatas".
- Dua pasangan dicocokkan berdasarkan nama panggilan:
  Pricilla Amoura → Amora Neno; Pricylla → Prisco Bone. Jika salah, n = 7 dan
  p tetap 0,25.
- Jawaban B2 kosong dihitung 0 (tidak menjawab = tidak tahu).
- Validasi media baru satu penilai; sebutkan sebagai batasan.
- **Jangan mengarang referensi atau data.** Setiap entri pustaka harus
  diverifikasi (penulis, tahun, DOI).

## Yang masih kurang

1. Skor 20 butir dari Pak Risald → `Validasi_Media.csv`.
2. Nama, afiliasi, dan email 5 penulis + penulis korespondensi.
3. 25–30 referensi nyata dengan DOI.
4. Konfirmasi dua pasangan nama panggilan.
5. Perluasan naskah dari 6 halaman ke 8–12 halaman setelah referensi masuk.

## Berkas acuan

- Template: `docs/Jurnal/ID+11.346.pdf`
- Data produk: `docs/UAB_METO_IMPLEMENTATION_REPORT.md`,
  `docs/Stage5E_KarakterBaru.md`, `docs/Deployment_SMP_2026-11-24.md`
- Validasi bahasa: `docs/DAWAN_VALIDATION_SHEET.md`
- Instrumen siswa: `docs/instrumen_smp_putri/`
- Rencana prototipe ucapan: `docs/Speech_Prototype_Plan.md`
