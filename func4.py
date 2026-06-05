#scope of variables : LOCAL & GLOBAL 
#
number = int(input("enter the number:"))
i = 1
aggr = 1
while i <= number:
    aggr = i * aggr 
    i = i + 1

print (f"Factorial: {aggr}")

number = int(input("enter the number:"))   
i = 1
aggr = 1
for i in range(1,number):
    aggr = i * aggr
    i = i + 1

print (f"Factorial: {aggr}")

