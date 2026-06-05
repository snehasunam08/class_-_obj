
x = [10,20,30]
x.sort(reverse=True)
print(x)

a = [1,2,2,4]
b = a
a.remove(1) #values not index
print(a)
print(b) #a ma j cha b ma tei a=b
x = [6,7,8,9]
x = a.copy()
print (x)


a = [1,2,3]
b = [1,2,3,4]
c=a.copy()
print(c)


x = 'awesome'
def myfunc():
  x = 'fantastic'
myfunc()
print('Python is ' + x)