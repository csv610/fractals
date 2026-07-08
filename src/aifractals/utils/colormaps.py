"""Color mapping utilities for fractal visualization.

Provides functions for mapping iteration counts and density values
to RGB colors, including linear, logarithmic, cyclic, and histogram-equalized
transforms. These are the building blocks behind the color plates
discussed in Chapter 13.
"""

from __future__ import annotations

import numpy as np


def linear_map(
    values: np.ndarray,
    stops: list[tuple[float, tuple[float, float, float]]],
) -> np.ndarray:
    """Map scalar values to RGB via piecewise-linear color stops.

    Each stop is ``(position, (r, g, b))`` with positions in [0,1].
    Values outside [0,1] are clamped.  Positions must be increasing.

    Args:
        values: 1-D or 2-D array of scalar values (will be normalized
            to [0,1] internally if not already).
        stops: List of (position, (r,g,b)) tuples defining the gradient.

    Returns:
        float array of shape ``(*values.shape, 3)`` with channels in [0,1].
    """
    values = np.asarray(values, dtype=np.float64)
    vmin, vmax = values.min(), values.max()
    if vmax > vmin:
        norm = (values - vmin) / (vmax - vmin)
    else:
        norm = np.zeros_like(values)
    norm = np.clip(norm, 0.0, 1.0)

    pos = np.array([s[0] for s in stops])
    rgb = np.array([s[1] for s in stops])

    idx = np.searchsorted(pos, norm, side="right") - 1
    idx = np.clip(idx, 0, len(stops) - 2)

    t = (norm - pos[idx]) / (pos[idx + 1] - pos[idx] + 1e-16)
    t = np.clip(t[:, None] if norm.ndim == 1 else t[..., None], 0.0, 1.0)

    out = rgb[idx] + t * (rgb[idx + 1] - rgb[idx])
    return out


def log_map(
    values: np.ndarray,
    stops: list[tuple[float, tuple[float, float, float]]] | None = None,
) -> np.ndarray:
    """Log-scale values then map through a gradient.

    Applies ``log(1 + value)`` before normalizing and passing to
    :func:`linear_map`.  This compresses the dynamic range of
    high-dynamic-range fractal data (e.g. Buddhabrot histograms).

    Args:
        values: 1-D or 2-D array of positive scalar values.
        stops: Color stops passed to :func:`linear_map`.  Defaults to
            a perceptually uniform black-to-white gradient.

    Returns:
        float array of shape ``(*values.shape, 3)``.
    """
    if stops is None:
        stops = [(0.0, (0.0, 0.0, 0.0)), (1.0, (1.0, 1.0, 1.0))]
    logged = np.log1p(np.maximum(values, 0.0))
    return linear_map(logged, stops)


def cyclic_palette(
    values: np.ndarray,
    phase_shift: float = 0.0,
    freq: float = 1.0,
) -> np.ndarray:
    """Map scalar values to RGB using a smooth sine-based cyclic palette.

    The three colour channels are sine waves 120 degrees apart,
    producing a smooth rainbow cycle that repeats every period.
    This is useful for escape-time fractals where fine boundary
    structure is revealed by repeated colour cycles.

    Args:
        values: 1-D or 2-D array of scalar values (typically iteration
            counts or normalized distances).
        phase_shift: Global phase offset in radians.
        freq: Frequency multiplier  ---  values > 1 create additional
            colour cycles over the data range.

    Returns:
        float array of shape ``(*values.shape, 3)`` with channels in [0,1].
    """
    vmin, vmax = values.min(), values.max()
    if vmax > vmin:
        phi = (values - vmin) / (vmax - vmin) * 2 * np.pi * freq + phase_shift
    else:
        phi = np.zeros_like(values, dtype=np.float64)

    r = 0.5 + 0.5 * np.sin(phi)
    g = 0.5 + 0.5 * np.sin(phi + 2 * np.pi / 3)
    b = 0.5 + 0.5 * np.sin(phi + 4 * np.pi / 3)

    return np.stack([r, g, b], axis=-1)


def histogram_equalize(
    image: np.ndarray,
    bins: int = 256,
) -> np.ndarray:
    """Apply histogram equalization to a single-channel image.

    The transformation spreads out the most frequent intensity values,
    enhancing contrast in regions where the original has narrow peaks.
    This is especially useful for Buddhabrot and Nebulabrot renders
    where most of the density is concentrated in a small range.

    Args:
        image: 2-D array of scalar values.
        bins: Number of histogram bins for the cumulative distribution.

    Returns:
        2-D float array of the same shape with values in [0,1].
    """
    flat = image.ravel()
    hist, edges = np.histogram(flat, bins=bins, density=True)
    cdf = np.cumsum(hist)
    cdf = cdf / cdf[-1]

    digitized = np.digitize(flat, edges[1:], right=True)
    equalized = cdf[np.clip(digitized, 0, bins - 1)]
    return equalized.reshape(image.shape)


def gradient_stops(cmap_name: str, n: int = 256) -> list[tuple[float, tuple[float, float, float]]]:
    """Sample a Matplotlib colormap into a list of colour stops.

    Useful for converting a familiar Matplotlib colormap (``'inferno'``,
    ``'viridis'``, ``'twilight'``, etc.) into the stop format expected
    by :func:`linear_map`.

    Args:
        cmap_name: Name of a registered Matplotlib colormap.
        n: Number of stops to sample (higher = smoother).

    Returns:
        List of ``(position, (r, g, b))`` tuples.
    """
    import matplotlib.cm as cm

    cmap = cm.get_cmap(cmap_name)
    pos = np.linspace(0, 1, n)
    stops: list[tuple[float, tuple[float, float, float]]] = []
    for p in pos:
        r, g, b, _ = cmap(p)
        stops.append((float(p), (float(r), float(g), float(b))))
    return stops
