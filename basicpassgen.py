import string
import secrets

def password_strength(password):
    length = len(password)
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    score = sum([has_lower, has_upper, has_digit, has_symbol])

    # You can refine this logic as needed
    if length >= 12 and score == 4:
        return "Strong"
    elif length >= 8 and score >= 3:
        return "Medium"
    else:
        return "Weak"

def generate_password(length=12, use_uppercase=True, use_numbers=True, use_symbols=True):
    chars = string.ascii_lowercase
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_numbers:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation

    if not chars:
        raise ValueError("No character sets selected!")

    password = ''.join(secrets.choice(chars) for _ in range(length))
    return password

if __name__ == "__main__":
    print("=== Secure Password Generator ===")
    length = int(input("Enter password length (default 12): ") or 12)
    use_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    password = generate_password(length, use_uppercase, use_numbers, use_symbols)
    print("Generated password:", password)
    print("Password strength:", password_strength(password))
# This code provides a basic password generator and strength evaluator.
# It allows customization of character sets and evaluates the strength of the generated password.