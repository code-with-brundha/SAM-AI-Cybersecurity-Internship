import hashlib


users = {}


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users:
        print("\nUsername already exists!")
        return

    users[username] = hash_password(password)

    print("\nRegistration successful!")


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username not in users:
        print("\nInvalid username or password.")
        return

    if users[username] == hash_password(password):
        print(f"\nLogin successful! Welcome, {username}.")
    else:
        print("\nInvalid username or password.")


def main():
    while True:
        print("\n========================================")
        print("          SIMPLE LOGIN SYSTEM")
        print("========================================")
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            login()

        elif choice == "3":
            print("\nThank you for using the Login System!")
            break

        else:
            print("\nInvalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()