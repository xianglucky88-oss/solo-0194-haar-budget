from math import sqrt

SQRT_HALF=1/sqrt(2)

def split(a,b):
    high=a*SQRT_HALF-b*SQRT_HALF
    low=a*SQRT_HALF+b*SQRT_HALF
    return low,high

def join(low,high):
    return split(low,-high)[::-1]
