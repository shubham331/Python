# Question - 9 : Write a lambda function which accepts two numbers and returns Multiplication

Multiplication = lambda no1, no2 : no1 * no2

def main9():
    no1 = int(input("Enter the First Number : "))
    no2 = int(input("Enter the Second Number : "))
    ans = Multiplication(no1, no2)
    print("The Multiplication is : ",ans)

if __name__ == "__main__":
    main9()