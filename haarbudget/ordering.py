from .coordinates import entries

def by_importance(coefficients, keep_dc=True):
    return tuple(sorted(entries(coefficients),key=lambda item:(not (keep_dc and item[:2]==(0,0)), -abs(item[2]),item[:2])))
