# PROJECT_STATUS — rademacher-generalization-analysis

Pembaruan terakhir: 21 Desember 2026 (WIB).

| Fase | Status | Bukti |
|---|---|---|
| 0 — Audit lingkungan | SELESAI | Repo PUBLIC, commit `chore: struktur awal` |
| 1 — Desain dan tinjauan literatur | SELESAI (PR #1, merged) | `research/literature_review.md`, 20+ referensi diverifikasi via Crossref/arXiv; 2 entri gagal verifikasi dibuang |
| 2 — Fondasi matematika | SELESAI (PR #2, merged) | `docs/mathematical_foundations.md`: Proposisi 2.1, 2.2 dibuktikan; 2.3, 2.4 hanya dikutip |
| 3 — Implementasi inti | SELESAI (PR #2, merged) | `src/project_package/rademacher.py`, uji unit lulus, CI hijau |
| 4 — Verifikasi manual | SELESAI (sebagian) | `manual_calculations/01`, `02`; entri bukti CALC-015, CALC-016 (latexmk exit 0) |
| 5 — Eksperimen terkontrol | SELESAI (PR #3, merged) | 180 ulangan, 0 pelanggaran batas Rademacher, reproduksi hash identik |
| 6 — Eksperimen lanjutan | BELUM | Sensitivitas terhadap noise, d, dan B belum dikerjakan |
| 7 — Analisis akhir | BELUM | — |
| 8 — Dokumentasi/laporan | PARSIAL | README masih versi Fase 0 |
| 9 — Audit akhir | BELUM | `FINAL_AUDIT.md` belum dibuat |

## Catatan batasan (wajib dibaca)
- Proposisi 2.3 (contraction) dan 2.4 (batas generalisasi) **dikutip, belum dibuktikan ulang**.
- Hasil B4 (kontraksi Lipschitz) dan B5 (Sobolev 1D) **belum dikerjakan**.
- Bukti numerik bukan bukti matematis.
