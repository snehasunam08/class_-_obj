we write code to instruct computer to work.

uses translator to translate python language(HLL) to machine(LLL).

Translator-Compiler(translates the entire program at once(C,C++)) and Interpreter(translates line by line(Py, Javascript)).

Python is HLL, simple and easy, less syntax, likely slower, portable (can be use anywhere ios,windows,any OS).

Developed by Guido Van Rossum.

python is an interpreted language.
python intermediate is Byte Code.

Variable names are case-sensitive. a and A is not same.A variable name cannot be any of the Python keywords.
           
Syntax : Indentation,python variables and comments(#)
Indentation refers to the spaces at the beginning of a code line. Python uses indentation to indicate a block of code.
variables are created when you assign a value to it.
Comments start with a #, and Python will render the rest of the line as a comment.Comments can be used to explain Python code.Comments can be used to prevent execution when testing code.



#DAY 2
Character set
Token is smallest unit.When Python reads your code, it first breaks it into tokens before understanding what the code means.
7 Types-keywords,identifiers, Literls,operators,delimiters,Comments,Newlines / Indentation.
1. Keywords
Reserved words with special meaning. Cannot be used as variable names.
python. EXAMPLE : if,else,class , etc
2. Identifiers
Names given to variables, functions, classes, etc.
EXAMPLE: name,age,etc
3. Literals
Fixed constant values written directly in code.
EXAMPLE: sneha,3.14,etc
4. Operators
Symbols that perform operations on values. 
EXAMPLE: +,-,*,/
5. Delimiters
Symbols used to structure code — grouping, separating, or defining.

Operator performs operations by taking in one or more value,to give another value. Performed on variables and values.
Operator 7 types(arithmetic, assignment (j kam garnu parne cha teslai = ko agadi write ) , comparision {T/F} , logical {not/or/and}, identity {is, is not, == }, membership {in, not in}, bitwise
{&:AND, |:OR, ^:XOR, ~:NOT, <<:LEFT SHIFT, >>:RIGHT SHIFT})

NOTE : is = checks memory location/ obj id/ identity.  == checks values
NOTE: // doesn't exist in python. DOES but it is quotient(2 x 1 =2 where 1 is quotient  ) 

data types(integer, string,float, boolean, none,complex)

Type conversion: Automatic conversion done by py.
Type casting: Manual conversion done by you using function. 
To convert from 1 data type to another we do type cast 
we can't type cast charc string to float
You cannot convert complex numbers into another number type.Especially complex to float or int.

If you want to specify the data type of a variable, this can be done with casting.
You can get the data type of a variable with the type() function.


#Day 3
If you want to print multiple words on the same line, you can use the end parameter:
EG: print("hi", end= " ")
    print ("I hate you")

You can combine text and numbers in one output by separating them with a comma.
print ("Today is",16,"Feb")

Variables that are created outside of a function are known as global variables.
Global variables can be used by everyone,both inside of functions and outside.

when you create a variable inside a function, that variable is local, and can only be used inside that function
If you create a variable with the same name inside a function, this variable will be local, and can only be used inside the function. The global variable with the same name will remain as it was, global and with the original value.

To create a global variable inside a function, you can use the global keyword.

If you have a collection of values in a list, tuple etc. Python allows you to extract the values into variables. This is called unpacking.
The f prefix in f"{name} is {age} years old" creates an f-string (formatted string literal).  

Addition + and subtraction - has the same precedence, and therefore we evaluate the expression from left to right eg: 10-5+2 o/p will be 7

You can use spaces or tabs for indentation, but you must use the same amount of indentation for all statements within the same code block.

Zero (0), empty strings (""), None, and empty collections are treated as False. Everything else is treated as True.

This includes positive numbers (5), negative numbers (-3), and any non-empty string vaneko chei atleast something or 1 char should be inside string.


#day 4
conditional statements: if conditions
How If Statements Work
The if statement evaluates a condition (an expression that results in True or False). If the condition is true, the code block inside the if statement is executed. If the condition is false, the code block is skipped.
after if condition is written, next indentation(same amount of spaces for all statements within the same code block) is imp before printing.

The elif keyword is Python's way of saying "if the previous conditions were not true, then try this condition".
You can have as many elif statements as you need. Python will check each condition in order and execute the first one that is true.
Important: Only the first true condition will be executed. Even if multiple conditions are true, Python stops after executing the first matching block.
Use elif when you have multiple mutually exclusive conditions to check. This is more efficient than using multiple separate if statements because Python stops checking once it finds a true condition.

The else statement is executed when the if condition (and any elif conditions) evaluate to False.
you can also have an else without the elif.
The else statement must come last. You cannot have an elif after an else.
You can combine if, elif, and else to create a comprehensive decision-making structure.

shorthand if where awta line ma we can write if and print. Also shorthand if and else (but : is not used while doing this refer to apple.py)This is called a conditional expression (sometimes known as a "TERNARY operator").
When to Use Shorthand If
Shorthand if statements and ternary operators should be used when:

When to Use Shorthand If
1.The condition and actions are simple
2.It improves code readability
3.You want to make a quick assignment based on a condition

The pass Statement
if statements cannot be empty, but if you for some reason have an if statement with no content, put in the pass statement to avoid getting an error.
The pass statement is a null operation - nothing happens when it executes. It serves as a placeholder.
The pass statement is useful in several situations:

why use pass ?
When you're creating code structure but haven't implemented the logic yet
When a statement is required syntactically but no action is needed
As a placeholder for future code during development
In empty functions or classes that you plan to implement later

pass vs Comments
A comment is ignored by Python, but pass is an actual statement that gets executed (though it does nothing). You need pass where Python expects a statement, not just a comment.
While we focus on pass with if statements here, it's also commonly used with loops, functions, and classes.  

#DAY 5
pass,continue,break -loop
pass done up
continue : skip current iteration
break : end and exit the loop
    -=   