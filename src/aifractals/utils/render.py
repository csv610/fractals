"""Shared rendering utilities for fractal visualization."""

from __future__ import annotations

import os
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import numpy as np


def setup_backend(backend: str = "Agg") -> None:
    """Set matplotlib backend.

    Args:
        backend: Name of the matplotlib backend to use.
    """
    matplotlib.use(backend)


def save_figure(
    path: str | Path,
    dpi: int = 200,
    bbox_inches: str = "tight",
    tight_layout: bool = True,
) -> None:
    """Save figure.

    Args:
        path: Destination file path.
        dpi: Output resolution in dots per inch.
        bbox_inches: Bounding box setting for savefig.
        tight_layout: Whether to call plt.tight_layout() before saving.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if tight_layout:
        plt.tight_layout()
    plt.savefig(path, dpi=dpi, bbox_inches=bbox_inches)
    plt.close()


def plot_escape_time(
    data: np.ndarray,
    extent: tuple[float, float, float, float],
    title: str = "",
    cmap: str = "inferno",
    figsize: tuple[float, float] = (12, 8),
    colorbar: bool = False,
) -> None:
    """Plot escape-time.

    Args:
        data: 2D array of iteration counts.
        extent: (xmin, xmax, ymin, ymax) bounding box.
        title: Plot title.
        cmap: Matplotlib colormap name.
        figsize: (width, height) of the figure in inches.
        colorbar: Whether to show a colour bar.
    """
    plt.figure(figsize=figsize)
    plt.imshow(data, cmap=cmap, extent=extent, aspect="auto")
    if colorbar:
        plt.colorbar(label="Iterations")
    if title:
        plt.title(title)
    plt.xlabel("Re")
    plt.ylabel("Im")
    plt.tight_layout()


def plot_curve(
    xs: np.ndarray,
    ys: np.ndarray,
    title: str = "",
    figsize: tuple[float, float] = (10, 10),
    linewidth: float = 0.5,
    color: str = "b-",
    fill: bool = False,
    fill_color: str = "steelblue",
    fill_alpha: float = 0.5,
) -> None:
    """Plot curve.

    Args:
        xs: 1D array of x-coordinates.
        ys: 1D array of y-coordinates.
        title: Plot title.
        figsize: (width, height) of the figure in inches.
        linewidth: Width of the plotted line.
        color: Matplotlib line style string.
        fill: Whether to fill the interior of the curve.
        fill_color: Fill colour.
        fill_alpha: Fill opacity.
    """
    plt.figure(figsize=figsize)
    if fill:
        plt.fill(xs, ys, color=fill_color, alpha=fill_alpha)
    plt.plot(xs, ys, color, linewidth=linewidth)
    if title:
        plt.title(title)
    plt.axis("equal")
    plt.axis("off")
    plt.tight_layout()


def plot_attractor_3d(
    xs: np.ndarray,
    ys: np.ndarray,
    zs: np.ndarray,
    title: str = "",
    figsize: tuple[float, float] = (12, 10),
    linewidth: float = 0.3,
    color: str = "steelblue",
) -> None:
    """Plot 3D attractor.

    Args:
        xs: 1D array of x-coordinates.
        ys: 1D array of y-coordinates.
        zs: 1D array of z-coordinates.
        title: Plot title.
        figsize: (width, height) of the figure in inches.
        linewidth: Width of the plotted line.
        color: Line colour string.
    """
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection="3d")
    ax.plot(xs, ys, zs, linewidth=linewidth, color=color)
    if title:
        ax.set_title(title)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    plt.tight_layout()


def plot_scatter(
    xs: np.ndarray,
    ys: np.ndarray,
    title: str = "",
    figsize: tuple[float, float] = (10, 10),
    markersize: float = 0.1,
    color: str = "steelblue",
    cmap: str | None = None,
    extent: tuple[float, float, float, float] | None = None,
    axis_off: bool = True,
) -> None:
    """Plot scatter.

    Args:
        xs: 1D array of x-coordinates.
        ys: 1D array of y-coordinates.
        title: Plot title.
        figsize: (width, height) of the figure in inches.
        markersize: Size of scatter markers.
        color: Marker colour.
        cmap: Optional colormap for colour-mapped scatter.
        extent: Optional (xmin, xmax, ymin, ymax) limits.
        axis_off: Whether to hide axes.
    """
    plt.figure(figsize=figsize)
    if cmap:
        plt.scatter(xs, ys, s=markersize, c=color, cmap=cmap, marker=".")
    else:
        plt.plot(xs, ys, ",", markersize=markersize, color=color)
    if title:
        plt.title(title)
    if extent:
        plt.xlim(extent[0], extent[1])
        plt.ylim(extent[2], extent[3])
    if axis_off:
        plt.axis("off")
    plt.axis("equal")
    plt.tight_layout()


def plot_grid(
    grid: np.ndarray,
    title: str = "",
    figsize: tuple[float, float] = (10, 10),
    cmap: str = "binary",
    interpolation: str = "none",
    axis_off: bool = True,
) -> None:
    """Plot grid.

    Args:
        grid: 2D numpy array to display.
        title: Plot title.
        figsize: (width, height) of the figure in inches.
        cmap: Matplotlib colormap name.
        interpolation: Image interpolation method.
        axis_off: Whether to hide axes.
    """
    plt.figure(figsize=figsize)
    plt.imshow(grid, cmap=cmap, interpolation=interpolation)
    if title:
        plt.title(title)
    if axis_off:
        plt.axis("off")
    plt.tight_layout()


def plot_lines(
    lines: list[tuple[float, float, float, float]],
    title: str = "",
    figsize: tuple[float, float] = (10, 10),
    linewidth: float = 0.5,
    color: str = "b-",
) -> None:
    """Plot line segments.

    Args:
        lines: List of (x1, y1, x2, y2) line segment tuples.
        title: Plot title.
        figsize: (width, height) of the figure in inches.
        linewidth: Width of the plotted lines.
        color: Matplotlib line style string.
    """
    plt.figure(figsize=figsize)
    for x1, y1, x2, y2 in lines:
        plt.plot([x1, x2], [y1, y2], color, linewidth=linewidth)
    if title:
        plt.title(title)
    plt.axis("equal")
    plt.axis("off")
    plt.tight_layout()


def plot_voxels(
    voxels: np.ndarray,
    title: str = "",
    figsize: tuple[float, float] = (10, 10),
    facecolor: str = "steelblue",
    alpha: float = 0.5,
) -> None:
    """Plot voxels.

    Args:
        voxels: 3D boolean voxel array.
        title: Plot title.
        figsize: (width, height) of the figure in inches.
        facecolor: Colour of the voxel faces.
        alpha: Opacity of the voxels.
    """
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection="3d")
    ax.voxels(voxels, edgecolor="grey", linewidth=0.1, facecolor=facecolor, alpha=alpha)
    if title:
        ax.set_title(title)
    ax.set_box_aspect((1, 1, 1))
    ax.axis("off")
    plt.tight_layout()
