#print only the even numbers from 1 - 100 using STEP and CONTINUE.
#step comes from the range() function  which is used in loop (mainly for loop)and part of iteration
#continue comes under loop control statement that is BREAK, CONTINUE, PASS
#Continue skips the current loop iteration and goes to next number 

for i in range(1,101):
    if i % 2 != 0:    #if the number is odd
        continue 
    print(i) 

for i in range(2,101,2):
    print(i)   #using step here 

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
result = 0

for i in range(b):
    result = result + a

print("Result:", result)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
result = 0
i = 0

while i < b:
    result = result + a
    i = i + 1

print("Result:", result) 