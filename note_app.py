
FILE_NAME = "notes.txt"


def add_note():
    note = input("Enter your note: ").strip()

    if not note:
        print("Note cannot be empty!")
        return

    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(note + "\n")

    print("Note added successfully!")


def view_notes():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            notes = file.readlines()

        if not notes:
            print("No notes found!")
            return

        print("\n----- All Notes -----")

        for index, note in enumerate(notes, start=1):
            print(f"{index}. {note.strip()}")

    except FileNotFoundError:
        print("No notes file found!")


def search_note():
    keyword = input("Enter keyword: ").strip().lower()

    if not keyword:
        print("Keyword cannot be empty!")
        return

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            notes = file.readlines()

        found = False

        for index, note in enumerate(notes, start=1):
            if keyword in note.lower():
                print(f"{index}. {note.strip()}")
                found = True

        if not found:
            print("No matching note found!")

    except FileNotFoundError:
        print("No notes file found!")


def delete_note():
    view_notes()

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            notes = file.readlines()

        if not notes:
            return

        number = int(input("Enter note number to delete: "))

        if number < 1 or number > len(notes):
            print("Invalid note number!")
            return

        deleted = notes.pop(number - 1)

        with open(FILE_NAME, "w", encoding="utf-8") as file:
            file.writelines(notes)

        print("Deleted:", deleted.strip())

    except ValueError:
        print("Please enter a valid number!")

    except FileNotFoundError:
        print("No notes file found!")


def main():
    while True:
        print("\n===== NOTES APPLICATION =====")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Search Note")
        print("4. Delete Note")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_note()

        elif choice == "2":
            view_notes()

        elif choice == "3":
            search_note()

        elif choice == "4":
            delete_note()

        elif choice == "5":
            print("Thank you for using Notes App!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
