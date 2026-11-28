class Student:

    University = "Marwadi University" 

    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
    @classmethod
    def show_university(cls):
        print("School:", cls.University)
    @staticmethod
    def message():
        print("Welcome to Python Programming!")

s1 = Student("AJ", 78)
print("Instance Method:")
s1.display()
print("\nClass Method:")
Student.show_university()
print("\nStatic Method:")
Student.message()