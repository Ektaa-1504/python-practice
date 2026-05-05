import math 

print(10+3)
print(10-3)
print(10*3)
print(10/3) # this is used to get the quotient of the division and it returns a float value
print(10//3) # this is used to get the quotient of the division and it returns an integer value
print(10%3) # this is used to get the remainder of the division
print(10**3) # this is used to get the power of a number

print(round(2.5)) # this is used to round the number to the nearest integer
print(round(2.9)) 
print(round(2.4))
print(abs(-2.5)) # this is used to get the absolute value of a number
print(abs(2.5))
print(math.ceil(2.5)) 
print(math.floor(2.5)) 
print(math.sqrt(16)) # this is used to get the square root of a number
print(math.pow(2, 3)) # this is used to get the power of a number
import math

print(math.ceil(4.1))   # 5
print(math.ceil(4.9))   # 5 returns the smallest integer greater than or equal to the given number
print(math.floor(4.1))  # 4 returns the nearest integer to the given number
print(math.floor(4.9))  # 4 returns the nearest integer to the given number
print(math.ceil(-4.1))  # -4 



#input() function is used to take input from the user and it always returns a string value
name = input("Enter your name: ")
print(type(name)) # this is used to check the type of the variable
age = input("Enter your age: ")
print("Your name is", name)
 #num = age + 10  this will give an error because we cannot add a string value to an integer value
age = int(age) # this is used to convert the string value to an integer value   
print("Your age is", age)


# falsy values in python are 0, 0.0, 0j, '', [], {}, set(), None, False
# truthy values in python are all the values that are not falsy values
bool(0)
#Strings, numbers, and booleans are immutable data types, which means their values cannot be changed after they are created.
#However, we can create a new value and assign it to the same variable name.
x = 5
x = 10 # Here, 5 is NOT changed to 10 , A new object (10) is created and x now points to it