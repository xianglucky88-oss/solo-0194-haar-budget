def forward(row):
    from .pair import split
    pairs=[split(a,b) for a,b in zip(row[::2],row[1::2],strict=True)]
    return [a for a,_ in pairs]+[b for _,b in pairs]

def backward(row):
    from .pair import join
    half=len(row)//2
    return [x for lo,hi in zip(row[:half],row[half:],strict=True) for x in join(lo,hi)]
