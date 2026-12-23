"""Buat grafik skenario dari data/skenario_permintaan.csv. Butuh: pip install matplotlib"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
with open(ROOT / "data" / "skenario_permintaan.csv", encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f) if int(r["bulan"]) <= 12]
for kolom, skala, judul, berkas in (
        ("umkm_aktif", 1, "UMKM aktif (simulasi)", "skenario_umkm_aktif.png"),
        ("laba_kumulatif", 1e6, "Laba/rugi kumulatif, Rp juta (simulasi)", "laba_rugi_kumulatif.png")):
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    for nama, warna in (("rendah", "#2a78d6"), ("dasar", "#eb6834"), ("tinggi", "#1baf7a")):
        d = [r for r in rows if r["skenario"] == nama]
        x, y = [int(r["bulan"]) for r in d], [float(r[kolom]) / skala for r in d]
        ax.plot(x, y, color=warna, lw=2, label=nama.title())
        ax.annotate(f"{y[-1]:.0f}", (12, y[-1]), xytext=(6, 0), textcoords="offset points", va="center")
    ax.set_title(judul)
    ax.set_xlabel("Bulan")
    ax.set_xticks(range(1, 13))
    ax.grid(axis="y", color="#e5e5e5")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(ROOT / "visualisasi" / berkas)
