def caesar_cipher(text, shift):
    """
    Encrypt or decrypt a message using the Caesar Cipher.
    """

    result = ""

    for char in text:
        if char.isalpha():
            # Preserve uppercase and lowercase letters
            start = ord('A') if char.isupper() else ord('a')

            # Apply the shift and wrap around the alphabet
            shifted_char = chr(
                (ord(char) - start + shift) % 26 + start
            )

            result += shifted_char

        else:
            # Keep spaces, numbers and special characters unchanged
            result += char

    return result


def main():
    """Run the Caesar Cipher interactive menu."""

    while True:
        print("\n========================================")
        print("          CAESAR CIPHER TOOL")
        print("========================================")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            message = input("Enter message to encrypt: ")

            try:
                shift = int(input("Enter shift value: "))
                encrypted = caesar_cipher(message, shift)

                print("\nEncrypted message:", encrypted)

            except ValueError:
                print("\nInvalid input! Shift value must be a number.")

        elif choice == "2":
            message = input("Enter message to decrypt: ")

            try:
                shift = int(input("Enter shift value: "))
                decrypted = caesar_cipher(message, -shift)

                print("\nDecrypted message:", decrypted)

            except ValueError:
                print("\nInvalid input! Shift value must be a number.")

        elif choice == "3":
            print("\nThank you for using Caesar Cipher Tool!")
            break

        else:
            print("\nInvalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()