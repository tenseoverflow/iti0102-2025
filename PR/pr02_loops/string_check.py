"""Count lowercase letters."""


def count_lowercase_letters(text: str) -> int:
    """
    Count the number of lowercase letters in the given string.

    :param text: input string
    :return: number of lowercase letters
    """
    temp = 0
    for i in text:
        if i.islower():
            temp += 1

    return temp


def uppercase_vs_lowercase(text: str) -> bool:
    """
    Return True if the text has more uppercase than lowercase letters.

    :param text: the input string
    :return: boolean result
    """
    lower_case = 0
    upper_case = 0

    for i in text:
        if i.islower():
            lower_case += 1
        if i.isupper():
            upper_case += 1

    return True if upper_case > lower_case else False


def sum_of_one_to_x(x: int) -> int:
    """
    Calculate the sum of all numbers from 1 to x (inclusive).

    :param x: the upper limit (inclusive)
    :return: sum of numbers from 1 to x
    """

    return sum(range(x + 1))


if __name__ == "__main__":
    print(count_lowercase_letters("Hello World!"))  # 8
    print(count_lowercase_letters("ABC123"))  # 0
    print(count_lowercase_letters("aBcDeFgHiJkLm"))  # 7
    print(count_lowercase_letters("TÄHEline sõne"))  # 8
    print(count_lowercase_letters(""))  # 0

    print(uppercase_vs_lowercase("Hello World!"))  # False (5 suurt, 6 väikest)
    print(uppercase_vs_lowercase("HELLO world"))  # False (5 suurt, 5 väikest - võrdsed)
    print(uppercase_vs_lowercase("HELLO World"))  # True (6 suurt, 4 väikest)
    print(uppercase_vs_lowercase("ABC123def"))  # False (3 suurt, 3 väikest - võrdsed)
    print(uppercase_vs_lowercase("ABC123DEF"))  # True (6 suurt, 0 väikest)
    print(uppercase_vs_lowercase("123!@#"))  # False (0 suurt, 0 väikest)
    print(uppercase_vs_lowercase(""))  # False (tühi sõne)

    print(sum_of_one_to_x(5))  # 15 (1+2+3+4+5)
    print(sum_of_one_to_x(3))  # 6 (1+2+3)
    print(sum_of_one_to_x(1))  # 1
    print(sum_of_one_to_x(0))  # 0
