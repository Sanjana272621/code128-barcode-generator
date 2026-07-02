import csv
import itertools

lookup_width = []
char_to_value_A, char_to_value_B, char_to_value_C = {}, {}, {}
value_to_char_A, value_to_char_B, value_to_char_C = {}, {}, {}

with open('code128.csv', mode='r', newline='', encoding='utf-8') as file:

    csv_reader = csv.reader(file)
    
    for row in itertools.islice(csv_reader, 1, None):
        lookup_width.append(str(row[4]))
        value_to_char_A[int(row[0])] = row[1]
        value_to_char_B[int(row[0])] = row[2]
        value_to_char_C[int(row[0])] = row[3]

        char_to_value_A[(row[1])] = int(row[0])
        char_to_value_B[(row[2])] = int(row[0])
        char_to_value_C[(row[3])] = int(row[0])
