# Question - 7 : Write a program which accepts number from user and prints true,
# if the number is divisible by 5 otherwise returns false.

def checkNum(no):
    return (no % 5 == 0)

def main():
   no = int(input("Enter the Number : "))
   ans = checkNum(no)
   print("Number is divisible by 5 : ",ans)

if __name__ == "__main__":
    main()
