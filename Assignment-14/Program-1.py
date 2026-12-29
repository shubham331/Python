# Question - 1 : Write a lambda function that accepts one number and returns square of that number

square = lambda no : no * no

def main():
    no = int(input("Enter the Number : "))
    ans = square(no)
    print("Square of the give Number is : ", ans)

if __name__ == "__main__":
    main()