# You can remove 'pass' if you written code in the method
# Each exercise is a separate class. Write each class under its comment.
from inspect import AGEN_CLOSED


# Exercise 1
class Pet:
    def __init__(self, pName, pAnimal, pAge):
        self.Name=pName
        self.Animal=pAnimal
        self.Age=pAge


# Exercise 2
class Rectangle:
    def __init__(self, pWidth, pHeight):
        self.Width=pWidth
        self.Height=pHeight
    def Area(self):
        a=self.Width*self.Height
        return a
    def Perimeter(self):
        p=(self.Width+self.Height)*2
        return p

# Exercise 3
class Counter:
    def __init__(self):
        self.count=0
    def Increase(self):
        self.count+=1
    def Decrease(self):
        if self.count>0:
            self.count -= 1
    def Reset(self):
        self.count=0
# Exercise 4
class Student:
    def __init__(self, pName, pScore):
        self.Name=pName
        self.Score=pScore

    def HasPassed(self):
        if self.Score>=50:
            return True
        else:
            return False
    def Grade(self):
        if self.Score>=80:
            return "A"
        if self.Score>=60:
            return "B"
        if self.Score>=40:
            return "C"
        else:
            return "U"

# Exercise 5
class BankAccount:
    def __init__(self, pOwner):
        self.Owner=pOwner
        self.Balance=0
    def Deposit(self,pAmount):
        if self.Balance>0:
            self.Balance+=pAmount
            return True
        return False
    def Withdraw(self,pAmount):
        if self.Balance>0 and self.Balance>=pAmount:
            self.Balance -= pAmount
            return True
        return False
