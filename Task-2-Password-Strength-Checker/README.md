# 🔐 Password Strength Checker

A Python-based password strength checker that evaluates a password against multiple security criteria and classifies it as Weak, Medium, or Strong.

## 📌 Overview

This project checks the strength of a password based on five criteria:

- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character

The program calculates a score based on the number of criteria satisfied and provides detailed feedback for each requirement.

> **Note:** This is an educational password-strength checking tool. It does not store submitted passwords and should not be treated as a complete real-world password security solution.

## 🎯 Objective

The objective of this project is to understand basic password security concepts and implement a Python program that evaluates password strength based on common password requirements.

## ✨ Features

- 🔐 Password strength evaluation
- 📊 Score calculation out of 5
- 🟢 Weak, Medium, and Strong classification
- 📏 Minimum length checking
- 🔠 Uppercase and lowercase detection
- 🔢 Number detection
- 🔣 Special character detection
- 📋 Detailed criteria feedback
- ⚠️ Empty password validation
- 💻 Interactive command-line interface

## 🛠️ Technologies Used

- **Python 3**
- **VS Code**

## ⚙️ Password Strength Criteria

The program evaluates the password using five criteria:

| Criterion | Requirement |
|---|---|
| Length | Minimum 8 characters |
| Uppercase | At least one uppercase letter |
| Lowercase | At least one lowercase letter |
| Number | At least one numeric character |
| Special Character | At least one defined special character |

### Special Characters

The program recognizes characters such as:

```text
! @ # $ % ^ & * ( ) - _ + = [ ] { } ; : ' " , . < > / ? \
```

Spaces are not counted as special characters.

## Strength Classification

The password receives one point for every satisfied criterion.

| Score | Strength |
| ----: | -------- |
|   0–2 | Weak     |
|   3–4 | Medium   |
|     5 | Strong   |

## Testing

The program was tested with:

- Weak passwords
- Medium-strength passwords
- Strong passwords
- Empty input
- Passwords with numbers only
- Passwords with special characters
- Passwords containing spaces
- Exactly 8-character passwords
- Different combinations of uppercase and lowercase letters

## Project Structure

```text
Task-2-Password-Strength-Checker/
│
├── password_strength_checker.py
├── README.md
└── screenshots/
    ├── weak.png
    ├── medium.png
    ├── strong.png
    └── empty password.png
```
## Learning Outcomes

Through this project, I gained practical understanding of:

- Basic password security concepts
- Password strength evaluation
- Python functions
- Conditional statements
- Loops and dictionary handling
- String methods
- Input validation
- Score-based classification

## Author

Brundha R
Cyber Security Internship Project

SAM AI Technologes