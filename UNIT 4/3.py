class Student:
    University = "Marwadi University"
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("School:", Student.University)

s1 = Student("AJ", 78)
s2 = Student("NA", 19)
print("Student 1 Details:")
s1.display()

print("\nStudent 2 Details:")
s2.display()