
import secrets
import math


class PasswordGenerator:

    def __init__(
        self,
        length,
        uppercase,
        lowercase,
        numbers,
        symbols,
        exclude_ambiguous=False
    ):
        # Validate password length
        if type(length) is not int or length <= 0:
            raise ValueError("Password length must be a positive integer.")

        # Validate configuration options
        options = [
            uppercase,
            lowercase,
            numbers,
            symbols,
            exclude_ambiguous
        ]

        if any(type(option) is not bool for option in options):
            raise ValueError("Character options must be True or False.")

        self.length = length
        self.uppercase = uppercase
        self.lowercase = lowercase
        self.numbers = numbers
        self.symbols = symbols
        self.exclude_ambiguous = exclude_ambiguous

    def get_character_categories(self):

        categories = {}

        if self.uppercase:
            categories["uppercase"] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        if self.lowercase:
            categories["lowercase"] = "abcdefghijklmnopqrstuvwxyz"

        if self.numbers:
            categories["numbers"] = "0123456789"

        if self.symbols:
            categories["symbols"] = "!@#$%^&*"

        if self.exclude_ambiguous:

            ambiguous = "0O1lI"

            for category in categories:
                categories[category] = "".join(
                    character
                    for character in categories[category]
                    if character not in ambiguous
                )

        return categories

    def validate_configuration(self):

        categories = self.get_character_categories()

        if not categories:
            raise ValueError("Select at least one character category.")

        if self.length < len(categories):
            raise ValueError(
                "Password length is too small for selected categories."
            )

        return categories

    def generate_password(self):

        categories = self.validate_configuration()

        characters = "".join(categories.values())

        # Guarantee one character from each selected category
        password_characters = [
            secrets.choice(category)
            for category in categories.values()
        ]

        # Fill the remaining positions
        remaining_length = self.length - len(password_characters)

        for _ in range(remaining_length):
            password_characters.append(
                secrets.choice(characters)
            )

        # Randomize the character positions
        secrets.SystemRandom().shuffle(password_characters)

        return "".join(password_characters)

    def calculate_entropy(self):

        categories = self.validate_configuration()

        character_pool_size = sum(
            len(category)
            for category in categories.values()
        )

        # This is a pool-based estimate, not exact entropy
        return self.length * math.log2(character_pool_size)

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

    def generate_multiple_passwords(self, count):

        if type(count) is not int or count <= 0:
            raise ValueError(
                "Password count must be a positive integer."
            )

        # Validate configuration even before generating the list
        self.validate_configuration()

        return [
            self.generate_password()
            for _ in range(count)
        ]
