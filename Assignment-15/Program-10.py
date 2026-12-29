# Question - 10 : Write a lambda function using reduce() which will accepts list of numbers and returns the count of even numbers
# The code needs to be written on the single line in the lambda to return the count of even numbers
# That is why returning the list of even numbers and printing the length in the main function

products = lambda no : no % 2 == 0

def main():
    nos = [1,2,3,4,5,6,7,8]
    ans = list(filter(products, nos))
    print("Length of even numbers : ", len(ans))

if __name__ == "__main__":
    main()