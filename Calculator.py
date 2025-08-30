# Basic Calculator Program
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operation (+, -, *, /): ")

if op == "+":
    print(f"{a} + {b} = {a+b}")
elif op == "-":
    print(f"{a} - {b} = {a-b}")
elif op == "*":
    print(f"{a} * {b} = {a*b}")
elif op == "/":
    print(f"{a} / {b} = {a/b}")
else:
    print("Invalid operation")
