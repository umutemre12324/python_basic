number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

process = input("Choose the process (+, -, *, /): ")

if process == "+":
    print("sum:", number1 + number2)

elif process == "-":
    print("difference:", number1 - number2)

elif process == "*":
    print("product:", number1 * number2)

elif process == "/":
    if number2 == 0:
        print("division error")
    else:
        print("division:", number1 / number2)

else:
    print("Invalid process!")
