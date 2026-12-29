# Question - 5 : Write a lambda function which accepts two numbers and returns true if number is even otherwise false.

checkEven = lambda no1 : no1 % 2 == 0

def main5():
    no1 = int(input("Enter the Number : "))
    ans = checkEven(no1)
    if (ans):
        print("The number is Even : ",ans)
    else:
        print("The number is Even : ",ans)

if __name__ == "__main__":
    main5()