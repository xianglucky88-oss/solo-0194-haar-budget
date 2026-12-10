from .colpass import columns
from .dimensions import matrix
from .levels import levels
from .line import backward
from .rowpass import rows

def invert(coefficients):
    data=list(map(list,matrix(coefficients)))
    for height,width in reversed(tuple(levels(len(data),len(data[0])))):
        columns(data,height,width,backward)
        rows(data,height,width,backward)
    return matrix(data)
