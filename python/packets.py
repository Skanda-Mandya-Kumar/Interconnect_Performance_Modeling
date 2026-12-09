def wire_bytes(t,header=16):
    if t.kind=="read":return header,header+t.payload
    if t.kind=="write":return header+t.payload,header
    if t.kind=="atomic":return header+t.payload,header+t.payload
    if t.kind=="snoop":return header,header+t.payload
    return header,header
