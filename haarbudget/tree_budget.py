from dataclasses import dataclass
from math import fsum

from .coordinates import entries
from .forward import transform
from .packet import Packet
from .spatial import coefficient_tile


@dataclass(frozen=True)
class Node:
    coordinates: tuple
    children: tuple


def _tree(shape, coordinates):
    tiles = {}
    for row, col, value in coordinates:
        if (row, col) == (0, 0):
            continue
        tile = coefficient_tile(shape, row, col)
        key = tile.top, tile.left, tile.height, tile.width
        tiles.setdefault(key, []).append((row, col, value))
    children = {}
    for key in tiles:
        top, left, height, width = key
        if (height, width) != shape:
            h, w = min(shape[0], height * 2), min(shape[1], width * 2)
            parent = top // h * h, left // w * w, h, w
            children.setdefault(parent, []).append(key)

    def create(key):
        return Node(tuple(tiles.get(key, ())), tuple(create(k) for k in sorted(children.get(key, ()))))

    return create((0, 0, *shape))


def _tree_options(node, budget, allowance):
    result = {0: (0., ())}
    cost = len(node.coordinates)
    if not cost or cost > budget:
        return result
    active = {cost: (fsum(c*c for _, _, c in node.coordinates), node.coordinates)}
    for child in node.children:
        options = _tree_options(child, budget - cost, allowance)
        merged = {}
        for used, (score, kept) in active.items():
            for more, (gain, added) in options.items():
                allowance[0] -= 1
                if allowance[0] < 0:
                    raise ValueError('tree budget work limit exceeded')
                total = used + more
                if total <= budget and (total not in merged or score + gain > merged[total][0]):
                    merged[total] = (score + gain, kept + added)
        active = merged
    result.update(active)
    return result


def tree_budget(values, budget, *, work=1_000_000):
    """Optimize retained energy with DC and complete ancestor detail bundles."""
    if any(type(value) is not int or value < 0 for value in (budget, work)):
        raise ValueError('invalid coefficient or work budget')
    coeff = transform(values)
    shape = len(coeff), len(coeff[0])
    coordinates = tuple(entries(coeff))
    kept = ()
    if budget:
        options = _tree_options(_tree(shape, coordinates), min(budget, len(coordinates)) - 1, [work])
        _, (_, details) = max(options.items(), key=lambda item: (item[1][0], -item[0]))
        kept = (coordinates[0], *details)
    keys = {pair[:2] for pair in kept}
    return Packet(shape, kept, fsum(v*v for r, c, v in coordinates if (r, c) not in keys))
