# ==========================================
# Python Tutorial: 04_Data_Structures
# ==========================================

# 1. Lists
# Ordered, mutable (changeable) collection. Allows duplicates.
print("--- Lists ---")
fruits = ["apple", "banana", "cherry"]
print("Original List:", fruits)

# Accessing items (0-indexed)
print("First fruit:", fruits[0])

# Modifying items
fruits[1] = "blueberry"
print("Modified List:", fruits)

# Adding items
fruits.append("orange")
print("Appended List:", fruits)

# Removing items
fruits.remove("apple")
print("Removed 'apple':", fruits)

# 2. Tuples
# Ordered, immutable (unchangeable) collection. Allows duplicates.
print("\n--- Tuples ---")
coordinates = (10, 20)
print("Coordinates:", coordinates)
# coordinates[0] = 15  # This would cause an error!

# 3. Sets
# Unordered, unindexed collection. No duplicates allowed.
print("\n--- Sets ---")
unique_numbers = {1, 2, 3, 3, 4} # Duplicate '3' will be removed
print("Unique Set:", unique_numbers)

# 4. Dictionaries
# Key-Value pairs. Ordered (as of Python 3.7+), mutable, no duplicate keys.
print("\n--- Dictionaries ---")
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print("Person Dictionary:", person)

# Accessing values by key
print("Name:", person["name"])

# Adding/Modifying key-value pairs
person["job"] = "Engineer"
person["age"] = 31
print("Updated Person:", person)
