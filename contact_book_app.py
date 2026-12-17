# Initialize an empty dictionary to store all contacts (Name as Key, Inner Dict as Value)
contacts = {}

print("----- WELCOME TO THE CONTACT BOOK APP -----")

# Main infinite application control loop
while True:
    print("\n====================")
    print("  CONTACT BOOK APP  ")
    print("====================")
    print("1 - Create Contact")
    print("2 - View All Contacts")
    print("3 - Update Contact")
    print("4 - Delete Contact")
    print("5 - Search Contact")
    print("6 - Count Contacts")
    print("7 - Exit")
    
    choice = input("Enter your choice (1-7): ")
    
    # 1. CREATE OPERATION
    if choice == '1':
        name = input("Enter your name: ")
        if name in contacts:
            print(f"Contact '{name}' already exists!")
        else:
            age = input("Enter age: ")
            email = input("Enter email: ")
            mobile = input("Enter mobile number: ")
            
            # Map structural inputs as an inner dictionary to the name key
            contacts[name] = {
                "age": age,
                "email": email,
                "mobile": mobile
            }
            print(f"Contact '{name}' has been created successfully!")

    # 2. READ ALL OPERATION
    elif choice == '2':
        if not contacts:
            print("No contacts found in your book.")
        else:
            print("\n--- All Contacts List ---")
            for name, details in contacts.items():
                print(f"Name: {name} | Age: {details['age']} | Email: {details['email']} | Mobile: {details['mobile']}")

    # 3. UPDATE OPERATION
    elif choice == '3':
        name = input("Enter name to update contact: ")
        if name in contacts:
            age = input("Enter updated age: ")
            email = input("Enter updated email: ")
            mobile = input("Enter updated mobile number: ")
            
            # Re-assign structural properties onto target name
            contacts[name] = {
                "age": age,
                "email": email,
                "mobile": mobile
            }
            print(f"Contact '{name}' updated successfully!")
        else:
            print("Contact not found!")

    # 4. DELETE OPERATION
    elif choice == '4':
        name = input("Enter contact name to delete: ")
        if name in contacts:
            del contacts[name]
            print(f"Contact '{name}' has been deleted successfully!")
        else:
            print("Contact not found!")

    # 5. SEARCH OPERATION (Case Insensitive Match Pattern)
    elif choice == '5':
        search_name = input("Enter contact name to search: ")
        found = False
        
        # Iterate items checking against a lower-cased sub-string string window
        for name, details in contacts.items():
            if search_name.lower() in name.lower():
                print(f"\nFound Details for '{name}':")
                print(f"Age: {details['age']}")
                print(f"Email: {details['email']}")
                print(f"Mobile: {details['mobile']}")
                found = True
        
        if not found:
            print("No contact found with that name.")

    # 6. COUNT OPERATION
    elif choice == '6':
        # Retrieve structural dictionary size elements via standard len() checking
        total_count = len(contacts)
        print(f"Total contacts in your book: {total_count}")

    # 7. EXIT APP OPERATION
    elif choice == '7':
        print("Good bye! Closing the program....")
        break

    # Error Fallback gate for processing out-of-bounds user entries
    else:
        print("Invalid Input! Please select a valid number between 1 and 7.")
