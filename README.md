# AIFractals

A comprehensive, well-typed Python library of fractal algorithms — 103 implementations across 11 categories. Built for exploration, education, and reference.

## Installation

```bash
pip install -e ".[dev]"
```

## Usage

### As a library

```python
import numpy as np
from aifractals.fractals import escape_time, attractors

# Compute the Mandelbrot set
img = escape_time.mandelbrot(h=1000, w=1500, max_iter=256)

# Generate the Lorenz attractor
xs, ys, zs = attractors.lorenz(sigma=10, rho=28, beta=8/3, dt=0.01, n_steps=10000)
```

### CLI

```bash
# List available fractals
python -m aifractals

# Render all fractals
python -m aifractals all

# Render a single category
python -m aifractals escape_time

# Render a specific fractal
python -m aifractals mandelbrot
```

### Original standalone scripts

The original standalone scripts remain in `fractals/` and work as before:

```bash
python fractals/escape_time/mandelbrot.py
python run.py all
```

## Fractal Categories

| Category | Count | Description |
|---|---|---|
| `escape_time` | 16 | Mandelbrot, Julia, Burning Ship, Newton, etc. |
| `attractors` | 17 | Lorenz, Rossler, Henon, de Jong, Flame, etc. |
| `lsystems` | 14 | Dragon, Koch, Hilbert, Gosper, etc. |
| `ifs` | 11 | Barnsley Fern, Sierpinski, Apollonian, etc. |
| `number_theory` | 13 | Cantor, Ulam Spiral, Ford Circles, etc. |
| `cellular_automata` | 5 | Game of Life, Langton's Ant, Rule 30, etc. |
| `stochastic` | 5 | Plasma, DLA, Fractional Brownian Motion, etc. |
| `physics` | 5 | Sandpile, Gray-Scott, Ising Model, etc. |
| `tilings_geometric` | 7 | Penrose, Sierpinski Carpet, Hexaflake, etc. |
| `3d` | 6 | Menger Sponge, Koch Tetrahedron, etc. |
| `classic` | 4 | Weierstrass, Blancmange, Logistic Map, etc. |

## Testing

```bash
pytest                          # all tests
pytest -m "not slow"            # fast tests only
pytest tests/test_fractals.py   # single file
```

## Project Structure

```
src/aifractals/                 # Installable package
├── fractals/                   # Fractal implementations
│   ├── escape_time.py
│   ├── attractors.py
│   └── ...
├── utils/
│   └── render.py               # Shared rendering helpers
├── cli.py                      # Command-line interface
└── __main__.py                 # python -m entry point
fractals/                       # Original standalone scripts
images/                         # Generated output
tests/                          # Test suite
FRACTALS.md                     # Fractal encyclopedia
```

## License

MIT
