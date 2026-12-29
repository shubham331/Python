# Question - 4 : Write a lambda function that accepts two numbers and returns Minimum number

minNumber = lambda no1, no2 : no1 <= no2

def main4():
    no1 = int(input("Enter First Number : "))
    no2 = int(input("Enter Second Number : "))
    ans = minNumber(no1, no2)
    if (ans):
        print("The Minimum number is : ",no1)
    else:
        print("The Minimum number is : ",no2)

if __name__ == "__main__":
    main4()