class Calculator:
    def add(self, num1, num2):
        return num1 + num2

    def multiply(self, num1, num2):
        return num1 * num2

# Ask the user for two numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

# Use the Calculator class
calc = Calculator()
print("Addition:", calc.add(a, b))
print("Multiplication:", calc.multiply(a, b))

