from .forward import transform
from .ordering import by_importance
from .threshold import truncate

def compress(values,budget,keep_dc=True):
    coefs=transform(values)
    return truncate((len(coefs),len(coefs[0])),by_importance(coefs,keep_dc),budget)
