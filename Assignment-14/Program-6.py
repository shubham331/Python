# Question - 6 : Write a lambda function which accepts two numbers and returns true if number is Odd otherwise false.

checkOdd = lambda no1 : no1 % 2 != 0

def main6():
    no1 = int(input("Enter the Number : "))
    ans = checkOdd(no1)
    if (ans):
        print("The number is Odd : ",ans)
    else:
        print("The number is Odd : ",ans)

if __name__ == "__main__":
    main6()