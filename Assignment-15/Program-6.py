# Question - 6 : Write a lambda function using reduce() that accepts list of numbers and returns Minimum element
from functools import reduce

minNum = lambda a, b : b if a > b else a
  
def main():
    nos = [11,31,4,23,6,7,18,9]
    ans = reduce(minNum, nos)
    print("Minimum element is : ", ans)

if __name__ == "__main__":
    main()