"""Hitung ulang ekonomi layanan, skenario permintaan, dan uji A/B (SEMUA SIMULASI).
Jalankan dari folder utama: python analisis/model_simulasi.py
"""
import csv, math
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
with open(DATA / "asumsi_simulasi.csv", encoding="utf-8") as f:
    A = {r["parameter"]: float(r["nilai"]) for r in csv.DictReader(f)}

def kontribusi(harga):
    return harga + A["komisi"] * A["nilai_kampanye"] * A["kampanye_per_bulan"] - A["biaya_variabel"]

m = kontribusi(A["harga_langganan"])
print(f"Kontribusi per UMKM : Rp{m:,.0f}")
for h in (79000, 99000, 129000):
    print(f"BEP harga Rp{h:,}   : {math.ceil(A['biaya_tetap'] / kontribusi(h))} UMKM")
clv = m / A["churn"]
print(f"CLV Rp{clv:,.0f} | CLV/CAC {clv / A['cac']:.2f} | payback {A['cac'] / m:.2f} bulan")

rows = [["skenario", "bulan", "umkm_aktif", "laba_bulanan", "laba_kumulatif", "utilisasi"]]
for nama, baru in (("rendah", 10), ("dasar", 20), ("tinggi", 35)):
    kum, pertama = 0, None
    for n in range(1, 37):
        aktif = baru * (1 - (1 - A["churn"]) ** n) / A["churn"]
        laba = aktif * m - A["biaya_tetap"] - baru * A["cac"]
        kum += laba
        if laba > 0 and pertama is None:
            pertama = n
        rows.append([nama, n, round(aktif, 1), round(laba), round(kum),
                     round(aktif * A["jam_layanan_per_umkm"] / A["kapasitas_jam"], 3)])
    print(f"Skenario {nama:6}: untung bulanan pertama di bulan ke-{pertama}")
with open(DATA / "skenario_permintaan.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

n, xa, xb = 1000, 40, 55
pa, pb, p = xa / n, xb / n, (xa + xb) / (2 * n)
z = (pb - pa) / math.sqrt(p * (1 - p) * 2 / n)
se = math.sqrt(pa * (1 - pa) / n + pb * (1 - pb) / n)
print(f"Uji A/B: z={z:.2f}, p={math.erfc(z / math.sqrt(2)):.3f}, "
      f"CI95=({(pb - pa - 1.96 * se) * 100:.1f}, {(pb - pa + 1.96 * se) * 100:.1f}) poin")
