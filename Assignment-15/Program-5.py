# Question - 5 : Write a lambda function using reduce() that accepts list of numbers and returns Maximum element
from functools import reduce

maxNum = lambda a, b: a if a > b else b

def main():
    nos = [11,31,4,23,6,7,18,9]
    ans = reduce(maxNum, nos)
    print("Maximum element is : ", ans)

if __name__ == "__main__":
    main()