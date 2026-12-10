def entries(matrix):
    for i,row in enumerate(matrix):
        for j,value in enumerate(row):
            yield i,j,value
