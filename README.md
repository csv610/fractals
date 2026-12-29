<div align="center">

# AIFractals

**A comprehensive Python library of 188 fractal algorithms across 11 categories, accompanied by a graduate-level LaTeX textbook.**

*Built for exploration, education, and reference.*

[![CI](https://img.shields.io/github/actions/workflow/status/csv610/fractals/ci.yml?branch=main&label=CI)](https://github.com/csv610/fractals/actions)
[![Python](https://img.shields.io/pypi/pyversions/aifractals)](https://pypi.org/project/aifractals/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

</div>

---

## Overview

AIFractals is a well-typed, fully documented Python package that implements over 100 fractal algorithms spanning escape-time fractals, strange attractors, L-systems, iterated function systems, cellular automata, stochastic methods, physics-based simulations, number-theoretic constructions, geometric tilings, 3D fractals, and classical function-based curves.

The project ships with:

- **An installable Python package** (`src/aifractals/`) with a clean public API
- **A command-line interface** for rendering fractals without writing code
- **Analysis utilities** for fractal dimension estimation and Lyapunov exponents
- **A LaTeX textbook** (`book/`) covering the mathematical foundations of all 11 categories
- **A fractal encyclopedia** (`FRACTALS.md`) with history, applications, and facts for every implementation

---

## Quick Start

### Installation

```bash
git clone https://github.com/csv610/fractals.git
cd fractals
pip install -e ".[dev]"
```

Requires **Python >= 3.12** and depends on NumPy and Matplotlib.

### Generate a fractal in three lines

```python
from aifractals.fractals import escape_time

img = escape_time.mandelbrot(h=1000, w=1500, max_iter=256)
```

### Render from the command line

```bash
python -m aifractals                # list all fractals
python -m aifractals mandelbrot     # render a specific fractal
python -m aifractals escape_time    # render an entire category
python -m aifractals all            # render every fractal
```

Rendered images are saved under `~/.aifractals/images` by default. Set
`AIFRACTALS_OUTPUT_DIR` to choose another output directory.

---

## Fractal Categories

| Category | Module | Count | Notable Examples |
|---|---|---|---|
| Escape Time | `escape_time` | 25 | Mandelbrot, Julia, Newton-method basins, Nova, bicomplex slice |
| Attractors | `attractors` | 34 | Lorenz, Henon, Rucklidge, Sprott family, Smale–Williams, Zaslavskii |
| L-Systems | `lsystems` | 18 | Dragon variants, Koch, Wunderlich, Z-order |
| IFS | `ifs` | 22 | Apollonian gasket, Gosper island, rep-tiles, Schottky/Kleinian sets |
| Number Theory | `number_theory` | 18 | Cantor sets and dust, Ulam Spiral, Ford Circles, Stern-Brocot |
| Cellular Automata | `cellular_automata` | 11 | Rules 22/30/90/150, Pascal patterns, Fredkin replicator |
| Stochastic | `stochastic` | 22 | Brownian paths, SLE, percolation, multiplicative cascades |
| Physics | `physics` | 5 | Sandpile, Gray-Scott, Ising Model |
| Tilings & Geometric | `tilings_geometric` | 9 | Penrose, Sierpinski Carpet, Hexaflake, Pentaflake |
| 3D | `threed` + `escape_time` | 17 | Menger and Jerusalem cubes, 3D Vicsek, Apollonian spheres, octahedral fractal |
| Classic | `classic` | 7 | Weierstrass, Takagi, Riemann function, Blancmange |

**Total: 188 implementations**

---

## Library API

```python
from aifractals.fractals import escape_time, attractors, lsystems, ifs
from aifractals.utils import analysis, colormaps
import numpy as np

# Escape-time fractals return 2D NumPy arrays
img = escape_time.julia(c=-0.7 + 0.27015j, h=800, w=800, max_iter=256)

# Attractors return (x, y, z) coordinate arrays
xs, ys, zs = attractors.rossler(a=0.2, b=0.2, c=5.7, n=50000)

# L-systems and IFS return coordinate sequences
coords = lsystems.koch_snowflake(iterations=5)
coords = ifs.barnsley_fern(n=100000, rng=np.random.default_rng(42))

# Analysis utilities
points = np.random.default_rng(0).random((1000, 2))
epsilons, counts, dim = analysis.box_counting(points)
time_series = np.sin(np.linspace(0, 100, 1000))
lyap = analysis.lyapunov_exponent(time_series)
```

### Utilities

| Module | Description |
|---|---|
| `utils.render` | 8 plotting helpers: escape-time, curve, 3D scatter, grid, voxels, and more |
| `utils.colormaps` | Piecewise-linear, logarithmic, cyclic, and histogram-equalized color maps |
| `utils.analysis` | Box-counting dimension, correlation dimension, Lyapunov exponent estimation |

---

## High-Quality Rendering

For publication-quality output:

```bash
python render_hq.py
```

Produces 18 high-resolution images at **300 DPI** (up to 6000 x 4000 px) in the `images/hq/` directory.

---

## Testing

```bash
pytest                            # run all tests
pytest -m "not slow"              # skip slow tests
pytest tests/test_fractals.py     # single file
pytest --cov=aifractals           # with coverage
```

The test suite contains 78 test functions covering outputs, shapes, and edge cases across the fractal modules.

---

## Project Structure

```
AIFractals/
├── src/aifractals/                # Installable package (src layout)
│   ├── fractals/                  # 11 implementation modules
│   │   ├── escape_time.py         #   15 escape-time fractals
│   │   ├── attractors.py          #   34 chaotic attractors and maps
│   │   ├── lsystems.py            #   18 L-system and space-order curves
│   │   ├── ifs.py                 #   12 iterated function systems
│   │   ├── number_theory.py       #   18 number-theoretic fractals
│   │   ├── cellular_automata.py   #   11 cellular automata constructions
│   │   ├── stochastic.py          #   22 stochastic and self-affine constructions
│   │   ├── physics.py             #    5 physics-based models
│   │   ├── tilings_geometric.py   #    9 tilings and geometric fractals
│   │   ├── threed.py              #    6 three-dimensional fractals
│   │   └── classic.py             #    5 classical function-based curves
│   ├── utils/
│   │   ├── render.py              # Shared plotting functions
│   │   ├── colormaps.py           # Color mapping utilities
│   │   └── analysis.py            # Fractal dimension and Lyapunov tools
│   ├── cli.py                     # Command-line interface
│   └── __main__.py                # python -m entry point
├── fractals/                      # Original standalone scripts (116 files)
├── book/                          # LaTeX textbook (13 chapters + appendices)
├── tests/                         # Test suite
├── FRACTALS.md                    # Encyclopedia of every implementation
├── FractalBook.md                 # Full book content in Markdown
├── render_hq.py                   # High-quality image renderer
├── run.py                         # Legacy standalone script runner
└── pyproject.toml                 # Build config and tool settings
```

---

## The Textbook

The `book/` directory contains a complete graduate-level LaTeX textbook:

> *Fractals: From Mathematical Foundations to Computational Practice*

**13 chapters** covering Hausdorff dimension, complex dynamics, L-systems formal language theory, iterated function systems, strange attractors, cellular automata, stochastic fractals, physics-based models, number theory, tilings, 3D constructions, classical functions, and numerical methods. Includes a glossary of 48 terms and a bibliography of 50+ authoritative references (Mandelbrot, Falconer, Barnsley, Milnor, and others).

```bash
cd book
pdflatex aifractals && bibtex aifractals && pdflatex aifractals && pdflatex aifractals
```

The compiled PDF is written to `book/aifractals.pdf` by the commands above. It is a generated build artifact and is not included in the repository.

---

## Continuous Integration

CI runs on every push and pull request to `main`:

- **Linting** with Ruff (line length 120, comprehensive rule set)
- **Testing** with pytest across Python 3.12, 3.13, and 3.14

---

## Development

```bash
pip install -e ".[dev]"
ruff check src/          # lint
ruff format src/         # format
pytest                   # test
```

---

## License

[MIT](LICENSE)
