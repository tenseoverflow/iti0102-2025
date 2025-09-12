"""Caesar cipher."""


def encode(message: str, shift: int) -> str:
    """
    Encode a message using a Caesar cipher.

    Presume the message is already lowercase.
    For each letter of the message, shift it forward in the alphabet by shift amount.
    If the character isn't a letter, keep it the same.

    For example, shift = 3 then a => d, b => e, z => c (see explanation below)

    Shift:    0 1 2 3
    Alphabet:       A B C D E F G H I J
    Result:   A B C D E F G H I J

    Examples:
    1. encode('i like turtles', 6) == 'o roqk zaxzrky'
    2. encode('example', 1) == 'fybnqmf'
    3. encode('the quick brown fox jumps over the lazy dog.', 7) == 'aol xbpjr iyvdu mve qbtwz vcly aol shgf kvn.'

    :param message: message to be encoded
    :param shift: shift for encoding
    :return: encoded message
    """
    bits: list[int] = [ord(letter.lower()) for letter in message]

    the_shift: list[int] = []
    for number in bits:
        if number not in range(97, 123):
            the_shift.append(number)
        elif number + shift > 122:
            excess = (number + shift) - 122

            the_shift.append(96 + excess)
        else:
            the_shift.append(number + shift)
            # the_shift.append((((number - 97) + shift) % 26) + 97) possible variant

    return "".join(chr(i) for i in the_shift)


if __name__ == "__main__":
    print(encode("i like turtles", 6))  # -> o roqk zaxzrky
    print(encode("o roqk zaxzrky", 20))  # -> i like turtles
    print(encode("example", 1))  # -> fybnqmf
    print(encode("don't change", 0))  # -> don't change
    print(
        encode("the quick brown fox jumps over the lazy dog.", 7)
    )  # -> aol xbpjr iyvdu mve qbtwz vcly aol shgf kvn.
    print(encode("abcdefghijklmnopqrstuvwxyz", 2))
