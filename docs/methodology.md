# Desain Penelitian — Proyek B (Rademacher complexity)

Status: **Fase 1, draf**.

## Pertanyaan penelitian
Lihat `research/research_questions.md`.

## Hipotesis (dinyatakan sebagai hipotesis)
- H1: Untuk kelas linear dengan ‖w‖₂ ≤ B dan ‖x_i‖₂ ≤ R, kompleksitas Rademacher empiris memenuhi batas (B R)/√n. (Ini hasil klasik; yang diuji adalah verifikasi numerik dan ketatnya.)
- H2: Galat generalisasi empiris berada di bawah batas teoretis pada semua konfigurasi yang diuji. (Hipotesis; kemungkinan gagal pada ukuran sampel kecil, dan harus dilaporkan jika gagal.)
- H3: Kendala kehalusan (Sobolev 1D) menurunkan kompleksitas dengan laju yang bergantung pada orde kehalusan. (Hipotesis; belum diturunkan.)

## Asumsi matematis
- Sampel IID. Loss terbatas dan Lipschitz bila diperlukan.
- Kelas berhingga untuk enumerasi eksak.

## Metode
- Enumerasi eksak untuk n kecil (kelas berhingga).
- Monte Carlo untuk n besar; validasi terhadap enumerasi eksak.
- Seed independen untuk replikasi; laporan variasi.
- Test set tidak digunakan untuk pemilihan hyperparameter.

## Kemungkinan kegagalan
- Batas teoretis longgar sehingga tidak informatif; itu harus dilaporkan sebagai hasil.
- Estimasi Monte Carlo bias pada n kecil.

## Batasan
Hasil numerik tidak membuktikan batas. Pembuktian hanya untuk pernyataan yang diturunkan secara tertulis.
