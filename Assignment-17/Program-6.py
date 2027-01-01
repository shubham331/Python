# Question - 6 : Write a program which accepts one number and prints pattern.


def main():
    no = int(input("Enter the Number : "))
    for i in range(no, 0, -1):
        print("* " * i)


if __name__ == "__main__":
    main()