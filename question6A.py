#create an array of numbers using array literal
#find min 
#max 
#average 
#sum 
#even number count 
#odd number count

#minimum
num = [28,43,50,77,93]
current_minimum = 100

for current_number in num:
    print("current number:", current_number)
    print("current minimum:",current_minimum)
    if current_number < current_minimum:
        print("new minimum found:", current_number)
        current_minimum = current_number
    else:
        print("no minimum found")


#maximum
num = [27,54,10,83,95]
current_maximum = 100

for current_number in num:
    print("current_number:", current_number)
    print("current_maximum:", current_maximum)
    if current_number > current_maximum:  
        print("new maximum found:", current_number)
        current_maximum = current_number
    else:
        print("no maximum found")


#average
num = [2,4,6,6,10]
sum = 0 
count = 0
for numbers in num:
    sum = sum + numbers
    count = count + 1
average = sum/count

print("average=",average) 


#sum
num = [10,5,3,8,9]
i = 0 
for numbers in num:
    i = i + numbers
print ("sum=:",i)



#even 
count = 0 
num = [3,4,1,5,8]
for numbers in num:
     if numbers % 2 == 0:
         count = count + 1
print("even_count is:",count) 


#odd
count = 0 
num = [3,4,1,5,8]
for numbers in num:
     if numbers % 2!= 0:
         count = count + 1
print("odd_count is:",count) 




