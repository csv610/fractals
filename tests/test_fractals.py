"""Tests for all fractal modules."""

from __future__ import annotations

import numpy as np
import pytest

from aifractals.fractals import (
    attractors,
    cellular_automata,
    classic,
    escape_time,
    ifs,
    lsystems,
    number_theory,
    physics,
    stochastic,
    threed,
    tilings_geometric,
)


def test_escape_time_mandelbrot() -> None:
    img = escape_time.mandelbrot(100, 150, max_iter=50)
    assert img.shape == (100, 150)
    assert img.dtype == np.int32 or img.dtype == np.int64
    assert img.min() >= 0
    assert img.max() <= 50


def test_escape_time_julia() -> None:
    img = escape_time.julia(100, 100, max_iter=50)
    assert img.shape == (100, 100)


def test_escape_time_burning_ship() -> None:
    img = escape_time.burning_ship(80, 100, max_iter=50)
    assert img.shape == (80, 100)


def test_escape_time_tricorn() -> None:
    img = escape_time.tricorn(80, 100, max_iter=50)
    assert img.shape == (80, 100)


def test_escape_time_biomorph() -> None:
    div, X, Y = escape_time.biomorph(80, 100, max_iter=30)
    assert div.shape == (80, 100)
    assert X.shape == (80, 100)
    assert Y.shape == (80, 100)


def test_escape_time_buddhabrot() -> None:
    img = escape_time.buddhabrot(samples=5000, max_iter=50, res=50)
    assert img.shape == (50, 50)


def test_escape_time_nebulabrot() -> None:
    img = escape_time.nebulabrot(samples=5000, res=50)
    assert img.shape == (50, 50, 3)


def test_escape_time_lyapunov() -> None:
    img = escape_time.lyapunov(res=30, n_iter=50, discard=10)
    assert img.shape == (30, 30)


def test_escape_time_magnet() -> None:
    img = escape_time.magnet(50, 50, max_iter=30)
    assert img.shape == (50, 50)


def test_escape_time_mandelbox() -> None:
    img = escape_time.mandelbox_slice(res=50, max_iter=20)
    assert img.shape == (50, 50)


def test_escape_time_mandelbulb() -> None:
    img = escape_time.mandelbulb_slice(res=50, max_iter=20)
    assert img.shape == (50, 50)


def test_escape_time_multibrot() -> None:
    img = escape_time.multibrot(50, 50, max_iter=30)
    assert img.shape == (50, 50)


def test_escape_time_newton() -> None:
    img = escape_time.newton_fractal(50, 50, max_iter=20)
    assert img.shape == (50, 50)


def test_escape_time_nova() -> None:
    img = escape_time.nova_fractal(50, 50, max_iter=20)
    assert img.shape == (50, 50)


def test_escape_time_quaternion_julia() -> None:
    img = escape_time.quaternion_julia_slice(res=50, max_iter=20)
    assert img.shape == (50, 50)


class TestLSystems:
    def test_dragon_curve(self) -> None:
        xs, ys = lsystems.dragon_curve(5)
        assert len(xs) > 0
        assert len(ys) > 0

    def test_koch_snowflake(self) -> None:
        xs, ys = lsystems.koch_snowflake(3)
        assert len(xs) > 0

    def test_koch_curve(self) -> None:
        xs, ys = lsystems.koch_curve(3)
        assert len(xs) > 0

    def test_gosper_curve(self) -> None:
        xs, ys = lsystems.gosper_curve(2)
        assert len(xs) > 0

    def test_hilbert_curve(self) -> None:
        xs, ys = lsystems.hilbert_curve(3)
        assert len(xs) > 0

    def test_levy_c_curve(self) -> None:
        xs, ys = lsystems.levy_c_curve(5)
        assert len(xs) > 0

    def test_peano_curve(self) -> None:
        pts = lsystems.peano_curve(2)
        assert pts.shape[1] == 2


class TestIFS:
    def test_barnsley_fern(self) -> None:
        xs, ys = ifs.barnsley_fern(100)
        assert len(xs) == 101
        assert len(ys) == 101

    def test_sierpinski_triangle(self) -> None:
        pts = ifs.sierpinski_triangle(100)
        assert pts.shape == (100, 2)

    def test_apollonian_gasket(self) -> None:
        xs, ys = ifs.apollonian_gasket(100)
        assert len(xs) == 100


class TestAttractors:
    def test_lorenz(self) -> None:
        xs, ys, zs = attractors.lorenz(n_steps=100)
        assert len(xs) == 101
        assert len(ys) == 101
        assert len(zs) == 101

    def test_rossler(self) -> None:
        xs, ys, zs = attractors.rossler(n=100)
        assert len(xs) == 101

    def test_thomas(self) -> None:
        xs, ys, zs = attractors.thomas(n=100)
        assert len(xs) == 101

    def test_henon(self) -> None:
        xs, ys = attractors.henon(n=100)
        assert len(xs) == 101

    def test_dejong(self) -> None:
        xs, ys = attractors.dejong(n=100)
        assert len(xs) == 101

    def test_flame(self) -> None:
        img = attractors.flame(n=1000, width=50, height=50)
        assert img.shape == (50, 50)

    def test_lu(self) -> None:
        xs, ys, zs = attractors.lu(n=100)
        assert len(xs) == 101
        assert len(ys) == 101
        assert len(zs) == 101

    def test_rabinovich_fabrikant(self) -> None:
        xs, ys, zs = attractors.rabinovich_fabrikant(n=100)
        assert len(xs) == 101

    def test_newton_leipnik(self) -> None:
        xs, ys, zs = attractors.newton_leipnik(n=100)
        assert len(xs) == 101

    def test_burke_shaw(self) -> None:
        xs, ys, zs = attractors.burke_shaw(n=100)
        assert len(xs) == 101

    def test_lozi(self) -> None:
        xs, ys = attractors.lozi(n=100)
        assert len(xs) == 101

    def test_ikeda(self) -> None:
        xs, ys = attractors.ikeda(n=100)
        assert len(xs) == 101

    def test_tinkerbell(self) -> None:
        xs, ys = attractors.tinkerbell(n=100)
        assert len(xs) == 101

    def test_gingerbreadman(self) -> None:
        xs, ys = attractors.gingerbreadman(n=100)
        assert len(xs) == 101

    def test_circle_map(self) -> None:
        xs, ys = attractors.circle_map(n=100)
        assert len(xs) == 100

    def test_kaplan_yorke(self) -> None:
        xs, ys = attractors.kaplan_yorke(n=100)
        assert len(xs) == 101

    def test_tent_map(self) -> None:
        xs, ys = attractors.tent_map(n=100)
        assert len(xs) == 100

    def test_duffing(self) -> None:
        xs, ys = attractors.duffing(n=100)
        assert len(xs) == 101

    def test_van_der_pol(self) -> None:
        xs, ys = attractors.van_der_pol(n=100)
        assert len(xs) == 101


class TestCellularAutomata:
    def test_brians_brain_defaults(self) -> None:
        frames = cellular_automata.brians_brain(10, 5)
        assert len(frames) == 6
        assert frames[0].shape == (10, 10)

    def test_langtons_ant(self) -> None:
        grid = cellular_automata.langtons_ant(50, 20)
        assert grid.shape == (20, 20)

    def test_ca_rule30(self) -> None:
        grid = cellular_automata.ca_rule(10, 20, 30)
        assert grid.shape == (10, 20)

    def test_cyclic_ca(self) -> None:
        frames = cellular_automata.cyclic_ca(10, 4, 2, 5)
        assert len(frames) == 6


class TestStochastic:
    def test_plasma(self) -> None:
        grid = stochastic.plasma(33, 0.5)
        assert grid.shape == (33, 33)
        assert 0 <= grid.min() <= grid.max() <= 1

    def test_dla(self) -> None:
        grid = stochastic.dla(50, 51)
        assert grid.shape == (51, 51)

    def test_fractal_coastline(self) -> None:
        pts = stochastic.fractal_coastline(0, 0, 10, 0, iterations=3)
        assert pts.shape[1] == 2

    def test_fractional_brownian(self) -> None:
        x, y = stochastic.fractional_brownian(100)
        assert len(x) == 100
        assert len(y) == 100


class TestPhysics:
    def test_sandpile(self) -> None:
        grid = physics.sandpile(10, 50)
        assert grid.shape == (10, 10)
        assert grid.dtype == int

    def test_gray_scott(self) -> None:
        result = physics.gray_scott(30, n_steps=100)
        assert result.shape == (30, 30)

    def test_forest_fire(self) -> None:
        grid = physics.forest_fire(10, n_steps=10)
        assert grid.shape == (10, 10)

    def test_ising_metropolis(self) -> None:
        spins = physics.ising_metropolis(10, n_steps=100)
        assert spins.shape == (10, 10)
        assert set(np.unique(spins)).issubset({-1, 1})

    def test_percolation(self) -> None:
        labels = physics.percolation(20)
        assert labels.shape == (20, 20)


class TestNumberTheory:
    def test_cantor_set(self) -> None:
        intervals = number_theory.cantor_set(3)
        assert len(intervals) > 0

    def test_ulam_spiral(self) -> None:
        xs, ys = number_theory.ulam_spiral(100)
        assert len(xs) > 0

    def test_fibonacci_word(self) -> None:
        xs, ys = number_theory.fibonacci_word_fractal(5)
        assert len(xs) > 0

    def test_thue_morse(self) -> None:
        xs, ys = number_theory.thue_morse_fractal(100)
        assert len(xs) > 0

    def test_minkowski_question(self) -> None:
        x = np.linspace(0, 1, 100)
        y = number_theory.minkowski_question(x)
        assert len(y) == 100

    def test_stern_brocot(self) -> None:
        lines = number_theory.stern_brocot_tree(3)
        assert isinstance(lines, list)

    def test_ford_circles(self) -> None:
        circles = number_theory.ford_circles(10)
        assert len(circles) > 0


class TestTilingsGeometric:
    def test_sierpinski_carpet(self) -> None:
        carpet = tilings_geometric.sierpinski_carpet(2)
        assert carpet.shape == (9, 9)

    def test_hexaflake(self) -> None:
        grid = tilings_geometric.hexaflake(2, 27)
        assert grid.shape == (27, 27)

    def test_vicsek(self) -> None:
        grid = tilings_geometric.vicsek(2)
        assert grid.shape == (9, 9)

    def test_penrose_tiling(self) -> None:
        verts = tilings_geometric.penrose_tiling(2)
        assert verts.shape[1] == 2

    def test_t_square(self) -> None:
        squares = tilings_geometric.t_square(3)
        assert len(squares) > 0


class Test3D:
    def test_menger_sponge(self) -> None:
        voxels = threed.menger_sponge(2)
        assert voxels.shape == (9, 9, 9)
        assert voxels.dtype == bool

    def test_cantor_cheese(self) -> None:
        voxels = threed.cantor_cheese(2)
        assert voxels.shape == (9, 9, 9)

    def test_koch_tetrahedron(self) -> None:
        tris = threed.koch_tetrahedron(1)
        assert len(tris) > 0


class TestClassic:
    def test_weierstrass(self) -> None:
        x = np.linspace(-2, 2, 100)
        y = classic.weierstrass(x, n_terms=10)
        assert len(y) == 100

    def test_blancmange(self) -> None:
        x = np.linspace(0, 1, 100)
        y = classic.blancmange(x, n_terms=5)
        assert len(y) == 100

    def test_bifurcation(self) -> None:
        xs, ys = classic.bifurcation(r_min=2.5, r_max=4.0, n_r=50, n_per_r=20, discard=10)
        assert len(xs) == 50 * 20

    def test_de_rham_curve(self) -> None:
        pts = classic.de_rham_curve(iterations=3)
        assert pts.shape[1] == 2


@pytest.mark.slow
class TestSlow:
    """Tests that take longer but verify correctness at normal resolutions."""

    def test_mandelbrot_basin(self) -> None:
        img = escape_time.mandelbrot(200, 200, max_iter=100)
        assert img[0, 0] < 10
        assert img.min() >= 0
        assert img.max() <= 100

    def test_lorenz_known_values(self) -> None:
        xs, ys, zs = attractors.lorenz(sigma=10, rho=28, beta=8 / 3, dt=0.01, n_steps=10000)
        assert 0 < abs(xs[-1]) < 25
        assert 0 < abs(ys[-1]) < 30
        assert 0 < abs(zs[-1]) < 50
