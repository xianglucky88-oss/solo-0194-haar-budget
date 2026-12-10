from dataclasses import dataclass

from .levels import levels


@dataclass(frozen=True)
class Tile:
    top: int
    left: int
    height: int
    width: int
    row_flip: bool
    column_flip: bool

    def intersects(self, rectangle):
        top, left, stop_row, stop_col = rectangle
        return (top < stop_row and left < stop_col
                and self.top < stop_row and top < self.top + self.height
                and self.left < stop_col and left < self.left + self.width)


def _detail_tile(shape, low_shape, row, col):
    h, w = shape
    low_h, low_w = low_shape
    height, width = h // low_h, w // low_w
    return Tile((row % low_h) * height, (col % low_w) * width,
                height, width, row >= low_h, col >= low_w)


def _bands(shape):
    for rows, columns in levels(*shape):
        yield rows, columns, max(1, rows // 2), max(1, columns // 2)


def tile_map(shape):
    """Map every coefficient to the pixel rectangle and Haar sign pattern it supports."""
    yield (0, 0), Tile(0, 0, *shape, False, False)
    for rows, columns, low_h, low_w in _bands(shape):
        for row in range(rows):
            for col in range(low_w if row < low_h else 0, columns):
                yield (row, col), _detail_tile(shape, (low_h, low_w), row, col)


def coefficient_tile(shape, row, col):
    """Find one support in logarithmic time without enumerating the image."""
    if not (0 <= row < shape[0] and 0 <= col < shape[1]):
        raise ValueError('unmapped Haar coefficient')
    if (row, col) == (0, 0):
        return Tile(0, 0, *shape, False, False)
    for _, _, low_h, low_w in _bands(shape):
        if row >= low_h or col >= low_w:
            return _detail_tile(shape, (low_h, low_w), row, col)
    raise ValueError('unmapped Haar coefficient')
