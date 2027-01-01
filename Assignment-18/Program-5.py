# Question - 1 : Write a program which accepts N numbers from users and store it into list. 
# Accepts another number and returns frequency from the list.
from MarvellousNum import ChkPrime

def ListPrime(no):
    result = ChkPrime(no)
    return result

def main():
    numberList = list()
    nos = int(input("Enter the number of elements want to enter : "))
    for i in range (nos):
        num = int(input("Enter the Number : "))
        numberList.append(num)
    ans = ListPrime(numberList)
    
    print("Prime Numbers are : ",ans)

if __name__ == "__main__":
    main()