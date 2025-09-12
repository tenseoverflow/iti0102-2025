"""Bruh."""


def is_long_enough(password: str) -> bool:
    """Check if the password length is at least 8 characters."""
    return len(password) >= 8


def has_uppercase(password: str) -> bool:
    """Check if the password contains at least one uppercase letter."""
    return True in (i.isupper() for i in password)


def has_digit(password: str) -> bool:
    """Check if the password contains at least one digit."""
    return True in (i.isdigit() for i in password)


def contains_space(password: str) -> bool:
    """Check if the password contains any space characters."""
    return " " in password


def ends_with_exclamation(password: str) -> bool:
    """Check if the password ends with an exclamation mark (!) character."""
    return password[-1] == "!"


def is_simple_password_valid(password: str) -> bool:
    """Check if the password meets all simple validation rules."""
    return (
        is_long_enough(password)
        and has_uppercase(password)
        and has_digit(password)
        and ends_with_exclamation(password)
        and not contains_space(password)
    )


if __name__ == "__main__":
    print("Check password length (at least 8 characters):")
    print(is_long_enough("Short7!"))  # -> False
    print(is_long_enough("GoodPass9!"))  # -> True

    print("\nCheck if password has an uppercase letter:")
    print(has_uppercase("goodpass9!"))  # -> False
    print(has_uppercase("Goodpass9!"))  # -> True
    print(has_uppercase("goodPass9!"))  # -> True

    print("\nCheck if password has a digit:")
    print(has_digit("Goodpass!"))  # -> False
    print(has_digit("Goodpass9!"))  # -> True

    print("\nCheck if password ends with '!':")
    print(ends_with_exclamation("Goodpass9"))  # -> False
    print(ends_with_exclamation("Goodpass9!"))  # -> True

    print("\nCheck if password contains spaces:")
    print(contains_space("Good pass9!"))  # -> True
    print(contains_space("Goodpass9!"))  # -> False

    print("\nValidate complete password:")
    print(is_simple_password_valid("Goodpass9!"))  # -> True
    print(is_simple_password_valid("goodPass9!"))  # -> True
    print(is_simple_password_valid("Good pass9!"))  # -> False (contains space)
    print(is_simple_password_valid("Goodpass9"))  # -> False (no '!')
    print(is_simple_password_valid("goodpass9!"))  # -> False (no uppercase)
    print(is_simple_password_valid("Goodpass!"))  # -> False (no digit)
