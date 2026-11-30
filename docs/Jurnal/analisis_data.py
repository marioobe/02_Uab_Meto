"""Analisis data uji coba Uab Meto untuk artikel JTIIK.

Cara pakai (dari folder proyek):
    python docs/Jurnal/analisis_data.py
    python docs/Jurnal/analisis_data.py --rekap lain.csv --output hasil.md

Masukan:
    Rekap_Data_SMP.csv   satu baris per siswa (lihat Panduan_Rekap_Data.md)
    Validasi_Media.csv   skor 1-5 dari validator media

Keluaran:
    Hasil_Analisis.md    tabel siap salin ke artikel + ringkasan angka
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import pandas as pd
from scipy import stats

BASE = Path(__file__).resolve().parent

KEY_B = {"1": "C", "2": "A", "3": "B"}  # pre_b1/post_b1 -> C, dst.
OPTIONS = ["A", "B", "C", "D"]
LIKERT_A = {"A": 4, "B": 3, "C": 2, "D": 1}


def num(value: float, digits: int = 2) -> str:
    """Angka dengan koma desimal (gaya Indonesia)."""
    text = f"{value:.{digits}f}"
    return text.replace(".", ",")


def pct(part: int, total: int) -> str:
    if total == 0:
        return "0,00"
    return num(part / total * 100, 2)


def letter(value) -> str | None:
    if value is None:
        return None
    text = str(value).strip().upper()
    return text if text in OPTIONS else None


def n_gain(pre: float, post: float) -> float | None:
    if pre >= 3:
        return None
    return (post - pre) / (3 - pre)


def n_gain_category(value: float | None) -> str:
    if value is None or pd.isna(value):
        return "sudah maksimal"
    if value >= 0.70:
        return "tinggi"
    if value >= 0.30:
        return "sedang"
    return "rendah"


def describe(series: pd.Series) -> dict:
    clean = series.dropna()
    if clean.empty:
        return {"n": 0}
    return {
        "n": int(clean.count()),
        "mean": float(clean.mean()),
        "sd": float(clean.std(ddof=1)) if len(clean) > 1 else 0.0,
        "min": float(clean.min()),
        "max": float(clean.max()),
        "median": float(clean.median()),
    }


def wilcoxon_block(pre: pd.Series, post: pd.Series) -> list[str]:
    pairs = pd.DataFrame({"pre": pre, "post": post}).dropna()
    n = len(pairs)
    if n < 5:
        return ["Uji Wilcoxon tidak dijalankan: pasangan data kurang dari 5."]

    diff = pairs["post"] - pairs["pre"]
    lines: list[str] = []
    if diff.nunique() <= 1 and diff.iloc[0] == 0:
        return ["Seluruh responden tidak mengalami perubahan skor; uji tidak bermakna."]

    method = "exact" if n <= 25 else "auto"
    try:
        result = stats.wilcoxon(pairs["pre"], pairs["post"], method=method,
                                alternative="two-sided")
        w, p_value = float(result.statistic), float(result.pvalue)
    except ValueError as exc:
        return [f"Uji Wilcoxon gagal dijalankan: {exc}"]

    mean_w = n * (n + 1) / 4
    sd_w = math.sqrt(n * (n + 1) * (2 * n + 1) / 24)
    z_value = (w - mean_w) / sd_w if sd_w else 0.0
    effect = abs(z_value) / math.sqrt(n)
    changed = int((diff != 0).sum())
    zeros = n - changed

    lines += [
        f"- Jumlah pasangan: **{n}**",
        f"- Pasangan berubah: **{changed}**; tidak berubah: **{zeros}**",
        f"- Statistik W: **{num(w, 1)}**",
        f"- Nilai p (dua sisi, metode {method}): **{num(p_value, 4)}**",
    ]
    if changed >= 5:
        lines.append(f"- Effect size r = |Z|/√n: **{num(effect, 3)}** "
                     f"(Z ≈ {num(z_value, 3)})")
    else:
        lines.append("- Effect size tidak diinterpretasikan karena pasangan yang "
                     "berubah kurang dari 5.")
    lines.append(
        f"- Kesimpulan: {'terdapat perbedaan signifikan' if p_value < 0.05 else 'tidak terdapat perbedaan signifikan'} "
        "pada taraf 0,05."
    )
    return lines


def mcnemar_row(pre_ok: pd.Series, post_ok: pd.Series) -> str:
    pairs = pd.DataFrame({"pre": pre_ok, "post": post_ok}).dropna()
    b = int(((pairs["pre"] == 1) & (pairs["post"] == 0)).sum())
    c = int(((pairs["pre"] == 0) & (pairs["post"] == 1)).sum())
    discordant = b + c
    if discordant == 0:
        return "tidak ada perubahan"
    p_value = stats.binomtest(c, discordant, 0.5).pvalue
    return f"b={b}, c={c}, p={num(p_value, 4)}"


def distribution(series: pd.Series) -> list[str]:
    clean = series.dropna()
    total = len(clean)
    lines = ["| Pilihan | Jumlah | Persentase |", "|---|---:|---:|"]
    for option in OPTIONS:
        count = int((clean == option).sum())
        lines.append(f"| {option} | {count} | {pct(count, total)}% |")
    lines.append(f"| **Total** | **{total}** | **100%** |")
    return lines


def validation_block(path: Path) -> list[str]:
    if not path.exists():
        return ["Berkas validasi tidak ditemukan."]

    data = pd.read_csv(path, dtype=str, keep_default_na=False)
    raters = [c for c in ("validator1", "validator2") if c in data.columns]
    if not raters:
        return ["Kolom validator tidak ditemukan."]

    lines: list[str] = []
    rows: list[tuple[str, str, float, float, int]] = []
    for _, row in data.iterrows():
        scores = []
        for rater in raters:
            raw = str(row.get(rater, "")).strip()
            if raw.isdigit() and 1 <= int(raw) <= 5:
                scores.append(int(raw))
        if not scores:
            continue
        n = len(scores)
        mean_score = sum(scores) / n
        v = sum(s - 1 for s in scores) / (n * (5 - 1))
        rows.append((str(row.get("butir", "")), str(row.get("aspek", "")),
                     mean_score, v, n))

    if not rows:
        return ["Belum ada skor validator yang terisi."]

    lines += [
        "| Butir | Aspek | Rata-rata skor | Aiken V | Jumlah penilai |",
        "|---|---|---:|---:|---:|",
    ]
    for butir, aspek, mean_score, v, n in rows:
        lines.append(f"| {butir} | {aspek} | {num(mean_score, 2)} | "
                     f"{num(v, 3)} | {n} |")

    aspect_values: dict[str, list[float]] = {}
    for _, aspect, _, v, _ in rows:
        aspect_values.setdefault(aspect, []).append(v)
    lines += ["", "**Ringkasan per aspek**", "",
              "| Aspek | Rata-rata Aiken V | Kategori |",
              "|---|---:|---|"]
    for aspect, values in aspect_values.items():
        mean_v = sum(values) / len(values)
        category = "tinggi" if mean_v >= 0.80 else "sedang" if mean_v >= 0.60 else "rendah"
        lines.append(f"| {aspect} | {num(mean_v, 3)} | {category} |")

    all_v = [v for _, _, _, v, _ in rows]
    overall = sum(all_v) / len(all_v)
    raters_used = max(n for _, _, _, _, n in rows)
    lines += [
        "",
        f"- Rata-rata Aiken V keseluruhan: **{num(overall, 3)}**",
        f"- Jumlah validator terisi: **{raters_used}**",
    ]
    if raters_used < 2:
        lines.append(
            "- Catatan: hanya satu validator, sehingga nilai V hanya merupakan "
            "transformasi skor dan belum mencerminkan kesepakatan antar-penilai."
        )
    return lines


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rekap", default=str(BASE / "Rekap_Data_SMP.csv"))
    parser.add_argument("--validasi", default=str(BASE / "Validasi_Media.csv"))
    parser.add_argument("--output", default=str(BASE / "Hasil_Analisis.md"))
    args = parser.parse_args()

    data = pd.read_csv(args.rekap, dtype=str, keep_default_na=False)
    data = data[data["kode"].astype(str).str.strip() != ""]
    data["kelas"] = data.get("kelas", "").astype(str).str.strip()

    if data.empty or data.filter(like="pre_b").apply(
            lambda col: col.astype(str).str.strip().ne("").any()).sum() == 0:
        print("Belum ada data terisi di", args.rekap)
        return 0

    for i in range(1, 11):
        data[f"pre_a{i}"] = data[f"pre_a{i}"].map(letter)
        data[f"post_a{i}"] = data[f"post_a{i}"].map(letter)

    for i in range(1, 4):
        # Bagian B: jawaban kosong dihitung 0 (tidak menjawab = tidak tahu).
        data[f"pre_b{i}_ok"] = data[f"pre_b{i}"].map(
            lambda v: int(letter(v) == KEY_B[str(i)]))
        data[f"post_b{i}_ok"] = data[f"post_b{i}"].map(
            lambda v: int(letter(v) == KEY_B[str(i)]))

    data["pre_total"] = data[[f"pre_b{i}_ok" for i in range(1, 4)]].sum(
        axis=1, min_count=3)
    data["post_total"] = data[[f"post_b{i}_ok" for i in range(1, 4)]].sum(
        axis=1, min_count=3)

    pre_filled = data[[f"pre_b{i}" for i in range(1, 4)]].apply(
        lambda col: col.astype(str).str.strip().ne("")).any(axis=1)
    post_filled = data[[f"post_b{i}" for i in range(1, 4)]].apply(
        lambda col: col.astype(str).str.strip().ne("")).any(axis=1)

    learning = data[pre_filled & post_filled].copy().reset_index(drop=True)
    post_data = data[post_filled].copy().reset_index(drop=True)
    if learning.empty:
        print("Tidak ada pasangan pre-post yang lengkap.")
        return 0

    learning["gain"] = learning["post_total"] - learning["pre_total"]
    learning["n_gain"] = [n_gain(p, q) for p, q in
                          zip(learning["pre_total"], learning["post_total"])]
    learning["kategori"] = [n_gain_category(v) for v in learning["n_gain"]]

    out: list[str] = ["# Hasil Analisis Data Uji Coba", ""]
    out += [f"Sumber data: `{Path(args.rekap).name}`", ""]

    out += ["## 1. Responden", "",
            f"- Pasangan pre–post dianalisis: **{len(learning)}**",
            f"- Lembar post-test untuk penerimaan pengguna: **{len(post_data)}**",
            f"- Kelas: {', '.join(sorted(set(k for k in learning['kelas'] if k))) or '—'}",
            f"- Populasi kelas: **29 siswa**",
            f"- Tingkat pengembalian pasangan: **{pct(len(learning), 29)}%**", ""]

    out += ["## 2. Hasil belajar kosakata", "",
            "### 2.1 Skor per siswa", "",
            "| Kode | Pre (0-3) | Post (0-3) | Gain | N-gain | Kategori |",
            "|---|---:|---:|---:|---:|---|"]
    for _, row in learning.iterrows():
        ng = "—" if pd.isna(row["n_gain"]) else num(row["n_gain"], 2)
        out.append(f"| {row['kode']} | {int(row['pre_total'])} | {int(row['post_total'])} | "
                   f"{int(row['gain'])} | {ng} | {row['kategori']} |")

    pre_desc = describe(learning["pre_total"])
    post_desc = describe(learning["post_total"])

    def desc_row(label: str, d: dict) -> str:
        if d["n"] == 0:
            return f"| {label} | 0 | — | — | — | — |"
        return (f"| {label} | {d['n']} | {num(d['mean'], 2)} | {num(d['sd'], 2)} | "
                f"{num(d['min'], 0)} | {num(d['max'], 0)} |")

    out += ["", "### 2.2 Statistik deskriptif", "",
            "| Data | n | Rata-rata | SD | Min | Maks |",
            "|---|---:|---:|---:|---:|---:|",
            desc_row("Pre-test", pre_desc),
            desc_row("Post-test", post_desc),
            ""]

    valid_gain = learning["n_gain"].dropna()
    ceiling = int((learning["pre_total"] == 3).sum())
    if not valid_gain.empty:
        out.append(f"- Rata-rata N-gain (hanya {len(valid_gain)} siswa yang memiliki "
                   f"ruang peningkatan): **{num(valid_gain.mean(), 3)}** "
                   f"({n_gain_category(valid_gain.mean())})")
    if ceiling:
        out.append(f"- Siswa yang sudah maksimal pada pre-test (N-gain tidak "
                   f"terdefinisi): **{ceiling}**")
    counts = learning["kategori"].value_counts()
    out.append("- Sebaran kategori N-gain: " + ", ".join(
        f"{k} = {int(v)} siswa" for k, v in counts.items()))
    out.append(f"- Jumlah siswa naik: **{int((learning['gain'] > 0).sum())}**, "
               f"tetap: **{int((learning['gain'] == 0).sum())}**, "
               f"turun: **{int((learning['gain'] < 0).sum())}**")
    if (learning["pre_total"] == 3).any():
        out.append("- Catatan: sebagian siswa sudah memperoleh skor maksimal pada "
                   "pre-test, sehingga N-gain tidak terdefinisi.")
    out.append("")

    out += ["### 2.3 Uji Wilcoxon signed-rank", ""]
    out += wilcoxon_block(learning["pre_total"], learning["post_total"])
    out += ["", "### 2.4 Perubahan per butir (McNemar)", "",
            "| Butir | Soal | Hasil uji |", "|---|---|---|"]
    questions = {
        "1": "Bahasa Dawan untuk jagung (kunci C)",
        "2": "Bahasa Dawan untuk sumur (kunci A)",
        "3": "Bahasa Dawan untuk tikar (kunci B)",
    }
    for i in range(1, 4):
        out.append(f"| B{i} | {questions[str(i)]} | "
                   f"{mcnemar_row(learning[f'pre_b{i}_ok'], learning[f'post_b{i}_ok'])} |")

    out += ["", "### 2.5 Persentase jawaban benar per butir", "",
            "| Butir | Pre (%) | Post (%) |", "|---|---:|---:|"]
    for i in range(1, 4):
        pre_ok = int(learning[f"pre_b{i}_ok"].sum())
        post_ok = int(learning[f"post_b{i}_ok"].sum())
        out.append(f"| B{i} | {pct(pre_ok, len(learning))} | {pct(post_ok, len(learning))} |")

    # Bagian A
    out += ["", "## 3. Kuesioner pengalaman (post-test)", ""]
    out += ["### 3.1 Distribusi jawaban", ""]
    for i in range(1, 11):
        out.append(f"**A{i}**")
        out.append("")
        out += distribution(post_data[f"post_a{i}"])
        out.append("")

    experience_cols = ["post_a1", "post_a2", "post_a3", "post_a4", "post_a7"]
    exp = post_data[experience_cols].map(
        lambda v: LIKERT_A.get(v) if isinstance(v, str) else None)
    exp_mean = exp.mean(axis=1, skipna=True)
    overall_exp = exp_mean.dropna()
    out += ["### 3.2 Skor pengalaman", ""]
    if overall_exp.empty:
        out.append("Belum ada jawaban Bagian A yang lengkap.")
    else:
        mean_score = float(overall_exp.mean())
        scale_100 = (mean_score - 1) / 3 * 100
        out += [f"- Rata-rata skor (skala 1–4): **{num(mean_score, 2)}**",
                f"- Skor pengalaman (0–100): **{num(scale_100, 1)}**",
                f"- Jumlah responden: **{len(overall_exp)}**"]

    ratings = pd.to_numeric(post_data.get("nilai_1_10", pd.Series(dtype=str)),
                            errors="coerce").dropna()
    if not ratings.empty:
        out += ["", "### 3.3 Nilai keseluruhan (1–10)", "",
                f"- Rata-rata: **{num(ratings.mean(), 2)}**",
                f"- Median: **{num(ratings.median(), 1)}**",
                f"- Rentang: **{num(ratings.min(), 0)}–{num(ratings.max(), 0)}**"]

    out += ["", "## 4. Validasi ahli media", ""]
    out += validation_block(Path(args.validasi))

    out += ["", "## 5. Catatan otomatis", "",
            "- Angka dihasilkan oleh `analisis_data.py`; periksa kembali sebelum masuk artikel.",
            "- N-gain memakai rumus Hake: (post − pre) / (3 − pre).",
            "- Wilcoxon memakai metode exact untuk n ≤ 25.",
            "- Effect size r dihitung dari pendekatan normal Z; nilai dapat sedikit "
            "berbeda bila banyak ties.",
            "- Uji McNemar memakai binomial exact pada pasangan yang berubah."]

    output = Path(args.output)
    output.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("OK", output)
    print(f"Pasangan: {len(learning)} | usability: {len(post_data)} | "
          f"pre {num(pre_desc['mean'], 2)} -> post {num(post_desc['mean'], 2)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
