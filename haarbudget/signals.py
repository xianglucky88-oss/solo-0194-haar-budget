from .dimensions import matrix

def alternating(shape,axis):
    if axis not in {0,1}:
        raise ValueError('axis must be 0 or 1')
    rows,columns=shape
    return matrix(((-1.0)**((i,j)[axis]) for j in range(columns)) for i in range(rows))
