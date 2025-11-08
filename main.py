import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []


def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)

def show_menu():
    print("\n--- CONTACT LIST ---")
    print("1. Kontakt qo'shish")
    print("2. Kontaktlarni ko'rish")
    print("3. Kontaktni o'chirish")
    print("4. Chiqish")

def add_contact(contacts):
    name = input("Ism / Familiya: ")
    phone = input("Telefon raqam: ")
    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print("✅ Kontakt qo'shildi!")

def view_contacts(contacts):
    if not contacts:
        print("❗ Kontaktlar yo'q")
        return
    print("\n--- Kontaktlar ---")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} — {c['phone']}")

def delete_contact(contacts):
    view_contacts(contacts)
    try:
        num = int(input("O'chirmoqchi bo'lgan kontakt raqami: "))
        contacts.pop(num - 1)
        save_contacts(contacts)
        print("🗑️ Kontakt o'chirildi!")
    except:
        print("❌ Noto'g'ri raqam!")

def main():
    contacts = load_contacts()

    while True:
        show_menu()
        choice = input("Tanlang: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            print("Dastur yakunlandi.")
            break
        else:
            print("❌ Noto'g'ri tanlov!")

if __name__ == "__main__":
    main()
