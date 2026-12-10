def payload_items(packet):
    cells=packet.shape[0]*packet.shape[1]
    return len(packet.coefficients),cells,len(packet.coefficients)/cells
