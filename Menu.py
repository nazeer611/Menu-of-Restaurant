menu = {
    'Pizza' : 40,
    'Pasta' : 50,
    'Burger': 60,
    'Salad' : 70,
    'Coffee': 80,
}

print("Welcome to PYTHON Restaurant")
print("Menu:")
for item, price in menu.items():
    print(f" {item}  : Rs{price}")

order_total = 0

while True:
    item = input("\nEnter the name of the item you want to order = ")
    
    if item in menu:
        order_total += menu[item]
        print(f"Your item '{item}' has been added to your order")
    else:
        print(f"Sorry, '{item}' is not available on the menu.")

    another_order = input("Do you want to add another item? (Yes/No) ").strip().lower()
    if another_order != "yes":
        break

print(f"\nThe total amount to pay is Rs{order_total}")
print("Thank you for visiting Our Restaurant!")
