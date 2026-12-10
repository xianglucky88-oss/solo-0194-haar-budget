from .footprint import replacements
from .update import apply

def update_check(a,b):
    edits=replacements(a,b)
    result=apply(a,edits,b.dropped_energy)
    return set(result.coefficients)==set(b.coefficients) and result.dropped_energy==b.dropped_energy,len(edits)
