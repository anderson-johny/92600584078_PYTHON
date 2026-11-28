# Parent class
class Animal:
    def sound(self):
        print("Animals make sounds")
class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

a = Animal()
d = Dog()
c = Cat()

print("Method Overriding:")
d.sound()
c.sound()
print("\nPolymorphism:")
for obj in (a, d, c):
    obj.sound()