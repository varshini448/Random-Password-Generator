
import math
import pytest

from password_logic import PasswordGenerator


def test_password_has_correct_length():
    generator = PasswordGenerator(16, True, True, True, True)

    password = generator.generate_password()

    assert len(password) == 16


def test_password_contains_all_selected_categories():
    generator = PasswordGenerator(20, True, True, True, True)

    password = generator.generate_password()

    assert any(c.isupper() for c in password)
    assert any(c.islower() for c in password)
    assert any(c.isdigit() for c in password)
    assert any(c in "!@#$%^&*" for c in password)


def test_password_excludes_ambiguous_characters():
    generator = PasswordGenerator(20, True, True, True, True, True)

    password = generator.generate_password()

    ambiguous = "0O1lI"

    assert not any(c in ambiguous for c in password)


def test_no_category_selected():
    generator = PasswordGenerator(16, False, False, False, False)

    with pytest.raises(ValueError):
        generator.generate_password()


def test_password_length_too_small():
    generator = PasswordGenerator(2, True, True, True, True)

    with pytest.raises(ValueError):
        generator.generate_password()


def test_multiple_password_generation():
    generator = PasswordGenerator(16, True, True, True, True)

    passwords = generator.generate_multiple_passwords(5)

    assert len(passwords) == 5

    for password in passwords:
        assert len(password) == 16


def test_invalid_password_count():
    generator = PasswordGenerator(16, True, True, True, True)

    with pytest.raises(ValueError):
        generator.generate_multiple_passwords(0)


def test_password_count_must_be_integer():
    generator = PasswordGenerator(16, True, True, True, True)

    with pytest.raises(ValueError):
        generator.generate_multiple_passwords(2.5)


def test_entropy_is_positive():
    generator = PasswordGenerator(16, True, True, True, True)

    entropy = generator.calculate_entropy()

    assert entropy > 0


def test_entropy_calculation():
    generator = PasswordGenerator(16, True, True, True, True)

    expected = 16 * math.log2(70)

    assert generator.calculate_entropy() == pytest.approx(expected)


@pytest.mark.parametrize(
    "entropy, expected_strength",
    [
        (39.9, "Weak"),
        (40, "Moderate"),
        (60, "Strong"),
        (80, "Very Strong")
    ]
)
def test_strength_thresholds(entropy, expected_strength):

    generator = PasswordGenerator(16, True, True, True, True)

    # Replace entropy calculation temporarily for boundary testing
    generator.calculate_entropy = lambda: entropy

    _, strength = generator.analyze_strength()

    assert strength == expected_strength


@pytest.mark.parametrize("length", [0, -1, 2.5, True])
def test_invalid_password_length(length):

    with pytest.raises(ValueError):
        PasswordGenerator(length, True, True, True, True)


def test_invalid_character_option():

    with pytest.raises(ValueError):
        PasswordGenerator(16, "yes", True, True, True)


def test_all_ambiguous_categories_are_filtered():

    generator = PasswordGenerator(16, True, True, True, True, True)

    categories = generator.get_character_categories()

    for category in categories.values():
        assert not any(c in "0O1lI" for c in category)


def test_generated_passwords_have_valid_length():

    generator = PasswordGenerator(20, True, True, True, True)

    passwords = generator.generate_multiple_passwords(5)

    assert all(len(password) == 20 for password in passwords)
