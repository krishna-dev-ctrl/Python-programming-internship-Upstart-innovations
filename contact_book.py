
import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

        if not isinstance(contacts, list):
            return []

        # Validate that each entry is a contact dictionary
        for contact in contacts:
            if not isinstance(contact, dict):
                return []
            if not all(key in contact for key in ("name", "phone", "email")):
                return []

        return contacts

    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        print("Warning: Contact file is missing or damaged.")
        print("Starting with an empty contact book.")
        return []


# Save contacts to JSON file
def save_contacts(contacts):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(contacts, file, indent=4)
        return True
    except OSError:
        print("Error: Could not save contacts.")
        return False


# Add a new contact
def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)

    if save_contacts(contacts):
        print("Contact added successfully!")


# List all contacts
def list_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print(f"Name : {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")


# Search contacts by part of a name
def search_contact(contacts):
    search_name = input("Enter name to search: ").strip().lower()

    if not search_name:
        print("Search name cannot be empty.")
        return

    found = False

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("\nContact Found")
            print(f"Name : {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            found = True

    if not found:
        print("No matching contacts found.")


# Edit an existing contact
def edit_contact(contacts):
    search_name = input("Enter name to edit: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search_name in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    if len(matches) > 1:
        print("Multiple contacts found:")
        for index, contact in enumerate(matches, start=1):
            print(f"{index}. {contact['name']} - {contact['phone']}")

        try:
            choice = int(input("Select contact number: "))
            if choice < 1 or choice > len(matches):
                print("Invalid choice.")
                return
        except ValueError:
            print("Please enter a valid number.")
            return

        contact = matches[choice - 1]
    else:
        contact = matches[0]

    print("Press Enter to keep the existing value.")

    name = input(f"New name ({contact['name']}): ").strip()
    phone = input(f"New phone ({contact['phone']}): ").strip()
    email = input(f"New email ({contact['email']}): ").strip()

    if name:
        contact["name"] = name

    if phone:
        contact["phone"] = phone

    if email:
        contact["email"] = email

    if save_contacts(contacts):
        print("Contact updated successfully!")


# Delete a contact
def delete_contact(contacts):
    search_name = input("Enter name to delete: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search_name in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    if len(matches) > 1:
        print("Multiple contacts found:")
        for index, contact in enumerate(matches, start=1):
            print(f"{index}. {contact['name']} - {contact['phone']}")

        try:
            choice = int(input("Select contact number: "))
            if choice < 1 or choice > len(matches):
                print("Invalid choice.")
                return
        except ValueError:
            print("Please enter a valid number.")
            return

        contact = matches[choice - 1]
    else:
        contact = matches[0]

    confirm = input(
        f"Delete {contact['name']}? (y/n): "
    ).strip().lower()

    if confirm == "y":
        contacts.remove(contact)

        if save_contacts(contacts):
            print("Contact deleted successfully!")
    else:
        print("Deletion cancelled.")


# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            list_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            edit_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
