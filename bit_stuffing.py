def bit_stuffing(binary_message):
    stuffed_message = ""
    consecutive_ones = 0
    for bit in binary_message:
        stuffed_message += bit
        if bit == '1':
            consecutive_ones += 1
            if consecutive_ones == 5:
                stuffed_message += '0'
                consecutive_ones = 0
        else:
            consecutive_ones = 0
    return stuffed_message
