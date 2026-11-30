# Panduan Rekap Data Uji Coba

Berkas: `Rekap_Data_SMP.csv`

## 1. Siapa yang diisi

Data berisi **9 pasangan** pre–post (S01–S09) dan **1 lembar post-only** (S10) untuk analisis penerimaan pengguna. Populasi kelas 29 siswa; tiga lembar pre-test tanpa pasangan dan satu lembar post-test tanpa pasangan pre-test tidak dimasukkan ke analisis hasil belajar. Rincian pencocokan ada di `Catatan_Pencocokan_Data.md`.

## 2. Aturan pengisian

| Kolom | Isi | Contoh |
|---|---|---|
| `kode` | Kode siswa, harus sama pada pre dan post | `S01` |
| `kelas` | Kelas | `VIII A` |
| `pre_a1` … `pre_a10` | Jawaban Bagian A pre-test | `A` |
| `pre_b1` … `pre_b3` | Jawaban Bagian B pre-test | `C` |
| `post_a1` … `post_a10` | Jawaban Bagian A post-test | `B` |
| `post_b1` … `post_b3` | Jawaban Bagian B post-test | `A` |
| `nilai_1_10` | Nilai keseluruhan post-test (soal 11) | `9` |
| `saran` | Kutipan saran (boleh kosong) | `Tambah bahasa lain` |

Ketentuan:

1. Bagian A dan B diisi **huruf kapital** `A`, `B`, `C`, atau `D` saja.
2. Jawaban Bagian A yang kosong dibiarkan kosong.
3. Jawaban Bagian B yang kosong dihitung **0** saat analisis (tidak menjawab = tidak tahu).
4. Bagian C (nilai & saran) tidak wajib lengkap.
5. Jangan mengubah urutan kolom.
6. S10 hanya berisi jawaban post-test; kolom pre dibiarkan kosong.

## 3. Kunci Bagian B

| Butir | Pertanyaan | Kunci |
|---|---|---|
| B1 | Bahasa Dawan untuk "jagung" | **C. Pena** |
| B2 | Bahasa Dawan untuk "sumur" | **A. Oe mata** |
| B3 | Bahasa Dawan untuk "tikar" | **B. Na'he** |

Skor tiap butir: benar = 1, salah atau "Belum tahu" = 0. Skor maksimal 3.

## 4. Cara menghitung manual (cadangan)

```
pre_total  = pre_b1 + pre_b2 + pre_b3      (0–3)
post_total = post_b1 + post_b2 + post_b3   (0–3)
gain       = post_total − pre_total
N-gain     = (post_total − pre_total) / (3 − pre_total)
```

Kategori N-gain: ≥ 0,70 tinggi; 0,30–0,69 sedang; < 0,30 rendah.
Jika `pre_total = 3`, N-gain tidak terdefinisi (tulis "sudah maksimal").

## 5. Menjalankan analisis otomatis

Dari folder proyek:

```powershell
python docs\Jurnal\analisis_data.py
```

Hasil ditulis ke `docs/Jurnal/Hasil_Analisis.md` dan siap disalin ke artikel.

Jika berkas berada di tempat lain:

```powershell
python docs\Jurnal\analisis_data.py --rekap data.csv --output hasil.md
```

## 6. Mengisi validasi media

Buka `Validasi_Media.csv`, isi kolom `validator1` (dan `validator2` bila ada) dengan angka **1–5**.

- Skor 1 = sangat tidak setuju
- Skor 2 = tidak setuju
- Skor 3 = cukup
- Skor 4 = setuju
- Skor 5 = sangat setuju

Jangan mengubah kolom `butir`, `aspek`, dan `pernyataan`.

## 7. Pemeriksaan sebelum analisis

- [ ] Jumlah baris terisi = 10 (S01–S09 pasangan, S10 post-only)
- [ ] Semua `kode` unik
- [ ] S01–S09 punya pre dan post; S10 hanya post
- [ ] Hanya berisi huruf A–D (selain sel kosong)
- [ ] `nilai_1_10` berisi angka 1–10
- [ ] Kolom validasi terisi angka 1–5
