library=[]
while True:
    print("\n ----library book system----")
    print("1.Add book")
    print("2. remove books")
    print("3. search books")
    print("4. Exit")

    choice=input("Enter your choice=")

    if choice=="1":
       book=input("Enter book name=")
       library.append(book)
       print("book addded")

    elif choice=="2":
        book=input("Enter book name to remove=")
        if book in library:
            library.remove(book)
            print("remove book")
        else:
            print("no found")

    elif choice=="3":
        book=input("Enter book name for search=")
        if book in library:
            print("book is here")
        else:
            print("no found")
   

    elif choice=="4":
        print("Exit program....")
        break
    else:
        print("invalid choice")
       
        
       