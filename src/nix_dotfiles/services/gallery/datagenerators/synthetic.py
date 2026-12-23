"""Seeded synthetic data for the gallery charts. Same seed, same plots."""

from dataclasses import dataclass

import numpy as np
import pandas as pd

SEED = 7


def time_series(n_series: int = 6, n: int = 120, seed: int = SEED) -> pd.DataFrame:
    """Wide frame of random walks indexed by date; six series fill the colour cycle."""
    rng = np.random.default_rng(seed)
    steps = rng.normal(0.1, 1.0, size=(n, n_series))
    walks = steps.cumsum(axis=0) + np.arange(n_series) * 4
    index = pd.date_range("2026-01-01", periods=n, freq="D", name="date")
    columns = [f"Series {chr(ord('A') + i)}" for i in range(n_series)]
    return pd.DataFrame(walks, index=index, columns=columns)


def categories(n_groups: int = 5, n_series: int = 3, seed: int = SEED) -> pd.DataFrame:
    """Long frame (group, series, value) for bars, pies and stacked areas."""
    rng = np.random.default_rng(seed)
    groups = ["North", "South", "East", "West", "Central", "Overseas", "Online"]
    rows = [
        {"group": group, "series": f"{year}", "value": float(rng.uniform(10, 60))}
        for group in groups[:n_groups]
        for year in range(2024, 2024 + n_series)
    ]
    return pd.DataFrame(rows)


def clusters(n_clusters: int = 4, n: int = 300, seed: int = SEED) -> pd.DataFrame:
    """Gaussian blobs: x, y and a cluster label."""
    rng = np.random.default_rng(seed)
    centres = rng.uniform(-6, 6, size=(n_clusters, 2))
    labels = rng.integers(0, n_clusters, size=n)
    points = centres[labels] + rng.normal(0, 1.1, size=(n, 2))
    return pd.DataFrame(
        {
            "x": points[:, 0],
            "y": points[:, 1],
            "cluster": [f"Cluster {label + 1}" for label in labels],
            "size": rng.uniform(5, 30, size=n),
        }
    )


def distributions(n_series: int = 3, n: int = 1000, seed: int = SEED) -> pd.DataFrame:
    """Long frame (series, value): normal, skewed and bimodal samples."""
    rng = np.random.default_rng(seed)
    samplers = [
        ("Normal", lambda: rng.normal(0, 1, n)),
        ("Skewed", lambda: rng.gamma(2.0, 0.8, n) - 1.5),
        (
            "Bimodal",
            lambda: np.concatenate(
                [rng.normal(-2, 0.6, n // 2), rng.normal(1.8, 0.8, n - n // 2)]
            ),
        ),
        ("Wide", lambda: rng.normal(0.5, 2.0, n)),
    ]
    frames = [
        pd.DataFrame({"series": name, "value": sample()})
        for name, sample in samplers[:n_series]
    ]
    return pd.concat(frames, ignore_index=True)


@dataclass(frozen=True)
class Surface:
    x: np.ndarray  # 1-D, length n
    y: np.ndarray  # 1-D, length n
    z: np.ndarray  # 2-D, shape (n, n), indexed [y, x]


def surface(n: int = 60, seed: int = SEED) -> Surface:
    """A smooth field (sum of Gaussian bumps plus a ripple) for heatmaps and contours."""
    rng = np.random.default_rng(seed)
    x = np.linspace(-3, 3, n)
    y = np.linspace(-3, 3, n)
    xx, yy = np.meshgrid(x, y)
    z = np.zeros_like(xx)
    for cx, cy, height, width in zip(
        rng.uniform(-2, 2, 4),
        rng.uniform(-2, 2, 4),
        rng.uniform(0.5, 1.5, 4),
        rng.uniform(0.6, 1.2, 4),
        strict=True,
    ):
        z += height * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * width**2))
    z += 0.1 * np.sin(2 * xx) * np.cos(2 * yy)
    return Surface(x=x, y=y, z=z)
