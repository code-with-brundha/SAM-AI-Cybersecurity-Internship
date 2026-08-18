# Task 1: Caesar Cipher Tool

A simple Python-based Caesar Cipher tool that can encrypt and decrypt text messages using a user-defined shift value.

##  Overview

The Caesar Cipher is a classical substitution cipher where each letter in a message is shifted by a fixed number of positions in the alphabet.

This project implements both encryption and decryption through an interactive command-line interface.

> **Note:** Caesar Cipher is a classical cryptographic technique used for learning purposes and is not considered secure for protecting sensitive information in modern applications.

##  Objective

The objective of this project is to understand the basic concepts of encryption and decryption by implementing a Caesar Cipher in Python.

The program allows users to:

- Encrypt a message using a shift value
- Decrypt an encrypted message
- Preserve uppercase and lowercase letters
- Preserve spaces, numbers, and special characters
- Handle invalid user input

##  Features

-  Message encryption
-  Message decryption
-  Custom numeric shift value
-  Alphabet wrap-around
-  Preserves letter case
-  Preserves numbers and special characters
-  Input validation
-  Interactive command-line interface

##  Technologies Used

- **Python 3**
- **VS Code**

##  How It Works

### Encryption

Each alphabetic character is shifted forward according to the specified shift value.

For example, with a shift value of `3`:

```text
A → D
B → E
C → F
...
X → A
Y → B
Z → C
```

## Testing

The program was tested with:

- Normal text encryption and decryption
- Shift value of 0
- Large shift values
- Negative shift values
- Uppercase and lowercase letters
- Numbers and special characters
- Invalid shift input
- Invalid menu choices

## Screenshots

Encryption

Decryption

Input Validation

## Project Structure

```text
Task-1-Caesar-Cipher/
│
├── caesar_cipher.py
├── README.md
│
└── screenshots/
    ├── Encryption.png
    ├── Encryption_2.png
    ├── Decryption.png
    ├── Input-validation.png
    └── Exit.png
``` 

## Learning Outcomes

Through this project, I gained practical understanding of:

- Basic cryptographic concepts
- Encryption and decryption
- Character manipulation in Python
- Functions and loops
- Input validation
- Alphabet wrap-around logic
- Command-line application development

## Author

### Brundha R
Cyber Security Internship Project

SAM AI Technologies
