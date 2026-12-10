from dataclasses import dataclass
from math import isfinite
from .dimensions import power_of_two

@dataclass(frozen=True)
class Packet:
    shape: tuple
    coefficients: tuple
    dropped_energy: float

    def __post_init__(self):
        r,c=self.shape
        coords={(i,j) for i,j,_ in self.coefficients}
        if not power_of_two(r) or not power_of_two(c) or len(coords)!=len(self.coefficients) or any(not 0<=i<r or not 0<=j<c for i,j in coords):
            raise ValueError('invalid packet geometry')
        if not isfinite(self.dropped_energy) or self.dropped_energy<0 or any(not isfinite(v) for _,_,v in self.coefficients):
            raise ValueError('invalid packet energy or coefficient')
