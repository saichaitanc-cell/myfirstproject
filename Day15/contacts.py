import os
def save_contacts(contacts):
    with open("contacts.txt","w")as file:
        for name,phone in contacts.items():
            file.write(f"{name}:{phone}\n")
            
def load_contacts():
    contacts = {}
    if not os.path.exists("contacts.txt"):
        return contacts        # first run: no file, empty book
    with open("contacts.txt","r")as file:
        for line in file:
            name,phone = line.strip().split(':')
            contacts[name]=phone
    return contacts

def add_contact(contacts):
    # 1. Ask for a name until it's not empty
    while True:
        name = input("Name: ").strip().title()
        if name != "":
            break
        print("Please enter a name.")

    # 2. Already exists? Ask before replacing
    if name in contacts:
        answer = input(f"{name} already exists. Update number? (y/n): ")
        if answer.lower() != "y":
            print("Not changed")
            return
    
    # 3. Ask for a phone until it's all digits
    while True:
        phone = input("Phone: ").strip()
        if phone.isdigit():
            break
        print("Phone must be numbers only. Try again.")

    # 4. Save
    contacts[name] = phone
    print(f"{name} saved")
    save_contacts(contacts)

def list_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts yet")
    else:
        number = 1
        for name,phone in sorted(contacts.items()):
            print(f"{number}. {name}:{phone}")
            number +=1
contacts = load_contacts() 

def search_contact(contacts):
    name = input("Enter the name: ").strip().title()
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"{name} not found")

def delete_contact(contacts):
    name = input("Enter the name: ").strip().title()
    if name in contacts:
        del contacts[name]
        save_contacts(contacts) 
        print(f"{name} deleted")
    else:
        print(f"{name} not found")


contacts = load_contacts()
while True:
    choice = input("\na-Add  s-Search  d-Delete  l-List  q-Quit\n Choose: ")
    if choice == "q":
        print("Goodbye!")
        break
    if choice == "a":
        add_contact(contacts)
    elif choice == "s":
        search_contact(contacts)
    elif choice == "l":
        list_contacts(contacts)
    elif choice == "d":
        delete_contact(contacts)
    else:
        print("Invalid Choice")
    





