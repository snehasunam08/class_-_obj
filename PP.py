for row_number in range(5,0, -1):
    stars_to_print = 5 - row_number + 1
    for col_number in range(1, row_number):
        print(' ', end='')
    for col_number in range(1, stars_to_print + 1):
        print(' *', end='')
    print()

#OR 
for row_number in range(1,6):
    spaces_to_print = 5 - row_number 
    for col_number in range(1, spaces_to_print + 1):
        print(' ', end='')

    for col_number in range(1,row_number + 1):
        print(' *', end='')
    print()



for row_number in range(5,0, -1):
    stars_to_print = 5 - row_number + 1
    for col_number in range(1, row_number):
        print(' ', end='')
    for col_number in range(1, stars_to_print + 1):
        print('*', end='')
    print()

for row_number in range(1,6):
    spaces_to_print = 5 - row_number 
    for col_number in range(1, spaces_to_print + 1):
        print(' ', end='')

    for col_number in range(1,row_number + 1):
        print('*', end='')
    print()


for i in range(1,6):
    for j in range(1, i + 1):
        print("*", end="")
    print()

## Pythonic way
for i in range(1,6):
    print('*' * i)


for i in range(5,0, -1):
    for j in range(1, i + 1):
        print("*", end="")
    print()

## Pythonic way
for i in range(5,0, -1):
    print('*' * i)


#for i in range(1,6):
  #  for j in range(1,i+1):
   #     print('*', end='')
   # print()