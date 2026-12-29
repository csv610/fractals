"""Command-line interface for generating fractal images."""

from __future__ import annotations

import os
import sys
import time
from collections.abc import Callable
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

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
from aifractals.utils.render import (
    plot_attractor_3d,
    plot_curve,
    plot_escape_time,
    plot_grid,
    plot_lines,
    plot_scatter,
    plot_voxels,
    save_figure,
    setup_backend,
)

setup_backend("Agg")


IMAGES_DIR = Path(os.environ.get("AIFRACTALS_OUTPUT_DIR", str(Path.home() / ".aifractals" / "images"))).expanduser()


def _output_path(name: str) -> Path:
    return IMAGES_DIR / f"{name}.png"


def _make_escape_time(
    fn: Callable[..., np.ndarray],
    name: str,
    extent: tuple[float, float, float, float],
    cmap: str | None = "inferno",
) -> None:
    img = fn()
    plot_escape_time(img, extent=extent, title=name.replace("_", " ").title(), cmap=cmap)
    save_figure(_output_path(name))
    print(f"Saved {name}.png")


def _make_curve(fn: Callable[..., tuple[np.ndarray, np.ndarray]], name: str, **kw: object) -> None:
    xs, ys = fn()
    plot_curve(xs, ys, title=name.replace("_", " ").title(), **kw)
    save_figure(_output_path(name))
    print(f"Saved {name}.png")


def _make_scatter(fn: Callable[..., tuple[np.ndarray, np.ndarray]], name: str, **kw: object) -> None:
    xs, ys = fn()
    plot_scatter(xs, ys, title=name.replace("_", " ").title(), **kw)
    save_figure(_output_path(name))
    print(f"Saved {name}.png")


def _make_attractor_3d(fn: Callable[..., tuple[np.ndarray, np.ndarray, np.ndarray]], name: str) -> None:
    xs, ys, zs = fn()
    plot_attractor_3d(xs, ys, zs, title=name.replace("_", " ").title())
    save_figure(_output_path(name))
    print(f"Saved {name}.png")


def _make_grid(fn: Callable[..., np.ndarray], name: str, **kw: object) -> None:
    grid = fn()
    title = name.replace("_", " ").title()
    if grid.ndim == 3:
        plot_voxels(grid.astype(bool), title=title)
    else:
        plot_grid(grid, title=title, **kw)
    save_figure(_output_path(name))
    print(f"Saved {name}.png")


# Registry of all fractal generators
FRACTAL_REGISTRY: dict[str, dict[str, Callable[..., object]]] = {
    "escape_time": {},
    "lsystems": {},
    "ifs": {},
    "attractors": {},
    "cellular_automata": {},
    "stochastic": {},
    "physics": {},
    "number_theory": {},
    "tilings_geometric": {},
    "3d": {},
    "classic": {},
}

CATEGORY_DESCRIPTIONS: dict[str, str] = {
    "escape_time": "Complex iteration (Mandelbrot, Julia, etc.)",
    "lsystems": "L-system fractal curves",
    "ifs": "Iterated Function Systems",
    "attractors": "Strange attractors & chaotic maps",
    "cellular_automata": "Cellular automata",
    "stochastic": "Stochastic / random fractals",
    "physics": "Physics-based models",
    "number_theory": "Number theory & sequences",
    "tilings_geometric": "Tilings & geometric patterns",
    "3d": "3D fractals",
    "classic": "Classic function-based fractals",
}


def _register_escape_time() -> None:
    registry = FRACTAL_REGISTRY["escape_time"]
    for name, extent, cmap in [
        ("mandelbrot", (-2.5, 1.5, -2, 2), "inferno"),
        ("julia", (-1.5, 1.5, -1.5, 1.5), "inferno"),
        ("burning_ship", (-2, 1, -2, 1), "hot"),
        ("tricorn", (-2, 1, -2, 2), "inferno"),
        ("biomorph", (-2, 2, -2, 2), "inferno"),
        ("buddhabrot", (-2, 2, -2, 2), "inferno"),
        ("nebulabrot", (-2, 2, -2, 2), None),
        ("lyapunov", (2, 4, 2, 4), "seismic"),
        ("magnet", (-2, 2, -2, 2), "inferno"),
        ("mandelbox_slice", (-2, 2, -2, 2), "inferno"),
        ("mandelbulb_slice", (-1.5, 1.5, -1.5, 1.5), "inferno"),
        ("multibrot", (-1.5, 1.5, -1.5, 1.5), "inferno"),
        ("newton_fractal", (-2, 2, -2, 2), None),
        ("halley_fractal", (-2, 2, -2, 2), None),
        ("nova_fractal", (-2, 2, -2, 2), "viridis"),
        ("fractal_dendrite", (-2, 2, -2, 2), None),
        ("bicomplex_mandelbrot_slice", (-2, 2, -2, 2), "inferno"),
        ("householder_fractal", (-2, 2, -2, 2), None),
        ("schroder_fractal", (-2, 2, -2, 2), None),
        ("chebyshev_fractal", (-2, 2, -2, 2), None),
        ("laguerre_fractal", (-2, 2, -2, 2), None),
        ("secant_fractal", (-2, 2, -2, 2), None),
        ("relaxed_newton_fractal", (-2, 2, -2, 2), None),
        ("transcendental_newton_fractal", (-7, 7, -2, 2), None),
        ("quaternion_julia_slice", (-1.5, 1.5, -1.5, 1.5), "inferno"),
    ]:
        fn = getattr(escape_time, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name, extent=extent, cmap=cmap: _make_escape_time(
                fn, name, extent, cmap
            )


def _register_lsystems() -> None:
    registry = FRACTAL_REGISTRY["lsystems"]
    for name in [
        "dragon_curve",
        "koch_snowflake",
        "koch_curve",
        "koch_antisnowflake",
        "gosper_curve",
        "hilbert_curve",
        "levy_c_curve",
        "cesaro_curve",
        "minkowski",
        "quadratic_koch_curve",
        "moore_curve",
        "paperfolding_curve",
        "sierpinski_arrowhead",
        "terdragon",
        "z_order_curve",
        "wunderlich_curve",
    ]:
        fn = getattr(lsystems, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_curve(fn, name)

    if hasattr(lsystems, "peano_curve"):
        registry["peano_curve"] = lambda: _make_scatter(lsystems.peano_curve, "peano_curve")


def _render_branch_tree(fn: Callable[..., list], name: str) -> None:
    lines = fn()
    plot_lines([(x1, y1, x2, y2) for (x1, y1), (x2, y2) in lines], name)
    save_figure(_output_path(name.lower().replace(" ", "_")))
    print(f"Saved {name.lower().replace(' ', '_')}.png")


def _render_3d_points(points: np.ndarray, name: str) -> None:
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_subplot(111, projection="3d")
    ax.scatter(points[:, 0], points[:, 1], points[:, 2], s=0.2, c="steelblue", alpha=0.7)
    ax.set_title(name)
    ax.set_box_aspect((1, 1, 1))
    ax.axis("off")
    save_figure(_output_path(name.lower().replace(" ", "_")))


def _render_jerusalem_cubes(cubes: list[tuple[float, float, float, float]]) -> None:
    ax = plt.figure(figsize=(10, 10)).add_subplot(111, projection="3d")
    for x, y, z, size in cubes:
        ax.bar3d(x, y, z, size, size, size, color="steelblue", alpha=0.55, linewidth=0.05)
    ax.set_box_aspect((1, 1, 1))
    ax.axis("off")
    save_figure(_output_path("jerusalem_cube"))


def _register_ifs() -> None:  # noqa: PLR0912 - IFS renderers span several output types
    registry = FRACTAL_REGISTRY["ifs"]
    for name in [
        "barnsley_fern",
        "black_spleenwort_fern",
        "twin_dragon",
        "apollonian_gasket",
        "ifs_coral",
        "kleinian_group",
        "pentaplexity",
        "spiral_ifr",
    ]:
        fn = getattr(ifs, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_scatter(fn, name, markersize=0.05)

    if hasattr(ifs, "sierpinski_triangle"):

        def _render_ifs_sierpinski() -> None:
            pts = ifs.sierpinski_triangle()
            plot_scatter(pts[:, 0], pts[:, 1], "Sierpinski Triangle", markersize=0.3)
            save_figure(_output_path("sierpinski"))
            print("Saved sierpinski.png")

        registry["sierpinski"] = _render_ifs_sierpinski

    if hasattr(ifs, "chaos_game_polygon"):
        registry["chaos_game_polygon"] = lambda: _make_scatter(
            lambda: ifs.chaos_game_polygon(n=50000, sides=5, r=0.618), "chaos_game_polygon", markersize=0.1
        )

    if hasattr(ifs, "general_affine_ifs_attractor"):
        affine_sierpinski_maps = np.array(
            [
                [[0.5, 0, 0], [0, 0.5, 0]],
                [[0.5, 0, 0.5], [0, 0.5, 0]],
                [[0.5, 0, 0.25], [0, 0.5, np.sqrt(3) / 4]],
            ]
        )
        registry["general_affine_ifs_attractor"] = lambda: _make_scatter(
            lambda: ifs.general_affine_ifs_attractor(affine_sierpinski_maps, n_points=100000),
            "general_affine_ifs_attractor",
            markersize=0.1,
        )

    if hasattr(ifs, "gosper_island"):
        registry["gosper_island"] = lambda: _make_grid(ifs.gosper_island, "gosper_island", cmap="binary")

    for name in ["fractal_rep_tile", "schottky_group"]:
        fn = getattr(ifs, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_scatter(fn, name, markersize=0.1)

    if hasattr(ifs, "levy_tapestry"):
        registry["levy_tapestry"] = lambda: _make_curve(ifs.levy_tapestry, "levy_tapestry")

    if hasattr(ifs, "fractal_substitution_tile"):
        registry["fractal_substitution_tile"] = lambda: _make_grid(
            lambda: ifs.fractal_substitution_tile({"A": ("AB", "BA"), "B": ("BA", "AB")}) == "A",
            "fractal_substitution_tile", cmap="binary",
        )

    if hasattr(ifs, "fractal_tree"):

        def _render_fractal_tree() -> None:
            lines = ifs.fractal_tree()
            plot_lines([(x1, y1, x2, y2) for (x1, y1), (x2, y2) in lines], "Fractal Tree")
            save_figure(_output_path("fractal_tree"))
            print("Saved fractal_tree.png")

        registry["fractal_tree"] = _render_fractal_tree
        registry["binary_fractal_tree"] = lambda: _render_branch_tree(ifs.binary_fractal_tree, "Binary Fractal Tree")
        registry["ternary_fractal_tree"] = lambda: _render_branch_tree(ifs.ternary_fractal_tree, "Ternary Fractal Tree")
        registry["cactus_fractal"] = lambda: _render_branch_tree(ifs.cactus_fractal, "Cactus Fractal")

    if hasattr(ifs, "fractal_canopy"):

        def _render_fractal_canopy() -> None:
            lines = ifs.fractal_canopy()
            plot_lines([(x1, y1, x2, y2) for (x1, y1), (x2, y2) in lines], "Fractal Canopy")
            save_figure(_output_path("fractal_canopy"))
            print("Saved fractal_canopy.png")

        registry["fractal_canopy"] = _render_fractal_canopy

    if hasattr(ifs, "pythagoras_tree"):

        def _render_pythagoras_tree() -> None:
            lines = ifs.pythagoras_tree()
            plot_lines([(x1, y1, x2, y2) for (x1, y1), (x2, y2) in lines], "Pythagoras Tree")
            save_figure(_output_path("pythagoras_tree"))
            print("Saved pythagoras_tree.png")

        registry["pythagoras_tree"] = _render_pythagoras_tree


def _register_attractors() -> None:
    registry = FRACTAL_REGISTRY["attractors"]
    for name in [
        "lorenz",
        "rossler",
        "thomas",
        "aizawa",
        "chen",
        "chua",
        "dadras",
        "halvorsen",
        "sprott",
        "lu",
        "rabinovich_fabrikant",
        "newton_leipnik",
        "burke_shaw",
        "rucklidge",
        "sprott_family",
        "smale_williams_solenoid",
    ]:
        fn = getattr(attractors, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_attractor_3d(fn, name)

    for name in [
        "henon",
        "dejong",
        "hopalong",
        "arnold_cat",
        "bakers_map",
        "lozi",
        "ikeda",
        "tinkerbell",
        "gingerbreadman",
        "kaplan_yorke",
        "zaslavskii_map",
        "tent_map",
        "circle_map",
        "duffing",
        "van_der_pol",
    ]:
        fn = getattr(attractors, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_scatter(fn, name, markersize=0.1)

    if hasattr(attractors, "standard_map"):
        registry["standard"] = lambda: _make_scatter(
            attractors.standard_map, "standard", markersize=0.1, axis_off=False
        )

    if hasattr(attractors, "double_pendulum"):
        registry["pendulum"] = lambda: _make_curve(attractors.double_pendulum, "pendulum", linewidth=0.5, fill=False)

    if hasattr(attractors, "flame"):
        registry["flame"] = lambda: _make_grid(attractors.flame, "flame", cmap="inferno", interpolation="bilinear")


def _register_cellular_automata() -> None:
    registry = FRACTAL_REGISTRY["cellular_automata"]

    if hasattr(cellular_automata, "langtons_ant"):
        registry["langtons_ant"] = lambda: _make_grid(cellular_automata.langtons_ant, "Langton's Ant")

    if hasattr(cellular_automata, "ca_rule"):
        registry["ca_rule"] = lambda: _make_grid(cellular_automata.ca_rule, "ca_rule")
        for rule in (22, 90, 150):
            registry[f"rule_{rule}_fractal"] = lambda rule=rule: _make_grid(
                lambda: cellular_automata.ca_rule(rule=rule), f"rule_{rule}_fractal", cmap="binary"
            )

    for name in [
        "pascal_triangle_mod", "ulam_warburton", "fredkin_replicator", "additive_ca_2d",
        "recursive_substitution_automaton",
    ]:
        fn = getattr(cellular_automata, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(fn, name, cmap="binary")

    if hasattr(cellular_automata, "pascal_triangle_mod"):
        for modulus in (2, 3, 5):
            name = f"pascal_triangle_mod_{modulus}"
            registry[name] = lambda modulus=modulus, name=name: _make_grid(
                lambda: cellular_automata.pascal_triangle_mod(modulus=modulus), name, cmap="binary"
            )


def _register_stochastic() -> None:  # noqa: PLR0912, PLR0915 - registry maps multiple rendering styles
    registry = FRACTAL_REGISTRY["stochastic"]

    if hasattr(stochastic, "plasma"):
        registry["plasma"] = lambda: _make_grid(stochastic.plasma, "plasma", cmap="terrain")

    for name in ["dla", "dielectric_breakdown"]:
        fn = getattr(stochastic, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(fn, name)

    for name in [
        "brownian_sheet", "random_sierpinski_carpet", "critical_percolation_cluster",
        "invasion_percolation_cluster", "fractal_percolation",
    ]:
        fn = getattr(stochastic, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(fn, name, cmap="binary")

    for name in ["levy_flight", "random_koch_curve", "sle_curve", "multifractal_random_walk"]:
        fn = getattr(stochastic, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_curve(fn, name)

    for name in ["bedford_mcmullen_carpet", "baranski_carpet", "lalley_gatzouras_carpet"]:
        fn = getattr(stochastic, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_scatter(fn, name, markersize=0.1)

    if hasattr(stochastic, "brownian_motion"):
        registry["brownian_motion"] = lambda: _make_curve(stochastic.brownian_motion, "brownian_motion")

    if hasattr(stochastic, "random_cantor_set"):

        def _render_random_cantor() -> None:
            intervals = stochastic.random_cantor_set()
            plot_lines([(left, 0, right, 0) for left, right in intervals], "Random Cantor Set", linewidth=1.0)
            save_figure(_output_path("random_cantor_set"))
            print("Saved random_cantor_set.png")

        registry["random_cantor_set"] = _render_random_cantor

    if hasattr(stochastic, "random_recursive_fractal"):
        registry["random_recursive_fractal"] = lambda: _make_scatter(
            stochastic.random_recursive_fractal, "random_recursive_fractal", markersize=0.2
        )

    if hasattr(stochastic, "random_multiplicative_cascade"):

        def _render_cascade() -> None:
            masses = stochastic.random_multiplicative_cascade()
            plt.figure(figsize=(12, 5))
            plt.plot(np.arange(len(masses)), masses, linewidth=0.5)
            plt.title("Random Multiplicative Cascade")
            save_figure(_output_path("random_multiplicative_cascade"))
            print("Saved random_multiplicative_cascade.png")

        registry["random_multiplicative_cascade"] = _render_cascade

    if hasattr(stochastic, "binomial_multifractal_measure"):

        def _render_binomial_measure() -> None:
            masses = stochastic.binomial_multifractal_measure()
            plt.figure(figsize=(12, 5))
            plt.plot(np.arange(len(masses)), masses, linewidth=0.5)
            plt.title("Binomial Multifractal Measure")
            save_figure(_output_path("binomial_multifractal_measure"))
            print("Saved binomial_multifractal_measure.png")

        registry["binomial_multifractal_measure"] = _render_binomial_measure

    if hasattr(stochastic, "fractal_coastline"):
        registry["coastline"] = lambda: _make_curve(
            stochastic.fractal_coastline, "coastline", fill=True, figsize=(14, 4)
        )

    if hasattr(stochastic, "fractional_brownian"):

        def _render_fractional_brownian() -> None:
            x, y = stochastic.fractional_brownian()
            plt.figure(figsize=(12, 6))
            plt.plot(x, y, "b-", linewidth=0.5)
            plt.title("Fractional Brownian Motion")
            plt.grid(alpha=0.3)
            save_figure(_output_path("fractional_brownian"))
            print("Saved fractional_brownian.png")

        registry["fractional_brownian"] = _render_fractional_brownian


def _register_physics() -> None:
    registry = FRACTAL_REGISTRY["physics"]
    for name in ["sandpile", "forest_fire", "gray_scott", "ising_metropolis"]:
        fn = getattr(physics, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(fn, name)

    if hasattr(physics, "percolation"):

        def _render_percolation() -> None:
            labels = physics.percolation()
            plt.figure(figsize=(10, 10))
            plt.imshow(labels % 20, cmap="tab20", interpolation="none")
            plt.title("Percolation Clusters")
            plt.axis("off")
            save_figure(_output_path("percolation"))
            print("Saved percolation.png")

        registry["percolation"] = _render_percolation


def _register_number_theory() -> None:
    registry = FRACTAL_REGISTRY["number_theory"]

    for name in ["cantor_set", "generalized_cantor_set", "smith_volterra_cantor"]:
        fn = getattr(number_theory, name, None)
        if fn:

            def _render_cantor_intervals(fn=fn, name=name) -> None:
                intervals = fn()
                lines = [(x, y, x + length, y) for x, y, length in intervals]
                plot_lines(lines, name.replace("_", " ").title(), linewidth=1.2)
                save_figure(_output_path(name))
                print(f"Saved {name}.png")

            registry[name] = _render_cantor_intervals

    for name in ["cantor_dust", "cantor_square"]:
        fn = getattr(number_theory, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(fn, name.replace("_", " ").title(), cmap="binary")

    for name in ["ulam_spiral", "euclids_orchard"]:
        fn = getattr(number_theory, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_scatter(fn, name, markersize=0.5)

    for name in ["cantor_function", "minkowski_question"]:
        fn = getattr(number_theory, name, None)
        if fn:

            def _render_cantor_or_minkowski(fn=fn, name=name) -> None:
                x, y = fn()
                plt.figure(figsize=(12, 6))
                plt.plot(x, y, "b-", linewidth=1)
                plt.title(name.replace("_", " ").title())
                plt.grid(alpha=0.3)
                save_figure(_output_path(name))
                print(f"Saved {name}.png")

            registry[name] = _render_cantor_or_minkowski

    if hasattr(number_theory, "farey_sunburst"):

        def _render_farey() -> None:
            data = number_theory.farey_sunburst()
            plt.figure(figsize=(10, 10))
            ax = plt.subplot(111, projection="polar")
            for theta, r, cv in data:
                plt.plot([0, theta], [0, r], color=plt.cm.plasma(cv), linewidth=0.3, alpha=0.5)
            ax.set_title("Farey Sunburst", y=1.08)
            ax.axis("off")
            save_figure(_output_path("farey_sunburst"))
            print("Saved farey_sunburst.png")

        registry["farey_sunburst"] = _render_farey

    if hasattr(number_theory, "fibonacci_word_fractal"):
        registry["fibonacci_word"] = lambda: _make_curve(number_theory.fibonacci_word_fractal, "fibonacci_word")

    if hasattr(number_theory, "rauzy_fractal"):
        registry["rauzy"] = lambda: _make_curve(number_theory.rauzy_fractal, "rauzy")

    if hasattr(number_theory, "thue_morse_fractal"):
        registry["thue_morse"] = lambda: _make_curve(number_theory.thue_morse_fractal, "thue_morse")


def _register_tilings() -> None:
    registry = FRACTAL_REGISTRY["tilings_geometric"]

    if hasattr(tilings_geometric, "h_fractal"):

        def _render_h_fractal() -> None:
            lines = tilings_geometric.h_fractal()
            plot_lines([(x1, y1, x2, y2) for (x1, y1), (x2, y2) in lines], "H-Fractal")
            save_figure(_output_path("h_fractal"))
            print("Saved h_fractal.png")

        registry["h_fractal"] = _render_h_fractal

    if hasattr(tilings_geometric, "t_square"):

        def _render_t_square() -> None:
            squares = tilings_geometric.t_square()
            plt.figure(figsize=(10, 10))
            for x, y, s in squares:
                plt.fill(
                    [x, x + s, x + s, x], [y, y, y + s, y + s], color="steelblue", edgecolor="white", linewidth=0.2
                )
            plt.title("T-Square Fractal")
            plt.axis("equal")
            plt.axis("off")
            save_figure(_output_path("t_square"))
            print("Saved t_square.png")

        registry["t_square"] = _render_t_square

    for name in ["sierpinski_carpet", "vicsek", "hexaflake", "pentaflake", "penrose_tiling"]:
        fn = getattr(tilings_geometric, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(
                fn, name.replace("_", " ").title(), cmap="binary" if name != "penrose_tiling" else "gray"
            )


def _register_3d() -> None:
    registry = FRACTAL_REGISTRY["3d"]
    for name in ["menger_sponge", "cantor_cheese", "cantor_cube", "hexaflake_3d", "vicsek_fractal_3d"]:
        fn = getattr(threed, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(fn, name)

    for name in ["mandelbulb_volume", "mandelbox_volume", "amazing_box_volume", "quaternion_julia_3d_slice"]:
        fn = getattr(escape_time, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _make_grid(fn, name)

    for name in ["kaleidoscopic_ifs", "octahedral_fractal"]:
        fn = getattr(threed, name, None)
        if fn:
            registry[name] = lambda fn=fn, name=name: _render_3d_points(fn(), name.replace("_", " ").title())

    if hasattr(threed, "jerusalem_cube"):
        registry["jerusalem_cube"] = lambda: _render_jerusalem_cubes(threed.jerusalem_cube())

    if hasattr(threed, "apollonian_sphere_packing"):

        def _render_apollonian_spheres() -> None:
            centers, radii = threed.apollonian_sphere_packing()
            visible = radii > 0
            fig = plt.figure(figsize=(10, 10))
            ax = fig.add_subplot(111, projection="3d")
            u, v = np.mgrid[0 : 2 * np.pi : 12j, 0 : np.pi : 8j]
            for center, radius in zip(centers[visible], radii[visible]):
                x = center[0] + radius * np.cos(u) * np.sin(v)
                y = center[1] + radius * np.sin(u) * np.sin(v)
                z = center[2] + radius * np.cos(v)
                ax.plot_surface(x, y, z, color="steelblue", linewidth=0, alpha=0.45)
            ax.set_box_aspect((1, 1, 1))
            ax.axis("off")
            save_figure(_output_path("apollonian_sphere_packing"))

        registry["apollonian_sphere_packing"] = _render_apollonian_spheres

    if hasattr(threed, "koch_surface"):

        def _render_koch_surface() -> None:
            triangles = threed.koch_surface()
            ax = plt.figure(figsize=(10, 10)).add_subplot(111, projection="3d")
            ax.add_collection3d(Poly3DCollection(triangles, facecolor="steelblue", edgecolor="white", linewidth=0.1))
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.set_zlim(0, 1)
            ax.set_box_aspect((1, 1, 1))
            ax.axis("off")
            save_figure(_output_path("koch_surface"))

        registry["koch_surface"] = _render_koch_surface


def _register_classic() -> None:
    registry = FRACTAL_REGISTRY["classic"]

    if hasattr(classic, "weierstrass"):

        def _render_weierstrass() -> None:
            x = np.linspace(-2, 2, 20000)
            y = classic.weierstrass(x)
            plt.figure(figsize=(12, 6))
            plt.plot(x, y, "b-", linewidth=0.3)
            plt.title("Weierstrass Function")
            plt.grid(alpha=0.3)
            save_figure(_output_path("weierstrass"))
            print("Saved weierstrass.png")

        registry["weierstrass"] = _render_weierstrass

    if hasattr(classic, "blancmange"):

        def _render_blancmange() -> None:
            x = np.linspace(0, 1, 10000)
            y = classic.blancmange(x)
            plt.figure(figsize=(12, 6))
            plt.plot(x, y, "b-", linewidth=0.5)
            plt.title("Blancmange Curve")
            plt.grid(alpha=0.3)
            save_figure(_output_path("blancmange"))
            print("Saved blancmange.png")

        registry["blancmange"] = _render_blancmange

    if hasattr(classic, "takagi"):

        def _render_takagi() -> None:
            x = np.linspace(0, 1, 10000)
            _make_curve(lambda: (x, classic.takagi(x)), "takagi")

        registry["takagi"] = _render_takagi

    if hasattr(classic, "riemann_function"):

        def _render_riemann_function() -> None:
            x = np.linspace(0, 1, 10000)
            _make_curve(lambda: (x, classic.riemann_function(x)), "riemann_function")

        registry["riemann_function"] = _render_riemann_function

    if hasattr(classic, "bifurcation"):

        def _render_logistic() -> None:
            xs, ys = classic.bifurcation()
            plt.figure(figsize=(14, 8))
            plt.plot(xs, ys, ",", markersize=0.05, color="steelblue")
            plt.title("Logistic Map Bifurcation Diagram")
            plt.xlabel("r")
            plt.ylabel("x")
            save_figure(_output_path("logistic"))
            print("Saved logistic.png")

        registry["logistic"] = _render_logistic

    if hasattr(classic, "de_rham_curve"):
        registry["derham"] = lambda: _make_curve(classic.de_rham_curve, "derham")


def list_fractals() -> dict[str, list[str]]:
    """Return a dict mapping category names to lists of fractal names."""
    result: dict[str, list[str]] = {}
    for cat, cat_registry in FRACTAL_REGISTRY.items():
        if cat_registry:
            result[cat] = sorted(cat_registry.keys())
    return result


def render_all() -> bool:
    """Render all registered fractals and report whether every render succeeded."""
    succeeded = True
    for cat in CATEGORY_DESCRIPTIONS:
        expected = len(FRACTAL_REGISTRY[cat])
        succeeded = render_category(cat) == expected and succeeded
    return succeeded


def render_category(category: str) -> int:
    """Render all fractals in a category and return the successful render count."""
    registry = FRACTAL_REGISTRY.get(category, {})
    names = sorted(registry.keys())
    if not names:
        print(f"No fractals registered in '{category}'")
        return 0
    print(f"\n{'#' * 60}")
    print(f"  Category: {category} — {CATEGORY_DESCRIPTIONS.get(category, '')}")
    print(f"{'#' * 60}")
    return sum(render_one(category, name) for name in names)


def render_one(category: str, name: str) -> bool:
    """Render a single fractal by category and name; return whether it succeeded."""
    fn = FRACTAL_REGISTRY.get(category, {}).get(name)
    if fn is None:
        print(f"  Unknown fractal: {category}/{name}", file=sys.stderr)
        return False
    print(f"\n{'=' * 60}")
    print(f"  {name}")
    print(f"{'=' * 60}")
    t0 = time.time()
    try:
        fn()
        elapsed = time.time() - t0
        print(f"  [{elapsed:.1f}s]")
        return True
    except Exception as e:
        print(f"  ERROR: {e}", file=sys.stderr)
        return False


def _init_registry() -> None:
    _register_escape_time()
    _register_lsystems()
    _register_ifs()
    _register_attractors()
    _register_cellular_automata()
    _register_stochastic()
    _register_physics()
    _register_number_theory()
    _register_tilings()
    _register_3d()
    _register_classic()


_init_registry()


def main() -> int:
    """Entry point for the CLI. Return a nonzero status if rendering fails."""
    if len(sys.argv) == 1:
        print("Usage:")
        print("  python -m aifractals            — list categories")
        print("  python -m aifractals all        — run all fractals")
        print("  python -m aifractals <category> — run one category")
        print("  python -m aifractals <name>     — run specific fractal")
        print("\nCategories:")
        for cat, desc in CATEGORY_DESCRIPTIONS.items():
            names = list(FRACTAL_REGISTRY[cat].keys())
            print(f"  {cat:20s} ({len(names):2d} fractals)  {desc}")
        total = sum(len(v) for v in FRACTAL_REGISTRY.values())
        print(f"\nTotal: {total} fractals")
        return 0
    try:
        os.makedirs(IMAGES_DIR, exist_ok=True)
    except OSError as e:
        print(f"Cannot create output directory {IMAGES_DIR}: {e}", file=sys.stderr)
        return 1

    if sys.argv[1] == "all":
        return 0 if render_all() else 1
    if sys.argv[1] in CATEGORY_DESCRIPTIONS:
        category = sys.argv[1]
        return 0 if render_category(category) == len(FRACTAL_REGISTRY[category]) else 1

    succeeded = True
    for arg in sys.argv[1:]:
        found = False
        for cat, registry in FRACTAL_REGISTRY.items():
            if arg in registry:
                succeeded = render_one(cat, arg) and succeeded
                found = True
                break
        if not found:
            print(f"  Unknown fractal: {arg}", file=sys.stderr)
            succeeded = False
    return 0 if succeeded else 2


if __name__ == "__main__":
    main()
