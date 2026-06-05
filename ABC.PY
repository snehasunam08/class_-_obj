for row_number in range(5,0,-1):
    spaces_to_print = 5 - row_number + 1

    for column_number in range(1,spaces_to_print + 1):
        print('',end='')

    for col_number in range(1,row_number + 1):
        print('', end='')

    print()


for row_number in range(1,6):
    spaces_to_print = 5 - row_number
    for column_number in range(1,spaces_to_print + 1):
        print(' ', end='')
    for column_number in range(1,row_number+1):
        print(' *', end='')
    print()


for row in range(8):
    for col in range(8):
        if row == 0 or row == 7 or col == 0 or col == 7:
            print('*', end='')
        elif row == col or row + col == 7:
            print('*', end='')
        else:
            print(' ', end='')
    print()



x = [1,2,3]
y = x
y.append(4)
print(x)

a = b = c = 10
b = 20
print(a,b,c)