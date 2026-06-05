#Variable- Length Arguments (*arg) dherai parameters we can put. awta array dinu then we will handel. 
def add(*numbers):  #* le jati pani parameters accept garcha sabai lai array banawcha ani numbers vanera dincha cs usually (a,b,c) huncha but if we assign (1,2,3,4) where 4 goes ans is no where so *is used.   
    print(sum(numbers))
    for i in numbers:
        print(i)

add(3,2,7,6)
add(2)

#IMPORTANT : Return statement #return ja cha tya dekhi tala func run hundaina.
name = "sneha" #this is global variable (see notes).
#yesle simple sneha value lai assign garcha name ma who does this is return statement
#why we need? to exit the func (break in loop to end) and data pani return garna sakcha , return the value.
def get_name():
    return "get_name hello"

name = "Hello"
name = "get_name"



#res= print("hello ") print le j return garcha tei return le garcha 
#return res 