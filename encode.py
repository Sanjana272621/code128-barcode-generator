from lookup import lookup_width, char_to_value_A, char_to_value_B, char_to_value_C, value_to_char_A, value_to_char_B, value_to_char_C
START_CODE_A = 103
START_CODE_B = 104
START_CODE_C = 105
END_CODE = 107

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

def calculate_checksum(encoded_data, code_type):
    match code_type:
        case "A":
            checksum = START_CODE_A

            for i in range(len(encoded_data)):
                checksum += encoded_data[i] * (i+1) 
        case "B":
            checksum = START_CODE_B

            for i in range(len(encoded_data)):
                checksum += encoded_data[i] * (i+1) 
        case "C":
            checksum = START_CODE_C

            for i in range(len(encoded_data)):
                checksum += encoded_data[i] * (i+1) 
    checksum %= 103 

    return checksum

def construct_barcode(data, code_type):
    match code_type:
        case "A":
            encoded_data = encode_A(data)
            checksum = calculate_checksum(encoded_data, "A")
            encoded_data = [START_CODE_A, ] + encoded_data + [checksum, END_CODE]
        case "B":
            encoded_data = encode_B(data)
            checksum = calculate_checksum(encoded_data, "B")
            encoded_data = [START_CODE_B, ] + encoded_data + [checksum, END_CODE]
        case "C":
            encoded_data = encode_C(data)
            checksum = calculate_checksum(encoded_data, "C")
            encoded_data = [START_CODE_C, ] + encoded_data + [checksum, END_CODE]

    return encoded_data

