# Question - 8 : Write a lambda function using filter() that accepts list of Number and returns list of Numbers
# divisible by 3 and 5.

divisible = lambda ltr : ltr % 3 == 0 and ltr % 5 == 0

def main():
    letters = [12,15,16,17,18,20,25,28,30]
    ans = list(filter(divisible, letters))
    print("List of elements divisible by 3 and 5 : ", ans)

if __name__ == "__main__":
    main()