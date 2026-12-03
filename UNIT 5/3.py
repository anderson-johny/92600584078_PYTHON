class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("You are not eligible to vote.")

    else:
        print("You are eligible to vote.")

except InvalidAgeError as e:
    print("User Defined Exception:", e)

finally:
    print("Program execution completed.")
