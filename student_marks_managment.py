students=[]
marks=[]

while True:
    print("------- Student Marks Managment -------")
    print("1: Add Student and Marks")
    print("2: Show All Students")
    print("3: Show Statistics")
    print("4: Sort Marks")
    print("5: Update Marks")
    print("6: Exit")

    choice=input("Enter Your Choice: ")
    # Add Student and Marks
    if choice=="1":
        name=input("Enter Student Name: ")
        mark=int(input("Enter Marks(0-100): "))

        if 0<= mark <=100:
            students.append(name)
            marks.append(mark)
            print("Student added successfully")
        else:
            print("invalid marks!")

    #Show All Students
    elif choice=="2":
        if len(marks)==0:
            print("No students found.")
        else:
            for i in range(len(marks)):
                print("Name: ", students[i], "Marks: ", marks[i])


    #Show Statistics
    elif choice=="3":
        if len(marks)==0:
            print("No students found.")

        else:
            print("Total Student: ", len(students))
            print("Total Marks: ", sum(marks))
            print("Avegare Marks: ", sum(marks)/len(marks))
            print("Highest Marks: ", max(marks))
            print("Lowest Marks: ", min(marks))


    #Sort Marks
    elif choice=="4":
        if len(marks)==0:
            print("No students found.")

        else:
            stored_data=sorted(zip(marks, students),reverse=True)
            count=1
            print("\n----- Ranking -----")
            for marks, name in stored_data:
                print(count, name," - ", marks)
                count+=1


    #Update Marks
    elif choice=="5":
        name=input("Enter student name: ") 
        newmark=int(input("Enter Marks(0-100)"))
        if 0<= newmark <= 100:
            students.append(name)
            marks.append(newmark)
            print("Student add successfully")
        else:
            print("Invalid number!")
    
    
    
    #EXIT
    elif choice=="6":
        print("Thank you for using Student Marks Manager!")
        break


    else:
        print("Invalid Choice")
            