from collections import Counter
from .bitplane import band_at

def slots(packet):
    return dict(Counter(band_at(packet.shape,r,c) for r,c,_ in packet.coefficients))
