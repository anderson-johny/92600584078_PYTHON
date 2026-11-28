class Student:
    def __init__(self):
        print("Constructor is called")
    def __del__(self):
        print("Destructor is called and object is destroyed")
s1 = Student()
del s1