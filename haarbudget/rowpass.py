def rows(data,height,width,operation):
    if width>1:
        for i in range(height):
            data[i][:width]=operation(data[i][:width])
