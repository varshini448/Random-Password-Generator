
import secrets
import math


class PasswordGenerator:

    def __init__(
        self,
        length,
        uppercase,
        lowercase,
        numbers,
        symbols
    ):
        self.length = length
        self.uppercase = uppercase
        self.lowercase = lowercase
        self.numbers = numbers
        self.symbols = symbols

    def generate_password(self):

        characters = ""

        if self.uppercase:
            characters += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        if self.lowercase:
            characters += "abcdefghijklmnopqrstuvwxyz"

        if self.numbers:
            characters += "0123456789"

        if self.symbols:
            characters += "!@#$%^&*"

        password = ""

        for i in range(self.length):
            password += secrets.choice(characters)

        return password

    def calculate_entropy(self):

        character_pool_size = 0

        if self.uppercase:
            character_pool_size += 26

        if self.lowercase:
            character_pool_size += 26

        if self.numbers:
            character_pool_size += 10

        if self.symbols:
            character_pool_size += 8

        entropy = self.length * math.log2(character_pool_size)

        return entropy

    def analyze_strength(self):

        entropy = self.calculate_entropy()

        if entropy < 40:
            strength = "Weak"

        elif entropy < 60:
            strength = "Moderate"

        elif entropy < 80:
            strength = "Strong"

        else:
            strength = "Very Strong"

        return entropy, strength

    # Generate multiple passwords
    def generate_multiple_passwords(self, count):

        passwords = []

        for i in range(count):
            password = self.generate_password()
            passwords.append(password)

        return passwords


# Main program
print("===== Random Password Generator =====")

try:
    length = int(input("Enter password length: "))

    uppercase = input("Include uppercase? (yes/no): ").lower() == "yes"
    lowercase = input("Include lowercase? (yes/no): ").lower() == "yes"
    numbers = input("Include numbers? (yes/no): ").lower() == "yes"
    symbols = input("Include symbols? (yes/no): ").lower() == "yes"

    if length <= 0:
        print("Error: Password length must be positive.")

    elif not (uppercase or lowercase or numbers or symbols):
        print("Error: Select at least one character category.")

    else:

        count = int(input("How many passwords do you want to generate? "))

        if count <= 0:
            print("Error: Password count must be positive.")

        else:

            generator = PasswordGenerator(
                length,
                uppercase,
                lowercase,
                numbers,
                symbols
            )

            passwords = generator.generate_multiple_passwords(count)

            entropy, strength = generator.analyze_strength()

            print("\n===== Generated Passwords =====")

            for i, password in enumerate(passwords, start=1):
                print(f"Password {i}: {password}")

            print("\n===== Password Analysis =====")
            print("Estimated Entropy per password:", round(entropy, 2), "bits")
            print("Password Strength:", strength)

except ValueError:
    print("Error: Please enter valid whole numbers.")
