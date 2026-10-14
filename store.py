# Product details
product_name = "Sugar"
price = 250.50
quantity = 3
in_stock = True

# Print all four on one line
print(product_name, price, quantity, in_stock)

# Convert quantity to a string and join pieces using +
quantity_text = str(quantity)
print(product_name + ": " + quantity_text + " kilograms")

# Convert "250" to an integer, add 50, and print
text = "250"
number = int(text)
answer = number + 50

print(answer)