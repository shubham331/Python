# Question - 2 : Write a program that contains one function named as ChkNum(), Which accepts one param as Number.
# If number is even then it should display "Even Number" otherwise print "Odd Number"

def ChkNum(no):
    if (no % 2 == 0):
        print("Even Number")
    else:
        print("Odd Number")

def main():
    no = int(input("Enter the number : "))
    ChkNum(no)

if __name__ == "__main__":
    main()
