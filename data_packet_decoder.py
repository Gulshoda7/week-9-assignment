def decode_packet(packet_string, required_fields):
    keys =[]
    values = []
    missing_list = []
    if packet_string[-1]==';':
        packet_string=packet_string[:-1]
        pairs_list = packet_string.split('|') 
    else:
        return "Error: Invalid packet format."
    for pair in pairs_list:
        if ':' in pair:
            key, value = pair.split(':',1)
            keys.append(key)
            values.append(value)
    for req in required_fields:
        if not req in keys:
            missing_list.append(req)
    if missing_list!= []:
        return f'Error: Missing required fields: {missing_list}'
    result = []
    for req in required_fields:
        index=keys.index(req)
        result.append(values[index])
    return result

packet1 = "ID:A45F|STATUS:OK|PAYLOAD:Data123|CHECKSUM:XYZ;"
required1 = ["ID", "STATUS", "PAYLOAD"]
print(decode_packet(packet1, required1))

# Test Case 2: Valid packet but missing a required field
packet2 = "ID:B98C|STATUS:PENDING;"
required2 = ["ID", "STATUS", "PAYLOAD"]
print(decode_packet(packet2, required2))

# Test Case 3: Packet with invalid format (missing semicolon)
packet3 = "ID:C12D|STATUS:ERROR"
required3 = ["ID"]
print(decode_packet(packet3, required3))

# Test Case 4: Valid packet, different order of fields
packet4 = "PAYLOAD:MoreData|STATUS:OK|ID:D45E;"
required4 = ["ID", "STATUS", "PAYLOAD"]
print(decode_packet(packet4, required4))