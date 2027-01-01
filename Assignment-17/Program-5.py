# Question - 5 : Write a program which accepts one number and prints whether it is prime or not.

def chkPrime(no):
    if no <= 1:
        return False

    for i in range(2, no):
        if no % i == 0:
            return False

    return True

def main():
    no = int(input("Enter the Number : "))
    ans = chkPrime(no)
    print("Number is Prime : ",ans)


if __name__ == "__main__":
    main()