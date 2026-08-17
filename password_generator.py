import random

print("Password Generator")

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

lowercase = "abcdefghijklmnopqrstuvwxyz"
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*"

while True:

    try:
        length = int(input("Enter password length (minimum 8): "))
    except ValueError:
        print("Please enter a number.")
        continue

    if length < 8:
        print("Password must be at least 8 characters long.")
        continue

    password = ""

    password += random.choice(lowercase)
    password += random.choice(uppercase)
    password += random.choice(numbers)
    password += random.choice(symbols)

    for i in range(length - 4):
        password += random.choice(characters)

    password = list(password)
    random.shuffle(password)
    password = "".join(password)

    if length < 10:
        strength = "Medium"
    elif length < 14:
        strength = "Strong"
    else:
        strength = "Very Strong"

    print("Your password is:", password)
    print("Password strength:", strength)

    again = input("Generate another password? (y/n): ").lower()

    if again != "y":
        break

print("Goodbye!")