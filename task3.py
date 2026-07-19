contacts = []
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contacts.append({"name": name, "phone": phone, "email": email, "address": address})
    print("✅ Contact added!")

def view_contacts():
    if not contacts:
        print("No contacts saved yet!")
    else:
        print("\n--- Contact List ---")
        for i, c in enumerate(contacts, 1):
            print(f"{i}. {c['name']} - {c['phone']}")
        print("--------------------\n")

def search_contact():
    keyword = input("Enter name or phone to search: ")
    found = False
    for c in contacts:
        if keyword.lower() in c['name'].lower() or keyword in c['phone']:
            print("\nContact Found:")
            print(f"Name: {c['name']}")
            print(f"Phone: {c['phone']}")
            print(f"Email: {c['email']}")
            print(f"Address: {c['address']}\n")
            found = True
    if not found:
        print("❌ No contact found.")

def update_contact():
    view_contacts()
    try:
        num = int(input("Enter contact number to update: "))
        if 1 <= num <= len(contacts):
            c = contacts[num-1]
            print("Leave blank to keep old value.")
            name = input(f"New name ({c['name']}): ") or c['name']
            phone = input(f"New phone ({c['phone']}): ") or c['phone']
            email = input(f"New email ({c['email']}): ") or c['email']
            address = input(f"New address ({c['address']}): ") or c['address']
            contacts[num-1] = {"name": name, "phone": phone, "email": email, "address": address}
            print("✏️ Contact updated!")
        else:
            print("Invalid number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def delete_contact():
    view_contacts()
    try:
        num = int(input("Enter contact number to delete: "))
        if 1 <= num <= len(contacts):
            removed = contacts.pop(num-1)
            print(f"🗑️ Contact '{removed['name']}' deleted!")
        else:
            print("Invalid number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def main():
    while True:
        print("\n--- Contact Book Menu ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose option (1-6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
