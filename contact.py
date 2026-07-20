def list_contacts(contacts):
  for index, contact in enumerate(contacts, start=1):
    print(f"{index}. {contact["name"]} - {contact["phone"]} - {contact["email"]}{" ⭐️" if contact["favorite"] else ""}")
  print("\n\n")
  return

def _is_contact_valid(name, phone, email):
  if not name:
    print("Name is mandatory\n\n")
    return False

  if not phone:
    print("Phone is mandatory\n\n")
    return False

  if not email:
    print("Email is mandatory\n\n")
    return False

  return True

def _get_real_index(old_index):
  index = int(old_index)
  return index - 1

def new_contact(contacts, name, phone, email):
  if not _is_contact_valid(name, phone, email):
    return

  contacts.append({"name": name, "phone": phone, "email": email, "favorite": False})
  print(f"\nContact {name} added successfully\n\n")
  return

def edit_contact(contacts, index, name, phone, email):
  if not _is_contact_valid(name, phone, email):
    return

  contact = contacts[_get_real_index(index)]
  contacts[_get_real_index(index)] = {"name": name, "phone": phone, "email": email, "favorite": contact["favorite"] }

  print(f"\nContact {name} updated successfully\n\n")
  return

def toggle_favorite(contacts, index):
  contact = contacts[_get_real_index(index)]
  contact["favorite"] = not contact["favorite"]

  print(f"Contact {contact["name"]} is {" NOT" if not contact["favorite"] else ""} a favorite\n\n")
  return

def list_favorites(contacts):
  print("\nList of favorites:")
  list_contacts(filter(lambda contact: contact["favorite"], contacts))
  return

def delete_contact(contacts, index):
  contact = contacts.pop(_get_real_index(index))
  print(f"\nContact {contact["name"]} deleted successfully\n\n")
  return