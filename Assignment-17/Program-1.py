# Question - 1 : Create module which contains 4 functions Add() Sub() Mult() Div()

import Arithmatic

def main():
    no1 = int(input("Enter first Number : "))
    no2 = int(input("Enter second Number : "))
    addition = Arithmatic.Add(no1,no2)
    substraction = Arithmatic.Sub(no1,no2)
    multiplication = Arithmatic.Mul(no1,no2)
    division = Arithmatic.Div(no1,no2)

    print("Addition is : ",addition)
    print("Substraction is : ",substraction)
    print("Multiplication is : ",multiplication)
    print("Division is : ",division)

if __name__ == "__main__":
    main()