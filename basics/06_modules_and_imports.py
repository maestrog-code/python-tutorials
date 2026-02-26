# ==========================================
# Python Tutorial: 06_Modules_and_Imports
# ==========================================

# 1. Importing a Module
# A module is a file containing a set of functions you want to include in your application.
# Python comes with many built-in modules.

import math

# Using a function from the math module
print("Square root of 16 is:", math.sqrt(16))
print("Value of Pi is:", math.pi)

# 2. Importing Specific Parts
# You can choose to import only parts from a module using the `from` keyword.

from random import randint, choice

# Generate a random integer between 1 and 10 (inclusive)
random_number = randint(1, 10)
print("Random number between 1 and 10:", random_number)

# Choose a random element from a list
options = ["apple", "banana", "cherry"]
random_choice = choice(options)
print("Random choice:", random_choice)

# 3. Renaming a Module
# You can create an alias when you import a module using the `as` keyword.

import datetime as dt

current_time = dt.datetime.now()
print("Current date and time:", current_time)

# 4. Creating and using your own modules
# If you created a file named `05_functions.py` in the same directory,
# you could import it. However, since the filename starts with a number,
# it's not a valid identifier in standard Python import syntax without special handling.
# Typically, module names should start with a letter.

# Example strict usage if file was named `my_module.py`:
# import my_module
# my_module.my_function()
