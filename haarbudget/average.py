from math import sqrt

def global_average(packet):
    return next((value for row,col,value in packet.coefficients if (row,col)==(0,0)),0)/sqrt(packet.shape[0]*packet.shape[1])
