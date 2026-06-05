#why if elif else
#which is required(if) which is opt 
#why << (defines scopes)

#create a function using positional argument, keyword argument and default argument.
#write a function :
#name: test_function 
#parameters : first_parameter,second_parameter, third parameters
#default value: third_parameter = "default value"
#task: Print all the parameters

#positional argument
def test_function(first_parameter, second_parameter, third_parameter):
    print(first_parameter, second_parameter, third_parameter)

test_function(10,20,30)

#keyword argument
def test_function(first_parameter, second_parameter, third_parameter):
    print(first_parameter, second_parameter, third_parameter)

test_function(second_parameter=2, first_parameter = 12, third_parameter = 15)

#default argument jaile pani back bata start hunu parcha. ambiguity awta term cha.
def test_function(first_parameter, second_parameter, third_parameter = 7):
    print(first_parameter, second_parameter, third_parameter)

test_function(55,91)
