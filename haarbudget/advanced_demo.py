"""Runnable checks for the advanced algorithm workflows."""

from math import isclose

from .band_budget import band_budget
from .certificate import verify
from .compress import compress
from .per_band import slots
from .region import crop_payload, region
from .spatial import tile_map
from .tree_budget import tree_budget
from .unpack import decompress


def band_quotas():
    values = [[i*i + j for j in range(4)] for i in range(4)]
    packet = band_budget(values, 5, {(0, 'DC'): (1, 1), (1, 'V'): (2, 2)})
    assert slots(packet)[1, 'V'] == 2 and slots(packet)[0, 'DC'] == 1
    assert len(packet.coefficients) == 5 and verify(values, packet)


def optimize_tree_bundles():
    values = [[r*c+r for c in range(4)] for r in range(4)]
    low, high = tree_budget(values, 3), tree_budget(values, 7)
    assert len(low.coefficients) == 1 and len(high.coefficients) == 7
    assert low.dropped_energy > high.dropped_energy and verify(values, high)


def reconstruct_region():
    values = [[i + j*j for j in range(2)] for i in range(8)]
    packet = compress(values, 10)
    expected = tuple(row[1:] for row in decompress(packet)[3:6])
    actual = region(packet, (3, 1, 6, 2))
    assert all(isclose(a[0], b[0], rel_tol=1e-12, abs_tol=1e-12) for a, b in zip(actual, expected))


def prune_disjoint_payload():
    values = [[i*i + 3*j for j in range(8)] for i in range(8)]
    packet = compress(values, 64)
    rectangle = (0, 0, 1, 2)
    cropped = crop_payload(packet, rectangle)
    assert region(cropped, rectangle) == region(packet, rectangle)
    assert len(cropped.coefficients) < len(packet.coefficients) and verify(values, cropped)
    assert len(dict(tile_map(packet.shape))) == 64
