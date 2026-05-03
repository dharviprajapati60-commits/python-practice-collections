
Employee={}
while True:
    print("\n----Employee management system-----")
    print("1. Add employees")
    print("2. update salary")
    print("3. Display all")
    print("4. Exit")

    choice=input("Enter your choice=")

    if choice=="1":
        id=input("Enter employee id=")
        name=input("Enter employee name=")
        salary=input("Enter employee salry=")

        Employee[id]={
            "name":name,
            "salary":salary,
        }
        print("Employee details added successfully")

    elif choice=="2":
        id=input("Enter employee id for upadate salary=")
        if id in Employee:
            new_salary=input("Enter updated salry=")
            Employee[id]["salary"]=new_salary
            print("salry updated successfully")
        else:
                print("no data found")

    elif choice=="3":
        if Employee:
             print("\n employee records")
             for id,data in Employee.items():
                  print(f"Id:{id},name:{data['name']},salary:{data['salary']}")

        

    elif choice=="4":
         print("Exit program.....")
         break
    else:
         print("invalid choice")