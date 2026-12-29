# Question - 8 : Write a lambda function which accepts two numbers and returns addition

addition = lambda no1, no2 : no1 + no2

def main8():
    no1 = int(input("Enter the First Number : "))
    no2 = int(input("Enter the Second Number : "))
    ans = addition(no1, no2)
    print("The Addition is : ",ans)

if __name__ == "__main__":
    main8()