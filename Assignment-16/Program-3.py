# Question - 3 : Write a program that contains one function named as Add(), Which accepts two Numbers.
# Add returns addition of 2 numbers

def Add(no1, no2):
    return no1 + no2

def main():
    no1 = int(input("Enter First number : "))
    no2 = int(input("Enter First number : "))
    ans = Add(no1, no2)
    print("Addition is : ",ans)

if __name__ == "__main__":
    main()
