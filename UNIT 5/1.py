print(' 1.ZeroDivisionError')
try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

print('2.NameError')
try:
    print(x)
except NameError:
    print("Error: Variable is not defined!")

print('3.TypeError')
try:
    result = 10 + "Hello"
except TypeError:
    print("Error: Cannot add integer and string!")

print(' 5. ValueError')
try:
    num = int("abc")
except ValueError:
    print("Error: Invalid value for conversion!")

print(' 6. IndexError')
try:
    numbers = [10, 20, 30]
    print(numbers[5])
except IndexError:
    print("Error: List index is out of range!")

print('7. KeyError') 
try:
    student = {"name": "Rahul", "age": 20}
    print(student["marks"])
except KeyError:
    print("Error: Dictionary key not found!")

print('8. FileNotFoundError')
try:
    file = open("unknown.txt", "r")
except FileNotFoundError:
    print("Error: File does not exist!")

print('9. ImportError')
try:
    from math import unknown_function
except ImportError:
    print("Error: Cannot import the specified function!")

print('10. Exception handling using finally')
try:
    print("Program executed successfully!")
except Exception as e:
    print("Error:", e)
finally:
    print("Finally block is always executed.")
