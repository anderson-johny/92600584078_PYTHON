class A:
    def show(self):
        print("This is class A")

class B(A):
    def show(self):
        print("This is class B")

class C(A):
    def show(self):
        print("This is class C")

class D(B, C):
    pass
obj = D()

print("Method Resolution Order:")
obj.show()
print("\nMRO of class D:")
print(D.mro())

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return "Name: " + self.name + ", Age: " + str(self.age)

    def __len__(self):
        return len(self.name)

    def __del__(self):
        print("Student object is destroyed")

s1 = Student("anderson", 22)

print("\nMagic Methods:")
print(s1)
print("Length of name:", len(s1))
del s1