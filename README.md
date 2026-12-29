# 🐍 Python

## 📑 Table of contents
- [How Python work:](#section-001)
- [Identifier:](#section-002)
- [Constant:](#section-003)
- [Variable:](#section-004)
- [print() function:](#section-005)
- [Type Conversion:](#section-006)
  - [1. Implicit Type Conversion (Automatic Type Conversion):](#section-007)
  - [2. Explicit Type Conversion (Type Casting):](#section-008)
- [input() function:](#section-009)
- [Operators:](#section-010)
  - [1.Python Arithmetic Operator](#section-011)
  - [2.Python Comparison Operator](#section-012)
  - [3.Python Logical Operator](#section-013)
  - [4.Assignment Operators:](#section-014)
  - [5.Bitwise Operators:](#section-015)
  - [6.Python Membership Operators:](#section-016)
  - [7.Python Identity Operators:](#section-017)
  - [Operator precedence :](#section-018)
- [If statement:](#section-019)
- [If else statement:](#section-020)
- [If-elif statement:](#section-021)
- [While loop:](#section-022)
- [range() function:](#section-023)
- [For loop:](#section-024)
- [Break statement:](#section-025)
- [Continue Statement:](#section-026)
- [Datatype:](#section-027)
  - [Built-in Datatype:](#section-028)
  - [1. None Type:](#section-029)
  - [2. Numeric type /Number:](#section-030)
  - [3. Sequence Type:](#section-031)
  - [4. Sets:](#section-032)
  - [5. Mapping type/ dict/ dictionary:](#section-033)
- [Mutable And Immutable:](#section-034)
  - [Mutable:](#section-035)
  - [Immutable:](#section-036)
- [String:](#section-037)
  - [1. Creating Strings:](#section-038)
  - [2. String Concatenation:](#section-039)
  - [3. String Length:](#section-040)
  - [4. String Slicing:](#section-041)
  - [5. Basic String Operations:](#section-042)
  - [String Method:](#section-043)
- [Function:](#section-044)
- [Types of functions:](#section-045)
  - [Built-in Functions:](#section-046)
  - [User-Defined Functions:](#section-047)
  - [1. Function Definition:](#section-048)
  - [2. Function Call:](#section-049)
- [Parameter And Argument:](#section-050)
  - [Parameter:](#section-051)
  - [Argument:](#section-052)
- [Nested Function:](#section-053)
- [Passing function as a parameter:](#section-054)
- [Argument:](#section-055)
  - [Actual Argument And Formal Argument:](#section-056)
  - [1. Actual Argument (Actual Parameter):](#section-057)
  - [2. Formal Argument (Formal Parameter):](#section-058)
- [Type of Arguments:](#section-059)
  - [1. Positional Arguments:](#section-060)
  - [2. Keyword Arguments:](#section-061)
  - [3. Default Arguments:](#section-062)
  - [4. Variable length argument:( \*args (Arbitrary Positional Arguments) ):](#section-063)
  - [5.Keyword Variable length argument: (\*\* kwargs (Arbitrary Keyword Arguments) ):](#section-064)
- [Lambda Function:](#section-065)
- [Nested lambda function:](#section-066)
- [Local variable:](#section-067)
- [Global Variable:](#section-068)
- [Global keyword:](#section-069)
- [Globals Function:](#section-070)
- [Recursive function:](#section-071)
- [Decorator:](#section-072)
- [List:](#section-073)
- [List Method:](#section-074)
- [Slicing of List:](#section-075)
- [Concatenation of list:](#section-076)
- [Nested List:](#section-077)
- [List Function:](#section-078)
- [Tuple:](#section-079)
  - [1. Definition and Syntax:](#section-080)
  - [2. Immutable Nature:](#section-081)
  - [3. Mixed Data Types:](#section-082)
  - [4. Accessing Elements:](#section-083)
  - [5. Length:](#section-084)
  - [Use Cases:](#section-085)
  - [Tuple method:](#section-086)
  - [1. count() method:](#section-087)
  - [2. index() method:](#section-088)
- [Set:](#section-089)
- [Set operations:](#section-090)
  - [1. Union (| or \`union()\`):](#section-091)
  - [2. Intersection (&amp; or \`intersection()\`):](#section-092)
  - [2.1 intersection\_update():](#section-093)
  - [3. Difference (- or \`difference()\`):](#section-094)
  - [3.1 difference\_update():](#section-095)
  - [4. Symmetric Difference (^ or \`symmetric\_difference()\`):](#section-096)
  - [4.1 symmetric\_difference\_update():](#section-097)
  - [Subset and Superset Concept:](#section-098)
  - [subset:-](#section-099)
  - [Superset:-](#section-100)
  - [5. Subset (\`issubset()\`):](#section-101)
  - [6. Superset (\`issuperset()\`):](#section-102)
  - [7. Disjoint Sets:](#section-103)
- [Adding and Removing Elements:](#section-104)
  - [1. add(element):](#section-105)
  - [2.  update(iterable):](#section-106)
  - [3. remove(element):](#section-107)
  - [4. discard(element):](#section-108)
  - [5. pop():](#section-109)
- [Copy and Clear method:](#section-110)
  - [Copy():](#section-111)
  - [clear():](#section-112)
- [Dictionary:](#section-113)
- [Rules for defining a dictionaries:](#section-114)
  - [1. Enclosure with Curly Braces (\`\{\}\`):](#section-115)
  - [2. Keys are Unique:](#section-116)
  - [3. Keys are Immutable:](#section-117)
  - [4. Key-Value Pairs:](#section-118)
  - [5. Order (Python 3.7 and later):](#section-119)
  - [6. Accessing Values:](#section-120)
  - [7. Mutable:](#section-121)
- [Dictionaries Method:](#section-122)
  - [1.clear():](#section-123)
  - [2.copy():](#section-124)
  - [3.fromkeys():](#section-125)
  - [4.get():](#section-126)
  - [5.items():](#section-127)
  - [6.key():](#section-128)
  - [7.values():](#section-129)
  - [8.pop():](#section-130)
  - [9.popitem():](#section-131)
  - [10.setdefault():](#section-132)
  - [11.update():](#section-133)
- [List Comprehension:](#section-134)
  - [Nested If statement:](#section-135)
  - [If else statement:](#section-136)
  - [Nested For loop Statement:](#section-137)
- [Higher order Function:](#section-138)
  - [1.map():](#section-139)
  - [2.filter():](#section-140)
  - [3.reduce():](#section-141)
- [Call by value vs call by reference](#section-142)
  - [Example 1: Immutable (int, str, tuple = Call by Value-like)](#section-143)
  - [Example 2: Mutable (list, dict = Call by Reference-like)](#section-144)
  - [Summary](#section-145)

Python is a general-purpose interpreted, interactive, object-oriented, and high-level programming language.It contains features of both C and Java programming language.

Python is a case sensitive programming language.

<a id="section-001"></a>
## 📘 How Python work:

```text
source code/program------>bytecode------>binary/machine            code---->computer
(sample.py)                       (sample.pyc)                                              (output)
```

PVM(python virtual machine) interpreter: convert byte code into machine code

<a id="section-002"></a>
## 📘 Identifier:

“An identifier is a name given to an entity”.

1. Identifier is a user-defined name given to a variable, a function, a class, a module, or any other object.

Examples of a valid identifier:

- num1

- FLAG

- get\_user\_name

- userDetails

- \_1234

2. An identifier cannot start with a digit.eg 1num.

3. cannot use special symbols in the identifiers name.Symbols like ( !, @, \#, $, %, . ) are invalid.eg num$1.

4. A keyword cannot be used as an identifier. In Python, keywords are the reserved names that are built-in in Python.

<a id="section-003"></a>
## 📘 Constant:

A constant is an identifier whose values cannot be changed throughout the execution of the program whereas variable values keep on changing.

There are no constants in Python, the way they exist in C and Java.

We can define a constant written in all capital letters separating words with \_ .But defined constants are not actually a constant just for remembering we define constants in capital letters.

<a id="section-004"></a>
## 📘 Variable:

In python variables are considered as a tag and values are considered as objects. In python, memory is allocated to the values instead of variables. While in C and Java memory is allocated to the variable not to the values.

Every variable name should start with alphabet or underscore(\_)

No space are allowed in variable declaration

Except underscore(\_) no other special symbol are allowed in the middle of variable declaration

No reserved keyword can be use a variable name

Note:- In python memory allocated to the values, while in C and Java memory is allocated to the variable.

```pycon
>>>a=100
>>> id(a)
8791191328816
>>> b=100
>>> id(b)
8791191328816
```

In the above example both a and b have the same memory address because in python memory is allocated to the values instead of variables. Due to which less memory is utilized. While in C and Java each variable is allocated a different memory address.

```pycon
>>> a= 100
>>> a=200
>>> print(a)
>>>200
```

In this example first we assign value 10 to the variable a after that we assign 20 to the variable b. As we discuss, python allocates memory to the address not to the variable. As value 10 has no tag variable as variable a given the value 20, so value 10 will become useless and it will be deleted by the garbage collector in python.

<a id="section-005"></a>
## 📘 print() function:

```python
print(*objects, sep=' ', end='\n', file=sys.stdout, flush=False)
```

file: This is an optional parameter that specifies the file where you want to print the output. By default, it's set to \`sys.stdout\`, which means it prints to the standard output (usually the console).

flush: This is an optional parameter that, when set to \`True\`, forces the output to be flushed immediately. By default, it's set to \`False\`.

<a id="section-006"></a>
## 📘 Type Conversion:

In Python, data type conversion, also known as type casting, can be performed explicitly and implicitly.

<a id="section-007"></a>
### 🔹 1. Implicit Type Conversion (Automatic Type Conversion):

Implicit type conversion occurs automatically when Python converts one data type to another without any direct action from the programmer.

<a id="section-008"></a>
### 🔹 2. Explicit Type Conversion (Type Casting):

Explicit type conversion, also known as type casting, involves the programmer explicitly converting one data type to another. You can use built-in functions like \`int()\`, \`float()\`, \`str()\`, and others to convert between data types. This is useful when you want to control the type conversion or when it's not happening automatically, and you want to ensure compatibility.

Explicit type conversion:

int(x): Converts \`x\` to an integer.

float(x): Converts \`x\` to a floating-point number.

str(x): Converts \`x\` to a string.

bool(x): Converts \`x\` to a boolean value.

list(x): Converts \`x\` to a list.

tuple(x): Converts \`x\` to a tuple.

set(x): Converts \`x\` to a set.

bin(x): Convert ‘x’ to a binary

<a id="section-009"></a>
## 📘 input() function:

In Python, you can get input from the user using the \`input()\` function.

input() function always returns the user's input as a string. If you need the input in a different data type, like an integer or a float, you should perform explicit type conversion after using input().

It stops the flow of the program until the user input the details.

<a id="section-010"></a>
## 📘 Operators:

<a id="section-011"></a>
### 🔹 1.Python Arithmetic Operator

![1.Python Arithmetic Operator](assets/python-notes/image7.png)

In the floor division // rounds the result down to the nearest whole number

<a id="section-012"></a>
### 🔹 2.Python Comparison Operator

![2.Python Comparison Operator](assets/python-notes/image2.png)

In comparison /Relational operators result is in the form of True or False.

eg:

```python
x = 5
y = 3
print(x == y)
```

```text
o/p - False
```

returns False because 5 is not equal to 3

<a id="section-013"></a>
### 🔹 3.Python Logical Operator

![3.Python Logical Operator](assets/python-notes/image4.png)

In logical operators the result is in the form of True or False.

```text
                      —-----------AND Operator—----------
True and Expression=Expression
False and Expression= False
True and Expression1 and Expression2 = Expression2
False and Expression1 and Expression2 = False

                      —-----------OR Operator—----------
True or Expression = True
False or Expression = Expression
True or Expression1 or Expression2 = True
False or Expression1 or Expression2 = Expression1
```

```pycon
>>> a = 10
>>> b = 20
>>> c = 30
>>> print(a<b and c)
o/p- 30
>>> a = 10
>>> b = 20
>>> c = 30
>>> d = 40
>>> print(a<b and c and d)
o/p- 40
>>> a = 10
>>> b = 20
>>> c = 30
>>> d = 40
>>> print(a<b and a<d and c)
o/p- 30
```

<a id="section-014"></a>
### 🔹 4.Assignment Operators:

![4.Assignment Operators:](assets/python-notes/image6.png)

<a id="section-015"></a>
### 🔹 5.Bitwise Operators:

![5.Bitwise Operators:](assets/python-notes/image1.png)

<a id="section-016"></a>
### 🔹 6.Python Membership Operators:

![6.Python Membership Operators:](assets/python-notes/image3.png)

<a id="section-017"></a>
### 🔹 7.Python Identity Operators:

![7.Python Identity Operators:](assets/python-notes/image5.png)

Same will be for is not.

<a id="section-018"></a>
### 🔹 Operator precedence :

Operator precedence : which operator executes first while execution, like BODMAS in mathematics the same way in python there is PEMDAS.

![Operator precedence :](assets/python-notes/image8.png)

<a id="section-019"></a>
## 📘 If statement:

Syntax

```python
if condition:
    # Code to be executed if the condition is True
```

If the condition is true then only the block of statements inside the if statement will be executed.

<a id="section-020"></a>
## 📘 If else statement:

Syntax

```python
if condition:
    # Code to be executed if the condition is True
else:
    # Code to be executed if the condition is False
```

If the condition is true then only the block of statements inside the if statement will be executed otherwise the else part will be executed.

<a id="section-021"></a>
## 📘 If-elif statement:

Syntax

```python
if condition1:
    # Code to be executed if condition1 is True
elif condition2:
    # Code to be executed if condition2 is True
elif condition3:
    # Code to be executed if condition3 is True
# ...
else:
    # Code to be executed if none of the conditions are True
```

The if-elif (short for "else if") statement in Python allows you to evaluate multiple conditions and execute different blocks of code based on the first condition that is True.

If the condition is true then only the block of statements inside the if statement will be executed otherwise the elif part will be executed

If all conditions are false then lastly the else part will be executed.

<a id="section-022"></a>
## 📘 While loop:

The \`while\` loop in Python is used to repeatedly execute a block of code as long as a specified condition is \`True\`.

Syntax

```python
while condition:
    # Code to be executed as long as the condition is True
```

It's important to be cautious with \`while\` loops to avoid infinite loops, where the condition is always \`True\`, leading to continuous execution. To prevent this, ensure that the condition becomes \`False\` at some point to exit the loop.

<a id="section-023"></a>
## 📘 range() function:

The \`range()\` function in Python is used to generate a sequence of numbers. It is often used in combination with loops, especially with the \`for\` loop, to iterate over a sequence of numbers. The \`range()\` function can be used in three different ways:

1. range(stop): Generates a sequence of numbers from 0 up to (but not including) the specified \`stop\` value.

2. range(start, stop): Generates a sequence of numbers from the \`start\` value up to (but not including) the \`stop\` value.

3. range(start, stop, step): Generates a sequence of numbers starting from the \`start\` value, up to (but not including) the \`stop\` value, with the specified \`step\` increment.

The range() function is a useful way to generate a sequence of numbers for iterations and other operations.

<a id="section-024"></a>
## 📘 For loop:

A \`for\` loop in Python is used to iterate over a sequence (such as a list, tuple, string, or range) or any other iterable object.

Syntax

```python
for variable in iterable:
    # Code to be executed in each iteration
```

for: It is the keyword that starts the loop.

variable: This is a variable that takes the value of each item in the iterable during each iteration.

in: It is the keyword used to specify the iterable.

iterable: This is the collection or sequence of items that the loop will iterate over.

Code block: The indented block of code following the \`for\` statement is executed in each iteration, with the \`variable\` taking on the value of the current item from the iterable.

<a id="section-025"></a>
## 📘 Break statement:

The \`break\` statement in Python is used to exit or terminate a loop prematurely. It is commonly used within loops, such as \`for\` or \`while\` loops, to immediately stop the loop's execution and exit it, even if the loop's termination condition has not been met.

Syntax:

```python
for variable in iterable:
    if condition:
        break
```

Or for a while loop:

Syntax:

```python
while condition:
    if condition:
        break
```

<a id="section-026"></a>
## 📘 Continue Statement:

In Python, the \`continue\` statement is used inside loops (like \`for\` and \`while\` loops) to skip the current iteration and proceed to the next iteration of the loop.

Syntax:

```python
for variable in sequence:
    if condition:
        continue
```

<a id="section-027"></a>
## 📘 Datatype:

Datatype represents the type of data stored into a variable or memory.

There are two type of datatype:

- Built-in datatype

- User-defined datatype

<a id="section-028"></a>
### 🔹 Built-in Datatype:

1. None type

2. Numeric type

3. Sequences

4. Sets

5. Mapping

User-defined datatype:

1. Array

2. Class

3. Module

<a id="section-029"></a>
### 🔹 1. None Type:

It is a datatype represent an object that doesn’t contain any value.(In java we read as a Null)

<a id="section-030"></a>
### 🔹 2. Numeric type /Number:

- Int - Int datatype represent an integer number. integers are zero, positive or negative whole numbers without a fractional part and having unlimited precision, e.g. 0, 100, -10. There is no limit for the size of an int datatype

- Float - Float datatype represent an floating point number. It is a number that contains decimal points. eg: 0.5, 1.23 etc.

- Complex - Complex numbers are written in the form, x + yj , where x is the real part and y is the imaginary part. j or J value is square root of -1.

- Bool Type: Bool datatype represents boolean value True or False. Python internally represents True as 1 and False as 0.

<a id="section-031"></a>
### 🔹 3. Sequence Type:

- String - String represents a single or group of characters. String are enclosed in single or double quotes eg: “hello”, ‘hello’.

- List - A list is a group of elements. A list can store different types of elements which can be modified. Lists are dynamic which means size is not fixed. Lists are represented using square brackets\[ \].eg. \[10, -20, 2.3, ‘hello’\].List items are indexed, the first item has index \[0\], the second item has index \[1\] etc. Lists have a defined order, and that order will not change.If we add new items to a list, the new items will be placed at the end of the list. Lists allowed duplicates of data. We can also access data by negative indexing starting from \[-1\],\[-2\] etc.

- Tuple - A tuple contains a group of elements which can be different types. It is similar to List but tuples are read only(immutable) which means we cannot modify its elements. Tuples are represented using parentheses ( ). Tuple allow duplicates.

- Range - Range represents a sequence of numbers. The numbers in the range are immutable. Eg: rg =range(5) o/p 01234. The elements can be accessed through indexing.

<a id="section-032"></a>
### 🔹 4. Sets:

- A set is a collection which is unordered, unchangeable\*, and unindexed.

- \* Note: Set items are unchangeable, but you can remove items and add new items.

- In sets duplicates are not allowed.

- Sets are written with curly brackets

<a id="section-033"></a>
### 🔹 5. Mapping type/ dict/ dictionary:

- Dictionaries are used to store data values in key:value pairs.

- A dictionary is a collection which is ordered\*, changeable and do not allow duplicates.As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

- Dictionaries are written with curly brackets, and have keys and values:

Note: In python there is no concept of char datatype to represent a single character.

<a id="section-034"></a>
## 📘 Mutable And Immutable:

<a id="section-035"></a>
### 🔹 Mutable:

In Python, the term "mutable" refers to objects that can be modified or changed after they are created.

- List

- Sets

- Dictionaries

- User defined Classes

<a id="section-036"></a>
### 🔹 Immutable:

In Python, "immutable" refers to objects that cannot be modified or changed after they are created.

- Strings

- Tuples

- Integers, floats, booleans

- Immutable sets (frozensets):

E.g. my\_frozenset = frozenset(\{1, 2, 3\})

<a id="section-037"></a>
## 📘 String:

In Python, a string is a sequence of characters enclosed within either single quotes (\`'\`) or double quotes (\`"\`). Strings are used to represent text or a sequence of characters, and they are one of the fundamental data types in Python.

str datatype represent string datatype

<a id="section-038"></a>
### 🔹 1. Creating Strings:

You can create strings using single or double quotes. For example:

```python
string1 = 'This is a string.'
string2 = "This is another string."
```

<a id="section-039"></a>
### 🔹 2. String Concatenation:

You can concatenate (combine) strings using the \`+\` operator:

```python
full_string = string1 + " " + string2
```

<a id="section-040"></a>
### 🔹 3. String Length:

You can find the length of a string using the \`len()\` function:

```python
length = len(my_string)
```

<a id="section-041"></a>
### 🔹 4. String Slicing:

str\[start:end:step\]: Slices the string from the 'start' index to 'end' index.

str\[:end\]: Slices from the beginning to the 'end' index.

str\[start:\]: Slices from the 'start' index to the end.

step: An optional parameter indicating the step size, i.e., how many    characters to skip. If omitted, it defaults to 1.

<a id="section-042"></a>
### 🔹 5. Basic String Operations:

- +: Concatenation

- \*: Repetition

- len(): Returns the length of the string

<a id="section-043"></a>
### 🔹 String Method:

Python provides a wide range of string functions and methods that you can use to manipulate strings.

Commonly used string functions and methods:

- str.upper(): Converts the string to uppercase.

- str.lower(): Converts the string to lowercase.

- str.capitalize(): Capitalizes the first character.

- str.title(): Capitalizes the first character of each word.

- str.strip(): Removes leading and trailing whitespace. By default it removes all spaces.

- str.lstrip(): Removes leading whitespace from left.

- str.rstrip(): Removes trailing whitespace from right.

- str.startswith(substring): Checks if the string starts with a given substring.

- str.endswith(substring): Checks if the string ends with a given substring.

- str.replace(old, new): Replaces all occurrences of 'old' with 'new'.

- str.count(value): count method is a built-in method for sequences such as strings, lists, and tuples. It is used to count the number of occurrences of a specified element within the sequence.

- str.find(value, start, end):

The find() method finds the first occurrence of the specified value.

The find() method returns -1 if the value is not found.

The find() method is almost the same as the index()method, the only difference is that the index() method raises an exception if the value is not found.

- str.rfind(value, start, end): The rfind() method finds the last occurrence of the specified value.

The rfind() method returns -1 if the value is not found.

The rfind() method is almost the same as the rindex()method, the only difference is that the rindex() method raises an exception if the value is not found.

- str.split(delimiter, maxsplit):

Splits the string into a list of substrings using the delimiter.

delimiter is the character or substring at which the string should be split. It is an optional parameter, and if not provided, it defaults to splitting at whitespace (spaces, tabs, and newline characters).

maxsplit is also an optional parameter that determines the maximum number of splits to make. If not provided, or set to -1, it will split the string as many times as possible.

- separator\_string.join(iterable):

The join method in Python is used to concatenate elements of an iterable (e.g., a list, tuple, or string) into a single string, using a specified separator. It is the inverse operation of the split method.

separator\_string is the string that you want to use as a separator between the elements of the iterable.

iterable is the collection of elements you want to join together.

- str.isdigit(): Checks if the string consists of only digits.

- str.isalpha(): Checks if the string consists of only alphabetic characters.

- str.isalnum(): Checks if the string consists of alphanumeric characters.

- str.islower(): Checks if all characters are lowercase.

- str.isupper(): Checks if all characters are uppercase.

- str.isnumeric(): Checks if the string consists of only numeric characters, also consider numeric data from the other language.

- string.swapcase(): Built-in string method that is used to swap the case of each character in a string. It converts lowercase characters to uppercase and uppercase characters to lowercase while leaving non-alphabetic characters unchanged.

<a id="section-044"></a>
## 📘 Function:

Function is a block of organized, reusable code that performs a specific task. It's a set of instructions that you can use over and over again to perform a specific task.

<a id="section-045"></a>
## 📘 Types of functions:

<a id="section-046"></a>
### 🔹 Built-in Functions:

Python provides a set of built-in functions that are always available for you to use. Examples include \`print()\`, \`len()\`, \`input()\`, and \`type()\`. These functions serve general purposes and are part of the Python standard library.

<a id="section-047"></a>
### 🔹 User-Defined Functions:

You can create your own functions using the \`def\` keyword. These functions are defined by you to perform specific tasks as needed in your program. User-defined functions allow you to encapsulate logic and promote code reusability.

<a id="section-048"></a>
### 🔹 1. Function Definition:

```python
def function_name(parameters):
    """Optional docstring"""
    # Function code
    # ...
```

def: This keyword is used to define a function.

function\_name: Giving valid name to the function, by which we can know which operation it can perform

parameters: This is a list of input arguments that the function expects. Parameters are enclosed in parentheses and separated by commas. You can have zero or more parameters.

"""Optional docstring""":To describe what the function does. It's good practice to provide clear and informative documentation for your functions.

\# Function code: This is the block of code that performs the task or operation of the function. It should be indented under the \`def\` statement.

<a id="section-049"></a>
### 🔹 2. Function Call:

To use the function, you call it by its name, passing any required arguments:

```python
print( function_name(arguments))
```

function\_name: Replace this with the actual name of your function.

arguments: Provide the values that correspond to the parameters defined in the function. If the function doesn't have any parameters, you can call it without any arguments.

<a id="section-050"></a>
## 📘 Parameter And Argument:

<a id="section-051"></a>
### 🔹 Parameter:

A parameter is a variable or name declared in the function definition. It acts as a placeholder for an argument.

```python
def greet(name):  # Here, 'name' is a parameter.
    print(f"Hello, {name}!")
```

<a id="section-052"></a>
### 🔹 Argument:

An argument is the actual value or expression that you pass to a function when calling it.

greet("John")  Here, "John" is an argument passed to the 'John'

<a id="section-053"></a>
## 📘 Nested Function:

Nested functions in Python refer to defining one function within another function. The inner function has access to the variables and scope of the outer function. This concept is often used to encapsulate functionality or create helper functions within a larger function.

<a id="section-054"></a>
## 📘 Passing function as a parameter:

In Python, you can pass a function as a parameter to another function, which allows you to create more flexible and reusable code. Functions that accept other functions as arguments are often referred to as higher-order functions.

<a id="section-055"></a>
## 📘 Argument:

<a id="section-056"></a>
### 🔹 Actual Argument And Formal Argument:

<a id="section-057"></a>
### 🔹 1. Actual Argument (Actual Parameter):

- An actual argument in Python is the value or expression that is provided as an input when calling a function or method.

- Actual arguments can be constants, variables, expressions, or the results of other function calls.

For example, in the function call \`add(3, 5)\`, the values \`3\` and \`5\` are the actual arguments.

<a id="section-058"></a>
### 🔹 2. Formal Argument (Formal Parameter):

- A formal argument in Python is the name used in the function or method definition to represent a placeholder for an actual argument.

Example:

```python
def add(a, b): # In the add function, a and b are formal arguments.
    return a + b

result = add(3, 5)  # Here, 3 and 5 are actual arguments.
print(result)
```

<a id="section-059"></a>
## 📘 Type of Arguments:

In Python, actual arguments can take various forms, depending on the specific needs of your function or method. The type of actual arguments can be categorized as follows:

<a id="section-060"></a>
### 🔹 1. Positional Arguments:

- Positional arguments are the most common type of actual arguments in Python.

- They are matched to formal parameters based on their position in the function or method call.

<a id="section-061"></a>
### 🔹 2. Keyword Arguments:

- Keyword arguments are actual arguments specified using the parameter names in the function or method call.

- They allow you to pass arguments in any order as long as you associate them with the correct formal parameters using their names.

<a id="section-062"></a>
### 🔹 3. Default Arguments:

- Default arguments are values assigned to formal parameters in the function or method definition.

- If you don't provide a corresponding actual argument for a default parameter, the default value is used.

<a id="section-063"></a>
### 🔹 4. Variable length argument:( \*args (Arbitrary Positional Arguments) ):

- The \`\*args\` parameter allows a function to accept an arbitrary number of positional arguments as a tuple.

- You can use \`\*args\` when you want to handle an unspecified number of non-keyword arguments.

<a id="section-064"></a>
### 🔹 5.Keyword Variable length argument: (\*\* kwargs (Arbitrary Keyword Arguments) ):

- The \`kwargs\` parameter allows a function to accept an arbitrary number of keyword arguments as a dictionary.

- You can use \`kwargs\` when you want to handle an unspecified number of keyword arguments.

<a id="section-065"></a>
## 📘 Lambda Function:

In Python, an anonymous function is also known as a lambda function. Lambda functions are small, unnamed functions that can have any number of arguments but can only have one expression. They are often used for short, simple operations that can be defined in a single line of code.

Syntax:

```python
lambda arguments: expression
```

<a id="section-066"></a>
## 📘 Nested lambda function:

In many programming languages, including Python, you can create nested lambda expressions, which means you can define a lambda function inside another lambda function.

Syntax :

```python
outer_lambda = lambda argument1: (lambda argument2: expression)(argument1)
```

outer\_lambda is the outer lambda function.

argument1 is the argument for the outer lambda function.

argument2 is the argument for the inner lambda function.

expression is the code or expression that the inner lambda function operates on.

<a id="section-067"></a>
## 📘 Local variable:

In Python, a local variable is a variable that is defined within a specific scope, such as within a function or a block of code. Local variables have limited visibility, and they are only accessible within the scope in which they are defined.

If you try to access it outside the function, it will result in a NameError because the variable is out of scope.

<a id="section-068"></a>
## 📘 Global Variable:

Variables defined in the global scope are accessible from anywhere within the script or module. They are not confined to any specific function or code block and can be used globally throughout the program.

<a id="section-069"></a>
## 📘 Global keyword:

In Python, the global keyword is used to indicate that a variable declared within a function should be treated as a global variable rather than a local variable. When you create a variable inside a function without using the

global keyword, it is considered a local variable, which means it is only accessible within that function's scope.

<a id="section-070"></a>
## 📘 Globals Function:

In Python, the globals() function is a built-in function that returns a dictionary representing the current global symbol table. This dictionary contains all global variables and their values in the current module, including both variables and functions.

<a id="section-071"></a>
## 📘 Recursive function:

A recursive function in programming is a function that calls itself to solve a problem. A recursive function is like a task that breaks itself into smaller, similar tasks until it's easy enough to solve.

In a recursive function, there are typically two parts:

- Base Case: This is the condition under which the recursion stops. When the base case is met, the function returns a specific value without making another recursive call.

- Recursive Case: This is where the function calls itself with modified arguments to solve a smaller instance of the same problem. The idea is that each recursive call gets closer to the base case, and eventually, the base case is reached.

<a id="section-072"></a>
## 📘 Decorator:

A decorator in Python is a design pattern and a powerful feature that allows you to modify or extend the behavior of functions or methods without changing their source code.

Decorators are implemented as functions that take another function as an argument, extend the behavior of that function, and then return the original or a modified function.

Decorators are often denoted with the "@" symbol in Python.

<a id="section-073"></a>
## 📘 List:

In Python, a list is a data structure that allows you to store a collection of items.

- Lists are ordered.

- List are mutable.

- Lists can contain elements of different data types, and these elements are separated by commas and enclosed in square brackets \[\].

- Lists are represented using \[\] brackets.

<a id="section-074"></a>
## 📘 List Method:

Python provides a variety of built-in methods for working with lists. Here's a list of some commonly used list methods:

1. append(x): Adds an element \`x\` to the end of the list.

2. extend(iterable): Appends all the elements from an iterable (e.g.,  another list) to the end of the list.

3. insert(i, x): Inserts element \`x\` at index \`i\`,and moves the current element forward but does not replace the elements.

4. remove(x): Removes the first occurrence of element \`x\` from the list.

5. pop(\[i\]): Removes and returns the element at index \`i\`. If \`i\` is not specified, it removes and returns the last element.

6. clear(): Removes all elements from the list, making it empty.

7. index(x\[, start\[, end\]\]): Returns the index of the first occurrence of element \`x\` within the specified slice \`\[start:end\]\`. Raises a \`ValueError\` if \`x\` is not found.

8. count(x): Returns the number of times element \`x\` appears in the list.

9. sort(key=None, reverse=False): Sorts the list in ascending order. You can customize the sorting behavior using the \`key\` function and specify \`reverse=True\` for descending order.

10. reverse(): Reverses the order of elements in the list.

11. copy(): Returns a shallow copy of the list (a new list with the same elements).

12. len(): Returns the number of elements in the list.

<a id="section-075"></a>
## 📘 Slicing of List:

In Python, slicing is a way to extract a portion of a list, string, or other sequence types.

Syntax:

```python
my_list[start:stop:step]
```

start: The index where the slice begins (inclusive).

stop: The index where the slice ends (exclusive).

step: The step or increment between elements in the slice (default is 1).

<a id="section-076"></a>
## 📘 Concatenation of list:

In Python, you can concatenate lists using the + operator or by using the extend() method.

<a id="section-077"></a>
## 📘 Nested List:

In Python, a nested list is a list that appears as an element in another list. This means you have lists within lists. Each inner list is considered a separate element of the outer list.

<a id="section-078"></a>
## 📘 List Function:

There is also a built-in list() function in Python. This function can be used to convert other iterable objects (like strings, tuples, or sets) into a list.

<a id="section-079"></a>
## 📘 Tuple:

<a id="section-080"></a>
### 🔹 1. Definition and Syntax:

- A tuple is a collection data type that is similar to a list.

- It is defined using parentheses ().

```python
my_tuple = (1, 2, 3, 'a', 'b')
```

<a id="section-081"></a>
### 🔹 2. Immutable Nature:

- Tuples are immutable, meaning their elements cannot be changed or modified after creation.

- Once a tuple is defined, you cannot add, remove, or modify elements.

<a id="section-082"></a>
### 🔹 3. Mixed Data Types:

- Tuples can contain elements of different data types.

- You can mix integers, floats, strings, and other types within the same tuple.

```python
mixed_tuple = (1, 'two', 3.0, [4, 5])
```

<a id="section-083"></a>
### 🔹 4. Accessing Elements:

- Elements in a tuple are accessed using indexing (starting from 0).

<a id="section-084"></a>
### 🔹 5. Length:

- The \`len()\` function returns the number of elements in a tuple.

<a id="section-085"></a>
### 🔹 Use Cases:

1. Coordinates:

2. RGB Color Values:

3. Employee Information:

4. Geographical Data:

5. Stock Data:

<a id="section-086"></a>
### 🔹 Tuple method:

Tuples in Python have two built-in methods: count() and index().

<a id="section-087"></a>
### 🔹 1. count() method:

The \`count()\` method returns the number of occurrences of a specified element in the tuple.

Syntax:

```python
tuple.count(element)
```

<a id="section-088"></a>
### 🔹 2. index() method:

The \`index()\` method returns the index of the first occurrence of a specified element in the tuple.

Syntax:

```python
tuple.index(element[, start[, end]])
```

element: The element to search for in the tuple.

start (optional): The index from which the search begins. Default is 0.

end (optional): The index at which the search ends. Default is the end of the tuple.

Note: If the specified element is not found in the tuple, both \`count()\` and \`index()\` methods will raise a \`ValueError\`. To avoid this, you can check the presence of an element using the \`in\` operator before using these methods.

<a id="section-089"></a>
## 📘 Set:

In Python, a set is an unordered and mutable collection of unique elements.

1. Unordered: The elements in a set do not have a specific order. Unlike lists, you cannot access elements by index in a set.

2. Mutable: You can add and remove elements from a set. This allows you to modify the content of a set after its creation.

3. Unique Elements: A set does not allow duplicate elements. If you try to add an element that already exists in the set, it won't be added again.

4. Syntax: Sets are defined using curly braces \`\{\}\` or the \`set()\` constructor. For example:

```python
my_set = {1, 2, 3, 4, 5}
```

5. Creating an Empty Set: An empty set can be created using \`set()\`:

```python
empty_set = set()
```

6. Common Operations: Sets support various operations inspired by mathematical set theory, including union, intersection, difference, and symmetric difference.

7. Use Cases: Sets are useful when dealing with collections of unique elements, such as removing duplicates from a list, checking for membership, or performing set operations.

Sets are particularly useful in scenarios where you need to work with unique elements and perform set operations efficiently.

<a id="section-090"></a>
## 📘 Set operations:

Some common set operations.

<a id="section-091"></a>
### 🔹 1. Union (| or \`union()\`):

The union of two sets includes all unique elements from both sets.

<a id="section-092"></a>
### 🔹 2. Intersection (&amp; or \`intersection()\`):

The intersection of two sets includes only the common elements between them.

<a id="section-093"></a>
### 🔹 2.1 intersection\_update():

intersection\_update() method is different from the intersection() method, because the intersection() method returns a new set, without the unwanted items, and the intersection\_update() method removes the unwanted items from the original set.

<a id="section-094"></a>
### 🔹 3. Difference (- or \`difference()\`):

The difference of two sets includes elements that are in the first set but not in the second.

<a id="section-095"></a>
### 🔹 3.1 difference\_update():

difference\_update() method is different from the difference() method, because the difference() method returns a new set, without the unwanted items, and the difference\_update() method removes the unwanted items from the original set.

<a id="section-096"></a>
### 🔹 4. Symmetric Difference (^ or \`symmetric\_difference()\`):

The symmetric difference of two sets includes elements that are in either of the sets, but not in both.

<a id="section-097"></a>
### 🔹 4.1 symmetric\_difference\_update():

The symmetric\_difference\_update() method updates the original set by removing items that are present in both sets, and inserting the other items.

<a id="section-098"></a>
### 🔹 Subset and Superset Concept:

<a id="section-099"></a>
### 🔹 subset:-

For two sets A and B, if every element in set A is present in set B, then set A is a subset of set B(A ⊆ B) and B is the superset of

set A(B ⊇ A).

Example: A = \{1,2,3\} B = \{1,2,3,4,5,6\}

A ⊆ B, since all the elements in set A are present in set B.

<a id="section-100"></a>
### 🔹 Superset:-

In set theory, a superset is the opposite concept of a subset. If set (A) contains every element of set (B), and possibly more elements, then (A) is considered a superset of (B).

For example, continuing with the previous example:

\[ A = \{1, 2, 3, 4, 5\} \]

\[ B = \{1, 2, 3\} \]

Here, (A) is a superset of (B) because every element in (B) (1, 2, 3) is also present in (A), and (A) has additional elements (4, 5). This relationship is denoted as (A is a superset of B).

<a id="section-101"></a>
### 🔹 5. Subset (\`issubset()\`):

Check if one set is a subset of another.

<a id="section-102"></a>
### 🔹 6. Superset (\`issuperset()\`):

Check if one set is a superset of another.

<a id="section-103"></a>
### 🔹 7. Disjoint Sets:

Two sets are disjoint sets if there are no common elements in both sets.

Example: A = \{1,2,3,4\} B = \{7,8,9,10\}. Here, set A and set B are disjoint sets.

<a id="section-104"></a>
## 📘 Adding and Removing Elements:

<a id="section-105"></a>
### 🔹 1. add(element):

The add() method adds a single element to the set.

If the element already exists, the add() method does not add the element.

<a id="section-106"></a>
### 🔹 2.  update(iterable):

Adds multiple elements from an iterable (list, tuple, set, etc.) to the set.

<a id="section-107"></a>
### 🔹 3. remove(element):

Removes the specified element from the set. Raises an error if the element is not present.

<a id="section-108"></a>
### 🔹 4. discard(element):

Removes the specified element from the set if it is present. Does not raise an error if the element is not found.

<a id="section-109"></a>
### 🔹 5. pop():

The pop() method removes and returns a random item from the set. Raises an error if the set is empty.

<a id="section-110"></a>
## 📘 Copy and Clear method:

<a id="section-111"></a>
### 🔹 Copy():

The copy() method copies the set.

<a id="section-112"></a>
### 🔹 clear():

The clear() method removes all elements in a set.

<a id="section-113"></a>
## 📘 Dictionary:

A dictionary in Python is an ordered collection of key-value pairs. Each key must be unique, and it is associated with a corresponding value. Dictionaries are created using curly braces \{\} or the dict() constructor.

<a id="section-114"></a>
## 📘 Rules for defining a dictionaries:

<a id="section-115"></a>
### 🔹 1. Enclosure with Curly Braces (\`\{\}\`):

Dictionaries are defined using ‘curly braces’.

Each key-value pair is separated by a colon ‘:’

Syntax:

```python
{key1: value1, key2: value2, ...}
```

<a id="section-116"></a>
### 🔹 2. Keys are Unique:

Every key in a dictionary must be unique. If you try to assign a value to an existing key, it will overwrite the previous value associated with that key.

<a id="section-117"></a>
### 🔹 3. Keys are Immutable:

Keys must be of an immutable data type (e.g., strings, numbers, or tuples). Lists and other dictionaries are not allowed as keys.

<a id="section-118"></a>
### 🔹 4. Key-Value Pairs:

Dictionaries consist of key-value pairs separated by a colon (\`:\`). Each key is followed by its corresponding value.

<a id="section-119"></a>
### 🔹 5. Order (Python 3.7 and later):

Starting from Python 3.7, dictionaries maintain the order in which items were inserted. This means that when you iterate over the dictionary, the order of items will be preserved.

<a id="section-120"></a>
### 🔹 6. Accessing Values:

Values in a dictionary are accessed using their corresponding keys.

```python
print(my_dict['name'])  
```

<a id="section-121"></a>
### 🔹 7. Mutable:

Dictionaries are mutable, meaning you can modify, add, or remove key-value pairs after the dictionary is created.

<a id="section-122"></a>
## 📘 Dictionaries Method:

<a id="section-123"></a>
### 🔹 1.clear():

The clear() method removes all items from a dictionary. After using clear(), the dictionary becomes empty.

Syntax:

```python
my_dict.clear()
```

<a id="section-124"></a>
### 🔹 2.copy():

The copy() method in Python is used to create a shallow copy of a dictionary. A shallow copy means that a new dictionary is created, but the keys and values inside the new dictionary are references to the same objects as the keys and values in the original dictionary.

Syntax:

```python
copied_dict = original_dict.copy()
```

<a id="section-125"></a>
### 🔹 3.fromkeys():

The fromkeys() method creates a new dictionary with keys from a given iterable and values set to a default value.

Here, iterable is the iterable (list, tuple, etc.) from which keys will be taken, and value is the default value to be set for all keys. If value is not provided, it defaults to None.

Syntax:

```python
dict.fromkeys(iterable, value)
```

<a id="section-126"></a>
### 🔹 4.get():

The get() method retrieves the value associated with a specified key. It provides a way to safely access dictionary elements without raising a KeyError if the key is not present.

Syntax:

```python
dictionary.get(key, default)
```

- key: The key to look up in the dictionary.

- default: The value to return if the key is not found. If not specified, the default value is None.

<a id="section-127"></a>
### 🔹 5.items():

The items() method returns a view of the dictionary's key-value pairs as tuples. Each tuple contains a pair of the key and its corresponding value.

This view object can be converted to a list or used in various iterations.

<a id="section-128"></a>
### 🔹 6.key():

The keys() method displays a list of all the keys in a dictionary.

Syntax:

```python
keys_view = my_dict.keys()
```

<a id="section-129"></a>
### 🔹 7.values():

The values() method displays a list of all the values in a dictionary.

Syntax:

```python
keys_view = my_dict.values()
```

<a id="section-130"></a>
### 🔹 8.pop():

The pop() method removes and returns the value associated with a specified key from a dictionary. If the key is not found, it raises a KeyError or returns a specified default value if provided.

syntax:

```python
pop(key, default=None):
```

- key: The key whose associated value is to be removed and returned.

- default (optional): If the key is not found, the method returns this value. If not provided and the key is not found, a KeyError is raised

<a id="section-131"></a>
### 🔹 9.popitem():

The popitem() method removes and returns the last key-value pair from the dictionary as a tuple.

Syntax:

```python
removed_item = my_dict.popitem()
```

<a id="section-132"></a>
### 🔹 10.setdefault():

setdefault() method gets the value of a key from a dictionary. If the key is present in the dictionary, it returns the corresponding value. If the key is not present, it inserts the key with a specified default value and returns that value.

syntax:

```python
dictionary.setdefault(key, default_value)
```

- key: The key to be searched in the dictionary.

- default\_value: The value to be inserted for the key if the key is not present in the dictionary.

<a id="section-133"></a>
### 🔹 11.update():

The update() method inserts the specified items to the dictionary.

The specified items can be a dictionary, or an iterable object with key value pairs.

If a key already exists in the original dictionary, its value is updated; otherwise, a new key-value pair is added.

Syntax:

```python
dictionary.update({key:value})
```

<a id="section-134"></a>
## 📘 List Comprehension:

List comprehension is a concise way to create lists in Python. It allows you to create a new list by specifying the elements you want to include, often in a single line of code. List comprehensions are both expressive and efficient, making your code more readable and concise.

Syntax:

```python
new_list = [expression for item in iterable if condition]
```

- expression: The expression to be evaluated and included in the new list.

- item: The variable representing each item in the iterable.

- iterable: The sequence (e.g., list, tuple, string, etc.) to iterate over.

- condition (optional): An optional condition that filters elements based on a specified criterion.

<a id="section-135"></a>
### 🔹 Nested If statement:

Syntax:

```python
new_list = [expression for item in iterable if condition1 if condition2 ...]
```

<a id="section-136"></a>
### 🔹 If else statement:

Syntax:

```python
new_list = [result_if_true if condition else result_if_false for item in iterable]
```

<a id="section-137"></a>
### 🔹 Nested For loop Statement:

Syntax:

```python
new_list = [expression for outer_item in outer_iterable for inner_item in inner_iterable if condition]
```

<a id="section-138"></a>
## 📘 Higher order Function:

Higher-order functions in Python are functions that take one or more functions as arguments or return a function as a result.

<a id="section-139"></a>
### 🔹 1.map():

The map() function in Python is a built-in function that applies a specified function to all items in an iterable (such as a list, tuple, or string) and returns an iterator that produces the results. It provides a concise way to perform operations on each element of a collection without the need for explicit loops.

Syntax:

```python
map(function, tierable, ...)
```

function: The function to apply to each item in the iterable.

iterable: One or more iterables (e.g., lists, tuples) whose elements will be processed by the function.

Note:

- The \`map()\` function returns an iterator, so you often need to convert it to a list or another iterable type to see the results.

- map() can accept multiple iterable arguments. In this case, the provided function must take as many arguments as there are iterables.

- The function provided to \`map()\` can be a built-in function, a user-defined function, or a lambda function.

<a id="section-140"></a>
### 🔹 2.filter():

The \`filter()\` function in Python is a built-in function used for filtering elements of an iterable (e.g., a list) based on a specified function called a "predicate." The \`filter()\` function returns an iterator containing the elements from the iterable for which the predicate returns \`True\`.

Syntax:

```python
filter(function, iterable)
```

function: A function that tests whether each element of an iterable should be included in the result. If \`None\`, it simply returns the elements of the iterable that are true.

iterable: The iterable (e.g., list, tuple, string, etc.) whose elements are tested by the function.

<a id="section-141"></a>
### 🔹 3.reduce():

The \`reduce()\` function in Python is part of the \`functools\` module and is used to successively apply a function (a function taking two arguments) to the items of an iterable, reducing it to a single cumulative result. It's particularly useful for operations like computing the sum of elements, finding the maximum value, or any other cumulative operation like sum()\`, \`max()\`, or \`min()\`

Syntax:

```python
functools.reduce(function, iterable)
```

function: The function to apply. It should take two arguments.

iterable: The iterable (e.g., list, tuple, etc.) whose elements will be successively combined.

<a id="section-142"></a>
## 📘 Call by value vs call by reference

Understanding call by value vs call by reference is key to avoiding bugs and weird behavior in Python and other languages.

| Concept | Meaning |
| --- | --- |
| Call by Value | A copy of the variable is passed to the function. The original is unchanged. |
| Call by Reference | The actual variable's reference is passed, so changes inside the function affect the original. |

“Mutable objects behave like call by reference, while immutable objects behave like call by value.”

<a id="section-143"></a>
### 🔹 Example 1: Immutable (int, str, tuple = Call by Value-like)

```python
def modify(x):
    x = x + 5
    print("Inside function:", x)

num = 10
modify(num)
print("Outside function:", num)
```

Output:

```text
Inside function: 15
Outside function: 10
```

The value of num didn’t change outside. (Because int is immutable)

<a id="section-144"></a>
### 🔹 Example 2: Mutable (list, dict = Call by Reference-like)

```python
def modify_list(my_list):
    my_list.append(100)
    print("Inside function:", my_list)

nums = [1, 2, 3]
modify_list(nums)
print("Outside function:", nums)
```

Output:

```text
Inside function: [1, 2, 3, 100]
Outside function: [1, 2, 3, 100]
```

The list was modified both inside and outside the function.

<a id="section-145"></a>
### 🔹 Summary

| Data Type | Behavior in Function |
| --- | --- |
| int, float, str, tuple | Call by value-like (immutable) |
| list, dict, set | Call by reference-like (mutable) |

Want to try a small quiz to test it? Or do you want a real-world example like working with a shopping cart or database records?
