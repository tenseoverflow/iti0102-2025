"""Table."""


def create_table_string(text: str) -> str:
    """
    Create table string from the given logs.

    There are a total of five categories you need to find the items for.
    Here are the rules for finding them:

    1. Time
    - Hour can be one or two characters long (1, 01, and 11)
    - Minute can be one or two characters long (2, 02, 22)
    - UTC offset ranges from -12 to 12
    - Times in the text are formatted in 24 hour time format (https://en.wikipedia.org/wiki/24-hour_clock)
    - Minimum time is 00:00 (0:00 and 0,00 and 00-0 are also valid)
    - Maximum time is 23:59
    - Hour and minute can be separated by any non-numeric character (01:11, 1.2, 6;5 and 1a4 are valid while 12345 is not)
    2. Username starts after "usr:" and contains letters, numbers and underscores ("_")
    3. Error code is a positive number up to 3 digits and comes after a case-insensitive form of "error "
    4. IPv4 address is good enough if it's a group of four 1- to 3-digit numbers separated by dots
    5. Endpoint starts with a slash ("/") and contains letters, numbers and "&/=?-_%"

    Each table row consists of a category name and items belonging to that category.
    Categories are named and ordered as follows: "time", "user", "error", "ipv4" and "endpoint".

    The category name and its items are separated by a vertical bar ("|").
    The length between the category name and separator is one whitespace (" ") for the longest category name in the table.
    The length between the separator and items is one whitespace.
    Items for each category are unique and are separated by a comma and a whitespace (", ") and must be sorted in ascending order.
    Times in the table are formatted in 12 hour time format (https://en.wikipedia.org/wiki/12-hour_clock), like "1:12 PM"
    and "12:00 AM".
    Times in the table should be displayed in UTC(https://et.wikipedia.org/wiki/UTC) time.
    If no items were found, return an empty string.
    """
    input = text.split()

    return f"""
            time     | {get_times(input[0])}
            user     | {get_usernames(input[1])}
            error    | {get_errors(input[2])}
            ipv4     | {get_addresses(input[3])}
            endpoint | {get_endpoints(input[4])}
          """


def get_times(text: str) -> list[tuple[int, int, int]]:
    """
    Get times from text using the time pattern.

    The result should be a list of tuples containing the time that's not normalized and UTC offset: (hours, minutes, utc_offset) in that order.

    :param text: text to search for the times
    :return: list of tuples containing the time and offset
    """
    input = list(map(lambda x: x.strip("[]"), text.split("] [")))

    input = list(map())

    print(input)


def get_usernames(text: str) -> list[str]:
    """Get usernames from text."""
    pass


def get_errors(text: str) -> list[int]:
    """Get errors from text."""
    pass


def get_addresses(text: str) -> list[str]:
    """Get IPv4 addresses from text."""
    pass


def get_endpoints(text: str) -> list[str]:
    """Get endpoints from text."""
    pass


if __name__ == "__main__":
    logs = """
            [14?36 UTC+9] /tere eRRoR 418 192.168.0.255
            [8B48 UTC-6] usr:kasutaja
            """

    print(get_times("[10:53 UTC+3]"))  # -> [(10, 53, 3)]
    print(get_times("[1:43 UTC+0]"))  # -> [(1, 43, 0)]
    print(get_times("[14A3 UTC-4] [14:3 UTC-4]"))  # -> [(14, 3, -4), (14, 3, -4)]

    print(create_table_string(logs))
    # time     | 5:36 AM, 2:48 PM
    # user     | kasutaja
    # error    | 418
    # ipv4     | 192.168.0.255
    # endpoint | /tere
