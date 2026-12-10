from math import sqrt

from .packet import Packet
from .spatial import coefficient_tile


def _rectangle(shape, rectangle):
    rectangle = tuple(rectangle)
    top, left, bottom, right = rectangle
    if (any(type(value) is not int for value in rectangle)
            or not 0 <= top <= bottom <= shape[0] or not 0 <= left <= right <= shape[1]):
        raise ValueError('invalid pixel region')
    return top, left, bottom, right


def region(packet, rectangle, *, cells=1_000_000):
    """Reconstruct just a rectangular pixel region from intersecting basis supports."""
    rectangle = _rectangle(packet.shape, rectangle)
    top, left, bottom, right = rectangle
    rows, columns = bottom - top, right - left
    if type(cells) is not int or cells < 0 or rows * max(columns, 1) > cells:
        raise ValueError('region exceeds reconstruction cell limit')
    if not columns:
        return ((),) * rows
    result = [[0.] * columns for _ in range(rows)]
    for row, col, coefficient in packet.coefficients:
        tile = coefficient_tile(packet.shape, row, col)
        if not tile.intersects(rectangle):
            continue
        value = coefficient / sqrt(tile.height * tile.width)
        for i in range(max(top, tile.top), min(bottom, tile.top + tile.height)):
            y = tile.row_flip and i - tile.top >= tile.height // 2
            result_row = result[i - top]
            for j in range(max(left, tile.left), min(right, tile.left + tile.width)):
                x = tile.column_flip and j - tile.left >= tile.width // 2
                result_row[j - left] += -value if x != y else value
    return tuple(map(tuple, result))


def crop_payload(packet, rectangle):
    """Remove coefficients with disjoint supports while preserving region values."""
    rectangle = _rectangle(packet.shape, rectangle)
    kept, dropped = [], 0.
    for row, col, value in packet.coefficients:
        if coefficient_tile(packet.shape, row, col).intersects(rectangle):
            kept.append((row, col, value))
        else:
            dropped += value * value
    return Packet(packet.shape, tuple(kept), packet.dropped_energy + dropped)
