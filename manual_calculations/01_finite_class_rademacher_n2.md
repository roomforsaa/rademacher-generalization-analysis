# Perhitungan tangan 01 — Kelas hingga, n=2, dua fungsi

Tanggal: 21 Desember 2026. Zona waktu: WIB.

## Asumsi
- Sampel $S=(x_1,x_2)$ dengan $x_1=1$, $x_2=2$ (skalar).
- Kelas $\mathcal{F}=\{f_a,f_b\}$ dengan $f_a(x)=x$ dan $f_b(x)=-x$.
- $\sigma\in\{\pm1\}^2$, masing-masing dengan probabilitas $1/4$.

## Langkah 1: Enumerasi vektor tanda
| $\sigma$ | $\sum_i\sigma_i f_a(x_i)=\sigma_1\cdot1+\sigma_2\cdot2$ | $\sum_i\sigma_i f_b(x_i)=-(\sigma_1+2\sigma_2)$ | $\max$ |
|---|---|---|---|
| $(+,+)$ | $3$ | $-3$ | $3$ |
| $(+,-)$ | $-1$ | $1$ | $1$ |
| $(-,+)$ | $1$ | $-1$ | $1$ |
| $(-,-)$ | $-3$ | $3$ | $3$ |

## Langkah 2: Rata-rata maksimum
$$\mathbb{E}_\sigma\max=\frac{1}{4}(3+1+1+3)=\frac{8}{4}=2.$$

## Langkah 3: Kompleksitas empiris
$$\hat{\mathfrak{R}}_S(\mathcal{F})=\frac{1}{n}\cdot2=\frac{2}{2}=1.$$

## Langkah 4: Cek kesetaraan dengan kelas simetris
Karena $\mathcal{F}$ simetris ($f_b=-f_a$), $\max_f\sum\sigma_i f(x_i)=|\sum\sigma_i x_i|$. Rata-rata $|\sigma_1+2\sigma_2|$ adalah $\frac14(3+1+1+3)=2$. Hasilnya sama dengan Langkah 2. ✓

## Hasil
$\hat{\mathfrak{R}}_S(\mathcal{F})=1$.

## Validasi independen
Dihitung dua cara (enumerasi tabel dan formula $|\sum\sigma_i x_i|$). Keduanya memberi $1$.
