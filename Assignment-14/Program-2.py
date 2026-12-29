# Question - 2 : Write a lambda function that accepts one number and returns cube of that number

cube = lambda no : no ** 3

def main2():
    no = int(input("Enter the Number : "))
    ans = cube(no)
    print("Cube of the give Number is : ", ans)

if __name__ == "__main__":
    main2()