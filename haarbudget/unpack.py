from .inverse import invert

def decompress(packet):
    r,c=packet.shape
    dense=[[0.0]*c for _ in range(r)]
    for i,j,v in packet.coefficients:
        dense[i][j]=v
    return invert(dense)
