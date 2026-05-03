contacts={}
while True:
    print("\n-------contact details----")
    print("1. Add contact")
    print("2. search contact")
    print("3. Delete contact")
    print("4. Exit")

    choice=input("Enter your choice=")

    if choice=="1":
        name=input("Enter name=")
        phone=input("Enter phone=")
        contacts[name]=phone
        print("contact addede successfully")


    elif choice=="2":
        name=input("Enter name to search=")
        if name in contacts:
            print("Phone numbers:",contacts[name])
        else:
            print("contact not found")

    elif choice=="3":
        name=input("Enter name to delete=")
        if name in contacts:
            del contacts[name]
            print("contact deleted")
        else:
            print("contact not found")

    elif choice=="4":
        print("exit program....")
        break
    else:
        print("invalid choice! please try again")

