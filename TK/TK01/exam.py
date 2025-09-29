"""TK01."""


def can_be_divided(a: int, b: int) -> str:
    """
    Check if integer 'a' is divisible by integer 'b' without a remainder.

    The function takes two integers as input: 'a' and 'b'.
    - If 'b' is 0, return the string "Ei jagu" (division by zero is not allowed).
    - If 'a' is divisible by 'b' without a remainder, return the string "Jagub".
    - Otherwise, return the string "Ei jagu".

    Examples:
    - can_be_divided(6, 3) => "Jagub" (6 ÷ 3 = 2, remainder 0)
    - can_be_divided(0, 5) => "Jagub" (0 is divisible by everything, 0 ÷ 5 remainder 0)
    - can_be_divided(5, 0) => "Ei jagu" (division by zero is not allowed)
    - can_be_divided(-7, 3) => "Ei jagu" (-7 ÷ 3 = -2.333…, remainder -1)

    :param a: The dividend.
    :param b: The divisor.
    :return: A string indicating divisibility ("Jagub" or "Ei jagu").
    """
    if b == 0:
        return "Ei jagu"

    return "Jagub" if a % b == 0 else "Ei jagu"


def is_valid_reference_value(value: str) -> bool:
    """
    Find if the string has a correct reference value.

    * The string only consists of numbers and is always more than 2 numbers long.
    * The last digit in the string is the reference value, the number before
      it has to be validated (ie this is the 'data' part).
    * If the data's remainder when dividing by 7 is the same as the reference
      value, then return True, otherwise return False.

    Samples:
    "103" -> True, the data part is 10, reference value is 3. When dividing 10 with 7, the remainder is 3.
    "55"  -> True, the data part is 5, reference value is 5. When dividing 5 with 7, the remainder is 5
    "429" -> False, the data part is 42, reference value is 9. When dividing 42 with 7, the remainder is 0.

    :param value: Value to be checked to have the correct checksum, last digit is the checksum,
                  all digits before that is data.
    :return: True, if reference value is valid, otherwise False.
    """
    return int(value[:-1]) % 7 == int(value[-1])


def repeat_characters(text: str) -> str:
    """
    Return a new string where each LETTER and NUMBER in the input string is repeated 3 times in a row.

    - An empty input returns an empty string.

    repeat_characters("abc") -> "aaabbbccc"
    repeat_characters("Hi!") -> "HHHiii!"
    repeat_characters("GO 3") -> "GGGOOO 333"
    repeat_characters("") -> ""

    :param text: Input string.
    :return: String with each letter and number repeated 3 times
    """
    temp: list[str] = []
    for i in text:
        if i.isalnum():
            temp.append(i * 3)
        else:
            temp.append(i)

    return "".join(temp)


def most_popular_age(ages: list):
    """
    Given a list of ages, return the most frequently occurring age.

    If multiple ages have the same highest frequency, return the one that appears last among them in the original list.

    If the list is empty then return 0.
    most_popular_age([10,23,53,10]) -> 10
    most_popular_age([18, 18, 24, 24, 25]) -> 24
    most_popular_age([]) -> 0
    :param ages: A list of ages.
    :return: The most popular age.
    """
    if not ages:
        return 0

    popular: dict[int, int] = {}
    for i in ages:
        if popular.get(i) is not None:
            popular[i] += 1
        else:
            popular[i] = 1

    highest = 0
    for i in popular:
        if popular[highest] <= popular[i]:
            print(highest)
            highest = i

    return ages[highest]


def shift_string(s: str, n: int) -> str:
    """
    Shift the characters in the string `s` left or right by `n` positions circularly.

    If `n` is positive, shift the string to the right by `n` positions.
    If `n` is negative, shift the string to the left by `|n|` positions.
    The shift is circular, so characters moved off one end reappear at the other.

    If `s` is empty or the shift is a multiple of the string length, return the original string.

    shift_string("abcdef", 2) -> "efabcd"
    shift_string("abcdef", -2) -> "cdefab"
    shift_string("abc", 3) -> "abc"
    shift_string("abc", -1) -> "bca"
    shift_string("", 5) -> ""

    :param s: The input string to shift.
    :param n: The number of positions to shift. Positive = right, negative = left.
    :return: The shifted string.
    """
    temp = []
    for i in range(len(s)):
        if (i + n) >= len(s):
            temp.append(s[i + n - len(s)])
        else:
            temp.append(s[i + n])

    return "".join(temp)


if __name__ == "__main__":
    print(can_be_divided(6, 3))    # "Jagub"
    print(can_be_divided(0, 5))    # "Jagub"
    print(can_be_divided(5, 0))    # "Ei jagu"
    print(can_be_divided(-7, 3))   # "Ei jagu"

    print(is_valid_reference_value("55"))   # -> True
    print(is_valid_reference_value("103"))  # -> True
    print(is_valid_reference_value("429"))  # -> False

    print(repeat_characters("abc"))    # "aaabbbccc"
    print(repeat_characters("Hi!"))    # "HHHiii!"
    print(repeat_characters("GO 3"))   # "GGGOOO 333"
    print(repeat_characters(""))       # ""

    print(most_popular_age([10, 23, 53, 10]))          # 10
    print(most_popular_age([18, 18, 24, 24, 25]))   # 24
    print(most_popular_age([]))                     # 0

    print(shift_string("abcdef", 2))    # -> "efabcd"
    print(shift_string("abcdef", -2))   # -> "cdefab"
    print(shift_string("abc", 3))       # -> "abc"
    print(shift_string("abc", -1))      # -> "bca"
    print(shift_string("", 5))          # -> ""
