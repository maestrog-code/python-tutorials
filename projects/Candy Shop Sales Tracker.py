# CANDY SHOP SALES TRACKER - A Beginner's Tutorial on Conditions and Comparison
# This program helps a candy shop owner track sales and compare which candy is doing best.

print("Welcome to the Candy Shop Sales Tracker")

# We use a list to store information about our candies.
# A list is like a box where we can keep many pieces of information together.
candies = []

# We'll ask the user to enter details for 3 different types of candy.
for i in range(1, 4):
    print(f"\nEntering details for Candy {i}:")
    
    # input() takes text from the user. 
    # We use float() for prices (decimals) and int() for quantities (whole numbers).
    name = input("Candy Name: ")
    price = float(input("Candy Price: "))
    quantity = int(input("Candy Quantity: "))
    candy_type = input("Candy Type (e.g., Chocolate, Gummy): ")
    
    # Calculate how much money this candy made (Revenue)
    revenue = price * quantity
    
    # Store all this information in a small "package" called a dictionary
    candy_data = {
        "name": name,
        "type": candy_type,
        "quantity": quantity,
        "sales": revenue
    }
    
    # Add this candy package to our main list
    candies.append(candy_data)

# --- COMPARISON LOGIC (Using Conditions) ---
# We want to find out which candy sold the most and which made the most money.

# We start by assuming the first candy in our list is the "record holder" for now.
most_sold_candy = candies[0]
highest_revenue_candy = candies[0]

# Now we use a loop to check every candy in our list.
for candy in candies:
    # CONDITION 1: Check if this candy sold more units than our current record holder.
    if candy["quantity"] > most_sold_candy["quantity"]:
        # If it did, this candy becomes the new record holder!
        most_sold_candy = candy
        
    # CONDITION 2: Check if this candy made more money than our current record holder.
    if candy["sales"] > highest_revenue_candy["sales"]:
        # If it did, update our record holder for revenue.
        highest_revenue_candy = candy

# --- SHOWING THE RESULTS ---
print("\n--- Daily Sales Summary ---")

# We use f-strings to print our variables inside the text.
print(f"Top Seller (Units): {most_sold_candy['name']} with {most_sold_candy['quantity']} units sold.")
print(f"Top Earner (Money): {highest_revenue_candy['name']} with ${highest_revenue_candy['sales']:.2f} in sales.")

# Final logic: Check if the business is doing well overall.
total_daily_revenue = candies[0]["sales"] + candies[1]["sales"] + candies[2]["sales"]
print(f"\nTotal Revenue Today: ${total_daily_revenue:.2f}")

# Using an if-else statement to give different messages based on the total.
if total_daily_revenue > 100:
    print("Result: A very profitable day! �")
else:
    print("Result: Sales were a bit slow today. Try a promotion tomorrow! 🍬")
