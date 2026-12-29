# Question - 3 : Write a lambda function that accepts two numbers and returns Maximum number

maxNumber = lambda no1, no2 : no1 >= no2

def main3():
    no1 = int(input("Enter First Number : "))
    no2 = int(input("Enter Second Number : "))
    ans = maxNumber(no1, no2)
    if (ans):
        print("The Maximum number is : ",no1)
    else:
        print("The Maximum number is : ",no2)

if __name__ == "__main__":
    main3()