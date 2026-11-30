"""Versi gambar yang dioptimalkan untuk kolom DOCX (lebar ±8,2 cm)."""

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


def box(ax, x, y, w, h, text, fill=LIGHT, edge=ACCENT, size=6.5, bold=False):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.008,rounding_size=0.015",
        linewidth=0.8, edgecolor=edge, facecolor=fill,
    ))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=size, color=INK, fontweight="bold" if bold else "normal")


def arrow(ax, x1, y1, x2, y2, color=ACCENT):
    ax.add_patch(FancyArrowPatch(
        (x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=8,
        linewidth=0.8, color=color, shrinkA=1, shrinkB=1,
    ))


# Gambar 1
fig, ax = plt.subplots(figsize=(3.5, 2.3))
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
    (0.02, 0.58, 0.28, 0.26),
    (0.36, 0.58, 0.28, 0.26),
    (0.70, 0.58, 0.28, 0.26),
    (0.70, 0.12, 0.28, 0.26),
    (0.36, 0.12, 0.28, 0.26),
    (0.02, 0.12, 0.28, 0.26),
]
for (x, y, w, h), text in zip(coords, labels):
    box(ax, x, y, w, h, text)
arrow(ax, 0.30, 0.71, 0.36, 0.71)
arrow(ax, 0.64, 0.71, 0.70, 0.71)
arrow(ax, 0.84, 0.58, 0.84, 0.38)
arrow(ax, 0.70, 0.25, 0.64, 0.25)
arrow(ax, 0.36, 0.25, 0.30, 0.25)
fig.tight_layout(pad=0.1)
fig.savefig(OUT / "fig1_mdlc_col.png", dpi=300, bbox_inches="tight",
            facecolor="white")
plt.close(fig)

# Gambar 2 (versi vertikal untuk kolom)
fig, ax = plt.subplots(figsize=(3.5, 3.6))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

box(ax, 0.06, 0.84, 0.88, 0.10, "GameBootstrap", fill=MID, bold=True)
box(ax, 0.06, 0.63, 0.88, 0.13,
    "SaveService · SettingsService\nProgressService · AudioManager")
box(ax, 0.06, 0.42, 0.88, 0.13,
    "CurriculumLoader → SceneRouter → UI")
box(ax, 0.06, 0.18, 0.42, 0.14,
    "Assets/Data/Learning\n32 objek, 124 soal")
box(ax, 0.52, 0.18, 0.42, 0.14,
    "StreamingAssets/Dawan\n31 audio pelafalan")

arrow(ax, 0.50, 0.84, 0.50, 0.76)
arrow(ax, 0.50, 0.63, 0.50, 0.55)
arrow(ax, 0.50, 0.42, 0.50, 0.32)
arrow(ax, 0.50, 0.42, 0.27, 0.32)
arrow(ax, 0.50, 0.42, 0.73, 0.32)
fig.tight_layout(pad=0.1)
fig.savefig(OUT / "fig2_arsitektur_col.png", dpi=300, bbox_inches="tight",
            facecolor="white")
plt.close(fig)

# Gambar 4
fig, ax = plt.subplots(figsize=(3.5, 2.7))
pre = [2, 3, 2, 3, 3, 3, 2, 3, 3]
post = [3, 3, 3, 3, 3, 3, 3, 3, 3]
improved = [0, 2, 6]

for i in range(len(pre)):
    jitter = (i - 4) * 0.015
    if i in improved:
        ax.plot([0 + jitter, 1 + jitter], [pre[i], post[i]],
                color=GREEN, linewidth=1.6, marker="o", markersize=3.5)
    else:
        ax.plot([0 + jitter, 1 + jitter], [pre[i], post[i]],
                color=GRAY, linewidth=0.9, alpha=0.55, marker="o",
                markersize=2.8)

ax.set_xlim(-0.25, 1.25)
ax.set_ylim(0, 3.4)
ax.set_xticks([0, 1])
ax.set_xticklabels(["Pre-test", "Post-test"], fontsize=8)
ax.set_yticks([0, 1, 2, 3])
ax.set_yticklabels(["0", "1", "2", "3"], fontsize=7.5)
ax.set_ylabel("Skor Bagian B (0–3)", fontsize=7.5)
ax.grid(axis="y", linestyle=":", color="#c9c1b4", linewidth=0.6)
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(axis="both", length=2)
ax.text(0.5, 3.22, "3 siswa: 2 → 3", ha="center", va="bottom",
        fontsize=7.5, color=GREEN, fontweight="bold")
ax.text(0.5, 1.35, "6 siswa: tetap 3 (efek langit-langit)", ha="center",
        va="center", fontsize=7, color=GRAY)
fig.tight_layout(pad=0.2)
fig.savefig(OUT / "fig4_prepost_col.png", dpi=300, bbox_inches="tight",
            facecolor="white")
plt.close(fig)

print("OK", sorted(p.name for p in OUT.glob("*_col.png")))
