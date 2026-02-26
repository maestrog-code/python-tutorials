# ==========================================
# Python Tutorial: 02_Control_Flow
# ==========================================

# 1. Comparison Operators
# Used to compare two values. Returns True or False.
x = 10
y = 5

print("Is x greater than y?", x > y)
print("Is x equal to y?", x == y)
print("Is x not equal to y?", x != y)

# 2. If, Elif, Else Statements
# Used to execute code only if a certain condition is true.

temperature = 25

if temperature > 30:
    print("It's a hot day!")
elif temperature > 20:
    # This runs if the first condition is False AND this one is True
    print("It's a nice day.")
else:
    # This runs if all previous conditions were False
    print("It's a bit cold.")

# 3. Logical Operators
# Used to combine conditional statements: and, or, not

has_umbrella = True
is_raining = True

# 'and' requires both to be True
if is_raining and has_umbrella:
    print("You won't get wet.")

# 'or' requires at least one to be True
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("You can relax today!")

# 'not' reverses the result
is_sunny = False
if not is_sunny:
    print("It is probably cloudy or night time.")
