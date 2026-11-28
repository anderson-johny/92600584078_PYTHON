from abc import ABC, abstractmethod
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  

    def deposit(self, amount):
        self.__balance += amount
        print("Amount deposited:", amount)

    def display_balance(self):
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

print("Encapsulation:")
b1 = BankAccount("Rahul", 5000)
b1.deposit(1000)
b1.display_balance()
print("\nAbstraction:")
r1 = Rectangle(10, 5)
print("Area of Rectangle:", r1.area())