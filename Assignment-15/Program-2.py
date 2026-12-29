# Question - 2 : Write a lambda function using filter() that accepts list of numbers and returns list of even numbers

checkEven = lambda no : no % 2 == 0

def main():
    nos = [2,3,4,5,6,7,8,9]
    ans = list(filter(checkEven, nos))
    print("List of Even Numbers : ", ans)

if __name__ == "__main__":
    main()