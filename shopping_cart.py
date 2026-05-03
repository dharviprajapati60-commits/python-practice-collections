cart = []

while True:
    print("\n1. Add Item")
    print("2. Remove Item")
    print("3. Display Cart")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Enter item: ")
        cart.append(item)

    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in cart:
            cart.remove(item)
        else:
            print("Item not found")

    elif choice == "3":
        print("Cart items:", cart)

    elif choice == "4":
        print("Exiting program....")
        break

    else:
        print("Invalid choice")