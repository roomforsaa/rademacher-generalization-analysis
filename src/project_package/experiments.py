"""Eksperimen terkontrol: batas Rademacher vs galat generalisasi empiris (kelas linear, B-bounded).

Semua keluaran bersifat reproducible: seed tetap, konfigurasi dari JSON.
Ini bukti numerik, bukan bukti matematis.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from numpy.typing import NDArray

from project_package.classes import project_to_l2_ball
from project_package.rademacher import (
    linear_class_rademacher_bound,
)

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class Config:
    """Konfigurasi eksperimen; diisi dari file JSON."""

    nama: str
    seed: int
    n_list: list[int]
    d: int
    B: float
    R_target: float
    noise_sigma: float
    ulangan: int
    n_test: int
    mc_draws_rademacher: int

    @staticmethod
    def from_json(path: Path) -> Config:
        """Muat konfigurasi dari JSON dan validasi dasar."""
        raw = json.loads(path.read_text(encoding="utf-8"))
        cfg = Config(
            nama=raw["nama"],
            seed=int(raw["seed"]),
            n_list=[int(v) for v in raw["n_list"]],
            d=int(raw["d"]),
            B=float(raw["B"]),
            R_target=float(raw["R_target"]),
            noise_sigma=float(raw["noise_sigma"]),
            ulangan=int(raw["ulangan"]),
            n_test=int(raw["n_test"]),
            mc_draws_rademacher=int(raw["mc_draws_rademacher"]),
        )
        if cfg.d < 1 or cfg.B <= 0 or cfg.R_target <= 0 or cfg.ulangan < 1:
            raise ValueError("konfigurasi tidak valid")
        return cfg


def sample_ball(rng: np.random.Generator, n: int, d: int, R: float) -> FloatArray:
    """Sampel seragam pada bola berjari-jari R di R^d."""
    g = rng.normal(size=(n, d))
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    radii = R * rng.uniform(size=(n, 1)) ** (1.0 / d)
    return g * radii


def squared_loss(pred: FloatArray, y: FloatArray, cap: float) -> FloatArray:
    """Loss kuadrat yang dibatasi ke [0, cap] agar sesuai asumsi batas loss."""
    return np.minimum((pred - y) ** 2, cap)


def run_one_replicate(cfg: Config, n: int, rng: np.random.Generator) -> dict[str, float]:
    """Satu ulangan: latih ERM dengan kendala norma (proyeksi), ukur gap dan batas."""
    w_star = rng.normal(size=cfg.d)
    w_star = cfg.B * w_star / np.linalg.norm(w_star)
    X = sample_ball(rng, n, cfg.d, cfg.R_target)
    y = X @ w_star + rng.normal(scale=cfg.noise_sigma, size=n)

    # ERM kendala norma: least squares lalu proyeksi ke bola B (estimasi sederhana,
    # bukan minimizer global untuk loss terpotong).
    w_hat, *_ = np.linalg.lstsq(X, y, rcond=None)
    w_hat = project_to_l2_ball(w_hat, cfg.B)

    cap = (2.0 * cfg.B * cfg.R_target + 3.0 * cfg.noise_sigma) ** 2
    train_loss = float(np.mean(squared_loss(X @ w_hat, y, cap)))

    X_te = sample_ball(rng, cfg.n_test, cfg.d, cfg.R_target)
    y_te = X_te @ w_star + rng.normal(scale=cfg.noise_sigma, size=cfg.n_test)
    test_loss = float(np.mean(squared_loss(X_te @ w_hat, y_te, cap)))

    gap = test_loss - train_loss

    # Kompleksitas Rademacher empiris dari kelas yang diinduksi oleh (X, B), dengan MC.
    # Kelas linear ||w||<=B: nilai eksak = (B/n) E||sum sigma_i x_i||; dihitung MC untuk n besar.
    sig = rng.choice(np.array([-1.0, 1.0]), size=(cfg.mc_draws_rademacher, n))
    norms = np.linalg.norm(sig @ X, axis=1)
    rad_hat = float(cfg.B / n * np.mean(norms))

    bound = linear_class_rademacher_bound(cfg.B, cfg.R_target, n)
    return {
        "n": float(n),
        "train_loss": train_loss,
        "test_loss": test_loss,
        "gap": gap,
        "rad_hat": rad_hat,
        "bound_BR_sqrt_n": bound,
    }


def run_experiment(cfg: Config, out_dir: Path) -> list[dict[str, float]]:
    """Jalankan seluruh grid dan simpan hasil mentah ke CSV."""
    out_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, float]] = []
    master = np.random.default_rng(cfg.seed)
    for n in cfg.n_list:
        for u in range(cfg.ulangan):
            rng = np.random.default_rng(master.integers(0, 2**32 - 1))
            row = run_one_replicate(cfg, n, rng)
            row["ulangan"] = float(u)
            rows.append(row)
    cols = ["n", "ulangan", "train_loss", "test_loss", "gap", "rad_hat", "bound_BR_sqrt_n"]
    lines = [",".join(cols)]
    for r in rows:
        lines.append(",".join(f"{r[c]:.10g}" for c in cols))
    (out_dir / f"{cfg.nama}_raw.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out_dir / f"{cfg.nama}_config.json").write_text(
        json.dumps(asdict(cfg), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return rows
