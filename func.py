#function is a reusable function. func ma def keyword use huncha, () use garnu parcha, : pani
#() yesko inside j val huncha func expects that only jaslai hami parameters vanchim.

#after calling actual values lai positional argument vancha
#whats the difference btw positional argument and keyword argument jun order ma  func define vako cha tei order ma position ma define vako cha tyai add huncha
#suppose (a,b) , if (b= 5, a= 2) then a= 5 and b = 2 
# default arguments is used when no argument is provided.

def calculate_sum(a, b): #function definition #a & b = parameters
    sum_val = a + b  
    print(sum_val)

calculate_sum(5,5) #function calling
calculate_sum(8,2) #8,2 = argument
calculate_sum(3,7)
    
#Parameters are defined variables in the function header, while arguments are the actual values passed during a function call.

x = "sneha" #GLOBAL VARIABLE

def user_name():
    x = "sai" #LOCAL VARIABLE
    print("name is " + x)

user_name()

print("name is " + x )


#To create a global variable inside a function, you can use the global keyword.


def user_name():
    global x
    x = "love"

user_name()

print("name is " + x)

#we can change var inside func using global keyword.
x = "bro"

def nick_name():
    global x
    x = "bhai"

nick_name()

print("he's my " + x)



#write a function that just prints hello
def say_hello(hello):  #function definition 
    print("hello world")

say_hello("hello world") #function calling
say_hello("hello world")
say_hello("hello world")

#2 create a function with two parameterss(start and end):
#A) print from start to end using for and while loop 

def function(start,end):
    number = range(start, end+1) #0 - 8 samma show garthyo but +1 garera 9 samma show garcha.
    for numbers in number:
        print(numbers)
function(0,9)


def function(start,end):
   i = start
   while i <= end :
        print(i)
        i += 1
function(0,10)


#3 create a function with three parameters: (start,end,is_inclusive): #is_inclusive= BOOLEAN
#A) Print from start to end using for and while loop
#B) Is_inclusive = true? print including end, else print excluding end

def function(start, end, is_inclusive):
    if is_inclusive:
        for i in range(start, end + 1):
            print(i)
        
    else:
        for i in range(start, end +1):
            print(i)
function(1, 10, False)


def function(start, end, is_inclusive):
    i = start
    if is_inclusive == True:
            while i<= end:
             print(i)
             i = i + 1
function(1, 10, True)

#create a function custom_max that prints max number in an array
#A) The array must be passed as parameter

def custom_max(number):
    max_number = 0 
    for numbers in  number:
        if numbers > max_number:
            max_number = numbers
    print(max_number) 
custom_max ([40,3,14,5,3,17])