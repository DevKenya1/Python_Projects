# Ask the user for the price of one item and convert it to a float
unit_price = float(input("Enter the price of one item: "))

# Ask the user for the quantity and convert it to an integer
quantity = int(input("Enter the quantity bought: "))

# Calculate the total cost
total_cost = unit_price * quantity

# Print the total cost with 2 decimal places using an f-string
print(f"Total cost: {total_cost:.2f} shillings")