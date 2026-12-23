**BAB V. TAHAP 4 — DIGITAL MARKETING ANALYTICS, DEMAND FORECASTING, AND OPERATIONS ALIGNMENT**

**5.1 Tujuan Pengukuran**

Pengukuran digunakan untuk mengetahui apakah strategi pemasaran berhasil membawa pengguna ke platform, apakah pengguna menyelesaikan proses pencocokan, dan apakah kapasitas layanan mampu menangani permintaan.

**5.2 KPI Pemasaran**

| **KPI**             | **Rumus**                                                  | **Satuan** |
|:--------------------|:-----------------------------------------------------------|:-----------|
| Visitor             | Jumlah kunjungan platform                                  | Kunjungan  |
| Registration Rate   | Pendaftar ÷ pengunjung × 100%                              | Persen     |
| Activation Rate     | Pengguna aktif awal ÷ pendaftar × 100%                     | Persen     |
| Match Rate          | Pencocokan berhasil ÷ permintaan pencocokan × 100%         | Persen     |
| Campaign Conversion | Kampanye disepakati ÷ pencocokan berhasil × 100%           | Persen     |
| Repeat Usage Rate   | Pengguna yang kembali ÷ pengguna periode sebelumnya × 100% | Persen     |

**5.3 Rancangan Eksperimen**

Eksperimen konseptual dapat membandingkan dua variasi pesan:

- **Variasi A:** “Temukan kreator untuk mempromosikan produk UMKM Anda.”

- **Variasi B:** “Cocokkan produk UMKM Anda dengan kreator kuliner lokal.”

Hipotesis: pesan yang menekankan kecocokan kategori produk dan kreator diperkirakan lebih relevan bagi calon pengguna dibandingkan pesan yang hanya menyebut promosi.

Variabel bebas: variasi pesan.  
Metrik utama: rasio klik atau rasio pendaftaran.  
Catatan: tanpa pengujian nyata atau dataset terbuka yang relevan, hasil tidak boleh dinyatakan sebagai pemenang. Analisis hanya berupa rancangan eksperimen.

Simulasi (bukan respons nyata): masing-masing variasi dilihat 1.000 pengunjung. Variasi A menghasilkan 40 pendaftar (4,0%) dan variasi B 55 pendaftar (5,5%). Selisihnya 1,5 poin persentase, z ≈ 1,58, p ≈ 0,11, dengan interval kepercayaan 95% sekitar −0,4 sampai 3,4 poin. Bukti belum cukup untuk memilih pemenang.

**5.4 Skenario Permintaan**

Tiga skenario disusun untuk membantu perencanaan kapasitas:

- **Rendah:** permintaan berada di bawah rencana dasar.

- **Dasar:** permintaan mengikuti asumsi perencanaan utama.

- **Tinggi:** permintaan melampaui rencana dasar.

Permintaan dihitung dengan UMKM aktif bulan n = pelanggan baru per bulan × (1 − 0,92ⁿ) ÷ 0,08, dengan churn 8%. Seluruh angka adalah simulasi.

| **Skenario** | **Baru/bulan** | **Aktif bulan 12** | **Hasil bulan 12** | **Utilisasi** |
|:-------------|:---------------|:-------------------|--------------------|:--------------|
| Rendah       | 10             | 79                 | −Rp3,31 juta       | 31%           |
| Dasar        | 20             | 158                | +Rp2,39 juta       | 62%           |
| Tinggi       | 35             | 277                | +Rp10,93 juta      | 108%          |

Hasil bulanan = UMKM aktif × 110.000 − 9.000.000 − pelanggan baru × 300.000. Keuntungan bulanan baru tercapai pada bulan ke-25 (rendah), ke-10 (dasar), dan ke-7 (tinggi). Kerugian kumulatif terdalam sekitar Rp54,4 juta (dasar, bulan ke-9) dan Rp46,1 juta (tinggi, bulan ke-7); skenario rendah mencapai Rp79,0 juta pada bulan ke-12 dan masih bertambah. Sumber modal belum tersedia.

**5.5 Kapasitas Operasional Layanan**

Aspek yang harus diperhatikan:

- Kapasitas server dan ketersediaan platform.

- Kecepatan pemuatan halaman dan waktu respons.

- Keberhasilan proses registrasi dan pencocokan.

- Kapasitas onboarding pengguna.

- Jumlah permintaan bantuan pelanggan.

- Keamanan data dan pengelolaan akses.

- Keberhasilan pencatatan transaksi dan kampanye.

Beban layanan diasumsikan 1 jam per UMKM per bulan (verifikasi 30 menit dan 1,5 tiket × 20 menit). Kapasitas efektif = 2 operator × 160 jam × 80% = 256 jam. Pada skenario tinggi, ambang 80% terlewati sekitar bulan ke-8 dan kapasitas habis sekitar bulan ke-11. Tambahan operator menaikkan biaya tetap dan BEP.

**5.6 KPI Operasional**

| **KPI**                 | **Rumus**                                                        | **Tujuan**                       |
|:------------------------|:-----------------------------------------------------------------|:---------------------------------|
| Uptime                  | Waktu tersedia ÷ total waktu pengamatan × 100%                   | Mengukur ketersediaan platform   |
| Error Rate              | Permintaan gagal ÷ total permintaan × 100%                       | Mengukur kegagalan sistem        |
| Response Time           | Total waktu respons ÷ jumlah permintaan                          | Mengukur kecepatan respons       |
| Onboarding Completion   | Pengguna selesai onboarding ÷ pengguna memulai onboarding × 100% | Mengukur keberhasilan onboarding |
| Support Resolution Rate | Tiket selesai ÷ total tiket masuk × 100%                         | Mengukur penyelesaian bantuan    |

**5.7 Memo Pengendalian**

Jika jumlah permintaan pencocokan meningkat melebihi kapasitas layanan, pengelola perlu memprioritaskan perbaikan proses pencocokan, memperluas kapasitas dukungan, dan mengatur antrean permintaan.

Jika tingkat kesalahan sistem meningkat, pengelola perlu memeriksa sumber kesalahan, melakukan perbaikan teknis, dan menyampaikan informasi kepada pengguna.

Jika banyak pengguna tidak menyelesaikan onboarding, pengelola perlu mengevaluasi kejelasan instruksi dan jumlah langkah yang harus dilakukan.

Ringkasan memo berikut memakai ambang usulan. Baseline belum tersedia.

| **KPI**           | **Pemicu** | **Penanggung jawab** | **Tindakan**                     | **Tinjau** |
|:------------------|:-----------|:---------------------|:---------------------------------|:-----------|
| Registration rate | \< 3%      | Pemasaran            | Perbaiki pesan dan halaman       | Mingguan   |
| Activation rate   | \< 50%     | Produk               | Sederhanakan onboarding          | Mingguan   |
| Utilisasi         | \> 80%     | Operasi              | Batasi promosi, tambah kapasitas | Mingguan   |
| Response time     | \> 3 detik | Teknis               | Periksa server                   | Harian     |
| Error rate        | \> 2%      | Teknis               | Perbaiki sumber galat            | Harian     |
| Churn             | \> 10%     | Produk               | Telaah alasan berhenti           | Bulanan    |

**5.8 Risiko dan Etika**

KreatorLokal harus menjaga privasi pengguna, transparansi biaya, kejelasan kerja sama komersial, keaslian konten, dan hak cipta. Platform tidak boleh menjanjikan peningkatan penjualan atau jangkauan tanpa bukti yang memadai.
