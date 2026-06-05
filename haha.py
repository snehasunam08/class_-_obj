
for row_number in range(5, 0, -1):
    spaces_to_print = 5 - row_number
    for col_number in range(1, spaces_to_print + 1):
        print(' ', end='')

    for col_number in range(1, row_number + 1):
        print('*', end='')
    print()

for row_number in range(1,6):
    spaces_to_print = 5 - row_number 
    for col_number in range(1, spaces_to_print + 1):
        print(' ', end='')

    for col_number in range(1,row_number + 1):
        print(' *', end='')
    print()
