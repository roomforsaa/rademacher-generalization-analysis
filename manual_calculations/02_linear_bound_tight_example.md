# Perhitungan tangan 02 — Batas Proposisi 2.1 pada sampel kecil

Tanggal: 21 Desember 2026. Zona waktu: WIB.

## Asumsi
- $\mathcal{F}_B=\{x\mapsto w^\top x:\|w\|_2\le B\}$ dengan $B=1$, $d=2$.
- Sampel: $x_1=(1,0)$, $x_2=(0,1)$, $n=2$. Maka $R=\max_i\|x_i\|=1$.

## Langkah 1: Hitung $\hat{\mathfrak{R}}_S$ secara eksak
$\sum_i\sigma_i x_i=(\sigma_1,\sigma_2)$. Dengan Proposisi 2.1 bagian pertama,
$$\hat{\mathfrak{R}}_S=\frac{B}{n}\mathbb{E}\|(\sigma_1,\sigma_2)\|_2=\frac{1}{2}\mathbb{E}\sqrt{\sigma_1^2+\sigma_2^2}=\frac12\cdot\sqrt2=\frac{\sqrt2}{2}.$$
Karena $\sigma_i^2=1$, $\|(\sigma_1,\sigma_2)\|_2=\sqrt2$ untuk setiap $\sigma$, sehingga ekspektasinya konstan.

## Langkah 2: Batas Proposisi 2.1
$$\frac{BR}{\sqrt n}=\frac{1\cdot1}{\sqrt2}=\frac{\sqrt2}{2}.$$

## Langkah 3: Perbandingan
$\hat{\mathfrak{R}}_S=\frac{\sqrt2}{2}$ sama dengan batas $\frac{BR}{\sqrt n}$. Dalam kasus ini batas **tercapai secara tepat**.

## Catatan
Kesetaraan di sini terjadi karena semua $\|x_i\|$ sama dan vektor $x_i$ ortogonal. Kasus umum tidak punya kesetaraan.

## Validasi independen
Dihitung dengan dua cara: formula $\mathbb{E}\|\cdot\|$ dan enumerasi 4 vektor tanda.
