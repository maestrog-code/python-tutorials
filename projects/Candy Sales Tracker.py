print("Welcome to the Candy Shop Sales Tracker")
print("Please enter the following information:")
#Ask for number of customers
num_customers = int(input("Number of Customers: "))
#Get the candy name,price,quantity,customers,type
candy_name = input("Candy Name: ")
candy_price = float(input("Candy Price: "))
candy_quantity = int(input("Candy Quantity: "))
candy_customers = int(input("Candy Customers: "))
candy_type = input("Candy Type: ")
#loop through the number of customers
for i in range(num_customers):
    #check if the candy is sold most
    if candy_type == "Chocolate":
        print("Chocolate is the most sold candy")
    elif candy_type == "Lollipop":
        print("Lollipop is the most sold candy")
    elif candy_type == "Gummy":
        print("Gummy is the most sold candy")
#check if the customer is a bulk buyer or regular buyer
count = 0
if candy_quantity > 10:
    print("Bulk Buyer")
else:
    print("Regular Buyer")
#Calculate the total candy sold for the day    
candy_total_sales = candy_price * candy_quantity
#Display the total candy sold,type of candy sold most, number of bulk buyers
print("Total Candy Sold: ", candy_total_sales)
print("Type of Candy Sold Most: ", candy_type)
print("Number of Bulk Buyers: ", candy_customers)