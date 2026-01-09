"""Exam0."""

from typing import Optional


def find_capital_letters(s: str) -> str:
    """
    Return only capital letters from the string.

    #1

    If there are no capital letters, return empty string.
    The string contains only latin letters (a-z and A-Z).
    The letters should be in the same order as they appear in the input string.

    find_capital_letters("ABC") => "ABC"
    find_capital_letters("abc") => ""
    find_capital_letters("aAbBc") => "AB"
    """
    temp = ""
    for i in s:
        if i.isupper():
            temp += i

    return temp


def close_far(a: int, b: int, c: int) -> bool:
    """
    Return if one value is "close" and other is "far".

    #2

    Given three ints, a b c, return true if one of b or c is "close" (differing from a by at most 1),
    while the other is "far", differing from both other values by 2 or more.

    close_far(1, 2, 10) => True
    close_far(1, 2, 3) => False
    close_far(4, 1, 3) => True
    """
    if abs(b - c) > 1 and (abs(b - a) > 1 or abs(c - a) > 1):
        if abs(c - a) in (0, 1):
            return True
        elif abs(b - a) in (0, 1):
            return True

    return False


def get_names_from_results(results_string: str, min_result: int) -> list:
    """
    Given a string of names and scores, return a list of names where the score is higher than or equal to min_result.

    #3

    Results are separated by comma (,). Result contains a score and optionally a name.
    Score is integer, name can have several names separated by single space.
    Name part can also contain numbers and other symbols (except for comma).
    Return only the names which have the score higher or equal than min_result.
    The order of the result should be the same as in input string.

    get_names_from_results("ago 123,peeter 11", 0) => ["ago", "peeter"]
    get_names_from_results("ago 123,peeter 11,33", 10) => ["ago", "peeter"]  # 33 does not have the name
    get_names_from_results("ago 123,peeter 11", 100) => ["ago"]
    get_names_from_results("ago 123,peeter 11,kitty11!! 33", 11) => ["ago", "peeter",  "kitty11!!"]
    get_names_from_results("ago 123,peeter 11,kusti riin 14", 12) => ["ago", "kusti riin"]
    """
    results: list[str] = results_string.split(",")

    names: list[str] = []
    for i in results:
        i = i.split(" ")
        if i[-1].isdigit() and int(i[-1]) >= min_result:
            names.append(" ".join(i[:-1]))

    return list(filter(lambda x: x != "", names))


def tic_tac_toe(game: list) -> int:
    """
    Find game winner.

    #4

    The 3x3 table is represented as a list of 3 rows, each row has 3 element (ints).
    The value can be 1 (player 1), 2 (player 2) or 0 (empty).
    The winner is the player who gets 3 of her pieces in a row, column or diagonal.

    There is only one winner or draw. You don't have to validate whether the game is in correct (possible) state.
    I.e the game could have four 1s and one 0 etc.

    tic_tac_toe([[1, 2, 1], [2, 1, 2], [2, 2, 1]]) => 1
    tic_tac_toe([[1, 0, 1], [2, 1, 2], [2, 2, 0]]) => 0
    tic_tac_toe([[2, 2, 2], [0, 2, 0], [0, 1, 0]]) => 2

    :param game
    :return: winning player id
    """
    game = [tuple(map(str, i)) for i in game]

    if game[0][0] != "0" and game[0][0] == game[1][1] == game[2][2]:
        return int(game[0][0])
    elif game[0][2] != "0" and game[0][2] == game[1][1] == game[2][0]:
        return int(game[0][2])

    for i in game:
        if i[0] != "0" and i[0] == i[1] == i[2]:
            return int(i[0])

    for i in zip(game[0], game[1], game[2]):
        if i[0] != "0" and i[0] == i[1] == i[2]:
            return int(i[0])

    return 0


def rainbows(field: str, lower=False) -> int:
    """
    Count rainbows.

    #5

    Function has to be recursive.

    assert rainbows("rainbowThisIsJustSomeNoise") == 1  # Lisaks vikerkaarele on veel sümboleid
    assert rainbows("WoBniar") == 1  # Vikerkaar on tagurpidi ja sisaldab suuri tähti
    assert rainbows("rainbowobniar") == 1  # Kaks vikerkaart jagavad tähte seega üks neist ei ole valiidne

    :param field: string to search rainbows from
    :return: number of rainbows in the string
    """
    if len(field) <= 7:
        if field.upper() == "RAINBOW" or field[::-1].upper() == "RAINBOW":
            return 1
        else:
            return 0
    elif field[:7].upper() == "RAINBOW" or field[:7].upper()[::-1] == "RAINBOW":
        return 1 + rainbows(field[7:])
    else:
        return 0 + rainbows(field[1:])


def longest_substring(text: str) -> str:
    """
    Find the longest substring.

    #6

    Substring may not contain any character twice.
    CAPS and lower case chars are the same (a == A)
    In output, the case (whether lower- or uppercase) should remain.
    If multiple substrings have same length, choose first one.

    aaa -> a
    abc -> abc
    abccba -> abc
    babcdEFghij -> abcdEFghij
    abBcd => Bcd
    '' -> ''
    """
    substrings = []
    for i in range(len(text)):
        subby = text[i]
        index = i + 1
        for y in text[index:]:
            if y.lower() in list(map(lambda x: x.lower(), subby)):
                break
            subby += y
        substrings.append(subby)

    if not substrings:
        return ""

    return max(substrings, key=lambda x: len(x))


class Student:
    """Student class."""

    def __init__(self, name: str, average_grade: float, credit_points: int):
        """Initialize student."""
        self.credit_points = credit_points
        self.average_grade = average_grade
        self.name = name


def create_student(name: str, grades: list, credit_points: int) -> Student:
    """
    Create a new student where average grade is the average of the grades in the list.

    Round the average grade up to three decimal places.
    If the list of grades is empty, the average grade will be 0.
    """
    if len(grades) > 0:
        avg_grade = round(sum(grades) / len(grades), 3)
    else:
        avg_grade = 0

    return Student(name, avg_grade, credit_points)


def get_top_student_with_credit_points(students: list[Student], min_credit_points: int):
    """
    Return the student with the highest average grade who has enough credit points.

    If there are no students with enough credit points, return None.
    If several students have the same average score, return the first.
    """
    filtered = list(filter(lambda x: x.credit_points >= min_credit_points, students))
    if not filtered:
        return None

    maxy = max(
        filtered,
        key=lambda x: x.average_grade,
    )
    return maxy if maxy else None


def add_result_to_student(
    student: Student, grades_count: int, new_grade: int, credit_points
) -> Student:
    """
    Update student average grade and credit points by adding a new grade (result).

    As the student object does not have grades count information, it is provided in this function.
    average grade = sum of grades / count of grades

    With the formula above, we can deduct:
    sum of grades = average grade * count of grades

    The student has the average grade, function parameters give the count of grades.
    If the sum of grades is known, a new grade can be added and a new average can be calculated.
    The new average grade must be rounded to three decimal places.
    Given credits points should be added to old credit points.

    Example1:
        current average (from student object) = 4
        grades_count (from parameter) = 2
        so, the sum is 2 * 4 = 8
        new grade (from parameter) = 5
        new average = (8 + 5) / 3 = 4.333
        The student object has to be updated with the new average

    Example2:
        current average = 0
        grades_count = 0
        calculated sum = 0 * 0 = 0
        new grade = 4
        new average = 4 / 1 = 4

    Return the modified student object.
    """
    sum_of_grades = grades_count * student.average_grade
    new_avg = (sum_of_grades + new_grade) / (grades_count + 1)

    return Student(student.name, round(new_avg, 3), credit_points)


def get_ordered_students(students: list[Student]) -> list:
    """
    Return a new sorted list of students by (down).

    credit points (higher first), average_grade (higher first), name (a to z).
    """
    return sorted(
        sorted(
            students, key=lambda x: (x.credit_points, x.average_grade), reverse=True
        ),
        key=lambda y: y.name,
    )


class Room:
    """Room."""

    def __init__(self, number: int, price: int):
        """Initialize room."""
        self.number = number
        self.price = price
        self.__booked = False
        self.__features = []

    def add_feature(self, feature: str) -> bool:
        """
        Add a feature to the room.

        Do not add the feature and return False if:
        - the room already has that feature
        - the room is booked.
        Otherwise, add the feature to the room and return True
        """
        if self.__booked or feature in self.get_features():
            return False

        self.__features.append(feature)

        return True

    def get_features(self) -> list:
        """Return all the features of the room."""
        return self.__features

    def get_price(self) -> int:
        """Return the price."""
        return self.price

    def get_number(self) -> int:
        """Return the room number."""
        return self.number

    def set_booked(self):
        """Brp."""
        self.__booked = True

    # def __hash__(self) -> int:
    #     return hash((self.number, self.price, self.__booked, self.__features))


class Hotel:
    """Hotel."""

    def __init__(self):
        """Initialize hotel."""
        self.__rooms: list[Room] = []
        self.__booked_rooms: list[Room] = []

    def add_room(self, room: Room) -> bool:
        """
        Add room to hotel.

        If a room with the given number already exists, do not add a room and return False.
        Otherwise add the room to hotel and return True.
        """
        if room.get_number() in list(map(lambda x: x.get_number(), self.__rooms)):
            return False

        self.__rooms.append(room)

        return True

    def book_room(self, required_features: list) -> Optional[Room]:
        """
        Book an available room which has the most matching features.

        Find a room which has most of the required features.
        If there are several with the same amount of matching features, return the one with the smallest room number.
        If there is no available rooms, return None
        """
        dicty: dict[Room, int] = {}

        if not self.get_available_rooms():
            return None

        for i in sorted(self.get_available_rooms(), key=lambda x: x.get_number()):
            the_features = len({y for y in required_features if y in i.get_features()})
            dicty.update({i: the_features})

        if not dicty:
            return None
        else:
            findy = max(dicty, key=lambda x: dicty[x])
            self.__booked_rooms.append(findy)
            findy.set_booked()
            return findy

    def get_available_rooms(self) -> list:
        """Return a list of available (not booked) rooms."""
        return list(set(self.__rooms) - set(self.__booked_rooms))

    def get_rooms(self) -> list:
        """Return all the rooms (both booked and available)."""
        return self.__rooms

    def get_booked_rooms(self) -> list:
        """Return all the booked rooms."""
        return self.__booked_rooms

    def get_feature_profits(self) -> dict:
        """
        Return a dict where key is a feature and value is the total price for the booked rooms which have the feature.

        Example:
            room1, price=100, features=a, b, c
            room2, price=200, features=b, c, d
            room3, price=400, features=a, c

        all the rooms are booked
        result:
        {
        'a': 500,
        'b': 300,
        'c': 700,
        'd': 200
        }
        """
        feature_fest: dict[str, int] = {}

        for i in self.__booked_rooms:
            for y in i.get_features():
                if y not in feature_fest:
                    feature_fest.update({y: i.get_price()})
                else:
                    feature_fest[y] += i.get_price()

        return feature_fest

    def get_most_profitable_feature(self) -> Optional[str]:
        """
        Return the feature which profits the most.

        Use get_feature_profits() method to get the total price for every feature.
        Return the feature which has the highest value (profit).
        If there are several with the same max value, return the feature which is alphabetically lower (a < z)
        If there are no features booked, return None.
        """
        alpha = self.get_feature_profits()

        if not alpha:
            return None

        alpha_sorted = sorted(sorted(alpha), key=lambda x: (alpha[x]), reverse=True)

        return alpha_sorted[0]


if __name__ == "__main__":
    hotel = Hotel()
    room1 = Room(1, 100)
    room1.add_feature("avc")
    room1.add_feature("tv")
    room1.add_feature("bed")
    room2 = Room(2, 200)
    room2.add_feature("avc")
    room2.add_feature("tv")
    room2.add_feature("sauna")
    hotel.add_room(room1)
    hotel.add_room(room2)
    # TODO: try to add room with existing number, try to add existing feature to room
    hotel.get_rooms()
    hotel.get_booked_rooms()

    hotel.book_room(["tv", "president"])
    hotel.get_available_rooms()
    hotel.get_booked_rooms()

    hotel.book_room([])
    hotel.get_available_rooms()

    print(hotel.get_feature_profits())
    print(hotel.get_most_profitable_feature())
    assert hotel.get_most_profitable_feature() == "tv"

    # TODO: try to add a room so that two or more features have the same profit
