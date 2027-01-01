# Question - 2 : Write a program which accepts one number and display pattern


def main():
    no = int(input("Enter the Number : "))
    for i in range(1, no + 1, 1):
        print("* " * no)


if __name__ == "__main__":
    main()