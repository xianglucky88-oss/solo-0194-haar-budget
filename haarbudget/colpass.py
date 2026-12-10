def columns(data,height,width,operation):
    if height>1:
        for j in range(width):
            vector=operation([data[i][j] for i in range(height)])
            for i,value in enumerate(vector):
                data[i][j]=value
