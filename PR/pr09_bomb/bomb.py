"""Learn recursion until your head explodes."""

import time


def bomb(fuse_length: int) -> str:
    """
    Visualize bomb with burning fuse.

    You do not have to change this function.

    :param fuse_length: int fuse length
    :return: the sound of an explosion or fizzle
    """
    # Base case: the fuse is burnt
    if fuse_length <= 0:
        return "Boom!"

    # Recursive step. First clear the screen, then construct bomb image.
    # Remember, that in Python it is possible to multiply a string with an integer.
    fuse_line = "-" * fuse_length + "*"
    print(f"( ){fuse_line}")

    # The function calls itself with a shorter fuse.
    return bomb(fuse_length - 1)


def fast_bomb(fuse_length: int) -> str:
    """
    Visualize bomb with burning fuse, that gets 2 units shorter after each recursive call.

    The bomb will explode if there is 1 unit of fuse left (or less).

    :param fuse_length: int fuse length
    :return: the sound of an explosion
    """
    if fuse_length <= 0:
        print("(*)")
        return "Boom!"

    if fuse_length == 1:
        print("(*)")
        return "BOOM!"

    # Add second base case here
    fuse_line = "-" * fuse_length + "*"
    print(f"( ){fuse_line}")

    return fast_bomb(fuse_length - 2)


def bomb_with_wet_fuse(fuse_length: int, burnt_length: int = 0) -> str:
    """
    Visualize bomb with burning fuse.

    The bomb explodes if there is no fuse left.
    If the fuse has burned more than 10 units, then it stops burning and returns "Sssss..."

    :param fuse_length: int fuse length left
    :param burnt_length: int burnt fuse length
    :return: the sound of an explosion or fizzle
    """
    if fuse_length <= 0:
        print("(*)")
        return "Boom!"

    if burnt_length >= 10:
        return "Sssss..."

    fuse_line = "-" * fuse_length + "*"
    print(f"( ){fuse_line}")

    return bomb_with_wet_fuse(fuse_length - 1, burnt_length + 1)


if __name__ == "__main__":
    print("This is the regular bomb")
    print(bomb(5))
    # Boom!

    print("\nThis is the fast bomb with especially large explosion")
    print(fast_bomb(5))
    # BOOM!

    print("\nThis is the fast bomb")
    print(fast_bomb(6))
    # Boom!

    print("\nThis is a bomb with a short wet fuse")
    print(bomb_with_wet_fuse(6))
    # Boom!

    print("\nThis is a bomb with a wet fuse that is short enough")
    print(bomb_with_wet_fuse(10))
    # Boom!

    print("\nThis is a bomb with a long wet fuse")
    print(bomb_with_wet_fuse(12))
    # Sssss...
