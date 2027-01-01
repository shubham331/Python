# Question - 1 : Write a program which accepts N numbers from users and store it into list. 
# Return Minimum Number from the list

from functools import reduce

def MinNum(a, b):
    if(a < b) : 
        return a
    else: 
        return b

def main():
    numberList = list()
    nos = int(input("Enter the number of elements want to enter : "))
    for i in range (nos):
        num = int(input("Enter the Number : "))
        numberList.append(num)
    res = reduce(MinNum, numberList)
    print("Minimum Number is : ",res)

if __name__ == "__main__":
    main()