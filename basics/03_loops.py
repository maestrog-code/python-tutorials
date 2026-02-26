# ==========================================
# Python Tutorial: 03_Loops
# ==========================================

# 1. For Loops
# Used to iterate over a sequence (list, tuple, string) or range.

print("--- For Loops ---")
# Using range(start, stop, step)
# Note: 'stop' is exclusive (not included)
for i in range(1, 6):
    print("Number:", i)

# Iterating over a string
for char in "Python":
    print("Character:", char)

# 2. While Loops
# Used to repeat code as long as a condition is true.

print("\n--- While Loops ---")
count = 0
while count < 3:
    print("Count is:", count)
    count += 1  # Increment count to avoid infinite loop

# 3. Control Statements: Break and Continue
# 'break': Exits the loop immediately
# 'continue': Skips the rest of the current iteration and goes to the next one

print("\n--- Break and Continue ---")
print("Numbers from 1 to 5, skipping 3:")
for num in range(1, 6):
    if num == 3:
        continue  # Skip 3
    print(num)

print("\nNumbers from 1 to 5, stopping at 3:")
for num in range(1, 6):
    if num == 3:
        break     # Stop loop entirely
    print(num)
