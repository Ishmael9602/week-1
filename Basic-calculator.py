number1 = input("Enter the first number: ")
number2 = input("Enter the second number: ")

operation = input("Enter the operation (+, -, *, /): ")

expression = f"{number1} {operation} {number2}"
result = eval(expression)

print(f"{expression} = {result}")
