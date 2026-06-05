

#for row_number in range(1,6):
    #spaces_to_print = 5 - row_number + 1

    #for col_number in range(1,spaces_to_print + 1):
     #   print(' ', end ='')

    #for col_num in range(1, row_number + 1):
     #   print('*', end ='')
      #  print()
#left aligned triangle
for row_number in range(1,6):
    for column_number in range(1, row_number + 1):
        print('*', end='')
    print()

#pythonic way 
for row_number in range(1,6):
    print('*' * row_number)

#right aligned trinagle 

for row_number in range(1,6):
    spaces_to_print = 5 - row_number 

    for col_number in range(1, spaces_to_print + 1):
        print(' ', end='')

    for col_number in range(1,row_number + 1):
        print('*', end='')
    print()


#left aligned inverted triangle
 
for row_number in range (5,0, -1):
    for column_number in range(1, row_number + 1):
        print('*', end='')
    print()
    

#right aligned inverted triangle 

for row_number in range(5,0,-1):
    spaces_to_print = 5 - row_number 

    for column_number in range(1,spaces_to_print + 1):
        print('*',end='')

    print()