# ==========================================
# Python Tutorial: 05_Functions
# ==========================================

# 1. Defining a Function
# A function is a block of code which only runs when it is called.
# You can pass data, known as parameters, into a function.
# A function can return data as a result.

def my_function():
  print("Hello from a function")

# Calling a function
my_function()

# 2. Arguments
# Information can be passed to functions as arguments.

def greet(name):
  print("Hello, " + name + "!")

greet("Alice")
greet("Bob")

# 3. Return Values
# To let a function return a value, use the return statement.

def square(x):
  return x * x

result = square(4)
print("Square of 4 is:", result)

# 4. Default Parameter Value
# If we call the function without argument, it uses the default value.

def describe_pet(animal_type, pet_name="Unknown"):
    print(f"I have a {animal_type} named {pet_name}.")

describe_pet("dog", "Buddy")
describe_pet("cat") # Uses default name "Unknown"

# 5. Docstrings
# Docstrings describe what the function does.
def add(a, b):
    """
    This function adds two numbers and returns the result.
    """
    return a + b

print(add(5, 3))
print(add.__doc__)
