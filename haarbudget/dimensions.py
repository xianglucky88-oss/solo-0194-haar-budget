from math import isfinite

def power_of_two(value):
    return value>0 and not value&(value-1)

def matrix(values):
    rows=tuple(tuple(map(float,row)) for row in values)
    if not rows or not power_of_two(len(rows)) or not power_of_two(len(rows[0])):
        raise ValueError('each axis must be a positive power of two')
    if any(len(row)!=len(rows[0]) or not all(map(isfinite,row)) for row in rows):
        raise ValueError('expected a rectangular matrix of finite numbers')
    return rows
