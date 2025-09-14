# simple_password_generator.py
import secrets
import string

def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    alphabet = string.ascii_lowercase
    if use_upper:
        alphabet += string.ascii_uppercase
    if use_digits:
        alphabet += string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+[]{};:,.<>?/"

    if length < 4:
        raise ValueError("Length should be at least 4")

    # ensure at least one of each requested character type
    password_chars = []
    password_chars.append(secrets.choice(string.ascii_lowercase))
    if use_upper:
        password_chars.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        password_chars.append(secrets.choice(string.digits))
    if use_symbols:
        password_chars.append(secrets.choice("!@#$%^&*()-_=+[]{};:,.<>?/"))

    # fill remaining with secure choices
    while len(password_chars) < length:
        password_chars.append(secrets.choice(alphabet))

    # shuffle securely
    secrets.SystemRandom().shuffle(password_chars)
    return ''.join(password_chars)

if __name__ == "__main__":
    pwd = generate_password(length=16, use_symbols=True)
    print("Generated password:", pwd)