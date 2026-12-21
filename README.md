# rademacher-generalization-analysis

Repositori riset kecil tentang kompleksitas Rademacher dan batas generalisasi untuk kelas fungsi dengan kendala norma, ditulis dalam Bahasa Indonesia. Fokusnya adalah derivasi, verifikasi numerik, dan perbandingan eksperimen, bukan klaim kebaruan.

> **Status:** Fase 0–5 selesai. Eksperimen lanjutan (sensitivitas), hasil B4 (kontraksi Lipschitz), dan B5 (Sobolev 1D) belum dikerjakan. Audit akhir belum dibuat. Lihat [`PROJECT_STATUS.md`](PROJECT_STATUS.md).

## Pertanyaan

Seberapa ketat batas $BR/\sqrt{n}$ untuk kompleksitas Rademacher kelas linear dengan norma terbatas, dan bagaimana laju terhadap $n$ terlihat pada data sintetis?

## Hasil utama (bukti numerik)

Kelas linear $\{x\mapsto w^\top x:\|w\|_2\le B\}$, $B=1$, $R=1$, $d=5$, 30 ulangan untuk setiap $n\in\{10,20,50,100,200,500\}$.

- Tidak ada pelanggaran $\hat{\mathfrak{R}}\le BR/\sqrt n$ dari 180 ulangan.
- Rasio $\hat{\mathfrak{R}}/(BR/\sqrt n)$ rata-rata sekitar $0.80$ di setiap $n$, dengan rentang per ulangan $0.72$–$0.87$.
- Kemiringan log-log rata-rata $\hat{\mathfrak{R}}$ terhadap $n$: $-0.5002$ (teori: $-0.5$).

Sumber: `results/tables/exp_linear_bound_summary.txt`, grafik `results/figures/rademacher_vs_n.png`.

## Yang dibuktikan dan yang tidak

- **Dibuktikan** (`docs/mathematical_foundations.md`): Proposisi 2.1, $\hat{\mathfrak{R}}_S(\mathcal{F}_B)\le BR/\sqrt n$; Proposisi 2.2, enumerasi eksak untuk kelas hingga.
- **Dikutip, tidak dibuktikan ulang:** Proposisi 2.3 (contraction principle, Ledoux–Talagrand) dan Proposisi 2.4 (batas generalisasi uniform). Keduanya bergantung pada asumsi dan konvensi konstanta yang harus dicocokkan dengan sumber sebelum dipakai di laporan final.
- **Tidak diklaim:** batas universal untuk ruang Sobolev; ketatnya batas di luar konfigurasi yang diuji.
- **Batas generalisasi terskala sangat longgar:** pada $n=10$ nilainya di atas 1 setelah normalisasi. Tidak adanya pelanggaran tidak membuat batas itu informatif.
- **Estimator bukan ERM global:** kuadrat terkecil lalu proyeksi ke bola $B$, dengan loss dipotong ke $[0,c]$. Gap yang diukur adalah gap estimator ini.

## Verifikasi

- `pytest -q`: 18 tes lulus, termasuk uji reproduksibilitas.
- `ruff check src tests scripts`: bersih.
- Perhitungan tangan: `manual_calculations/01_finite_class_rademacher_n2.md` (kelas hingga, $n=2$, hasil $1$) dan `02_linear_bound_tight_example.md` (sampel ortogonal satuan, batas tercapai, $\sqrt2/2$).
- Reproduksibilitas: dua kali eksekusi menghasilkan SHA-256 CSV yang sama (`d419b252…`).

## Cara menjalankan

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q && ruff check src tests scripts
python scripts/run_experiments.py configs/exp_linear_bound.json
python scripts/analyze_bounds.py > results/tables/exp_linear_bound_summary.txt
```

Seed utama: 20261221. Eksperimen berjalan di CPU dalam beberapa detik.

## Struktur

- `docs/` — fondasi matematika, metodologi, desain eksperimen.
- `research/` — tinjauan literatur terverifikasi (format IEEE), pertanyaan penelitian.
- `manual_calculations/` — perhitungan tangan yang bisa diperiksa.
- `src/project_package/` — kompleksitas Rademacher (eksak dan Monte Carlo), kelas linear, eksperimen.
- `tests/` — tes unit dan tes eksperimen.
- `scripts/` — eksperimen dan analisis.
- `results/` — CSV mentah, ringkasan, grafik, dan log versi perangkat lunak.

## Literatur

Daftar lengkap ada di [`research/literature_review.md`](research/literature_review.md). Rujukan utama: Bartlett & Mendelson (COLT 2001; JMLR 2002), Koltchinskii (IEEE TIT 2001), Bartlett, Bousquet & Mendelson (Ann. Stat. 2005), Ledoux & Talagrand (1991).

## Lisensi

MIT, lihat [`LICENSE`](LICENSE).
