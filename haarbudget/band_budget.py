from collections import defaultdict
from math import fsum

from .bitplane import band_at
from .coordinates import entries
from .forward import transform
from .packet import Packet


def band_budget(values, budget, quotas=None):
    """Minimize discarded energy with integer lower and upper counts per subband."""
    if type(budget) is not int or budget < 0:
        raise ValueError('invalid coefficient budget')
    quotas = {} if quotas is None else dict(quotas)
    coefficients = transform(values)
    shape = len(coefficients), len(coefficients[0])
    buckets = defaultdict(list)
    for row, col, value in entries(coefficients):
        buckets[band_at(shape, row, col)].append((row, col, value))
    if not quotas.keys() <= buckets.keys():
        raise ValueError('quota names an absent subband')
    retained, optional, excluded = [], [], []
    key = lambda item: (-abs(item[2]), item[0], item[1])
    for band, items in buckets.items():
        low, high = quotas.get(band, (0, len(items)))
        if any(type(value) is not int for value in (low, high)) or not 0 <= low <= high <= len(items):
            raise ValueError(f'infeasible count quota for {band}')
        ordered = sorted(items, key=key)
        retained.extend(ordered[:low])
        optional.extend(ordered[low:high])
        excluded.extend(ordered[high:])
    remaining = budget - len(retained)
    if remaining < 0:
        raise ValueError('minimum subband coverage exceeds budget')
    optional.sort(key=key)
    return Packet(shape, tuple(sorted(retained + optional[:remaining])),
                  fsum(value*value for _, _, value in (*excluded, *optional[remaining:])))
