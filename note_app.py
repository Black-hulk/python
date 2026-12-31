file_name ="note.txt"
def add_note():
    note = input("Enter your Note: ").strip()

    if not note:
        print ("Note Cannot be Empty...!")
        return

    with open(file_name,"a", encoding="utd-8") as file:
        file.write(note + "\n")

    print("Note added successfully..!")