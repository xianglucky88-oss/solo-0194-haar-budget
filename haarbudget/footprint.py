def replacements(a,b):
    if a.shape!=b.shape:
        raise ValueError('packet shape changed')
    left={(r,c):v for r,c,v in a.coefficients}
    right={(r,c):v for r,c,v in b.coefficients}
    return tuple((key,right.get(key)) for key in sorted(left.keys()|right.keys()) if left.get(key)!=right.get(key))
