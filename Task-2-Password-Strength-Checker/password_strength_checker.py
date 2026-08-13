def check_password_strength(password):

    special_characters = "!@#$%^&*()-_+=[]{};:'\",.<>/?\\"

    criteria = {
        "Minimum 8 characters": len(password) >= 8,
        "Uppercase letter": any(char.isupper() for char in password),
        "Lowercase letter": any(char.islower() for char in password),
        "Number": any(char.isdigit() for char in password),
        "Special character": any(
            char in special_characters for char in password
        )
    }

    score = sum(criteria.values())

    return score, criteria


def get_strength(score):
    """Classify the password based on its score."""

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def main():

    print("\n========================================")
    print("      PASSWORD STRENGTH CHECKER")
    print("========================================")

    password = input("\nEnter a password to check: ")

    if not password:
        print("\nPassword cannot be empty.")
        return

    score, criteria = check_password_strength(password)
    strength = get_strength(score)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 5")

    print("\nPassword Criteria:")

    for requirement, passed in criteria.items():
        status = "PASS" if passed else "FAIL"
        print(f"{requirement}: {status}")


if __name__ == "__main__":
    main()