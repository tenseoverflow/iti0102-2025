"""Pets."""


class Pet:
    """Pet class."""

    def __init__(self, name: str, age: int):
        """
        Initialize pet object.

        :param name: Pet name.
        :param age: Pet age.
        """
        self.name = name
        self.age = age

    def __eq__(self, other):
        """
        Check if two pet objects are equal.

        Objects are equal if they both are instances of Pet and have the same name (case-sensitive) and same age.

        :param other: Other object to compare.
        :return: True if pets have the same name and age.
        """
        return self.name == other.name and self.age == other.age

    def __hash__(self) -> int:
        """Return pet object hash."""
        return hash(self.name) + hash(self.age)

    def __repr__(self) -> str:
        """
        Return a string representation of the Pet object.

        Format: [name], [age] years old
        """
        return f"{self.name}, {self.age} years old"

    def celebrate_birthday(self) -> str:
        """
        Increase pet's age by 1.

        Return string in format: Happy Birthday [name]! Now you're [age] years old!
        """
        self.age += 1
        return f"Happy Birthday {self.name}! Now you're {self.age} years old!"


def sort_pets_by_name(pets: list[Pet]) -> list[Pet]:
    """
    Sort the given list of pets by name alphabetically.

    :param pets: The list of pets.
    :return: The sorted list of pets.
    """
    return sorted(pets, key=lambda x: x.name)


if __name__ == "__main__":
    list_of_pets = [
        Pet("Muki", 3),
        Pet("Miisu", 7),
        Pet("Roki", 1),
        Pet("Lulu", 5),
        Pet("Max", 2),
        Pet("Bella", 4),
    ]

    print(
        list_of_pets
    )  # [Muki, 3 years old, Miisu, 7 years old, Roki, 1 years old, Lulu, 5 years old, Max, 2 years old, Bella, 4 years old]
    print()

    pet1 = Pet("Miisu", 7)
    pet2 = Pet("Miisu", 3)
    pet3 = Pet("miisu", 7)
    print(pet1 != pet2)  # True
    print(pet1 != pet3)  # True
    print()

    pet4 = Pet("Roki", 1)
    pet4_hash1 = hash(("Roki", 1))
    pet4_hash2 = hash(("Roki", 2))
    pet4_hash3 = hash(("roki", 1))
    print(hash(pet4) == pet4_hash1)  # True
    print(hash(pet4) == pet4_hash2)  # False
    print(hash(pet4) == pet4_hash3)  # False
    print()

    pet5 = Pet("Miisu", 7)
    print(pet5.celebrate_birthday())  # Happy Birthday Miisu! Now you're 8 years old!
    print()

    print(
        sort_pets_by_name(list_of_pets)
    )  # [Bella, 4 years old, Lulu, 5 years old, Max, 2 years old, Miisu, 7 years old, Muki, 3 years old, Roki, 1 years old]
