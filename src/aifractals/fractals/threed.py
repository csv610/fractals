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
