products = {}

def add_product():
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    products[name] = quantity
    print("Product added!")

def view_products():
    print("Inventory:")
    for name, quantity in products.items():
        print(name, ":", quantity)

while True:
    print("\n1. Add product")
    print("2. View inventory")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        break
