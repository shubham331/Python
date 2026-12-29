# Question - 7 : Write a lambda function using filter() that accepts list of strings and returns list of string having length greated than 5

checkLength = lambda ltr : len(ltr) > 5

def main():
    letters = ["Hi", "Hello", "Marvellous", "JayGanesh", "Pune", "Shubham"]
    ans = list(filter(checkLength, letters))
    print("List of elements having length more than 5 : ", ans)

if __name__ == "__main__":
    main()