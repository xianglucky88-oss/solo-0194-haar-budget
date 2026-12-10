from math import isclose
from .mse import error
from .unpack import decompress

def verify(values,packet,tolerance=1e-10):
    return isclose(error(values,decompress(packet)),packet.dropped_energy/(packet.shape[0]*packet.shape[1]),rel_tol=tolerance,abs_tol=tolerance)
