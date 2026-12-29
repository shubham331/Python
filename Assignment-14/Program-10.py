# Question - 10 : Write a lambda function which accepts three numbers and returns largest Number 
# For finding the largest of 3 numbers, there would be a if else ladder required, so it cannot be written in lambda format.

def MaxNum(no1, no2, no3):
    if(no1 >= no2 and no1 >= no3):
        return "First Number is Largest"
    elif(no2 >= no1 and no2 >= no1):
        return "Second Number is Largest"
    else:
        return "Third Number is Largest"

def main10():
    no1 = int(input("Enter the First Number : "))
    no2 = int(input("Enter the Second Number : "))
    no3 = int(input("Enter the Three Number : "))
    ans = MaxNum(no1, no2, no3)
    print(ans)

if __name__ == "__main__":
    main10()