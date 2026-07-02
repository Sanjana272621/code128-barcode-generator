from lookup import lookup_width, char_to_value_A, char_to_value_B, char_to_value_C, value_to_char_A, value_to_char_B, value_to_char_C
START_CODE_A = "211412"
START_CODE_B = "211214"
START_CODE_C = "211232"
END_CODE = "2331112"

def encode_A(data):
    encoded_data = []

    for i in data:
        encoded_data.append(char_to_value_A[i])
    
    return encoded_data

def encode_B(data):
    encoded_data = []

    for i in data:
        encoded_data.append(char_to_value_B[i])
    
    return encoded_data

def encode_C(data):
    encoded_data = []

    for i in data:
        encoded_data.append(char_to_value_C[i])
    
    return encoded_data

def calculate_checksum(encoded_data):
    checksum = encoded_data[0] 

    for i in range(1, len(encoded_data)):
        checksum += encoded_data[i] * i 

    checksum %= 103 

    return checksum

def construct_barcode(data, code_type):
    match code_type:
        case "A":
            encoded_data = encode_A(data)
            checksum_char = calculate_checksum(encoded_data)
            checksum = char_to_value_A(checksum_char)
            encoded_data = [START_CODE_A, ] + encoded_data + [checksum, END_CODE]
        case "B":
            encoded_data = encode_B(data)
            checksum_char = calculate_checksum(encoded_data)
            checksum = char_to_value_B(checksum_char)
            encoded_data = [START_CODE_B, ] + encoded_data + [checksum, END_CODE]
        case "C":
            encoded_data = encode_C(data)
            checksum_char = calculate_checksum(encoded_data)
            checksum = char_to_value_C(checksum_char)
            encoded_data = [START_CODE_C, ] + encoded_data + [checksum, END_CODE]

