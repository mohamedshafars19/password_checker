
import string
import getpass
from pathlib import Path

def check_password(password):

    # Check character types
    uppercase = any(c in string.ascii_uppercase for c in password)
    lowercase = any(c in string.ascii_lowercase for c in password)
    digits = any(c in string.digits for c in password)
    special = any(c in string.punctuation for c in password)

    characters = [uppercase, lowercase, special, digits]

    # Calculate password length score
    score = 0
    length = len(password)

    if length > 8:
        score += 1
    if length > 12:
        score += 1
    if length > 17:
        score += 1
    if length > 20:
        score += 1

    print(f"\nPassword length: {length}")
    print(f"Length score: {score}")

    # Check common passwords
    try:
        common_file = Path(__file__).parent / "common.txt"
        with open(common_file, "r") as file:
            common_passwords = file.read().splitlines()
    except FileNotFoundError:
        common_passwords = [
            "password", "12345678", "qwerty123",
            "admin123", "password123"
        ]

    if password.lower() in [p.lower() for p in common_passwords]:
        print("\nPassword found in common password list!")
        print("Final Score: 0/7")
        print("Strength: Weak")
        print("Suggestion: Choose a unique password.")
        return

    # Calculate character diversity
    diversity = sum(characters)

    if diversity > 1:
        score += 1
    if diversity > 2:
        score += 1
    if diversity > 3:
        score += 1

    print(f"Different character types: {diversity}")
    print(f"Final Score: {score}/7")

    # Final evaluation
    if score < 4:
        strength = "Weak"
    elif score == 4:
        strength = "Okay"
    elif score < 6:
        strength = "Pretty Good"
    else:
        strength = "Strong"

    print(f"\nPassword Strength: {strength}")

    # Improvement feedback
    print("\nSuggestions:")


    if length <= 8:
        print("- Increase password length to more than 8 characters.")
    elif length <= 12:
        print("- Try using at least 13 characters.")

    if not uppercase:
        print("- Add uppercase letters.")
    if not lowercase:
        print("- Add lowercase letters.")
    if not digits:
        print("- Include numbers.")
    if not special:
        print("- Include special characters.")

    if score == 7:
        print("Excellent! All strength checks passed.")
    elif score >= 5:
        print("- Increase password length further to improve your score.")
    elif score == 4:
        print("- Try using a longer and more unique password.")



def main():
    print("=" * 45)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    password = getpass.getpass("\nEnter your password: ")

    check_password(password)

    print("\nThank you for using Password Strength Checker!")


if __name__ == "__main__":
    main()
