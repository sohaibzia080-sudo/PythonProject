class MyClass:
    x=5
p1=MyClass()
print('The value of x is',p1.x)

class MyRoomNo:
    def __init__(self):
     room=405
     print('Your Room No is',room)

p2=MyRoomNo()

class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age


p3=Student('Sohaib',20)
print('Student name is:',p3.name)
print('Age is:',p3.age)


class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def bark(self):
        print(f'{self.name} says woof!')

dog1=Dog("EHTISHAM",3)
dog2=Dog('ZAIN',5)

dog1.bark()
dog2.bark()

class Calculater:

    def Addfunction(a, b):
        return a + b

    def Substractionfunction(a, b):
        return a - b

    def divisionfunction(a, b):
        return a / b

    def modulasfunction(a, b):
        return a % b

    def multiplicationfunction(a, b):
        return a * b

    def floordivisionfunction(a, b):
        return a // b

    def exponentialfunction(a, b):
        return a ** b

    K = "--Welcome to Calculator--"
    print(K.center(50))
    a = int(input("Enter the first value:"))
    W = input("Select the operation (+,-,/,//,%,*,**):")
    b = int(input("Enter the second value:"))
    if (W == "+"):
        print("The Addition of", a, "and", b, "is:", Addfunction(a, b))
    elif (W == "-"):
        print("The Substraction of", a, "and", b, "is:", Substractionfunction(a, b))
    elif (W == "/"):
        print("The Division of", a, "and", b, "is:", divisionfunction(a, b))
    elif (W == "%"):
        print("The Modulas of", a, "and", b, "is:", modulasfunction(a, b))
    elif (W == "*"):
        print("The Multiplication of", a, "and", b, "is:", multiplicationfunction(a, b))
    elif (W == "//"):
        print("The FloorDivision of", a, "and", b, "is:", floordivisionfunction(a, b))
    elif (W == "**"):
        print("The Exponential of", a, "and", b, "is:", exponentialfunction(a, b))
    else:
        print("Invalid operation selected")


class Mathoperation:

