#list , we can store elements of different types in a list
#list is mutable, we can change the elements of a list after it is created
marks = [85, 90, 78, 92]
print(marks)
print(type(marks))
print(marks[0]) #similar to array indexing in other languages
print(marks[1])
print(marks[1:3])
print(marks[-1]) #negative indexing, -1 is the last element
print(marks[-2]) #second last element
print(marks[-3:-1]) #negative slicing, it will give us the elements from the end of the list
marks.append(95) #add an element to the end of the list
print(marks)
print(len(marks)) #length of the list
marks.insert(2, 88) #insert an element at a specific index
print(marks)
marks.sort()
print(marks)
print(marks.count(85)) #count the number of occurrences of an element in the list
marks.remove(78) #remove the first occurrence of an element from the list   
print(marks)
marks.pop() #remove the last element from the list and return it
print(marks)

#these methods do not return a new list, they modify the original list


student = ["Neha" , 20, "Computer Science"]
print(student)



#TUPLES are similar to lists but they are immutable, we cannot change the elements of a tuple after it is created
#tuples are defined using parentheses ()

tuple1 = (1, 2, 3, 4, 5)
print(tuple1)
print(type(tuple1))
print(tuple1[0]) #similar to array indexing in other languages
tup = (1 ,) #this is how we can create a tuple with only one element, we need to add a comma after the element so that it is recognized as a tuple and not as an integer

fav1 = input("Please enter your most favorite movie :")
fav2 = input("Please enter your 2nd most favorite movie :")
fav3 = input("Please enter your 3rd most favorite movie :")
movie = [fav1, fav2, fav3]
print("Your favorite movies are:", movie)



#DICTIONARIES are used to store data in key-value pairs, they are mutable, we can change the elements of a dictionary after it is created
#dictionaries are defined using curly braces {} , it does not maintain the order of the elements, it is unordered collection of data and does not allow duplicate keys

student = {
    "name" : "Neha Sharma",
    "age" : 20,
    "course" : "Computer Science",
    "subjects": ["Maths", "Physics", "Chemistry"]
}
print(student)
print(type(student))
print(student["name"]) #accessing the value of a key in a dictionary
print(student.get("age")) #this is another way to access the value of a key in

# a dictionary, it returns None if the key is not found in the dictionary
student["age"] = 21 #changing the value of a key in a dictionary
print(student)
student["grade"] = "A" #adding a new key-value pair to the dictionary
print(student)

#nested dictionaries, we can have a dictionary inside a dictionary
students = {
    "student1" : {
        "name" : "Neha Sharma",
        "age" : 20,
        "course" : "Computer Science"
    },
    "student2" : {
        "name" : "Rahul Verma",
        "age" : 22,
        "course" : "Mechanical Engineering"
    }
}
print(students)
print(students["student1"]["name"]) #accessing the value of a key in a
print(students.keys()) #this is used to get all the keys in a dictionary
print(students.values()) #this is used to get all the values in a dictionary
students.pop("student2") #this is used to remove a key-value pair from a dictionary and it returns the value of the removed key
print(students)
student.update({"grade": "A"}) #this is used to update the value of a key in a dictionary, if the key does not exist, it will add the key-value pair to the dictionary
new_student = {"student3" : {
    "name" : "Amit Kumar",
    "age" : 21,
    "course" : "Electrical Engineering"
}}
students.update(new_student) #this is used to add a new key-value pair to the dictionary

#SETS ARE MUTABLE BUT IT STORES IMMUTABLE ELEMENTS, we cannot store a list or a dictionary in a set because they are mutable data types and sets only allow immutable data types as elements
#SETS are used to store unique elements, they are mutable, we can change the elements of a set after it is created
#sets are defined using curly braces {} or the set() function, it does not maintain the order of the elements, it is unordered collection of data
# #and does not allow duplicate elements we cannot store dictionary and list because they r immutable data types and sets only allow immutable data types as elements

fruits = {"apple", "banana", "orange"}
print(fruits)
print(type(fruits))
fruits.add("grape") #this is used to add an element to a set
fruits.remove("banana") #this is used to remove an element from a set, it raises an error if the element is not found
print(fruits)

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1.union(set2)) #this is used to get the union of two sets, it returns a new set that contains all the elements from both sets
print(set1.intersection(set2)) #this is used to get the intersection of two sets, it returns a new set that contains only the elements that are present in both sets
set1.add(6) #this is used to add an element to a set
set1.remove(1) #this is used to remove an element from a set, it raises an error if the element is not found
set1.clear() #this is used to remove all elements from a set
set1.update({7, 8, 9}) #this is used to add multiple elements to a set, it takes an iterable as an argument and adds all the elements from the iterable to the set
set.pop() #this is used to remove and return an arbitrary element from a set, it raises an error if the set is empty