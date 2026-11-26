import os
'''count = 0
with open("notes.txt", "a") as file:
    while True:
        count += 1
        if count == 10:
            break
        file.write("Line3\n")
with open("notes.txt","r") as file:
    for line in file:
        print(line)'''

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

contacts = {"Ravi": "9876543210", "Priya": "9123456780"}
save_contacts(contacts)
contacts = load_contacts()
print(contacts)