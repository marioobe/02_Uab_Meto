"""Membuat gambar untuk naskah JTIIK: alur MDLC, arsitektur, dan grafik pre/post."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(__file__).resolve().parent
OUT = BASE / "figures"
OUT.mkdir(exist_ok=True)

INK = "#2b2118"
ACCENT = "#7a5b3a"
LIGHT = "#efe7d7"
MID = "#cbb89a"
GREEN = "#4f7a52"
GRAY = "#8a8378"


def box(ax, x, y, w, h, text, fill=LIGHT, edge=ACCENT, size=9.5, bold=False):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.012,rounding_size=0.02",
        linewidth=1.1, edgecolor=edge, facecolor=fill,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=size, color=INK, fontweight="bold" if bold else "normal",
            wrap=True)
    return patch


def arrow(ax, x1, y1, x2, y2, color=ACCENT):
    ax.add_patch(FancyArrowPatch(
        (x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=12,
        linewidth=1.2, color=color, shrinkA=2, shrinkB=2,
    ))


# ---------------------------------------------------------------- Gambar 1
fig, ax = plt.subplots(figsize=(7.2, 3.2))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

labels = [
    "1. Concept\n(tujuan, audiens)",
    "2. Design\n(alur, antarmuka)",
    "3. Material\nCollecting\n(aset, audio)",
    "4. Assembly\n(Unity, data)",
    "5. Testing\n(264 assertion)",
    "6. Distribution\n(APK luring)",
]
coords = [
    (0.03, 0.58, 0.26, 0.26),
    (0.37, 0.58, 0.26, 0.26),
    (0.71, 0.58, 0.26, 0.26),
    (0.71, 0.12, 0.26, 0.26),
    (0.37, 0.12, 0.26, 0.26),
    (0.03, 0.12, 0.26, 0.26),
]
for (x, y, w, h), text in zip(coords, labels):
    box(ax, x, y, w, h, text, size=9)

arrow(ax, 0.29, 0.71, 0.37, 0.71)
arrow(ax, 0.63, 0.71, 0.71, 0.71)
arrow(ax, 0.84, 0.58, 0.84, 0.38)
arrow(ax, 0.71, 0.25, 0.63, 0.25)
arrow(ax, 0.37, 0.25, 0.29, 0.25)

ax.text(0.5, 0.02, "Siklus pengembangan MDLC (Luther–Sutopo)",
        ha="center", va="bottom", fontsize=9, color=GRAY)
fig.tight_layout()
fig.savefig(OUT / "fig1_mdlc.png", dpi=220, bbox_inches="tight",
            facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- Gambar 2
fig, ax = plt.subplots(figsize=(7.2, 4.4))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

box(ax, 0.34, 0.84, 0.32, 0.11, "GameBootstrap", fill=MID, bold=True)
box(ax, 0.02, 0.60, 0.21, 0.13, "SaveService\n(save.json v5)")
box(ax, 0.26, 0.60, 0.21, 0.13, "SettingsService\n(volume, bahasa)")
box(ax, 0.50, 0.60, 0.21, 0.13, "ProgressService\n(XP, badge, hati)")
box(ax, 0.74, 0.60, 0.24, 0.13, "AudioManager\n(BGM, SFX, Dawan)")

box(ax, 0.04, 0.35, 0.26, 0.13, "CurriculumLoader\n+ LearningDatabase", fill=LIGHT)
box(ax, 0.37, 0.35, 0.26, 0.13, "SceneRouter\n(peta, Dapur, Rumah,\nKebun)", fill=LIGHT)
box(ax, 0.70, 0.35, 0.26, 0.13, "UI\n(HUD, InfoPanel, Quiz,\nSpeechPractice)", fill=LIGHT)

box(ax, 0.04, 0.08, 0.40, 0.13, "Assets/Data/Learning\n32 objek + 124 soal", fill="#f7f2e7")
box(ax, 0.54, 0.08, 0.42, 0.13, "StreamingAssets/Dawan\n31 audio pelafalan", fill="#f7f2e7")

arrow(ax, 0.50, 0.84, 0.50, 0.73)
for x in (0.125, 0.365, 0.605, 0.86):
    arrow(ax, 0.50, 0.84, x, 0.73, color=GRAY)
arrow(ax, 0.17, 0.60, 0.17, 0.48)
arrow(ax, 0.50, 0.60, 0.50, 0.48)
arrow(ax, 0.83, 0.60, 0.83, 0.48)
arrow(ax, 0.17, 0.35, 0.24, 0.21)
arrow(ax, 0.50, 0.35, 0.24, 0.21, color=GRAY)
arrow(ax, 0.83, 0.35, 0.75, 0.21)

ax.text(0.5, 0.01, "Arsitektur runtime: data konten terpisah dari logika permainan",
        ha="center", va="bottom", fontsize=9, color=GRAY)
fig.tight_layout()
fig.savefig(OUT / "fig2_arsitektur.png", dpi=220, bbox_inches="tight",
            facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- Gambar 4
fig, ax = plt.subplots(figsize=(6.4, 3.4))
pre = [2, 3, 2, 3, 3, 3, 2, 3, 3]
post = [3, 3, 3, 3, 3, 3, 3, 3, 3]
improved = [0, 2, 6]

# garis siswa yang tetap
for i in range(len(pre)):
    if i in improved:
        continue
    jitter = (i - 4) * 0.012
    ax.plot([0 + jitter, 1 + jitter], [pre[i], post[i]],
            color=GRAY, linewidth=1.2, alpha=0.55, marker="o", markersize=4)

# garis siswa yang naik
for i in improved:
    jitter = (i - 4) * 0.012
    ax.plot([0 + jitter, 1 + jitter], [pre[i], post[i]],
            color=GREEN, linewidth=2.2, alpha=0.95, marker="o", markersize=6)

ax.set_xlim(-0.25, 1.25)
ax.set_ylim(0, 3.4)
ax.set_xticks([0, 1])
ax.set_xticklabels(["Pre-test", "Post-test"], fontsize=11)
ax.set_yticks([0, 1, 2, 3])
ax.set_ylabel("Skor Bagian B (0–3)", fontsize=10)
ax.grid(axis="y", linestyle=":", color="#c9c1b4", linewidth=0.8)
ax.spines[["top", "right"]].set_visible(False)

ax.text(0.5, 3.22, "3 siswa: 2 → 3", ha="center", va="bottom",
        fontsize=10, color=GREEN, fontweight="bold")
ax.text(0.5, 1.35, "6 siswa: tetap 3 (efek langit-langit)", ha="center",
        va="center", fontsize=9, color=GRAY)

fig.tight_layout()
fig.savefig(OUT / "fig4_prepost.png", dpi=220, bbox_inches="tight",
            facecolor="white")
plt.close(fig)

print("OK", sorted(p.name for p in OUT.glob("*.png")))
