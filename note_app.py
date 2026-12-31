
import os

FILE_NAME = "notes.txt"


def add_note():
    note = input("Enter your note: ")

    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(note + "\n")

    print("Note saved successfully!")


def view_notes():
    if not os.path.exists(FILE_NAME):
        print("No notes found.")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        notes = file.readlines()

    if not notes:
        print("Your notes list is empty.")
        return

    print("\n===== YOUR NOTES =====")

    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note.strip()}")


def search_note():
    keyword = input("Enter keyword to search: ").lower()

    if not os.path.exists(FILE_NAME):
        print("No notes found.")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        notes = file.readlines()

    found = False

    for index, note in enumerate(notes, start=1):
        if keyword in note.lower():
            print(f"{index}. {note.strip()}")
            found = True

    if not found:
        print("No matching note found.")


def delete_note():
    if not os.path.exists(FILE_NAME):
        print("No notes found.")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        notes = file.readlines()

    view_notes()

    try:
        number = int(input("Enter note number to delete: "))

        if 1 <= number <= len(notes):
            deleted = notes.pop(number - 1)

            with open(FILE_NAME, "w", encoding="utf-8") as file:
                file.writelines(notes)

            print("Deleted:", deleted.strip())
        else:
            print("Invalid note number.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    while True:
        print("\n===== NOTES APPLICATION =====")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Search Note")
        print("4. Delete Note")
        print("5. Exit")

        choice = input("Choose an option: ")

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
