# Question - 9 : Write a lambda function using reduce() which will accepts list of numbers and returns the product of all elements
from functools import reduce

products = lambda a, b : a * b

def main():
    nos = [1,2,3,4,5,6,7,8]
    ans = reduce(products, nos)
    print("Product of numbers : ", ans)

if __name__ == "__main__":
    main()