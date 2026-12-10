from math import fsum
from .packet import Packet

def truncate(shape, ranked, size):
    if type(size) is not int or not 0<=size<=len(ranked):
        raise ValueError('invalid coefficient quota')
    return Packet(shape,tuple(ranked[:size]),fsum(v*v for _,_,v in ranked[size:]))
