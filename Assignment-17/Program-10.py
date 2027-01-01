# Question - 10 : Write a program which accepts number from user and prints the addition of the digits

def main():
    no = input("Enter a number: ")
    res = 0
    for i in range(len(no)):
        res = res + int(no[i])
    print("Addition of the digits : ", res)
      
if __name__ == "__main__":
    main()