name = input("enter your name:")
print(f"Hello, {name}! Welcome to Python.")

a = int(input("enter first number:"))
b = int(input("enter second number:"))
sum = a + b 
difference = a - b
product = a * b 
quotient = a / b 

print (sum)
print (difference)
print (product)
print (quotient)


a = 2
b = 4
a,b = b,a
print (b)
print (a)


number = int(input("enter a number"))
if number is int:
    print(type(number))
else:
    print ("float")