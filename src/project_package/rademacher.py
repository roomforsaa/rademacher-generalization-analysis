"""Kompleksitas Rademacher empiris: enumerasi eksak dan estimasi Monte Carlo.

Notasi mengikuti docs/mathematical_foundations.md (Definisi 1.1, Proposisi 2.1–2.2).
"""

from __future__ import annotations

from collections.abc import Callable
from itertools import product

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]
Hypothesis = Callable[[FloatArray], FloatArray]
MAX_EXACT_N = 20


def sign_vectors(n: int) -> FloatArray:
    """Semua 2^n vektor tanda {-1,+1}^n sebagai matriks (2^n, n).

    Raises:
        ValueError: jika n < 1 atau n > MAX_EXACT_N (untuk menghindari memori berlebih).
    """
    if n < 1 or n > MAX_EXACT_N:
        raise ValueError(f"n harus dalam 1..{MAX_EXACT_N}")
    return np.array(list(product((-1.0, 1.0), repeat=n)), dtype=np.float64)


def empirical_rademacher_exact(
    values: FloatArray,
) -> float:
    """Kompleksitas Rademacher empiris eksak untuk kelas hingga.

    Args:
        values: matriks (m, n) dengan values[j, i] = f_j(x_i), m = |F|.

    Returns:
        (1/n) E_sigma max_j sum_i sigma_i f_j(x_i), dihitung dengan enumerasi 2^n tanda.

    Raises:
        ValueError: jika bentuk tidak 2D atau kelas kosong.
    """
    if values.ndim != 2:
        raise ValueError("values harus berbentuk (m, n)")
    m, n = values.shape
    if m < 1:
        raise ValueError("kelas tidak boleh kosong")
    signs = sign_vectors(n)  # (2^n, n)
    # scores[s, j] = sum_i signs[s, i] * values[j, i]
    scores = signs @ values.T  # (2^n, m)
    return float(np.mean(np.max(scores, axis=1)) / n)


def empirical_rademacher_mc(
    values: FloatArray,
    n_draws: int,
    rng: np.random.Generator,
) -> tuple[float, float]:
    """Estimasi Monte Carlo kompleksitas Rademacher empiris.

    Args:
        values: matriks (m, n) seperti di empirical_rademacher_exact.
        n_draws: jumlah vektor tanda acak (>= 2).
        rng: generator acak (seed tetap di pemanggil).

    Returns:
        (estimasi, standar error) dari rata-rata sampel.

    Raises:
        ValueError: jika n_draws < 2 atau bentuk values salah.
    """
    if n_draws < 2:
        raise ValueError("n_draws harus >= 2")
    if values.ndim != 2:
        raise ValueError("values harus berbentuk (m, n)")
    _, n = values.shape
    sig = rng.choice(np.array([-1.0, 1.0]), size=(n_draws, n))
    scores = sig @ values.T
    per_draw = np.max(scores, axis=1) / n
    est = float(np.mean(per_draw))
    se = float(np.std(per_draw, ddof=1) / np.sqrt(n_draws))
    return est, se


def linear_class_rademacher_bound(B: float, R: float, n: int) -> float:
    """Batas atas Proposisi 2.1: B R / sqrt(n).

    Raises:
        ValueError: jika B < 0, R < 0, atau n < 1.
    """
    if B < 0 or R < 0 or n < 1:
        raise ValueError("B, R >= 0 dan n >= 1 diperlukan")
    return B * R / float(np.sqrt(n))


def linear_class_rademacher_exact_unit_ball(X: FloatArray, B: float) -> float:
    """Nilai eksak kelas linear: (B/n) E_sigma || sum_i sigma_i x_i ||_2.

    Ini adalah ekspresi tertutup dari sup atas bola ||w||<=B (lihat bukti Proposisi 2.1).
    Nilai E_sigma dihitung dengan enumerasi 2^n tanda.

    Args:
        X: matriks (n, d) berisi sampel x_i sebagai baris.
        B: radius norma bobot.

    Returns:
        Nilai eksak (dihitung enumerasi).

    Raises:
        ValueError: jika bentuk X salah atau n > MAX_EXACT_N.
    """
    if X.ndim != 2:
        raise ValueError("X harus berbentuk (n, d)")
    n = X.shape[0]
    signs = sign_vectors(n)  # (2^n, n)
    vecs = signs @ X  # (2^n, d): sum_i sigma_i x_i
    norms = np.linalg.norm(vecs, axis=1)
    return float(B / n * np.mean(norms))
