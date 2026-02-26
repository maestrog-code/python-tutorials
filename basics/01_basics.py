# ==========================================
# Python Tutorial: 01_Basics
# ==========================================

# 1. Printing to the Console
# The print() function displays text or numbers on the screen.
print("Hello, Python World!") 

# 2. Variables
# Variables are like containers for storing data values.
# In Python, you don't need to declare the type of a variable.
message = "Learning Python is fun!"
print(message)

# 3. Data Types
# Common data types include:
# - Strings (str): Text, surrounded by quotes
# - Integers (int): Whole numbers
# - Floats (float): Decimal numbers
# - Booleans (bool): True or False

my_string = "I am a string"
my_integer = 42
my_float = 3.14
my_boolean = True

print("String:", my_string)
print("Integer:", my_integer)
print("Float:", my_float)
print("Boolean:", my_boolean)

# 4. Checking Types
# You can check the type of a variable using type()
print("Type of my_integer:", type(my_integer))

# 5. Basic Arithmetic
# Python can be used as a calculator
sum_result = 10 + 5       # Addition
diff_result = 10 - 5      # Subtraction
prod_result = 10 * 5      # Multiplication
div_result = 10 / 5       # Division (always returns float)
int_div_result = 10 // 3  # Integer Division (cuts off decimal)
mod_result = 10 % 3       # Modulus (remainder)
exp_result = 2 ** 3       # Exponentiation (2 to the power of 3)

print("10 + 5 =", sum_result)
print("10 / 5 =", div_result)
print("10 // 3 =", int_div_result)
print("10 % 3 =", mod_result)
