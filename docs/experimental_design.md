# Desain dan hasil eksperimen — kelas linear dengan kendala norma

Status: **eksperimen pertama selesai** (bukti numerik, bukan bukti matematis).

## Pertanyaan
Apakah kompleksitas Rademacher empiris dari kelas linear B-terbatas berada di bawah batas $BR/\sqrt{n}$, dan bagaimana galat generalisasi empiris dibandingkan dengan batas Proposisi 2.4 (versi terskala)?

## Konfigurasi (`configs/exp_linear_bound.json`)
- Seed utama: 20261221. Setiap ulangan memakai seed turunan dari generator utama.
- $d=5$, $B=1$, $R=1$, $\sigma=0.5$, $n \in \{10,20,50,100,200,500\}$, 30 ulangan per $n$, $n_{\text{test}}=5000$.
- Model teacher $w^\star$ acak dengan $\|w^\star\|=B$; $x$ seragam pada bola $R$; $y=w^{\star\top}x+\varepsilon$.
- Estimator: kuadrat terkecil lalu proyeksi ke bola $\|w\|\le B$. Ini **bukan** minimizer global ERM untuk loss terpotong, sehingga disebut penyederhanaan.
- Loss dipotong ke $[0,c]$ dengan $c=(2BR+3\sigma)^2=12.25$. Pemotongan dipakai agar Proposisi 2.4 berlaku.

## Rumus yang diuji
- Kompleksitas empiris (Monte Carlo, 2000 tanda): $\hat{\mathfrak{R}}\approx\frac{B}{n}\,\overline{\|\sum_i\sigma_i x_i\|}$.
- Batas: $BR/\sqrt{n}$ (Proposisi 2.1, terbukti).
- Batas generalisasi terskala (Proposisi 2.4 dibagi $c$, $\delta=0.05$): $2\cdot BR/\sqrt n+\sqrt{\ln(1/\delta)/(2n)}$. **Proposisi 2.4 hanya dikutip dan belum dibuktikan ulang.**

## Hasil (dari `results/tables/exp_linear_bound_summary.txt`)

| n | rata-rata Rademacher | batas $BR/\sqrt n$ | pelanggaran | gap rata-rata (terskala) | batas gap (terskala) |
|---|---|---|---|---|---|
| 10 | 0.2540 | 0.3162 | 0/30 | 0.0148 | 1.0195 |
| 20 | 0.1806 | 0.2236 | 0/30 | 0.0075 | 0.7209 |
| 50 | 0.1133 | 0.1414 | 0/30 | 0.0031 | 0.4559 |
| 100 | 0.0805 | 0.1000 | 0/30 | 0.0013 | 0.3224 |
| 200 | 0.0569 | 0.0707 | 0/30 | 0.0003 | 0.2280 |
| 500 | 0.0360 | 0.0447 | 0/30 | 0.0003 | 0.1442 |

- Kemiringan log-log rata-rata Rademacher terhadap $n$: $-0.5002$ (teori: $-0.5$).
- Rasio $\hat{\mathfrak{R}}/(BR/\sqrt n)$ dihitung langsung dari CSV: rata-rata $0.803$, $0.808$, $0.801$, $0.805$, $0.804$, $0.804$ untuk $n=10,20,50,100,200,500$; rentang per ulangan $0.72$–$0.87$. Nilai ini dihitung dengan kode, bukan dari pembacaan grafik.

## Interpretasi (dipisah dari fakta)
- **Fakta numerik:** tidak ada pelanggaran $\hat{\mathfrak{R}}\le BR/\sqrt n$ pada 180 ulangan.
- **Fakta numerik:** kemiringan log-log sesuai laju $n^{-1/2}$.
- **Interpretasi:** batas $BR/\sqrt n$ cukup ketat (rasio sekitar 0.8) untuk konfigurasi ini. Ini tidak membuktikan ketatnya untuk semua distribusi.
- **Hipotesis yang tidak diuji:** perilaku pada $d$ besar atau distribusi tidak seragam.

## Keterbatasan dan hal yang tidak diklaim
1. Hasil ini dari satu konfigurasi ($d=5$, sintetis). Tidak digeneralisasi ke dataset nyata.
2. Batas generalisasi terskala bersifat sangat longgar (nilai batas $\gg$ gap). Bahwa tidak ada pelanggaran tidak berarti batas itu informatif; pada $n=10$ batasnya di atas 1 setelah normalisasi.
3. Estimator bukan ERM global untuk loss terpotong, sehingga gap yang diukur adalah gap dari estimator tersebut.
4. Monte Carlo dengan 2000 tanda; galat standar tidak dilaporkan di tabel ini.
5. Tidak ada eksperimen kelas Sobolev atau Lipschitz pada tahap ini; Hasil B4 dan B5 belum dikerjakan.

## Reproduksi
```
python scripts/run_experiments.py configs/exp_linear_bound.json
python scripts/analyze_bounds.py > results/tables/exp_linear_bound_summary.txt
```
Hash SHA-256 `results/tables/exp_linear_bound_raw.csv` identik di dua kali eksekusi: `d419b252ee54c3172ba08cf95929978ec310e5b095c1128034a460409f4e44fe`.
Versi perangkat lunak: `results/experiment_logs/versi_perangkat_lunak.txt`.
