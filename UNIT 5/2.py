try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

else:
    print("Division is:", result)
    print("No exception occurred.")
finally:
    print("Finally block is always executed.")
