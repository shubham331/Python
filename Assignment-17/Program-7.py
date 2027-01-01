# Question - 7 : Write a program which accepts one number and prints pattern.


def main():
    n = int(input("Enter a number: "))

    for i in range(n):
        row = ""
        for j in range(1, n + 1):
            row += str(j) + " "
        print(row)
        
if __name__ == "__main__":
    main()