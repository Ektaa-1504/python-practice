course = "Python Programming"
print(len(course))
print("I am learning", course)
message = """this is a multiline string 
yessss , it is a multiline string bro 
"""
print(message)
#slicing in string always returns a new string and it does not change the original string
print(course[0])
print(course[-1])
print(course[0:6])
print(course[:6])
print(course[:])
print(course[1 : -1])
print(course[::-1]) # this is used to reverse the string and it returns a new string
print(course[4:1:-1]) # this is used to reverse the string from index 4 to index 1 and it returns a new string

name = "Mrs \"john william" 
# this is how we can use double quotes inside a string
name1 = 'Mrs "john william'
# this is how we can use double quotes inside a string
print(name , name1)

first = "John"
last = "William"
full = f"{first} {last}" # this is called f-string and it is used to format the string
#full = first + " " + last
print(full)
name3 = f"{first} {2+2}"
print(name3)


learning = " Python Programming"
print(learning.upper())
print(learning.lower())
print(learning.title())  # this is used to convert the first letter of each word to uppercase and the rest of the letters to lowercase
print(learning.strip())  # this is used to remove the white spaces from the string at the begining and end of the string
print(learning.lstrip()) # this is used to remove the white spaces from the left side of the string
print(learning.rstrip()) # this is used to remove the white spaces from the right side of the string
print(learning.find("P")) # this is used to find the index of the first occurrence of the substring in the string
print(learning.find("Python")) # this is used to find the index of the first occurrence of the substring in the string
print(learning.replace("Python", "Java"))
print("Python" in learning) # this is used to check if the substring is present in the string or not and it returns a boolean value
print("Java" not in learning) # this is used to check if the substring is not present in the string or not and it returns a boolean value

#operators

print("bag" > "apple")

# Identity operators
# Check if both variables refer to same object
a = [1,2] 
b = a
print(a is b)      # True
print(a is not b)  # False

#Membership operators
name = "python"
print("p" in name)      # True
print("z" in name)      # False
print("z" not in name)  # True


#conditional statements
age = 18
if age >= 18:
    print("You are an adult")
    print("You can vote")
else:
    print("You are a minor")
    print("You cannot vote")
print("This is always executed")

marks = 75
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 50:
    print("C")
else:
    print("Fail")

age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Allowed")

age = 20
result = "Adult" if age >= 18 else "Minor"
print(result)

#loops
for i in range(5):
    print(i)

for i in range(1, 11):
    print(i)

nums = [1, 2, 3]
for n in nums:
    print(n)

for i in range(1, 11, 2):
    print(i)

for i in range(1, 11):
    if i == 5:
        break
    print(i)

for i in range(1, 11):
    if i == 5:
        continue
    print(i)

# the else block will be executed after the for loop is completed and it will be executed only if the for loop is not terminated by a break statement
for i in range(3):
    print(i)
else:
    print("Done")

for i in range(3):
    for j in range(3):
        print(i, j)

print(type(10))
print(type(range(5))) # this is used to check the type of the variable and it returns a class 'range' object which is an iterable object that represents a sequence of numbers.


def greet():
    print("Hello!")
    
greet()

def greet1(name):
    print("Hello", name)

greet("Ekta")


def add(a, b):
    return a + b
result = add(3, 4)
print(result)

#keyword arguments mean passing values to a function using the parameter names instead of just position.
def info(name, age):
    print(name, age)

info(name="Ekta", age=20)

#default arguments are parameters that already have a default value.
#If you don’t pass a value, Python uses the default one.
def greet(name="Guest"):
    print("Hello", name)

greet()         # uses default
greet("Ekta")   # overrides default