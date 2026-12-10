
# Restaurant Menu
menu = {
    'Pizza': 40,
    'Pasta': 50,
    'Burger': 60,
    'Salad': 70,
    'Coffee': 80
}

# Welcome
print("Welcome to PYTHON Restaurant")

print("Pizza: Rs 40")
print("Pasta: Rs 50")
print("Burger: Rs 60")
print("Salad: Rs 70")
print("Coffee: Rs 80")

order_total = 0

# First Order
item_1 = input("Enter the name of item: ")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"{item_1} has been added to your order.")
else:
    print(f"Sorry, {item_1} is not available!")

# Another Order
another_order = input("Do you want another item? (yes/no): ")

if another_order.lower() == "yes":
    item_2 = input("Enter the second item: ")

    if item_2 in menu:
        order_total += menu[item_2]
        print(f"{item_2} has been added to your order.")
    else:
        print(f"Sorry, {item_2} is not available!")

# Final Bill
print(f"Total amount to pay: Rs {order_total}")
