#Contact Book
contacts={}
while True:
    print("1: Add Contact")
    print("2: View All Contact")
    print("3: Search Contact")
    print("4: Update Cintact")
    print("5: Delete Contact")
    print("6: Ends")


    choice=input("Enter Your Choice: ")
    #print(choice)

    if choice=="1":
        name=input("Enter Name: ").strip()
        number=input("Enter Number: ").strip()

        if not name or not name:
            print("Name or phone number is empty!")

        elif name in contacts:
            print("Contact already exists: ")

        else:
            contacts[name]=number
            print("Contact add successfully!")
    elif choice=="2":
        if not contacts:
            print("No Contact Found")
        else:
            print("Name ","-", "Number")
            for names, numbers in contacts.items():
                print(names, "-", numbers)

    elif choice=="3":
        searching_name=input("Enter Name: ")
        if searching_name in contacts:
            print(searching_name, "-", contacts.get(searching_name))
        else:
            print("Contact not found!")

    elif choice=="4":
        name=input("Enter Name: ")
        if name in contacts:
            new_number=input("Enter New number: ")
            if new_number:
                contacts[name]=new_number
                print("Contact update successfully....")
            else:
                print("Phone number cab not be empty")
        else: 
            print("Contact not found!")
    elif choice=="5":
        name=input("Enter name: ")
        if name in contacts:
            contacts.pop(name)
            print("Contact deleted successfully.....!")
        else:
            print("Contact bot found !")
    elif choice=="6":
        print("Thank you for using Contact Book!")
        break
        #print("Thank you for using Contact Book!")

    else:
        print("Invalid choice........!")