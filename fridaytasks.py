# NAME MALIK SHERDIL
# FRIDAY TASKS
# FUNCTIONS
# 1
def greet(name):
    return f"Hello, {name}!"
print(greet("Ali"))

# 2
def add(a, b):
    return a + b
print(add(5, 3))

# 3
def Calculator(a,b,operator):
    if operator == "+":
        print(f"a + b = {a + b}")

    elif operator == "-":
        print(f"a - b = {a - b}")

    elif operator == "*":
        print(f"a * b = {a * b}")

    elif operator == "/":        
        print(f"a / b = {a / b}")

    else:
        print("Invalid operator")


Calculator(10,5,"+")        

# OOP
#  1
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"{self.year} {self.make} {self.model}")

my_car = Car("Toyota", "Corolla", 2020)
my_car.display_info()


