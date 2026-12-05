#poly mean many
#morph means forms
#When the same operator is allowed to have diffrent meaning according to the context 
"matlb ik hi cheez diffrent task perform kr rha h"

# def hello():
#     print("Hello World")
# def hello():
#     print("Hello Python")
# hello() #Hello Python

# class Animal ():
#     def speak(self):
#         print("Animal can not speak")

# class Human():
#     def speak(self):
#         print("Human can speak")

# obj1 = Animal()
# obj2 = Human()

# obj1.speak()  # Output: Animal can not speak
# obj2.speak()  # Output: Human can speak


class plate:
    def metrial(self):
        print("Plate is made of steel")

class cup:
    def metrial(self):
        print("Cup is made of glass")

obj1=plate()
obj2=cup()

obj2.metrial()
obj1.metrial()



"""
(Note: Built-in functions like len() are also considered Function Polymorphism 
because a single function can accept strings, lists, dictionaries, and custom objects 
that implement __len__
"""
