# Contact Management System
# Week 3 Project - Functions & Dictionaries

import re
from datetime import datetime

# ---------------- VALIDATION FUNCTIONS ----------------

def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# ---------------- CONTACT FUNCTIONS ----------------

def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")

    while True:
        name = input("Enter contact name: ").strip()
        if name:
            if name in contacts:
                print("Contact already exists!")
                choice = input("Update contact? (y/n): ").lower()
                if choice == 'y':
                    update_contact(contacts, name)
                return
            break
        print("Name cannot be empty!")

    while True:
        phone = input("Enter phone number: ")
        valid, cleaned_phone = validate_phone(phone)
        if valid:
            break
        print("Invalid phone number!")

    while True:
        email = input("Enter email (optional): ").strip()
        if not email or validate_email(email):
            break
        print("Invalid email format!")

    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip() or "Other"

    contacts[name] = {
        "phone": cleaned_phone,
        "email": email if email else None,
        "address": address if address else None,
        "group": group,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    print(f"✅ Contact '{name}' added successfully!")

def update_contact(contacts, name):
    print(f"\n--- UPDATE CONTACT ({name}) ---")

    contact = contacts[name]

    phone = input(f"New phone ({contact['phone']}): ").strip()
    if phone:
        valid, cleaned_phone = validate_phone(phone)
        if valid:
            contact["phone"] = cleaned_phone

    email = input(f"New email ({contact['email']}): ").strip()
    if email and validate_email(email):
        contact["email"] = email

    address = input(f"New address ({contact['address']}): ").strip()
    if address:
        contact["address"] = address

    group = input(f"New group ({contact['group']}): ").strip()
    if group:
        contact["group"] = group

    contact["updated_at"] = datetime.now().isoformat()
    print("✅ Contact updated successfully!")

def search_contacts(contacts, search_term):
    results = {}
    for name, info in contacts.items():
        if search_term.lower() in name.lower():
            results[name] = info
    return results

def display_search_results(results):
    if not results:
        print("No contacts found.")
        return

    print(f"\nFound {len(results)} contact(s):")
    print("-" * 40)

    for i, (name, info) in enumerate(results.items(), 1):
        print(f"{i}. {name}")
        print(f"   📞 Phone: {info['phone']}")
        if info['email']:
            print(f"   📧 Email: {info['email']}")
        if info['address']:
            print(f"   📍 Address: {info['address']}")
        print(f"   👥 Group: {info['group']}")
        print()

# ---------------- MAIN MENU ----------------

def main():
    contacts = {}

    while True:
        print("\n--- CONTACT MANAGEMENT SYSTEM ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            term = input("Enter name to search: ")
            results = search_contacts(contacts, term)
            display_search_results(results)

        elif choice == "3":
            print("👋 Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice!")

# Run program
main()
