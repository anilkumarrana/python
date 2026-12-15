# A set a python is a collection of unique elements. It is an unordered data sructure. It is mutable and iterable. It is used to store multiple items in a single variable. It is defined by using curly braces {} or the set() funaction. It is not allowed to have  duplicate elements in a set. 

# Different bitween mutables and immutables in python is that mutable objects can be changed after they are created, while immutable objects cannot be changed after they are created.

# Supports fast search, insertion, and deletion operations. It is commonly used for membership testing, removing duplicates from a list, and performing mathematical set operations like union, intersection, and difference. 

s= {10, 20, 30, 40, 50}
print(s)
print(type(s))


name = ["Anil", "Sunaina" , "Sunil" , "Ramesh", "Anil"]
print(name)
print(type(name))
name = set(name)
print(type(name))

num2 = {"Sunil", "Anil", "Sunaina" , "Anil"}
print(num2)

num2.add("Ramesh")

print(num2)

# Use add() method to add an element to thne set. If the element already exists, it will not be added again. 

# Use remove() method to remove an element from the set. If the element does not exist, it will raise a key error. 

num2.remove("Sunaina")
print(num2)

num2.remove("Deepak")
print(num2)

# discard() method to remove an element from the set. If the element does not exist, it will not raise an error.

num2.discard("Deepak")
print(num2)


Story = "Anil is a good boy. He is from hazaribagh Jharkhand and his gf name was Sunaina."
Story2 = "Now she is married to Tinku kumar and they are living in ranchi. Anil is still single and he is working in a software company in Bangalore."

Story3 = Story.union(Story2)
print(Story3)

# Difference is use difference() method to get the differenc between two sets. It will return a new set with elements that are present in the first set but not in the second set.

a = {1,3,3,45,6,6,7}
b = {34,67.79,8,2,3, }
c = a.difference(b)

print(c)

# Write a program to find the largest three number.

a = int(input("Enter the first number: "))
b = int(input("Enter thne second number: "))
c = int (input("Enter the third number: "))

if a > b and a > c:
    print("The llargest number is: " , a)
elif b > a and b > c:
    print("The largest number is: " , b)
else:
    print("The largest number is: " , c)


# Write a program to check whether a number is positive, negative or zero. 

num = int(input("Enter a number : "))

if num > 0:
    print("The number is positive.")
elif num < 0:
    print("Thne number is negative .")
else:
    print("The number is zero .")

# Write a program to find the factorial of a numeber.

num = int(input("Enter a number:"))

fact = 1

for i in range(1, num + 1 ):
     fact = fact * i
print("Thne factorial of" , num , "is" , fact)


# If else and elseif condition 
# It is a conditional statement that allows you to execute different blocks of code
# If statement is used to check a condition and execute a block of code if the condition is true.

# else statement is used to execute a block of code if the condition is false.

# elif statement is used to check multiple conditions and execute a block of code if one of the conditions is true.

# Write a program to check whether a number is even or add.

num = int(input("Enter a number :" ))

if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is add.")

# Write a program to check whether a number is prime or not.

# Write a program to check score of a student and print the grade based on the score.

subject01 = int(input("Enter thne number of marks in subject 01: "))
subject02 = int(input("Enter the number of marks in subject o2:"))
subject03 = int(input("Ente the number of marks in subject 03:"))

total_marks = subject01 + subject02 + subject03
average_makrs = total_marks / 3

if average_makrs >= 90:
    print("Congratulatioln ! Your grade is A.")
elif average_makrs >= 80:
    print("Congratulation ! Your grade is B.")
elif average_makrs >= 70:
    print("Congratulation ! Ypur grade is C.")
elif average_makrs >= 60:
    print("Your grade is D .")
else:
    print("Your grade is F. You have failed the exam . please try again.")




# Print  function is used to diplay the output on the screen. It is a built-in function in python. It can take multiple arguments and print them on the screen. It can also take optional parameters like sep, end, file, flush etc.

# variable is a container that is used to store data in python. It can be of different data types like int, float, str, list, tuple, set, dict etc. It can be  defineed by using the assignment operator (=) . Tne variable name should be a valid identfier and should not be a reserved keyword in python. It can be of any length and  can contain letters, digits and underscores. It should not start with a digit. 

# There are many data types in python like int, float, str, list, tuple, set, dict etc. Each data type has its own properties and methods. It is important to choose the right data type for the right purpose.


# Input function is used to take input from the user in python. It is a built-in function in python. It takes a string as an argument and displays it and wait for the user to enter the input. It returns the input as a string. It can also take optional parameters like prompt, end, file, flush etc.

# Data types in python are used to define the type of data that a variable can hold. It is important to choose the right data type for the right purpose. The comman data types in python are int, float, str, list, tuple, set, dict etc. Each data type has its own properties and methods. It is impportant to choose the right data type.


# Write a program to check whether a number is positive, negative or zero.
num  = int(input("Enter a  number: "))

if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")



# Write a program for swapping two numbers.
num1 = int(input("Enter the fist number:"))
num2 = int(input("Enter the second number:"))

temp = num1 
num1 = num2
num2 = temp

print("After swapping the number are :" , num1 , num2)
