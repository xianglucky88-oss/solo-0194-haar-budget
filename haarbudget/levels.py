def levels(height,width):
    while max(height,width)>1:
        yield height,width
        height,width=max(1,height//2),max(1,width//2)
