from datetime import datetime

# ---------------------------------------------------------
# Step 1: Get the subtotal from the user using a price/quantity loop
# ---------------------------------------------------------
subtotal = 0.0

while True:
    price_input = input("Please enter the price (or 0 quantity to stop): ")
    quantity_input = input("Please enter the quantity: ")

    quantity = int(quantity_input)

    if quantity == 0:
        break

    price = float(price_input)
    subtotal += price * quantity

# ---------------------------------------------------------
# Step 2: Get the day of the week from the operating system
# ---------------------------------------------------------
current_date_and_time = datetime.now()
day_of_week = current_date_and_time.weekday()

# TESTING ONLY: uncomment the line below to force a specific day
# 0 = Monday, 1 = Tuesday, 2 = Wednesday ... 6 = Sunday
# day_of_week = 2

# ---------------------------------------------------------
# Step 3: Apply the discount if applicable
# ---------------------------------------------------------
discount_amount = 0.0
is_discount_day = day_of_week == 1 or day_of_week == 2  # Tuesday or Wednesday

if is_discount_day and subtotal >= 50:
    discount_amount = subtotal * 0.10
    subtotal = subtotal - discount_amount
    print(f"Discount amount: {discount_amount:.2f}")
elif is_discount_day and subtotal < 50:
    # Enhancement: tell the customer how much more they need to spend
    amount_needed = 50 - subtotal
    print(f"Spend {amount_needed:.2f} more to get a 10% discount!")

# ---------------------------------------------------------
# Step 4: Compute sales tax and total
# ---------------------------------------------------------
sales_tax = subtotal * 0.06
total = subtotal + sales_tax

print(f"Sales tax amount: {sales_tax:.2f}")
print(f"Total: {total:.2f}")