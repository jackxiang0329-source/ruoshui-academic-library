#!/usr/bin/env python3
"""Independent reproducible enumeration of the 35 free hexominoes and 11 cube nets.

Cells form an edge-connected polyomino. Shapes are identified under the
eight symmetries of a square. Cube nets are checked by transporting an
oriented face frame across each shared edge and requiring six distinct,
globally consistent face normals. This is a mathematical enumerator, not
a visual review of the original figures.
"""
from __future__ import annotations

from collections import deque

NEIGHBORS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def canonical(cells):
    """Canonical sorted lattice coordinates under rotations and reflections."""
    choices = []
    for reflect in (1, -1):
        for turns in range(4):
            points = []
            for px, py in cells:
                x, y = reflect * px, py
                for _ in range(turns):
                    x, y = -y, x
                points.append((x, y))
            left = min(x for x, y in points)
            bottom = min(y for x, y in points)
            choices.append(tuple(sorted((x - left, y - bottom)
                                        for x, y in points)))
    return min(choices)


def enumerate_hexominoes():
    shapes = {canonical(((0, 0),))}
    totals = [1]
    for _size in range(2, 7):
        following = set()
        for cells in shapes:
            occupied = set(cells)
            for x, y in cells:
                for dx, dy in NEIGHBORS:
                    neighbor = (x + dx, y + dy)
                    if neighbor not in occupied:
                        following.add(canonical((*cells, neighbor)))
        shapes = following
        totals.append(len(shapes))
    return shapes, totals


def negative(vector):
    return tuple(-x for x in vector)


def folds_to_cube(cells):
    """Check globally consistent 90-degree face folds and unique cube normals."""
    occupied = set(cells)
    first = min(occupied)
    # Each face carries a right/up/outward orthonormal integer frame.
    frames = {first: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}
    pending = deque((first,))
    while pending:
        x, y = pending.popleft()
        u, v, outward = frames[(x, y)]
        for dx, dy in NEIGHBORS:
            neighbor = (x + dx, y + dy)
            if neighbor not in occupied:
                continue
            if dx == 1:
                frame = (negative(outward), v, u)
            elif dx == -1:
                frame = (outward, v, negative(u))
            elif dy == 1:
                frame = (u, negative(outward), v)
            else:
                frame = (u, outward, negative(v))
            if neighbor in frames:
                if frames[neighbor] != frame:
                    return False
            else:
                frames[neighbor] = frame
                pending.append(neighbor)
    return len(frames) == 6 and len({f[2] for f in frames.values()}) == 6


def main():
    hexominoes, counts = enumerate_hexominoes()
    nets = sum(folds_to_cube(polyomino) for polyomino in hexominoes)
    assert counts == [1, 1, 2, 5, 12, 35], counts
    assert nets == 11, nets
    print("Independent hexomino validation OK: "
          "free counts 1,1,2,5,12,35; cube nets 11.")


if __name__ == "__main__":
    main()
