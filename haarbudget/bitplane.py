def band_at(shape,row,col):
    from .levels import levels
    for depth,(r,c) in enumerate(levels(*shape),1):
        vertical=r>1 and row>=r//2
        horizontal=c>1 and col>=c//2
        if vertical or horizontal:
            return depth,('D' if vertical and horizontal else 'V' if vertical else 'H')
    return 0,'DC'
