"""Jalankan eksperimen terkonfigurasi; keluaran ke results/.

Contoh: python scripts/run_experiments.py configs/exp_linear_bound.json
"""

from __future__ import annotations

import sys
from pathlib import Path

from project_package.experiments import Config, run_experiment

ROOT = Path(__file__).resolve().parent.parent


def main(argv: list[str]) -> int:
    """Titik masuk CLI."""
    if len(argv) != 2:
        print("Pemakaian: python scripts/run_experiments.py <config.json>", file=sys.stderr)
        return 2
    cfg = Config.from_json(Path(argv[1]))
    rows = run_experiment(cfg, ROOT / "results" / "tables")
    print(f"Selesai: {len(rows)} baris untuk {cfg.nama}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
