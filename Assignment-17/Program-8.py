# Question - 8 : Write a program which accepts one number and prints pattern.


def main():
    no = int(input("Enter a number: "))

    for i in range(1, no + 1):
        row = ""
        for j in range(1, i + 1):
            row += str(j) + " "
        print(row)
        
if __name__ == "__main__":
    main()