from .packet import Packet

def apply(packet,changes,dropped_energy):
    current={(r,c):v for r,c,v in packet.coefficients}
    for address,value in changes:
        if value is None:
            current.pop(address,None)
        else:
            current[address]=value
    return Packet(packet.shape,tuple((r,c,v) for (r,c),v in sorted(current.items())),dropped_energy)
