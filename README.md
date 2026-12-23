# KreatorLokal

Platform pencocokan UMKM makanan dan minuman dengan kreator nano/mikro untuk menjangkau Generasi Z.

Portofolio Ujian Akhir Semester **Pengantar Pemasaran**, T.A. 2026/2027  
Putry Falensya Sitinjak (21S25031), S1 Manajemen Rekayasa, Institut Teknologi Del

> **Status: konsep.** Platform belum beroperasi. Data pasar bersifat sekunder; proyeksi, ekonomi layanan, dan uji A/B adalah **simulasi**, bukan hasil nyata.

## Ringkasan

| Aspek | Hasil |
|---|---|
| Target utama | UMKM F&B aktif media sosial tanpa proses kolaborasi kreator terstruktur |
| Model pendapatan (asumsi) | Rp99.000/bulan + komisi 10% |
| BEP operasional (simulasi) | 82 UMKM aktif, belum termasuk biaya akuisisi |
| CLV/CAC (simulasi) | 4,58 |
| Keputusan | Lanjut secara terbatas, belum diluncurkan komersial |

![Laba rugi kumulatif](visualisasi/laba_rugi_kumulatif.png)

## Isi repository

| Folder | Isi |
|---|---|
| [`laporan/`](laporan) | Laporan UAS (Word) |
| [`analisis/`](analisis) | Ringkasan empat tahap dan skrip Python |
| [`data/`](data) | Data sekunder, asumsi, hasil simulasi, daftar sumber |
| [`visualisasi/`](visualisasi) | Grafik |
| [`dashboard/`](dashboard) | Dashboard simulasi interaktif (`index.html`) |
| [`aset-komunikasi/`](aset-komunikasi) | Artikel, naskah video 60 detik, email |
| [`presentasi/`](presentasi) | Slide dan naskah video presentasi |

Tahapan: [1. Analisis pasar](analisis/01-analisis-pasar.md) · [2. Consumer insights & STP](analisis/02-consumer-insights-stp.md) · [3. Strategi](analisis/03-strategi-pemasaran.md) · [4. Analitik & operasi](analisis/04-analitik-operasi.md)

## Menjalankan

```bash
pip install matplotlib
python analisis/model_simulasi.py
python analisis/buat_grafik.py
```

Dashboard: buka `dashboard/index.html` di browser.

## Catatan

- Di `analisis/04-analitik-operasi.md`, bulan untung pertama skenario rendah ditulis **25** sesuai hitung ulang (dokumen laporan menulis 26).
- Belum ada survei, wawancara, atau kampanye nyata.
