"""Data."""

import re


def find_words(text: str) -> list:
    """Given string text, return all the words in that string.

    A word here is considered to be any combination letters that starts with
    a capital letter and contains of at least one more lowercase letter.
    Note that Estonian õ, ä, ö and ü should also be accepted here.
    Words must be found using regex.

    :param text: given string to find words from
    :return: list of words found in given string
    """
    return re.findall(r"[A-ZÖÄÜÕ][a-zöäüõ]+", text)


def find_words_with_vowels(text: str) -> list:
    """Given string text, return all the words in that string that start with a vowel.

    A word here is considered to be any combination letters that starts with
    a capital letter and contains of at least one more lowercase letter.
    Note that Estonian õ, ä, ö and ü should also be accepted here.
    Words must be found using regex.

    :param text: given string to find words from
    :return: list of words that start with a vowel found in given string
    """
    return re.findall(r"[AEIOUÕÄÖÜ][a-zöäüõ]+", text)


def replace_vowels_with_x(text: str) -> str:
    """Replace all vowels (a, e, i, o, u) in a string with the letter 'x'.

    Case-insensitive.
    Must be found using regex.
    For example:
    - "hello" becomes "hxllx"
    - "AEIOU" becomes "xxxxx"
    - "Programming" becomes "Prxgrxmmxng"

    :param text: The input string.
    :return: The string with vowels replaced by 'x'.
    """
    return re.sub(r"[aeiouõöäü|AEIOUÕÖÄÜ]", "x", text)


def dollar_amounts(text: str) -> list:
    """Given string text, return all dollar amounts found in that string that appear after the dollar sign.

    Return only the numeric part of the dollar amounts, without the dollar sign.
    Amounts must be found using regex.

    :param text: given string to find dollar amounts from
    :return: list of dollar amounts found in given string
    """
    return re.findall(r"\$(\d+)", text)


def words_before_comma(text: str) -> list:
    """Given string text that contains words.

    Return all words that are immediately followed by a comma. If after the
    word is whitespace and comma, it does not count.
    Must be found using regex.

    :param text: given string to find words from
    :return: list of words that are immediately followed by a comma
    """
    return re.findall(r"(\w+),", text)


def split_string_into_words(text: str) -> list:
    """Given a string of text, split it into a list of individual words using regex.

    Split on one or more whitespace characters.

    :param text: The input string.
    :return: A list of words from the input string.
    """
    return re.split(r"\s+", text) if text else []


if __name__ == "__main__":
    print(find_words("Tere Maailm! See on Test."))  # ['Tere', 'Maailm', 'See', 'Test']
    print(
        find_words_with_vowels("Apelsin ja Õun on maitsvad. Imelik!")
    )  # ['Apelsin', 'Õun', 'Imelik']
    print(replace_vowels_with_x("hello"))  # hxllx
    print(replace_vowels_with_x("AEIOU"))  # xxxxx
    print(replace_vowels_with_x("Programming"))  # Prxgrxmmxng
    print(
        dollar_amounts("Hind on $25 ja allahindlus $10. Kokku maksad $15.")
    )  # ['25', '10', '15']
    print(
        words_before_comma("Armas, kallis ja tark. Ilus, aga mitte noor , vaid vana.")
    )  # ['Armas', 'Ilus']
    print(
        split_string_into_words("See on näide stringist.")
    )  # ['See', 'on', 'näide', 'stringist.']
