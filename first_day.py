#print function
print("my name is Sneha.")
print("I am 19.")

print("My name is Sneha.","I am 19.")

#printing integer where "" is not required
print(23)
print(35)

print(23+35)

#DAY 2 - variables
name = "Sneha" #string  
age = 19 #integer
price = 12.00 #floating value

print("my name is :", name)
print("my age is :", age)

#data types
name = "Sneha"
age = 19
price = 21.4
old = False
a = None

print(type(name))
print(type(age))
print(type(price))
print(type(old))
print(type(a))

#arithmetic operator
a = 5
b = 3

print(a+b)
print(a-b)
print(a*b)
print(a**b) #power 5x5x5 5cube 
print(a%b)  #remainder
print(a/b) 
print(a//b) #3x1=3 so 1

#relational/comparision/conditional operator(always gives us T/F)
a = 2
b = 1
print(a ==b)
print(a !=b)
print(a >=b) 
print(a >b)
print(a <=b)
print(a <b)

#assignment operator
a = 5
a += 10

print("ASSIGNMENT OPERATOR:", a)

a *= 10
print(a)

a = 5
a **= 2
print(a)

#logical operator(not and or)
print("not false")
print("not true")

a = 50
b = 30
print(not(a>b))

a = 50
b = 30
print("OR OPERATOR :", a ==b)

a = 50
b = 30
print(a>b)

#identity operator (check whether 2 var are the same obj in memory, not just equal in value)
a = [1,2,3]
b = a       #b and a point to the same list
c = [1,2,3] #looks same but different place in memory 

print("identity operator:", a is b)      #same memory so True
print(a is c)      #same value  but diff memory
print(a is not c)

p = 256
q = 256
r = 257 
s = 257

print(p is q)
print(r is s) #here the output says true but small integers (from –5 to 256) are cached. That means it should be false.
 
#Membership operator(check something is present inside a string , list, tuple etc)
fruits = ["apple","grapes","orange"]

print("MEMBERSHIP OPERATOR:","apple" in fruits)
print("mango" in fruits)
print("mango" not in fruits)

#bitwise operators (works on bits 0s & 1s of number)
a = 5
b = 3

print("BITWISE OPERATOR:", a&b)
print(a|b)
print(a^b)
print(a<<1)
print(a>>1)


#type conversion 
x = 2
y = 3.2
z = x + y 
print(z)
#if integer and float then int automatically becomes float.

x =  float("2")
y = 4

print(type(x))
print(x+y)

#type casting
#a = "2" 
#b = 4.25 #we can never add string in floating value 

#print(a+b) #output will not come cs string (value remains constant) cha we can't add

#yesto situation ma jasma string huncha ani output error huncha simply teslai type cast garera sahi value ma we can convert.
x = float ("2")
y = 4.2

print("new value is :", x + y)

a = "30"
b = int(a)

print (b)  
print(type(a))
print(type(b))

#x = float("sneha") 
#y = 5.5 

#print(type(a))
#print(a+b)
#we can't type cast charc string to float
