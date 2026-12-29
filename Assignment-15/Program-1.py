# Question - 1 : Write a lambda function using map() that accepts list of numbers and returns list of squares of number

square = lambda no : no * no

def main():
    nos = [2,3,4,5,6,7,8,9]
    ans = list(map(square, nos))
    print("Square of the list is : ", ans)

if __name__ == "__main__":
    main()