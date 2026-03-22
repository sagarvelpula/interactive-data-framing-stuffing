def character_stuffing(message):
    stuffed_message = "STX DLE "
    for i in range(len(message)):
        stuffed_message += message[i]
        if i >= 2 and message[i-2:i+1] in ['DLE', 'dle']:
            stuffed_message += " DLE "
    stuffed_message += " DLE ETX"
    return stuffed_message
