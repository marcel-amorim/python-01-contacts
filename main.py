contacts = []

from contact import list_contacts, list_favorites, new_contact, edit_contact, delete_contact, toggle_favorite

while True:
  print("Manage you contacts:")
  print("1. List contacts")
  print("2. Add new contact")
  print("3. Edit contact")
  print("4. Delete contact")
  print("5. Toggle favorite")
  print("6. List favorites")
  print("7. Exit")

  option = input("Choose on option:")
  print("\n\n")

  if option == "1":
    if not contacts:
      print("Your contact list is empty\n\n")
    else: 
      print("Contact List:")
      list_contacts(contacts)
  elif option == "2":
    name = input("Name:")
    phone = input("Phone:")
    email = input("Email:")
    new_contact(contacts, name, phone, email)
  elif option == "3":
    print("Choose one contact to edit:") 
    list_contacts(contacts)
    index = input("Which contact would you like to edit?")
    name = input("Name:")
    phone = input("Phone:")
    email = input("Email:")
    edit_contact(contacts, index, name, phone, email)
  elif option == "4":
    print("Choose one contact to delete:") 
    list_contacts(contacts)
    index = input("Which contact would you like to delete?")
    delete_contact(contacts, index)
  elif option == "5":
    print("Choose one contact to toggle as favorite:") 
    list_contacts(contacts)
    index = input("Which contact would you like to change the favorite?")
    toggle_favorite(contacts, index)
  elif option == "6":
    list_favorites(contacts)
  else:
    break



