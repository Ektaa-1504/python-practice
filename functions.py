#def function_name(parameters):
    # code
    #return value

def greet():
    print("Hello")

greet()   # calling function

def greet(name):
    print("Hello", name)

greet("Ekta")

def add(a, b):
    return a + b

result = add(2, 3)
print(result)

#lambda functions are anonymous functions that are defined using the lambda keyword, they can take any number of arguments but can only have one expression, they are used for short and 
# simple functions that are not reused elsewhere in the code. lambda arguments: expression

square = lambda x: x**2 # this is a lambda function that takes one argument x and returns the square of x
print(square(5))

add = lambda a, b: a + b
print(add(2, 3))


#default parameters are parameters that already have a default value, if we do not pass a value for that parameter when calling the function, it will use the default value.
def greet(name="Guest"):
    print("Hello", name)

greet()        # Guest
greet("Ekta")  # Ekta

#keyword arguments are used to pass values to a function using the parameter names instead of just position, 
#this makes the code more readable and allows us to pass values in any order.

def info(name, age):
    print(name, age)

info(age=20, name="Ekta")

#args stands for arguments, it allows us to pass a variable number of non-keyword arguments to a function, it is used when we want to pass a variable number of arguments to a function and we want to access them using their position. args is a tuple that contains all the non-keyword arguments passed to the function.
def add(*numbers):
    print(sum(numbers))

add(1, 2, 3, 4)

#kwargs stands for keyword arguments, it allows us to pass a variable number of keyword arguments to a function, it is used when we want to pass a variable number of arguments to a function and we want to access them using their parameter names. kwargs is a dictionary that contains all the keyword arguments passed to the function.
def info(**data):
    print(data)

info(name="Ekta", age=20)

#recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
        

print(factorial(5))

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)
    
print(fibonacci(5))