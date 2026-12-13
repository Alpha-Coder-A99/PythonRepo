#when one class is derived/inherit some features (properties & methods)
# from another class then it is called inheritance
"""
Inheritance allows a new class (child) to adopt the attributes and methods of an existing class (parent), 
promoting code reusability.
"""

#Parent class
"Parent class is a class which inhert their propertie to another class.It is also known base class"
#Child class
"Child class is a class which inhert some properties from another class .It is also known as derived class"

#syntax of inheritance
class Parent:
    def __init__(self,char):
        self.char=char
    def details(self):
        print(f"My characteristics are {self.char}")
class Child(Parent):
    pass

obj1=Parent("Intellegence")
obj2=Child("Humour")
print(obj2.char)
obj2.details()
obj1.details()
class Vehicle:
    # 1. Double underscores (__) ka istemal
    def __init__(self, brand, model, rental_price_per_day):
        self.brand = brand
        self.model = model
        self.rental_price_per_day = rental_price_per_day

    # 2. Class ke andar methods banana
    def display_info(self):
        print(f"Vehicle: {self.brand} {self.model} | Rent/Day: ${self.rental_price_per_day}")

    def calculate_rent(self, days):
        return self.rental_price_per_day * days


class Car(Vehicle):
    def __init__(self, brand, model, rental_price_per_day, seating_capacity):
        # 3. Parent class ke attributes ko initialize karna
        super().__init__(brand, model, rental_price_per_day)
        self.seating_capacity = seating_capacity

    # Method Overriding
    def display_info(self):
        super().display_info()
        print(f"Seating Capacity: {self.seating_capacity} persons")


class Bike(Vehicle):
    def __init__(self, brand, model, rental_price_per_day, engine_cc):
        super().__init__(brand, model, rental_price_per_day)
        self.engine_cc = engine_cc

    # Method Overriding with Discount Logic
    def calculate_rent(self, days):
        total = super().calculate_rent(days)
        if days >= 7:
            total = total * 0.90  # 10% discount
        return total


# --- Objects Banana aur Test Karna ---
car1 = Car("Toyota", "Corolla", 50, 5)
car1.display_info()
print(f"10 Days Car Rent: ${car1.calculate_rent(10)}\n")

bike1 = Bike("Honda", "CD 125", 15, 125)
bike1.display_info()
print(f"10 Days Bike Rent (with 10% discount): ${bike1.calculate_rent(10)}")

