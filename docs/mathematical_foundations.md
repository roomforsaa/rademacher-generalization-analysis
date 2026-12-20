# Fondasi Matematika — Proyek B: Kompleksitas Rademacher

Status: **Fase 2, draf dengan pembuktian**. Label:
- **[K]** = hasil klasik, dikutip (lihat `research/literature_review.md`).
- **[T]** = dibuktikan di dokumen ini.
- **[H]** = hipotesis; belum dibuktikan.

## 1. Definisi

**Definisi 1.1 (Kompleksitas Rademacher empiris).** Untuk kelas $\mathcal{F}$ fungsi bernilai real dan sampel $S=(x_1,\dots,x_n)$,
$$\hat{\mathfrak{R}}_S(\mathcal{F})=\mathbb{E}_\sigma\Big[\sup_{f\in\mathcal{F}}\frac1n\sum_{i=1}^n\sigma_i f(x_i)\Big],$$
dengan $\sigma_i$ i.i.d. Rademacher ($\Pr[\sigma_i=\pm1]=\tfrac12$).

**Definisi 1.2 (Kompleksitas Rademacher).** $\mathfrak{R}_n(\mathcal{F})=\mathbb{E}_S\,\hat{\mathfrak{R}}_S(\mathcal{F})$ dengan $S$ sampel IID dari distribusi $\mu$.

**Definisi 1.3 (Kelas linear terbatas norma).** $\mathcal{F}_B=\{x\mapsto w^\top x:\ \|w\|_2\le B\}$.

## 2. Lemma dan proposisi

**Proposisi 2.1 [T] (kelas linear).** Misalkan $\|x_i\|_2\le R$ untuk semua $i$. Maka
$$\hat{\mathfrak{R}}_S(\mathcal{F}_B)\le\frac{BR}{\sqrt n}.$$

*Bukti.* Tulis $\sum_i\sigma_i w^\top x_i=w^\top\sum_i\sigma_i x_i$. Dengan $\sup$ atas $\|w\|_2\le B$ dan ketaksamaan Cauchy–Schwarz,
$$\sup_{\|w\|\le B}w^\top v=B\|v\|_2,\qquad v=\sum_i\sigma_i x_i.$$
Maka $\hat{\mathfrak{R}}_S=\frac{B}{n}\mathbb{E}_\sigma\|\sum_i\sigma_i x_i\|_2$. Dengan Jensen ($\mathbb{E}\|\cdot\|\le\sqrt{\mathbb{E}\|\cdot\|^2}$):
$$\mathbb{E}_\sigma\Big\|\sum_i\sigma_ix_i\Big\|^2=\sum_{i,j}\mathbb{E}[\sigma_i\sigma_j]\,x_i^\top x_j=\sum_i\|x_i\|^2\le nR^2,$$
karena $\mathbb{E}[\sigma_i\sigma_j]=\delta_{ij}$ (saling bebas, $\mathbb{E}\sigma_i=0$). Maka $\hat{\mathfrak{R}}_S\le\frac{B}{n}\sqrt{nR^2}=\frac{BR}{\sqrt n}$. $\blacksquare$

*Catatan.* Ini batas atas. Kesetaraan tidak selalu tercapai; ketatnya diukur secara numerik pada Fase 4.

**Proposisi 2.2 [T] (Kelas hingga, enumerasi eksak).** Untuk kelas berhingga $\mathcal{F}$ dengan $|\mathcal{F}|=m$ dan sampel $S$, $\hat{\mathfrak{R}}_S(\mathcal{F})=\frac{1}{n}\,\mathbb{E}_\sigma\max_{f}\sum_i\sigma_i f(x_i)$. Nilainya dapat dihitung eksak dengan $2^n$ vektor tanda (dengan $2^n$ kali $m$ operasi).

*Bukti.* Langsung dari Definisi 1.1 dan karena $\sigma$ berhingga ($2^n$ nilai, masing-masing $2^{-n}$). $\blacksquare$

**Proposisi 2.3 [K, dikutip] (contraction principle, Ledoux–Talagrand).** Jika $\phi$ Lipschitz dengan konstanta $L$ dan $\phi(0)=0$, maka $\mathbb{E}\sup_f\sum_i\sigma_i\phi(f(x_i))\le L\,\mathbb{E}\sup_f\sum_i\sigma_i f(x_i)$.
*Rujukan:* [5] pada tinjauan literatur (Ledoux & Talagrand 1991). Pembuktian lengkap belum disusun di dokumen ini; ditandai sebagai **kutipan, belum dibuktikan ulang**.

**Proposisi 2.4 [K, dikutip] (batas generalisasi uniform).** Untuk loss $\ell\in[0,1]$ dan kelas $\mathcal{G}$, dengan probabilitas minimal $1-\delta$,
$$\mathbb{E}\,\ell\le\frac1n\sum_i\ell_i+2\mathfrak{R}_n(\mathcal{G})+\sqrt{\frac{\ln(1/\delta)}{2n}}.$$
*Rujukan:* [1], [9]. Kutipan; syarat kelas dan konvensi konstanta harus dicocokkan dengan sumber sebelum dipakai di laporan final.

## 3. Hal yang tidak diklaim
- **[H]** Batas Rademacher universal untuk ruang Sobolev tanpa asumsi tambahan: tidak diklaim.
- **[H]** Bahwa batas Proposisi 2.1 ketat: diuji numerik, bukan dibuktikan.
- Proposisi 2.3 dan 2.4 bukan hasil orisinal dan belum dibuktikan ulang di sini.

## 4. Hubungan ke Fase berikutnya
- Proposisi 2.1 menjadi uji unit dan perhitungan tangan di `manual_calculations/`.
- Proposisi 2.2 menjadi enumerasi eksak di `src/`, dibandingkan dengan Monte Carlo.
