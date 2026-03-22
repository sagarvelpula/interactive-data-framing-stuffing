def variable_framing(message, frame_lengths):
    framed_message = "s"
    index = 0
    for length in frame_lengths:
        for i in range(length):
            if index < len(message):
                if message[index] in ['s', 'd', '*']:
                    framed_message += '*'
                framed_message += message[index]
                index += 1
        framed_message += str(length)
    framed_message += 'd'
    return framed_message
