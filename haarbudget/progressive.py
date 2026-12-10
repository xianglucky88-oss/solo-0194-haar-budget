from .forward import transform
from .ordering import by_importance
from .threshold import truncate

def progressive(values,budgets,keep_dc=True):
    source=transform(values)
    ranked=by_importance(source,keep_dc)
    previous=-1
    for budget in budgets:
        if budget < previous:
            raise ValueError('budgets must be nondecreasing')
        yield truncate((len(source),len(source[0])),ranked,budget)
        previous=budget
