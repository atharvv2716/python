Python

Python is a general-purpose interpreted, interactive, object-oriented, and high-level programming language.It contains features of both C and Java programming language.

Python is a case sensitive programming language.

How Python work:

source code/program------>bytecode------>binary/machine            code---->computer
(sample.py)                       (sample.pyc)                                              (output)

PVM(python virtual machine) interpreter: convert byte code into machine code
Identifier:

“An identifier is a name given to an entity”.

Identifier is a user-defined name given to a variable, a function, a class, a module, or any other object.

Examples of a valid identifier:

num1
FLAG
get_user_name
userDetails
_1234

An identifier cannot start with a digit.eg 1num.

cannot use special symbols in the identifiers name.Symbols like ( !, @, #, $, %, . ) are invalid.eg num$1.

A keyword cannot be used as an identifier. In Python, keywords are the reserved names that are built-in in Python.
Constant:
A constant is an identifier whose values cannot be changed throughout the execution of the program whereas variable values keep on changing.
There are no constants in Python, the way they exist in C and Java.
We can define a constant written in all capital letters separating words with _ .But defined constants are not actually a constant just for remembering we define constants in capital letters.

Variable:
In python variables are considered as a tag and values are considered as objects. In python, memory is allocated to the values instead of variables. While in C and Java memory is allocated to the variable not to the values. 
Every variable name should start with alphabet or underscore(_)
No space are allowed in variable declaration 
Except underscore(_) no other special symbol are allowed in the middle of variable declaration 
No reserved keyword can be use a variable name
Note:- In python memory allocated to the values, while in C and Java memory is allocated to the variable. 
 
>>>a=100
>>> id(a)
8791191328816
>>> b=100
>>> id(b)
8791191328816
In the above example both a and b have the same memory address because in python memory is allocated to the values instead of variables. Due to which less memory is utilized. While in C and Java each variable is allocated a different memory address.
>>> a= 100
>>> a=200
>>> print(a)
>>>200
In this example first we assign value 10 to the variable a after that we assign 20 to the variable b. As we discuss, python allocates memory to the address not to the variable. As value 10 has no tag variable as variable a given the value 20, so value 10 will become useless and it will be deleted by the garbage collector in python. 

print() function:


print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)

file: This is an optional parameter that specifies the file where you want to print the output. By default, it's set to `sys.stdout`, which means it prints to the standard output (usually the console).

flush: This is an optional parameter that, when set to `True`, forces the output to be flushed immediately. By default, it's set to `False`.

Type Conversion:

In Python, data type conversion, also known as type casting, can be performed explicitly and implicitly.

1. Implicit Type Conversion (Automatic Type Conversion):
   Implicit type conversion occurs automatically when Python converts one data type to another without any direct action from the programmer. 

2. Explicit Type Conversion (Type Casting):
   Explicit type conversion, also known as type casting, involves the programmer explicitly converting one data type to another. You can use built-in functions like `int()`, `float()`, `str()`, and others to convert between data types. This is useful when you want to control the type conversion or when it's not happening automatically, and you want to ensure compatibility.

Explicit type conversion:

int(x): Converts `x` to an integer.
float(x): Converts `x` to a floating-point number.
str(x): Converts `x` to a string.
bool(x): Converts `x` to a boolean value.
list(x): Converts `x` to a list.
tuple(x): Converts `x` to a tuple.
set(x): Converts `x` to a set.
bin(x): Convert ‘x’ to a binary


input() function:
In Python, you can get input from the user using the `input()` function. 

input() function always returns the user's input as a string. If you need the input in a different data type, like an integer or a float, you should perform explicit type conversion after using input().
It stops the flow of the program until the user input the details.
