# Question - 6 : Write a program which accepts number from user and prints whether,
# The number is positive, negative or zero.

def checkNum(no):
    if(no > 0):
        return "Number is Positive"
    elif(no < 0):
        return "Number is Negative"
    else:
        return "Number is Zero"

def main():
   no = int(input("Enter the Number : "))
   ans = checkNum(no)
   print(ans)

if __name__ == "__main__":
    main()
