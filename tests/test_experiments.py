"""Uji eksperimen: reproducibility, validasi konfigurasi, dan batas Rademacher pada data kecil."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest

from project_package.experiments import Config, run_one_replicate, sample_ball, squared_loss


def _cfg(**over: object) -> Config:
    base: dict[str, object] = dict(
        nama="uji",
        seed=1,
        n_list=[10],
        d=3,
        B=1.0,
        R_target=1.0,
        noise_sigma=0.5,
        ulangan=2,
        n_test=200,
        mc_draws_rademacher=500,
    )
    base.update(over)
    return Config(**base)  # type: ignore[arg-type]


def test_sample_ball_inside_radius() -> None:
    """Semua sampel berada di dalam bola berjari-jari R."""
    rng = np.random.default_rng(0)
    x = sample_ball(rng, 500, 4, 2.0)
    assert np.all(np.linalg.norm(x, axis=1) <= 2.0 + 1e-12)


def test_squared_loss_is_capped() -> None:
    """Loss yang dipotong tidak melebihi cap dan tidak negatif."""
    pred = np.array([0.0, 10.0])
    y = np.array([0.0, 0.0])
    out = squared_loss(pred, y, cap=5.0)
    np.testing.assert_allclose(out, [0.0, 5.0])


def test_replicate_is_reproducible_with_same_seed() -> None:
    """Seed sama menghasilkan keluaran identik (reproducibility)."""
    cfg = _cfg()
    a = run_one_replicate(cfg, 20, np.random.default_rng(123))
    b = run_one_replicate(cfg, 20, np.random.default_rng(123))
    assert a == b


def test_rademacher_empirical_below_bound_on_small_grid() -> None:
    """Estimasi Monte Carlo tidak melewati BR/sqrt(n) lebih dari toleransi MC kecil."""
    cfg = _cfg(mc_draws_rademacher=4000)
    row = run_one_replicate(cfg, 50, np.random.default_rng(7))
    assert row["rad_hat"] <= row["bound_BR_sqrt_n"] + 1e-2


def test_config_rejects_invalid_values(tmp_path: Path) -> None:
    """Konfigurasi tidak valid ditolak saat dimuat dari JSON."""
    bad = {
        "nama": "x",
        "seed": 1,
        "n_list": [10],
        "d": 0,
        "B": 1.0,
        "R_target": 1.0,
        "noise_sigma": 0.1,
        "ulangan": 1,
        "n_test": 10,
        "mc_draws_rademacher": 10,
    }
    p = tmp_path / "bad.json"
    p.write_text(json.dumps(bad), encoding="utf-8")
    with pytest.raises(ValueError):
        Config.from_json(p)


def test_config_loads_project_file() -> None:
    """Konfigurasi proyek dapat dimuat dan nilainya sesuai dokumen."""
    p = Path(__file__).resolve().parent.parent / "configs" / "exp_linear_bound.json"
    cfg = Config.from_json(p)
    assert cfg.seed == 20261221
    assert cfg.n_list == [10, 20, 50, 100, 200, 500]
