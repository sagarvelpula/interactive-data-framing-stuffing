def fixed_framing(message, frame_length):
    framed_message = "s"
    for i, char in enumerate(message):
        if char in ['s', 'd', '*']:
            framed_message += '*'
        framed_message += char
        if (i + 1) % frame_length == 0:
            framed_message += '$'
    framed_message += 'd'
    return framed_message
