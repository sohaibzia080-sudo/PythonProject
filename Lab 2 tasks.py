# TASK 1
class Calculator:
    def __init__(self, a, b):
        self.a=a
        self.b=b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Division by zero not allowed"


# Task 2
class Student:
    def __init__(self, name, semester):
        self.name = name
        self.semester = semester

    def display_info(self):
        print("Student Name:", self.name)
        print("Semester:", self.semester)


# Task 3
class Calculator(Calculator):

    # Method overriding example
    def divide(self):
        if self.b==0:
            return "Error: Cannot divide by zero"
        else:
            return self.a / self.b

    def power(self):
        return self.a ** self.b


# Task 4
def main():

    # Using simple class
    s1=Student("Sohaib", "2nd Semester")
    s1.display_info()

    print("\n--- Basic Calculator ---")
    calc = Calculator(10, 5)

    print("Addition:", calc.add())
    print("Subtraction:", calc.subtract())
    print("Multiplication:", calc.multiply())
    print("Division:", calc.divide())

    print("\n--- Advanced Calculator (Inheritance) ---")
    adv = Calculator(10, 2)

    print("Addition:", adv.add())
    print("Division:", adv.divide())
    print("Power:", adv.power())


# Run Program
main()