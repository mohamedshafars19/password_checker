# Password Strength Checker

A beginner-friendly Python project that evaluates password strength based on length, character diversity, and common password detection.

## Project Overview

The Password Strength Checker analyzes a user's password and assigns a security score out of 7. It checks password length, uppercase letters, lowercase letters, numbers, special characters, and whether the password appears in a common password list.

Based on the final score, it classifies the password as Weak, Okay, Pretty Good, or Strong and provides suggestions for improvement.

## Features

- **Password Length Analysis:** Evaluates password length and awards points.
- **Character Diversity:** Checks uppercase, lowercase, numbers, and special characters.
- **Common Password Detection:** Identifies passwords present in a common password list.
- **Strength Scoring:** Calculates a score out of 7.
- **Password Classification:** Categorizes passwords into four strength levels.
- **Improvement Suggestions:** Provides feedback to improve password security.
- **Secure Input:** Uses Python's `getpass` module to hide password input in the terminal.

## Technologies Used

- Python 3
- String Module
- Getpass Module

## Project Structure

```text
Password-Strength-Checker/
│
├── password_checker.py
├── common.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/mohamedshafars19/password_checker.git
```

### 2. Navigate to the Project Directory

```bash
cd password_checker
```

### 3. Run the Program

```bash
python password_checker.py
```

## Password Scoring System

| Criteria | Maximum Points |
|---|---:|
| Length greater than 8 | 1 |
| Length greater than 12 | 1 |
| Length greater than 17 | 1 |
| Length greater than 20 | 1 |
| Character diversity | 3 |
| **Total** | **7** |

### Password Strength Classification

| Score | Strength |
|---|---|
| Below 4 | Weak |
| 4 | Okay |
| 5 | Pretty Good |
| 6–7 | Strong |

### Character Diversity Scoring

- More than 1 character type: 1 point
- More than 2 character types: 1 point
- More than 3 character types: 1 point

## Sample Output

```text
=============================================
       PASSWORD STRENGTH CHECKER
=============================================

Enter your password:

Password length: 21
Length score: 4
Different character types: 4
Final Score: 7/7

Password Strength: Strong

Suggestions:
Excellent! All strength checks passed.

Thank you for using Password Strength Checker!
```

## Testing

The program was tested with different password combinations:

- Weak passwords
- Medium-strength passwords
- Strong passwords
- Commonly used passwords

All basic test cases produced the expected results.

## Learning Outcomes

- Understanding Python functions and conditional statements.
- Working with Python string operations.
- Using list comprehensions and the `any()` function.
- Understanding password validation techniques.
- Implementing a basic scoring algorithm.
- Handling files using Python.

## Future Improvements

- Integrate a larger common-password database.
- Add password entropy analysis.
- Detect repeated characters and predictable patterns.
- Develop a graphical user interface.
- Add breached-password detection.

## Disclaimer

This project is developed for educational purposes. It provides a basic password strength assessment and should not be considered a complete password security auditing solution.

## Author

**Mohamed Shafar S**

Cybersecurity Student | Python Developer

- GitHub: https://github.com/mohamedshafars19
- LinkedIn: https://linkedin.com/in/mohamed-shafar-s-0b8b9a386

---

**Project:** Password Strength Checker  
**Task ID:** task1  
**Language:** Python 3
