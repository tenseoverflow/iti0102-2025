"""Dictionaries and sets."""


def remove_duplicates(numbers: list[int]) -> list[int]:
    """
    Remove duplicate numbers from the list.

    For example: [3, 7, 2, 7, 1] -> [3, 2, 7, 1]
    """
    return list(set(numbers))


def is_possible_to_make_word(set_a: set, set_b: set, word: str) -> bool:
    """
    Check if a word can be formed using the letters in set_a and set_b.

    The function verifies whether all characters in the given word can be
    found in the union of set_a and set_b. The check is case-sensitive,
    and the same character may be used multiple times, even if it appears
    only once in the sets.

    Returns:
        bool: True if the word can be formed, False otherwise.
    """
    return all(map(lambda i: i in set_a | set_b, word))


def find_intersection(set_a: set, set_b: set, set_c: set) -> set:
    """
    Return a set of all numbers that are in both set_a and set_b sets but not in set_c.

    Example:
        find_intersection({6, 7, 9, 1}, {1, 2, 9}, {1, 3, 6}) => {9}
    """
    return set(set_a & set_b - set_c)


def get_sum_of_numbers(set_a: set) -> int:
    """Return a sum of all numbers from a given set except the minimum and maximum element."""
    return sum(set_a) - min(set_a) - max(set_a) if len(set_a) > 2 else 0


def find_sum_of_max_and_min(set_a: set, set_b: set):
    """
    Find the sum of the largest and smallest number that appears in only one of the two sets.

    Example:
        find_sum_of_max_and_min({1, 2, 3, 4, 5}, {1, 3, 9}) => 11  # (2 + 9)
    """
    return min(set_a ^ set_b) + max(set_a ^ set_b) if set_a ^ set_b else 0


def count_grades(student_scores: dict) -> dict:
    """
    Count how many times each grade occurs.

    Example:
        count_grades({"Mati": 5, "Karin": 5, "Raivo": 3}) -> {5: 2, 3: 1}
    """
    temp = {}
    for i in student_scores.values():
        if i not in temp:
            temp[i] = 1
        else:
            temp[i] += 1

    return temp


def can_buy_all_items(amount_of_money: float, items: dict) -> bool:
    """
    Check if there is enough money to buy all items.

    Example:
        can_buy_all_items(3.5, {"bread": 1.5, "milk": 1, "eggs": 1, "apple": 0.15})
        => False  # Total cost is 3.65
    """
    return amount_of_money > sum(items.values())


def add_odd_length_items(shopping_items: dict) -> dict:
    """
    Return a new dictionary with only those people whose shopping cart contains an odd number of items.

    Example:
        add_odd_length_items({"Mari": ["Milk", "Biscuits"], "Meelis": ["Water"]})
        -> {"Meelis": ["Water"]}
    """
    return {
        i: shopping_items[i] for i in shopping_items if len(shopping_items[i]) % 2 != 0
    }


def calculate_and_update_course_grades(all_grades: dict, course_grades: dict) -> dict:
    """
    Update course grades by recalculating the average grades from all_grades.

    Example:
        calculate_and_update_course_grades({"Mati": [1, 3, 3, 5]}, {"Mati": 2}) -> {"Mati": 3}
    """
    for i in all_grades:
        all_grades[i].append(course_grades[i])

        all_grades[i] = round(sum(all_grades[i]) / len(all_grades[i]))

    return all_grades


def remove_students_below_threshold(student_scores: dict) -> dict:
    """
    Remove students whose grade is below 2.

    Example:
        remove_students_below_threshold({"Mati": 2, "Karin": 5, "Raivo": 1})
        -> {"Mati": 2, "Karin": 5}
    """
    temp = {}
    for i in student_scores:
        if student_scores[i] >= 2:
            temp.update({i: student_scores[i]})

    return temp


if __name__ == "__main__":
    # remove duplicates
    print(remove_duplicates([3, 7, 2, 7, 1]))  # [3, 2, 7, 1]
    print("\n")

    # is possible to make word
    print(
        is_possible_to_make_word(
            {"r", "e", "T", "o"}, {"A", "m", "i", "L", "M", "a"}, "TereMaAiLm"
        )
    )  # True
    print(is_possible_to_make_word({"i", "a"}, {"m", "L"}, "MaAiLm"))  # False
    print("\n")

    # find intersection
    print(find_intersection({6, 7, 9, 1}, {1, 2, 9}, {1, 3, 6}))  # 9
    print("\n")

    # get sum of numbers
    print(get_sum_of_numbers({3, 4, 1, 7}))  # 7
    print("\n")

    # find sum of max and min
    print(find_sum_of_max_and_min({1, 2, 3, 4, 5}, {1, 3, 9}))  # 11 (9 + 2)
    print("\n")

    # count grades
    print(count_grades({"Mati": 5, "Karin": 5, "Raivo": 3}))  # {5: 2, 3: 1}
    print("\n")

    # can buy all items
    print(
        can_buy_all_items(3.5, {"bread": 1.5, "milk": 1, "eggs": 1, "apple": 0.15})
    )  # False
    print("\n")

    # add odd length items
    print(
        add_odd_length_items({"Mari": ["Milk", "Biscuits"], "Meelis": ["Water"]})
    )  # {"Meelis": ["Water"]}
    print("\n")

    # calculate and update course grades
    print(
        calculate_and_update_course_grades({"Mati": [1, 3, 3, 5]}, {"Mati": 2})
    )  # {"Mati": 3}
    print("\n")

    # remove students below threshold
    print(
        remove_students_below_threshold({"Mati": 2, "Karin": 5, "Raivo": 1})
    )  # {"Mati": 2, "Karin": 5}
