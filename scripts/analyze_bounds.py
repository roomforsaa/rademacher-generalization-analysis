"""Analisis hasil eksperimen batas: tabel ringkas, uji batas Rademacher, dan grafik log-log.

Jalankan: python scripts/analyze_bounds.py results/tables/exp_linear_bound_raw.csv
"""

from __future__ import annotations

import csv
import math
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DELTA = 0.05


def load(path: Path) -> dict[int, list[dict[str, float]]]:
    """Muat CSV mentah dikelompokkan per n."""
    by: dict[int, list[dict[str, float]]] = defaultdict(list)
    with path.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            by[int(float(row["n"]))].append({k: float(v) for k, v in row.items()})
    return by


def summarize(
    by: dict[int, list[dict[str, float]]], B: float, R: float, cap: float
) -> list[dict[str, float]]:
    """Ringkasan per n: rata-rata, uji batas Rademacher, dan uji batas generalisasi terskala."""
    out = []
    for n in sorted(by):
        rs = by[n]
        rad_bd = B * R / math.sqrt(n)
        full = 2 * rad_bd / 1.0 + math.sqrt(math.log(1 / DELTA) / (2 * n))
        gap_s = [r["gap"] / cap for r in rs]
        rad_viol = sum(1 for r in rs if r["rad_hat"] > r["bound_BR_sqrt_n"] + 1e-12)
        gap_viol = sum(1 for g in gap_s if g > full)
        out.append(
            {
                "n": float(n),
                "rad_mean": st.mean(r["rad_hat"] for r in rs),
                "bound_rad": rad_bd,
                "rad_viol": float(rad_viol),
                "gap_mean_scaled": st.mean(gap_s),
                "gap_bound_full": full,
                "gap_viol": float(gap_viol),
                "ulangan": float(len(rs)),
            }
        )
    return out


def loglog_slope(xs: list[float], ys: list[float]) -> float:
    """Kemiringan regresi kuadrat terkecil pada skala log-log."""
    lx = [math.log(x) for x in xs]
    ly = [math.log(y) for y in ys]
    mx, my = st.mean(lx), st.mean(ly)
    num = sum((a - mx) * (b - my) for a, b in zip(lx, ly, strict=True))
    den = sum((a - mx) ** 2 for a in lx)
    return num / den


def main(argv: list[str]) -> int:
    """Titik masuk CLI."""
    path = Path(argv[1]) if len(argv) > 1 else ROOT / "results/tables/exp_linear_bound_raw.csv"
    by = load(path)
    B, R, sigma = 1.0, 1.0, 0.5
    cap = (2 * B * R + 3 * sigma) ** 2
    rows = summarize(by, B, R, cap)
    print("n,ulangan,rad_mean,bound_BR_sqrt_n,rad_viol,gap_mean_scaled,gap_bound_full,gap_viol")
    for r in rows:
        print(
            ",".join(
                f"{r[k]:.6g}"
                for k in [
                    "n",
                    "ulangan",
                    "rad_mean",
                    "bound_rad",
                    "rad_viol",
                    "gap_mean_scaled",
                    "gap_bound_full",
                    "gap_viol",
                ]
            )
        )
    total_rad = int(sum(r["rad_viol"] for r in rows))
    total_gap = int(sum(r["gap_viol"] for r in rows))
    slope = loglog_slope([r["n"] for r in rows], [r["rad_mean"] for r in rows])
    print(f"\nPelanggaran batas Rademacher: {total_rad}")
    print(f"Pelanggaran batas generalisasi (terskala): {total_gap}")
    print(f"Kemiringan log-log rad_mean vs n: {slope:.4f} (teori batas: -0.5)")
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        xs = [r["n"] for r in rows]
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.loglog(xs, [r["rad_mean"] for r in rows], "o-", label="Rademacher empiris (rata-rata)")
        ax.loglog(xs, [r["bound_rad"] for r in rows], "s--", label=r"batas $BR/\sqrt{n}$")
        ax.set_xlabel("n")
        ax.set_ylabel("nilai")
        ax.set_title("Rademacher kelas linear (eksperimen terkontrol)", fontsize=10)
        ax.legend()
        ax.grid(True, which="both", alpha=0.3)
        out = ROOT / "results/figures/rademacher_vs_n.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.tight_layout()
        fig.savefig(out, dpi=120)
        print(f"Grafik disimpan: {out.relative_to(ROOT)}")
    except ImportError:
        print("matplotlib tidak tersedia; grafik dilewati")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
