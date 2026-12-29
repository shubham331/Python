# Question - 4 : Write a lambda function using reduce() that accepts list of numbers and returns addition of all the elements
from functools import reduce

addition = lambda a, b : a + b
  

def main():
    nos = [2,3,4,5,6,7,8,9]
    ans = reduce(addition, nos)
    print("List of Odd Numbers : ", ans)

if __name__ == "__main__":
    main()