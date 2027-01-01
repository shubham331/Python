# Question - 4 : Write a program which accepts one number and returns addition of it's factors

def additionFactors(no):
    result = 0
    for i in range(1, int((no/2) + 1), 1):
        if(no % i == 0):
            result = result + i

    return result

def main():
    no = int(input("Enter the Number : "))
    ans = additionFactors(no)
    print("Addition of Number",no,"is :",ans)


if __name__ == "__main__":
    main()