# Question - 7 : Write a lambda function which accepts one number and returns true if divisible by 5.

checkDivisible = lambda no1 : no1 % 5 == 0

def main7():
    no1 = int(input("Enter the Number : "))
    ans = checkDivisible(no1)
    if (ans):
        print("The number is Divisible by 5 : ",ans)
    else:
        print("The number is Divisible by 5 : ",ans)

if __name__ == "__main__":
    main7()