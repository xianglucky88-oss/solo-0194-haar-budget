def budget_for(packets,max_error):
    for packet in packets:
        if packet.dropped_energy/(packet.shape[0]*packet.shape[1])<=max_error:
            return packet
    return None
