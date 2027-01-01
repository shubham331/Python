# Question - 1 : Write a program which accepts N numbers from users and store it into list. 
# Accepts another number and returns frequency from the list.

def main():
    result = 0
    numberList = list()
    nos = int(input("Enter the number of elements want to enter : "))
    for i in range (nos):
        num = int(input("Enter the Number : "))
        numberList.append(num)
    freq = int(input("Enter the Number to find : "))
    for num in numberList:
        if (freq == num):
            result += 1
    
    print("Number of Occurances of the Numbers are : ",result)

if __name__ == "__main__":
    main()