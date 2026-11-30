# Rencana Prototipe "Cek Ucapan" (Mode AI Offline)

Status: rencana disetujui, belum diimplementasikan.
Tanggal: 30 November 2026.
Sasaran: pelafalan siswa, prototipe demo, sepenuhnya offline.

## 1. Keputusan

| Hal | Nilai |
|---|---|
| Sasaran | Pelafalan siswa di panel Latihan Bicara |
| Koneksi | 100% offline, tanpa upload, tanpa akun |
| Metode | MFCC + DTW, nearest-neighbor dari 3 referensi penutur |
| Kata demo | Pena (jagung), Oe mata (sumur), Na'he (tikar) |
| Label UI | "Cek Ucapan (Prototipe)" |
| Data terlindungi | Tidak menyentuh 32 aset Learning, 124 soal, save, GUID |
| Model | Tidak ada model biner; hanya fitur referensi ±100–300 KB |

Istilah jujur: pencocokan kemiripan suara, bukan pemahaman bahasa Dawan.
Tidak menampilkan skor persentase.

## 2. Yang dibuat dan tidak dibuat

Akan dibuat:

- Membandingkan rekaman siswa dengan rekaman penutur memakai MFCC + DTW.
- Umpan balik tiga tingkat: Mirip / Hampir / Belum mirip.
- Petunjuk teknis: terlalu pelan, terlalu pendek, terlalu keras, berisik.
- Deteksi kata terdekat dari tiga kata demo.
- Sepenuhnya offline.

Tidak dibuat:

- Model bahasa Dawan atau speech-to-text.
- Skor "akurasi 87%" atau angka presisi palsu.
- Klaim AI memahami tata bahasa Dawan.
- Cloud API, server, atau unggahan suara siswa.

## 3. Alur runtime

```
Rekam (maks 10 detik)
  -> potong keheningan (VAD berbasis energi)
  -> resample ke 16 kHz mono
  -> pre-emphasis, frame 25 ms / hop 10 ms, Hamming
  -> FFT 512, mel filterbank 26, log, DCT -> 13 MFCC
  -> delta (13) -> 26 dimensi
  -> normalisasi rata-rata dan simpangan baku (CMVN)
  -> DTW berband terhadap 3 referensi
  -> cek kualitas: pelan / keras / pendek / berisik
  -> keputusan: Mirip / Hampir / Belum mirip + saran
```

Karena ada tiga referensi, sistem dapat mengatakan:
"Kedengarannya seperti 'Oe mata', bukan 'Pena'. Coba lagi."

## 4. File yang akan disentuh (saat pindah ke Build)

| File | Status | Isi |
|---|---|---|
| `Assets/Scripts/Speech/SpeechFeatureExtractor.cs` | baru | VAD, resample, MFCC, delta, CMVN |
| `Assets/Scripts/Speech/SpeechScorer.cs` | baru | DTW + aturan kualitas + keputusan |
| `Assets/Scripts/Speech/SpeechReferenceLibrary.cs` | baru | Muat fitur referensi |
| `Assets/Scripts/UI/SpeechPracticePanel.cs` | ubah | Tombol "Cek Ucapan" + label hasil |
| `Tools/BuildSpeechReferences.py` | baru | Buat fitur dari 3 `.ogg` (librosa + ffmpeg) |
| `Assets/Resources/Speech/reference_features.json` | baru | ±100–300 KB |
| `docs/Speech_Prototype.md` | baru | Desain, batasan, log uji, kalibrasi |

Tidak menyentuh `Assets/Data/Learning`, save fixture, scene lama, atau `ProjectSettings`.

## 5. Umpan balik ke siswa

| Kondisi | Pesan |
|---|---|
| Kata terdekat = target, jarak rendah | "Mirip! Ucapanmu mendekati penutur." |
| Kata terdekat = target, jarak sedang | "Hampir. Coba ucapkan lebih jelas." |
| Kata terdekat = kata lain | "Kedengarannya seperti 'X'. Coba lagi 'Y'." |
| Terlalu pelan | "Suaramu terlalu pelan. Dekatkan ke mikrofon." |
| Terlalu pendek | "Ucapannya terlalu pendek. Ucapkan kata lengkap." |
| Berisik | "Ada suara latar. Cari tempat lebih tenang." |
| Terlalu keras / clipping | "Suaramu terlalu keras. Jauhkan sedikit dari mikrofon." |

## 6. Pengujian

1. Editor: 5 rekaman benar + 5 rekaman salah per kata (30 rekaman).
2. Kalibrasi ambang "mirip" dan "hampir" dari data itu, bukan perasaan.
3. Perangkat: ulangi 10 rekaman, catat keputusan dan waktu proses.
4. Regresi: 264 assertion, hash 33 aset data, 124 soal, save tetap sama.
5. Pastikan `speech_tmp.wav` tetap dihapus dan tidak ada unggahan.

## 7. Kriteria selesai

- [ ] Tombol muncul hanya setelah ada rekaman.
- [ ] Tiga kata memberi hasil masuk akal di Editor.
- [ ] Proses < 1 detik di perangkat.
- [ ] Tidak ada crash, tidak ada upload, berkas sementara dihapus.
- [ ] Hash 33 aset data dan 124 soal tidak berubah.
- [ ] Dokumen batasan jelas: kemiripan suara, bukan penilaian bahasa.

## 8. Kendala dan risiko

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Satu referensi per kata | Bias penutur, pitch, mikrofon | Tiga kata demo; ambang longgar; label prototipe |
| Mikrofon OPPO A3s tidak terdeteksi | Tidak bisa uji rekam di perangkat itu | Uji di HP lain yang mikrofonnya berfungsi |
| 19 dari 32 `caraBaca` kosong | Tidak ada petunjuk fonetik | Tidak dipakai untuk DTW; tampilkan hanya bila ada |
| DTW bisa menerima kata mirip | False accept | Nearest-neighbor 3 kata + margin; evaluasi 30 rekaman |
| 32-bit | DTW C# aman, tetapi APK saat ini arm64 | Build universal bila HP uji 32-bit |

## 9. Dampak ke naskah JTIIK

Prototipe ini terpisah dari naskah yang sedang disusun. Hasilnya masuk bagian
"pengembangan selanjutnya", bukan klaim hasil penelitian. Artikel kedua dapat
membahas penilaian pelafalan bahasa Dawan bila sudah ada data evaluasi.

## 10. Urutan kerja

| Hari | Pekerjaan |
|---|---|
| 1 | Skrip referensi + ekstraksi fitur + uji Editor |
| 2 | DTW + keputusan + kalibrasi awal |
| 3 | Integrasi UI + build + uji perangkat |
| 4 | Dokumentasi, log uji, rapikan |

## 11. Yang masih dibutuhkan

- Merek/tipe HP lain yang mikrofonnya berfungsi (untuk menentukan arm64 atau universal).
- Konfirmasi bahwa prototipe terpisah dari naskah JTIIK.
