"""Threed."""

from __future__ import annotations

import numpy as np


def cantor_cheese(order: int = 3) -> np.ndarray:
    """Cantor cheese.

    Args:
        order: Recursion depth (final size is 3**order).

    Returns:
        3D boolean voxel array of the Cantor cheese.
    """

    size = 3**order
    voxels = np.ones((size, size, size), dtype=bool)

    def carve(o, ox, oy, oz):
        if o == 0:
            return
        step = 3 ** (o - 1)
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    cx = ox + i * step
                    cy = oy + j * step
                    cz = oz + k * step
                    if i == 1 or j == 1 or k == 1:
                        voxels[cx : cx + step, cy : cy + step, cz : cz + step] = False
                    if i != 1 and j != 1 and k != 1:
                        carve(o - 1, cx, cy, cz)

    carve(order, 0, 0, 0)
    return voxels


def cantor_cube(order: int = 3) -> np.ndarray:
    """Return the 3D Cantor dust (Cantor cube), also called Cantor cheese."""
    return cantor_cheese(order)


def vicsek_fractal_3d(order: int = 3) -> np.ndarray:
    """Build the 3D Vicsek cross by keeping seven of each 3-by-3-by-3 block."""
    if order < 0:
        raise ValueError("order must be non-negative")
    size = 3**order
    voxels = np.zeros((size, size, size), dtype=bool)
    kept = [(1, 1, 1), (0, 1, 1), (2, 1, 1), (1, 0, 1), (1, 2, 1), (1, 1, 0), (1, 1, 2)]

    def fill(depth: int, ox: int, oy: int, oz: int) -> None:
        if depth == 0:
            voxels[ox, oy, oz] = True
            return
        step = 3 ** (depth - 1)
        for ix, iy, iz in kept:
            fill(depth - 1, ox + ix * step, oy + iy * step, oz + iz * step)

    fill(order, 0, 0, 0)
    return voxels


def jerusalem_cube(order: int = 2) -> list[tuple[float, float, float, float]]:
    """Return cube origins and edge lengths for the recursive Jerusalem cube.

    Each cube is replaced by eight corner cubes of edge ratio ``sqrt(2)-1``
    and twelve smaller edge cubes of ratio ``(sqrt(2)-1)**2``.
    """
    if order < 0:
        raise ValueError("order must be non-negative")
    cubes = [(0.0, 0.0, 0.0, 1.0)]
    ratio = np.sqrt(2) - 1
    small_ratio = ratio**2
    for _ in range(order):
        refined = []
        for x, y, z, size in cubes:
            corner_size = ratio * size
            edge_size = small_ratio * size
            for ix in (0.0, 1 - ratio):
                for iy in (0.0, 1 - ratio):
                    for iz in (0.0, 1 - ratio):
                        refined.append((x + ix * size, y + iy * size, z + iz * size, corner_size))
            edge_start = ratio * size
            edge_positions = (0.0, 1 - ratio)
            for a in edge_positions:
                for b in edge_positions:
                    refined.extend(
                        [
                            (x + edge_start, y + a * size, z + b * size, edge_size),
                            (x + a * size, y + edge_start, z + b * size, edge_size),
                            (x + a * size, y + b * size, z + edge_start, edge_size),
                        ]
                    )
        cubes = refined
    return cubes


def koch_surface(order: int = 3) -> list[np.ndarray]:
    """Return the triangular faces of the package's tetrahedral Koch surface."""
    return koch_tetrahedron(order)


def kaleidoscopic_ifs(
    n_points: int = 100000, scale: float = 0.42, rng: np.random.Generator | None = None
) -> np.ndarray:
    """Sample a six-map, octahedrally symmetric 3D affine IFS.

    This is a compact point-cloud KIFS-style construction with maps centered
    on the positive and negative coordinate axes.
    """
    if n_points < 0 or not 0 < scale < 0.5:
        raise ValueError("n_points must be non-negative and scale must lie between 0 and 0.5")
    rng = np.random.default_rng() if rng is None else rng
    translations = np.array(
        [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], dtype=np.float64
    ) * (1 - scale)
    point = np.zeros(3, dtype=np.float64)
    points = np.empty((n_points, 3), dtype=np.float64)
    for index in range(n_points + 20):
        point = scale * point + translations[rng.integers(6)]
        if index >= 20:
            points[index - 20] = point
    return points


def octahedral_fractal(order: int = 5) -> np.ndarray:
    """Return centers of recursively placed octahedral copies as an ``(n,3)`` array."""
    if order < 0:
        raise ValueError("order must be non-negative")
    points = np.zeros((1, 3), dtype=np.float64)
    directions = np.array(
        [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], dtype=np.float64
    )
    for _ in range(order):
        points = ((points[:, None, :] + directions[None, :, :]) / 2).reshape(-1, 3)
    return points


def apollonian_sphere_packing(levels: int = 2) -> tuple[np.ndarray, np.ndarray]:
    """Generate sphere centers and signed radii for a 3D Apollonian packing.

    The seed is four equal mutually tangent spheres inside a unit enclosing
    sphere. Each recursive step inserts a sphere into a curvilinear tetrahedral
    gap using the 3D Soddy–Gossett curvature relation.
    """
    if levels < 0:
        raise ValueError("levels must be non-negative")
    inner_radius = 1 / (1 + np.sqrt(6) / 2)
    center_radius = 1 - inner_radius
    directions = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], dtype=np.float64) / np.sqrt(3)
    centers = [np.zeros(3)] + [center_radius * direction for direction in directions]
    radii = [-1.0] + [inner_radius] * 4
    gaps = []
    for opposite in range(5):
        boundary = tuple(i for i in range(5) if i != opposite)
        gaps.append((boundary, opposite))

    for _ in range(levels):
        next_gaps = []
        for boundary, opposite in gaps:
            curvatures = np.array([1 / radii[index] for index in boundary])
            new_curvature = 2 * np.sum(curvatures) - 1 / radii[opposite]
            if new_curvature <= 0:
                continue
            new_radius = 1 / new_curvature
            reference = boundary[0]
            reference_center = centers[reference]
            rows, rhs = [], []
            for sphere_id in boundary[1:]:
                current_center = centers[sphere_id]
                current_radius = radii[sphere_id]
                rows.append(2 * (current_center - reference_center))
                rhs.append(
                    np.dot(current_center, current_center)
                    - np.dot(reference_center, reference_center)
                    - current_radius**2
                    + radii[reference]**2
                    - 2 * new_radius * (current_radius - radii[reference])
                )
            try:
                new_center = np.linalg.solve(np.asarray(rows), np.asarray(rhs))
            except np.linalg.LinAlgError:
                continue
            if any(np.linalg.norm(new_center - old_center) < 1e-8 and abs(new_radius - old_radius) < 1e-8
                   for old_center, old_radius in zip(centers, radii)):
                continue
            new_id = len(centers)
            centers.append(new_center)
            radii.append(new_radius)
            for omitted in boundary:
                child = tuple(sorted((set(boundary) - {omitted}) | {new_id}))
                next_gaps.append((child, omitted))
        gaps = next_gaps
    return np.asarray(centers), np.asarray(radii)


def hexaflake_3d(level: int = 3) -> np.ndarray:
    """Hexaflake 3D.

    Args:
        level: Recursion depth (final size is 3**level).

    Returns:
        3D boolean voxel array of the 3D hexaflake.
    """

    size = 3**level
    voxels = np.zeros((size, size, size), dtype=bool)
    cx = cy = size // 2
    voxels[cx, cy, 1:-1] = True

    def remove(o, ox, oy, oz, w):
        if o == 0:
            return
        step = 3 ** (o - 1)
        cx, cy, cz = ox + step, oy + step, oz + step
        voxels[ox : ox + w, cy, cz] = False
        voxels[cx, oy : oy + w, cz] = False
        voxels[cx, cy, oz : oz + w] = False
        for di in (-step, step):
            for dj in (-step, step):
                if di == 0 and dj == 0:
                    continue
                remove(o - 1, ox + step + di, oy + step + dj, oz, step)

    remove(level, 0, 0, 0, size)
    return voxels


def koch_tetrahedron(order: int = 3) -> list:
    """Koch tetrahedron.

    Args:
        order: Recursion depth of the fractal.

    Returns:
        List of triangles, each a (3, 3) numpy array of vertex coordinates.
    """

    s = np.sqrt(2 / 3)
    v = np.array(
        [
            [0, 0, 0],
            [1, 0, 0],
            [0.5, np.sqrt(3) / 2, 0],
            [0.5, np.sqrt(3) / 6, s],
        ]
    )

    faces_idx = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    tris = [(v[f[0]], v[f[1]], v[f[2]]) for f in faces_idx]
    all_tris = []

    for _ in range(order):
        new_tris = []
        for tri in tris:
            a, b, c = tri
            mab, mbc, mca = (a + b) / 2, (b + c) / 2, (c + a) / 2
            n = np.cross(b - a, c - a)
            n = n / np.linalg.norm(n)
            height = np.linalg.norm(mab - a) * np.sqrt(2 / 3)
            apex = (a + b + c) / 3 + n * height * 0.6
            new_tris.extend(
                [
                    (a, mab, mca),
                    (b, mbc, mab),
                    (c, mca, mbc),
                    (mab, mbc, mca),
                    (mab, mbc, apex),
                    (mbc, mca, apex),
                    (mca, mab, apex),
                ]
            )
        tris = new_tris

    all_tris = tris
    return all_tris


def menger_sponge(level: int = 3) -> np.ndarray:
    """Menger sponge.

    Args:
        level: Recursion depth (final size is 3**level).

    Returns:
        3D boolean voxel array of the Menger sponge.
    """

    size = 3**level
    voxel = np.ones((size, size, size), dtype=bool)

    def carve(l, offset):
        if l == 0:
            return
        step = 3 ** (l - 1)
        ox, oy, oz = offset
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if (i == 1 and j == 1) or (i == 1 and k == 1) or (j == 1 and k == 1):
                        if not (i == 1 and j == 1 and k == 1):
                            voxel[
                                ox + i * step : ox + (i + 1) * step,
                                oy + j * step : oy + (j + 1) * step,
                                oz + k * step : oz + (k + 1) * step,
                            ] = False
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if not ((i == 1 and j == 1) or (i == 1 and k == 1) or (j == 1 and k == 1)):
                        carve(l - 1, (ox + i * step, oy + j * step, oz + k * step))

    carve(level, (0, 0, 0))
    return voxel


def sierpinski_pyramid(order: int = 4) -> list:
    """Sierpinski pyramid.

    Args:
        order: Recursion depth of the fractal.

    Returns:
        List of faces (4 triangles + 1 base square per sub-pyramid).
    """

    face_idx = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 1, 2, 3)]
    all_faces = []

    def draw(o, cx, cy, cz, s):
        if o == 0:
            verts = [
                [cx - s, cy - s, cz],
                [cx + s, cy - s, cz],
                [cx + s, cy + s, cz],
                [cx - s, cy + s, cz],
                [cx, cy, cz + s],
            ]
            for fi in face_idx:
                pts = [verts[i] for i in fi]
                all_faces.append(np.array(pts))
            return
        hs = s / 2
        draw(o - 1, cx - hs, cy - hs, cz, hs)
        draw(o - 1, cx + hs, cy - hs, cz, hs)
        draw(o - 1, cx - hs, cy + hs, cz, hs)
        draw(o - 1, cx + hs, cy + hs, cz, hs)
        draw(o - 1, cx, cy, cz + hs, hs)

    draw(order, 0, 0, 0, 1)
    return all_faces


def sierpinski_tetrahedron(order: int = 4) -> list:
    """Sierpinski tetrahedron.

    Args:
        order: Recursion depth of the fractal.

    Returns:
        List of triangular faces, each a (3, 3) numpy array.
    """

    s = np.sqrt(2 / 3)
    v = np.array(
        [
            [0, 0, 0],
            [1, 0, 0],
            [0.5, np.sqrt(3) / 2, 0],
            [0.5, np.sqrt(3) / 6, s],
        ]
    )
    faces_idx = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    tetrahedra = [(v[0], v[1], v[2], v[3])]
    all_faces = []

    for _ in range(order - 1):
        new = []
        for t in tetrahedra:
            m01 = (t[0] + t[1]) / 2
            m02 = (t[0] + t[2]) / 2
            m03 = (t[0] + t[3]) / 2
            m12 = (t[1] + t[2]) / 2
            m13 = (t[1] + t[3]) / 2
            m23 = (t[2] + t[3]) / 2
            new.append((t[0], m01, m02, m03))
            new.append((m01, t[1], m12, m13))
            new.append((m02, m12, t[2], m23))
            new.append((m03, m13, m23, t[3]))
        tetrahedra = new

    for t in tetrahedra:
        for f in faces_idx:
            tri = np.array([t[i] for i in f])
            all_faces.append(tri)

    return all_faces
