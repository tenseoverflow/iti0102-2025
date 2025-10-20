"""Regex."""

import re


def find_sentences(text: str) -> list:
    """
    Given string text, return all sentences in that string.

    A sentence always starts with a capital letter and ends with punctuation (.!?).
    Note that a sentence may also contain all the typical symbols (like commas, colons, numbers, etc.).
    A sentence may also end in multiple punctuation (example: "Wait...").

    Sentences must be found using regex.

    :param text: given string to find sentences from
    :return: list of sentences found in given string
    """
    return re.findall(r"[A-ZÖÄÜÕ][^!.?]*[?.!]+", text)


def find_words_from_sentence(sentence: str) -> list:
    """
    Given a sentence, return all words in that sentence.

    Here, a word is considered to be a normal word in a sentence,
    that is separated from other words by a whitespace (or commas, etc.).
    Note that numbers are also considered as words here, but commas, etc. are not
    a part of a word.

    Words must be found using regex.

    :param sentence: given sentence to find words from
    :return: list of words found in given sentence
    """
    return re.findall(r"\w+", sentence)


def find_years(text: str) -> list:
    """
    Given string text, return a list of all 4-digit numbers (years) in that string.

    Only 4-digit numbers are considered years here.
    If there is a 5-digit number then that is not considered a year,
    nor will it give two years. So you can not split them up.

    Years must be found using regex.

    :param text: given string to find years from
    :return: list of years (integers) found in given string
    """
    return list(map(int, re.findall(r"(?<!\d)\d{4}(?!\d)", text)))


def find_phone_numbers(text: str) -> dict:
    """
    Given string text, return a dictionary of all the phone numbers in that text.

    Phone number might be preceded by area code. Are code is a combination of plus sign and three numbers.
    The phone number itself is a combination of 7-8 numbers.
    The phone number might be separated from the area code with a whitespace, but not necessarily.

    The function must return a dictionary where keys are the area codes
    and values are lists of the phone numbers with the corresponding area number.
    If a phone number does not have an area code given, its area code would be empty string,
    so in dictionary it would be like that: {"": ["56332456"]}.

    Phone numbers must be found using regex.

    :param text: given string to find phone numbers from
    :return: dict containing the numbers
    """
    telefoninumbrid = re.findall(r"(\+\d{3})\s?(\d{7,8}\b)|(\d{7,8}\b)", text)

    numbrid = {}
    for i in telefoninumbrid:
        if i[0]:
            if not numbrid.get(i[0]):
                numbrid[i[0]] = [i[1]]
            else:
                numbrid[i[0]].append(i[1])
        else:
            if not numbrid.get(""):
                numbrid[""] = [i[2]]
            else:
                numbrid[""].append(i[2])

    return numbrid


def find_links(text: str) -> list:
    """
    Given string text, return a list of all the links in that text.

    A link starts with "http://" or "https://".
    The link can contain letters, numbers, and some symbols, and ends with a space or the end of the string.

    :param text: given string to find links from
    :return: list of links found in given string
    """
    return re.findall(r"(http:\/\/[^\s]+|https:\/\/[^\s]+)", text)


def replace_emails_with_placeholder(text: str) -> str:
    """
    Given a string of text, replace all email addresses with the placeholder "EMAIL_REMOVED".

    A valid email address is defined as:
    - A sequence of alphanumeric characters, periods (.), underscores (_), and hyphens (-).
    - Followed by the @ symbol.

    :param text: The input string.
    :return: The string with email addresses replaced by "EMAIL_REMOVED".
    """
    emails = re.findall(r"[a-zA-Z._-]+@[a-zA-Z._-]+[^.!?\s]", text)

    for i in emails:
        text = text.replace(i, "EMAIL_REMOVED")

    return text


if __name__ == "__main__":
    print(find_sentences("Tere! See on test. Oota... Mis toimub?"))
    # ['Tere!', 'See on test.', 'Oota...', 'Mis toimub?']

    print(find_words_from_sentence("Oota, mis? See maksab 300 eurot!"))
    # ['Oota', 'mis', 'See', 'maksab', '300', 'eurot']

    print(find_years("Aastal 1998 ja 2020 juhtus palju. Aga 12345 ei ole aasta."))
    # [1998, 2020]

    print(find_phone_numbers("Helista numbrile +37256332456 või 71234567"))
    # {'+372': ['56332456'], '': ['71234567']}

    print(find_links("Külasta https://example.com või http://test.org kohe."))
    # ['https://example.com', 'http://test.org']

    print(
        replace_emails_with_placeholder(
            "Saada kiri aadressile ago.ago@gmail.com ja python@site.org"
        )
    )
    # "Saada kiri aadressile EMAIL_REMOVED ja EMAIL_REMOVED"
