# Question - 2 : Write a program which accepts N numbers from users and store it into list. 
# Return Maximum Number from the list

from functools import reduce

def MaxNum(a, b):
    if(a > b) : 
        return a
    else: 
        return b

def main():
    numberList = list()
    nos = int(input("Enter the number of elements want to enter : "))
    for i in range (nos):
        num = int(input("Enter the Number : "))
        numberList.append(num)
    res = reduce(MaxNum, numberList)
    print("Maximum Number is : ",res)

if __name__ == "__main__":
    main()