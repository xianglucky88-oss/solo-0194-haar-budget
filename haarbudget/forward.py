from .colpass import columns
from .dimensions import matrix
from .levels import levels
from .line import forward
from .rowpass import rows

def transform(values):
    data=list(map(list,matrix(values)))
    for height,width in levels(len(data),len(data[0])):
        rows(data,height,width,forward)
        columns(data,height,width,forward)
    return matrix(data)
