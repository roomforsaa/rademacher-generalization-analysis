"""Uji untuk kompleksitas Rademacher (Fase 3)."""

from __future__ import annotations

import numpy as np
import pytest

from project_package.classes import linear_predictions, project_to_l2_ball
from project_package.rademacher import (
    empirical_rademacher_exact,
    empirical_rademacher_mc,
    linear_class_rademacher_bound,
    linear_class_rademacher_exact_unit_ball,
    sign_vectors,
)


def test_sign_vectors_count_and_values() -> None:
    """2^n vektor tanda, semua +-1."""
    s = sign_vectors(3)
    assert s.shape == (8, 3)
    assert set(np.unique(s)) == {-1.0, 1.0}


def test_manual_case_finite_class_n2() -> None:
    """Perhitungan tangan 01: n=2, x=(1,2), F={x, -x} memberi 1."""
    values = np.array([[1.0, 2.0], [-1.0, -2.0]])
    assert empirical_rademacher_exact(values) == pytest.approx(1.0, abs=1e-12)


def test_exact_is_nonnegative_and_bounded_by_sup_norm() -> None:
    """Untuk kelas hingga, 0 <= R_hat <= max_j,i |f_j(x_i)|, karena |sum sigma f|/n <= max |f|."""
    rng = np.random.default_rng(42)
    values = rng.normal(size=(5, 6))
    r = empirical_rademacher_exact(values)
    assert r >= 0.0
    assert r <= float(np.max(np.abs(values))) + 1e-12


def test_singleton_class_has_zero_mean_complexity_sign() -> None:
    """Satu fungsi f: R_hat = (1/n) E|sum sigma f(x_i)| >= 0, dan 0 jika f = 0."""
    values = np.zeros((1, 4))
    assert empirical_rademacher_exact(values) == pytest.approx(0.0, abs=1e-12)


def test_mc_matches_exact_within_error() -> None:
    """Monte Carlo harus dekat dengan enumerasi eksak (validasi, bukan bukti)."""
    rng = np.random.default_rng(2026)
    values = rng.normal(size=(4, 10))
    exact = empirical_rademacher_exact(values)
    est, se = empirical_rademacher_mc(values, n_draws=200_000, rng=np.random.default_rng(7))
    assert abs(est - exact) < 5 * se + 1e-3


def test_linear_bound_manual_case_tight() -> None:
    """Perhitungan tangan 02: x1=(1,0), x2=(0,1), B=1, R=1: eksak = batas = sqrt(2)/2."""
    X = np.array([[1.0, 0.0], [0.0, 1.0]])
    exact = linear_class_rademacher_exact_unit_ball(X, B=1.0)
    bound = linear_class_rademacher_bound(B=1.0, R=1.0, n=2)
    assert exact == pytest.approx(np.sqrt(2) / 2, abs=1e-12)
    assert bound == pytest.approx(np.sqrt(2) / 2, abs=1e-12)


def test_linear_exact_never_exceeds_bound() -> None:
    """Proposisi 2.1: eksak <= BR/sqrt(n) untuk sampel acak dengan ||x_i|| <= R."""
    rng = np.random.default_rng(5)
    for _ in range(20):
        n, d = 8, 3
        X = rng.normal(size=(n, d))
        R = float(np.max(np.linalg.norm(X, axis=1)))
        B = 1.7
        exact = linear_class_rademacher_exact_unit_ball(X, B)
        assert exact <= linear_class_rademacher_bound(B, R, n) + 1e-12


def test_projection_reduces_norm_and_keeps_inside() -> None:
    """Proyeksi ke bola: hasil di dalam bola dan tidak mengubah titik di dalam."""
    w = np.array([3.0, 4.0])
    p = project_to_l2_ball(w, 1.0)
    assert np.linalg.norm(p) == pytest.approx(1.0)
    inside = np.array([0.1, 0.2])
    np.testing.assert_allclose(project_to_l2_ball(inside, 1.0), inside)


def test_linear_predictions_shape() -> None:
    """Prediksi linear untuk setiap sampel."""
    X = np.eye(3)
    w = np.array([1.0, 2.0, 3.0])
    np.testing.assert_allclose(linear_predictions(w, X), w)


@pytest.mark.parametrize("bad", [0, 21])
def test_exact_rejects_out_of_range_n(bad: int) -> None:
    """n di luar rentang ditolak."""
    with pytest.raises(ValueError):
        sign_vectors(bad)


def test_mc_rejects_too_few_draws() -> None:
    """Monte Carlo butuh minimal 2 draw untuk standar error."""
    with pytest.raises(ValueError):
        empirical_rademacher_mc(np.zeros((1, 2)), n_draws=1, rng=np.random.default_rng(0))
