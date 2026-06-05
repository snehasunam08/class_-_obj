#lambda
#def calc_something(a,b,calculating_function):
 #   print(calculating_function(a,b))
    
#calc_something((5,4,lambda a,b:a+b ))

    
#x = 10
#assert x > 0, "x must be positive"
#print("x is:", x) 


n = int( input("Enter the value:"))
factorial = 1

for i in range(1, n+1):
    factorial = factorial * i

print("Factorial:", factorial)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial (n - 1)

n = int(input("Enter the number:"))
print("Factorial:",factorial(n))