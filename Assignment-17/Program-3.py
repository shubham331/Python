# Question - 3 : Write a program which accepts one number and return factorial

def factorial(no):
    result = 1
    for i in range(1, no+1, 1):
        result = result * i
    return result

def main():
    no = int(input("Enter the Number : "))
    ans = factorial(no)
    print("Factorial of Number",no,"is :",ans)


if __name__ == "__main__":
    main()