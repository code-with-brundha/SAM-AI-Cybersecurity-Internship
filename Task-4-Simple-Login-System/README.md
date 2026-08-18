# Task 4: Simple Login System

A Python-based command-line authentication system that allows users to register and log in using username and password credentials.

## 📌 Overview

This project demonstrates the basic concepts of user authentication and password security.

During registration, the user's password is converted into a SHA-256 hash before being stored. During login, the entered password is hashed again and compared with the stored hash.

The system also includes basic input validation and duplicate username handling.

> **Note:** This is an educational project. User accounts are stored only in memory and are cleared when the program is closed.

## 🎯 Objective

The objective of this project is to understand:

- User registration
- Login authentication
- Password hashing
- Credential verification
- Input validation

## ✨ Features

- User registration
- SHA-256 password hashing
- Login authentication
- Duplicate username detection
- Invalid credential handling
- Input validation
- Menu-based interface
- Exit option

## 🛠️ Technologies Used

- Python 3
- `hashlib`
- VS Code

## 🔐 Password Security

The project uses Python's `hashlib` module to generate a SHA-256 hash of the password.

The password is not stored directly. During login, the entered password is hashed and compared with the stored hash.

> **Security note:** SHA-256 is used here for educational purposes. Production authentication systems should use a password-specific hashing algorithm such as Argon2, bcrypt, or scrypt.

## ⚙️ How It Works

```text
User
 │
 ├── Register
 │      ↓
 │   Enter credentials
 │      ↓
 │   Hash password
 │      ↓
 │   Store username + hash
 │
 └── Login
        ↓
     Enter credentials
        ↓
     Hash entered password
        ↓
     Compare with stored hash
        ↓
     Authentication result
```

## 🧪 Testing

The application was tested for:

- Successful registration
- Duplicate username
- Successful login
- Incorrect password
- Unknown username
- Invalid menu choice
- Exit functionality

## 📸 Screenshots

Screenshots demonstrating the application's functionality are included in the `screenshots` folder.

## 📁 Project Structure

```text
Task-4-Simple-Login-System/
│
├── login_system.py
├── README.md
└── screenshots/
    ├── Registration.png
    ├── Successful-Login.png
    ├── Invalid-Login.png
    └── Input-validation.png
```

## ⚠️ Limitation

Registered users are stored in an in-memory Python dictionary. Therefore, user accounts are cleared when the program is closed.

A production-ready implementation would require persistent storage and a password-specific hashing algorithm.

## 📚 Learning Outcomes

Through this project, I gained practical understanding of:

- Authentication fundamentals
- Password hashing
- Credential verification
- Python hashlib
- Input validation
- Functions and conditional logic
- Basic security practices

## 👩‍💻 Author

Brundha R

Cyber Security Internship Project

SAM AI Technologies
