"""Kelas fungsi kecil untuk eksperimen: linear dengan kendala norma."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def project_to_l2_ball(w: FloatArray, B: float) -> FloatArray:
    """Proyeksi Euclidean ke bola {||w||_2 <= B}.

    Raises:
        ValueError: jika B < 0.
    """
    if B < 0:
        raise ValueError("B harus >= 0")
    norm = float(np.linalg.norm(w))
    if norm <= B or norm == 0.0:
        return w.copy()
    return w * (B / norm)


def linear_predictions(w: FloatArray, X: FloatArray) -> FloatArray:
    """Prediksi f(x_i) = w^T x_i untuk setiap baris X."""
    return X @ w
