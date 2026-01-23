# ---------------------------
# Simple Calculator - Beginner Version
# Author: Afaq Ahmad
# ---------------------------

class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

   
    def addition(self):
        print(f"\nThe Addition of {self.num1} and {self.num2} is = {self.num1 + self.num2}")

    
    def subtraction(self):
        print(f"\nThe Subtraction of {self.num1} and {self.num2} is = {self.num1 - self.num2}")


    def multiplication(self):
        print(f"\nThe Multiplication of {self.num1} and {self.num2} is = {self.num1 * self.num2}")

    # Division
    def division(self):
        if self.num2 == 0:
            print("Cannot divide by zero!")
        else:
            print(f"\nThe Division of {self.num1} by {self.num2} is = {self.num1 / self.num2}")


while True:
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    print("\n==== Calculator Menu ====")
    print("1: Addition")
    print("2: Subtraction")
    print("3: Multiplication")
    print("4: Division")
    print("5: Exit")

    
    choice = int(input("Enter your choice (1-5): "))
   

    calc = Calculator(num1, num2)

    if choice == 1:
        calc.addition()
    elif choice == 2:
        calc.subtraction()
    elif choice == 3:
        calc.multiplication()
    elif choice == 4:
        calc.division()
    elif choice == 5:
        print("Exiting program! Goodbye 👋")
        break
    else:
        print("❌ Invalid option! Please choose 1–5.")
