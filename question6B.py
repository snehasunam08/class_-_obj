#ask user for a number (input) and
#if none found in array, say no items found
#if count of occurence <5 found, say found N items(where N is the occurrence)
#if count of occurrence >=5 found, say many items found.


arr = [4,7,5,3,8,5,2,1]
num = int(input("enter a number:"))
count = 0 
for numbers in arr:
    if numbers == num:
        count = count + 1

if count == 0:
    print("no items found")
elif count <= 5:
    print("found", count, "items")
else:
    print("many items found")
