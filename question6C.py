#find the number with most repetition with repetition count(nested loop)
#Ex: [1,3,4,5,5,7,5,5,5,5,5,5,9,5,5,5]
#Max Repeated Number:5
#Repetition count: 11

numbers = [1,3,4,5,5,7,5,5,5,5,5,5,9,5,5,5]
count = 0 
max_count = 0 #how many times a number appears
max_number = numbers[0] #which number is repeating the most

for number in numbers: #outer loop jasle pick garcha 1 no at a timer
    count = 0   
    for n in numbers:  #inner loop counts kati times tyo selected no appear huncha list ma 
    
        if number == n:
            count = count + 1
 
    if count > max_number:
        max_count = count
        max_number = number

print("max repeated number:", max_number)
print("repetition count:", max_count)


#Ask the user for a number and print the max number of consecutive occurrences of that number in the array.
#Example : [1,3,4,5,5,7,5,5,5,5,5,5,9,5,5,5]
#user input = 5 
#result = 6

