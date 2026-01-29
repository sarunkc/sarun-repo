def show_options():
    print("Select operation: ")
    print("v. View contact")
    print("a. Add contact")
    print("d. Delete contact")
    print("q. Quit")
def show_contacts(contacts):
    print("S.n\tName\tPhone")
    i=1
    for contact in contacts:
        (name,phone)=contact
        print(f"{i}\t{name}\t{phone}")
        i+=1
def add_contact(contacts):
    phone=input("Enter contact name: ")
    name=input("Enter contact number: ")
    contact=(name,phone)
    contacts.append(contact)
    return contacts
def delete_contact(contacts):
    show_contacts(contacts)
    index=int(input("Enter the ID of the contact to delete: "))
    del contacts[index-1]
    return contacts
def main(contacts=[("stish","123"),("Rita","321")]):
    while True:
        show_options()
        choice = input("Enter choice(v/a/d/q- quit): ")
        if choice == "v":
            print("\n------View_contact------")
            show_contacts(contacts)
        if choice=="a":
            print("\n------Add_contact------")
            contacts=add_contact(contacts)
            print("contact saved!")
        if choice=="d":
            delete_contact(contacts)
        if choice=="q":
            break
    print("------Goodbye!------")



main()