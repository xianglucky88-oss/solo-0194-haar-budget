from math import fsum

def energy(values):
    return fsum(v*v for row in values for v in row)
