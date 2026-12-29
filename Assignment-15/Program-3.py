# Question - 3 : Write a lambda function using filter() that accepts list of numbers and returns list of Odd numbers

checkOdd = lambda no : no % 2 != 0

def main():
    nos = [2,3,4,5,6,7,8,9]
    ans = list(filter(checkOdd, nos))
    print("List of Odd Numbers : ", ans)

if __name__ == "__main__":
    main()