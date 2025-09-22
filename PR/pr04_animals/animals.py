"""Put the animals into a tuple."""


def animal_tuple(animals: str) -> tuple:
    """
    Convert the string of animals into a tuple, leaving out the first and last animal. If the input string is empty or there are only two animals in the string, return an empty tuple. The animals are separated by spaces and are one worded.

    :param animals: input string
    :return: tuple of animals
    """
    return tuple(animals.split()[1:-1])


def animal_picking(animals: list, number: int) -> str:
    """
    Return the animal in the list by the given number. If the number is bigger than the size of the list, then return an empty string.

    :param animals: the input list of animals
    :param number: the input number
    :return: string of animal
    """
    return animals[number] if len(animals) > abs(number) else ""


if __name__ == "__main__":
    print(animal_tuple("cow cat dog mouse"))  # ("cat", "dog")
    print(animal_tuple("cow cat dog mouse hamster"))  # ("cat", "dog", "mouse")
    print(animal_tuple(""))  # ()
    print(animal_tuple("giraffe cat"))  # ()
    print(animal_tuple("giraffe cat dog"))  # ("cat",)
    print(animal_picking(["cow", "cat", "dog"], 2))  # "dog"
    print(animal_picking(["cow", "cat"], 2))  # ""
    print(animal_picking(["giraffe", "mouse", "chinchilla"], -1))  # "chinchilla"
    print(animal_picking(["cow", "cat", "dog"], 0))  # "cow"
