import string
import secrets


uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
special_characters = string.punctuation


def generate_password(length, use_uppercase, use_lowercase, use_numbers, use_special):
    characters = ""
    password_characters = []

    if use_uppercase:
        characters += uppercase
        password_characters.append(secrets.choice(uppercase))

    if use_lowercase:
        characters += lowercase
        password_characters.append(secrets.choice(lowercase))

    if use_numbers:
        characters += numbers
        password_characters.append(secrets.choice(numbers))

    if use_special:
        characters += special_characters
        password_characters.append(secrets.choice(special_characters))

    if not characters or length < len(password_characters):
        return None

    remaining_length = length - len(password_characters)

    for _ in range(remaining_length):
        password_characters.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)


def get_yes_no(prompt):
    while True:
        choice = input(prompt).lower()

        if choice in ("y", "n"):
            return choice == "y"

        print("Invalid input! Please enter y or n.")


def main():
    print("\n========================================")
    print("          PASSWORD GENERATOR")
    print("========================================")

    try:
        length = int(input("\nEnter password length: "))

        if length <= 0:
            print("\nPassword length must be greater than 0.")
            return

    except ValueError:
        print("\nInvalid input! Password length must be a number.")
        return

    use_uppercase = get_yes_no(
        "Include uppercase letters? (y/n): "
    )

    use_lowercase = get_yes_no(
        "Include lowercase letters? (y/n): "
    )

    use_numbers = get_yes_no(
        "Include numbers? (y/n): "
    )

    use_special = get_yes_no(
        "Include special characters? (y/n): "
    )

    password = generate_password(
        length,
        use_uppercase,
        use_lowercase,
        use_numbers,
        use_special
    )

    if password is None:
        print("\nUnable to generate password.")
        print("Select at least one character type and")
        print("make sure the password length is sufficient.")
        return

    print("\nGenerated Password:", password)


if __name__ == "__main__":
    main()