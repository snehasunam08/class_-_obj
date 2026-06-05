#for each method, create a custom function that does the same.

def custom_append(list,item):
    list += [item]

a = [8,9,7]
custom_append (a,3)
print(a)

def custom_insert(list,index,item):
    list (index) += [item]
    
b= (4,1,5)
custom_insert(b,1,5)
print(b)


c = [7,"God",8]



def custom_len(my_list_or_string):
    count = 0
    for item in my_list_or_string:
        count += 1
    return count
my_list = [1, 2, 3]
print(custom_len(my_list))  # Output: 3

my_string = "hello"
print(custom_len(my_string))  # Output: 5 

 

def custom_pop(my_list):
    if not my_list:  # Check if empty
        raise IndexError("pop from empty list")
    last_item = my_list[-1]  # Get the last one
    my_list[:] = my_list[:-1]  # Remove it by slicing
    return last_item

my_list = [1, 2, 3]
removed = custom_pop(my_list)
print(removed)  # Output: 3
print(my_list)  # Output: [1, 2]


