from collections import defaultdict
from math import fsum
from .bitplane import band_at
from .coordinates import entries

def band_energy(matrix):
    shape=len(matrix),len(matrix[0])
    totals=defaultdict(list)
    for r,c,v in entries(matrix):
        totals[band_at(shape,r,c)].append(v*v)
    return {key:fsum(values) for key,values in sorted(totals.items())}
