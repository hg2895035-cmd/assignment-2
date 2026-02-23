age = int(input("Enter age: "))
day = input("Enter day of week: ")
tickets = int(input("Enter number of tickets: "))

if age < 3:
    base_price = 0
    category = "Free"
elif age >= 3 and age <= 12:
    base_price = 150
    category = "Child"
elif age >= 13 and age <= 59:
    base_price = 300
    category = "Adult"
else:
    base_price = 200
    category = "Senior"

total_base = base_price * tickets
# Weekend discount: 20% (Friday - Sunday)
if day.lower() in ["friday", "saturday", "sunday"]:
    discount = total_base * 0.20
else:
    discount = 0

final_amount = total_base - discount

print("\n--- Ticket Summary ---")
print("Category:", category)
print("Base price per ticket: ₹", base_price)
print("Total base price: ₹", total_base)
print("Discount: ₹", discount)
print("Price after discount: ₹", final_amount)
print("Total amount to pay: ₹", final_amount)