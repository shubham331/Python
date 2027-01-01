# Question - 1 : Write a program which accepts N numbers from users and store it into list. 
# Return addition of all elements in it

from functools import reduce

def Addition(a, b):
    return a + b

def main():
    numberList = list()
    nos = int(input("Enter the number of elements want to enter : "))
    for i in range (nos):
        num = int(input("Enter the Number : "))
        numberList.append(num)
    res = reduce(Addition, numberList)
    print("Addition of Numbers : ",res)

if __name__ == "__main__":
    main()