# ==========================================
# Python Tutorial: 07_Classes_OOP
# ==========================================

# 1. Classes and Objects
# A Class is like an object constructor, or a "blueprint" for creating objects.
# An Object is an instance of a Class.

class Dog:
    # The __init__ method is the constructor. It initializes the object's attributes.
    # 'self' refers to the current instance of the class.
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    # Methods are functions defined inside a class that describe the behaviors of an object.
    def bark(self):
        print(f"{self.name} says woof!")

# Creating objects (instances of the Dog class)
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Rex", "German Shepherd")

# Accessing attributes
print(f"{dog1.name} is a {dog1.breed}.")
print(f"{dog2.name} is a {dog2.breed}.")

# Calling methods
dog1.bark()
dog2.bark()

# 2. Inheritance
# Inheritance allows us to define a class that inherits all the methods and properties from another class.
# Parent class: The class being inherited from (also called base class).
# Child class: The class that inherits from another class (also called derived class).

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Cat(Animal):
    def speak(self):
        return "Meow"

class Bird(Animal):
    def speak(self):
        return "Chirp"

# Creating instances of child classes
my_cat = Cat("Whiskers")
my_bird = Bird("Tweety")

print(f"{my_cat.name} says: {my_cat.speak()}")
print(f"{my_bird.name} says: {my_bird.speak()}")
