from math import fsum
from .dimensions import matrix

def error(a,b):
    a,b=matrix(a),matrix(b)
    if (len(a),len(a[0]))!=(len(b),len(b[0])):
        raise ValueError('matrix shapes differ')
    return fsum((x-y)**2 for row_a,row_b in zip(a,b) for x,y in zip(row_a,row_b))/(len(a)*len(a[0]))
