# Task 3: Password Generator

A Python-based password generator that creates random passwords according to the user's selected length and character types.

## 📌 Overview

This project provides an interactive command-line password generator. The user can specify the desired password length and choose whether to include:

* Uppercase letters
* Lowercase letters
* Numbers
* Special characters

The generator ensures that every selected character type is represented in the generated password.

> **Note:** This project is intended for educational purposes to demonstrate password generation and basic security concepts.

## 🎯 Objective

The objective of this project is to understand how secure random password generation can be implemented in Python using different character sets and user-defined requirements.

## ✨ Features

*  Random password generation
*  User-defined password length
*  Uppercase character selection
*  Lowercase character selection
*  Number selection
*  Special character selection
*  Guarantees at least one character from every selected type
*  Randomly shuffles generated characters
*  Password length validation
*  Invalid input handling
*  Interactive command-line interface

## 🛠️ Technologies Used

* **Python 3**
* **VS Code**
* Python `secrets` module
* Python `string` module

## ⚙️ How It Works

The program uses Python's `string` module to obtain different character sets:

```text
Uppercase letters → A-Z
Lowercase letters → a-z
Numbers           → 0-9
Special characters → punctuation characters
```

The Python `secrets` module is used to randomly select characters for the generated password.

### Character Type Selection

The user can choose which character types should be included.

For example:

```text
Uppercase → Yes
Lowercase → Yes
Numbers   → Yes
Special   → Yes
```

The program first selects at least one character from each selected category.

The remaining characters are then selected randomly from the combined character pool.

Finally, the generated characters are shuffled before the password is displayed.

##  Why `secrets`?

The project uses Python's built-in `secrets` module instead of the standard `random` module for password generation.

The `secrets` module is designed for generating random values for security-sensitive applications and is therefore more appropriate for a password-generation project.

##  Password Generation Example

```text
========================================
          PASSWORD GENERATOR
========================================

Enter password length: 12
Include uppercase letters? (y/n): y
Include lowercase letters? (y/n): y
Include numbers? (y/n): y
Include special characters? (y/n): y

Generated Password: G7@pL2#xQ9!m
```

The generated password will vary each time the program is executed.

##  Usage

### 1. Enter Password Length

The user specifies the desired password length.

Example:

```text
Enter password length: 12
```

### 2. Select Character Types

The program asks whether each character type should be included:

```text
Include uppercase letters? (y/n): y
Include lowercase letters? (y/n): y
Include numbers? (y/n): y
Include special characters? (y/n): y
```

Only `y` or `n` are accepted.

### 3. Generate Password

The program generates and displays the password based on the selected requirements.

## ⚠️ Input Validation

The program handles several invalid inputs.

### Invalid Password Length

```text
Enter password length: abc

Invalid input! Password length must be a number.
```

### Invalid Character-Type Selection

```text
Include uppercase letters? (y/n): maybe

Invalid input! Please enter y or n.
```

### Insufficient Length

If the requested password length is smaller than the number of selected character categories:

```text
Unable to generate password.
Select at least one character type and
make sure the password length is sufficient.
```

## 🧪 Testing

The program was tested with:

* All character types selected
* Specific character types selected
* Lowercase-only generation
* Numbers and special characters
* Different password lengths
* Invalid password length
* Invalid `y/n` input
* No character types selected
* Password length shorter than the number of selected character types

## 📸 Screenshots

### All Character Types

![All Character Types](screenshots/All Types.png)

### Selected Character Types

![Selected Character Types](screenshots/Selected Types.png)

### Invalid Length

![Invalid Length](screenshots/Invalid Length.png)

### Invalid Input

![Invalid Input](screenshots/Invalid Input.png)

## 📁 Project Structure

```text
Task-3-Password-Generator/
│
├── password_generator.py
├── README.md
└── screenshots/
    ├── All-types.png
    ├── Selected-types.png
    ├── Invalid-length.png
    └── Invalid-input.png
```

## 📚 Learning Outcomes

Through this project, I gained practical understanding of:

* Random password generation
* Python `secrets` module
* Character sets using the `string` module
* User input handling
* Input validation
* Functions and conditional statements
* Random character selection
* Character shuffling
* Basic password-generation concepts

## 👩‍💻 Author

**Brundha R**

Cyber Security Internship

SAM AI Technologies
