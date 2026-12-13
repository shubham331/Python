# Question - 1
value = 10

# Print the Value
print("Value is : ",10)

# Print Type of the value
print("Type of the value is : ",type(value))

# Print Memory Address of the Value
print("Memory Address of the value is : ",id(value))

# Question - 2

a = 10
b = 10
# Both have same memory address : Python uses same memory address for immutable objects.
# Both Variables a & b point to same memory address
print("Value of A : ", id(a) , "Value of B : ", id(b))
# Ans : Value of A :  4333727592 Value of B :  4333727592

a = [10]
b = [10]

# Lists are mutable, for both the lists separate memory is allocated
print("Value of list A : ", id(a) , "Value of list B : ", id(b))
# Ans : Value of list A :  4316226624 Value of list B :  4316371008


# Question - 3

# Ans : Id function returns memory address of the object. Yes, the value returned by id() for 2 variables holding the same value is same.

# Question - 4
from sys import getsizeof

a = 10
b = 3.14
# Ans : 28
print("memory size of a : ", getsizeof(a)) 
# Ans : 24
print("memory size of b : ", getsizeof(b))

# Ans : getsizeof() funtion returns the memory size in bytes of the object. the value differs with different data types.

# Question - 5

a = 10
b = 10

# returns True
print(id(a) == id(b))

# Ans : id() returns the memory address of the value that is stored in the variable.
# It returns true as for the 2 variables having same value (Immutable objects) the output is same.


# Question - 6

no1 = int(input("Enter First Number : "))
no2 = int(input("Enter Second Number : "))

addition = no1 + no2
subtraction = no1 - no2
multiplication = no1 * no2
division = no1 / no2

print ("Addition of 2 Numbers : ", addition)
print ("Subtraction of 2 Numbers : ", subtraction)
print ("Multiplication of 2 Numbers : ", multiplication)
print ("Division of 2 Numbers : ", division)


# Question - 7

# Because Python treats user input as raw text.
# When a user enters something through the keyboard, Python initially captures it as a sequence of characters rather than automatically determining its data type.
# We can convert the input into another data type by type converstion. ex: int(input('Enter First Number')), this converts string to Number.

# Question - 8
# Ans : <class 'str'> because python treats input as raw text so it returns the type of variable as string.


# Question - 9

name = input('Enter Your Name : ')
age = int(input('Enter Your age : '))

print("Hello ",name," You will turn ",(age + 1), "Next Year...")

# Question - 10
#Returns 1020, because python catches the data type as string and does a string concatination.
print("10"+"20")
#Returns 30, because python catches the data type as number and does the addition of numbers.
print(10+20)


