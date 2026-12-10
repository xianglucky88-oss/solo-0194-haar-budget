from .dimensions import matrix

def constant(shape,value):
    rows,columns=shape
    return matrix(([value]*columns for _ in range(rows)))
