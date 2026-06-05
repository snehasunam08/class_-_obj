#advance ma use huncha
#what is high order function?
# 

#Write a program: (Higher order function)
#with a function:
#calc_something(a,b,calculating_function)
#Pass add,subtract,divide, multiply to it all the calculations
   #cal_something(a,b,add)
   #cal_something(a,b,subtract)
   #cal_something(a,b,divide)
   #cal_something(a,b,multiply)


def add(a,b):
    print("sum:",a +b)

def calc_something(a,b,calculating_function):
     calculating_function(a,b)

calc_something(43,32,add)

def subtract(a,b):
    print("subtract:",a - b)

calc_something(43,32,subtract)

def multiply(a,b):
    print("multiply:",a * b)

calc_something(3,2,multiply)

def divide(a,b):
    print("divide:",a / b)

calc_something(4,2,divide)










