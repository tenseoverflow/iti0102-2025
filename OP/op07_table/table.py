"""Table."""

import re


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
    time = ", ".join(get_formatted_time(text))
    time_s = ("time", time) if time else ""

    usernames = ", ".join(sorted(set(get_usernames(text))))
    usernames_s = ("user", usernames) if usernames else ""

    error = ", ".join(map(str, sorted(set(get_errors(text)))))
    error_s = ("error", error) if error else ""

    ipv4 = ", ".join(sorted(set(get_addresses(text))))
    ipv4_s = ("ipv4", ipv4) if ipv4 else ""

    endpoints = ", ".join(sorted(set(get_endpoints(text))))
    endpoints_s = ("endpoint", endpoints) if endpoints else ""

    result = list(
        filter(
            lambda x: x != "",
            [time_s, usernames_s, error_s, ipv4_s, endpoints_s],
        )
    )
    if result == []:
        return ""

    ben = tuple(len(i[0]) for i in result)
    max_len = max(ben)

    return "\n".join(f"{i[0].ljust(max_len)} | {i[1]}" for i in result)


def get_times(text: str) -> list[tuple[int, int, int]]:
    """
    Get times from text using the time pattern.

    The result should be a list of tuples containing the time that's not normalized and UTC offset: (hours, minutes, utc_offset) in that order.

    :param text: text to search for the times
    :return: list of tuples containing the time and offset
    """
    input = text.split("[")

    temp = []
    for i in input:
        match = re.match(r"(\d{1,2})\D(\d{1,2})\sUTC([+-]\d{1,2})", i)
        if (
            match
            and 0 <= int(match.group(1)) <= 23
            and 0 <= int(match.group(2)) <= 59
            and -12 <= int(match.group(3)) <= 12
        ):
            hour, minute, utc = (
                int(match.group(1)),
                int(match.group(2)),
                int(match.group(3)),
            )
            temp.append((hour, minute, utc))

    return temp


def get_usernames(text: str) -> list[str]:
    """Get usernames from text."""
    return re.findall(r"usr:(\w+)", text)


def get_errors(text: str) -> list[int]:
    """Get errors from text."""
    return list(
        map(
            lambda x: int(re.sub(r"error ", "", x, flags=re.IGNORECASE)),
            re.findall(r"error \d{1,3}", text, flags=re.IGNORECASE),
        )
    )


def get_addresses(text: str) -> list[str]:
    """Get IPv4 addresses from text."""
    return re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", text)


def get_endpoints(text: str) -> list[str]:
    """Get endpoints from text."""
    return re.findall(r"\/[\w&=?%-/]+", text)


def get_formatted_time(text: str) -> list[str]:
    """Format 24 hour time to the 12 hour time."""
    time = sorted(set(get_times(text)))

    time_sorted: list[tuple[int, int]] = []
    for i in range(len(time)):
        hour, minute, utc = time[i]

        hour = (hour - utc) % 24

        if (hour, minute) in time_sorted:
            break

        time_sorted.append(
            (
                hour,
                minute,
            )
        )
    time_sorted = sorted(time_sorted, key=lambda x: x[0])

    time_stringified: list[str] = []
    for i in range(len(time_sorted)):
        hour, minute = time_sorted[i]

        if hour == 0:
            time_stringified.append(f"12:{minute:02d} AM")
        elif hour < 12:
            time_stringified.append(f"{hour}:{minute:02d} AM")
        elif hour == 12:
            time_stringified.append(f"12:{minute:02d} PM")
        else:
            hour -= 12
            time_stringified.append(f"{hour}:{minute:02d} PM")

    return time_stringified


if __name__ == "__main__":
    logs = """
            [14?36 UTC+9] /tere eRRoR 418 192.168.0.255
            [8B48 UTC-6] usr:kasutaja
            """

    print(get_times("[10:53 UTC+3]"))  # -> [(10, 53, 3)]
    print(get_times("[1:43 UTC+0]"))  # -> [(1, 43, 0)]
    print(get_times("[14A3 UTC-4] [14:3 UTC-4]"))  # -> [(14, 3, -4), (14, 3, -4)]

    print(get_times("[24:48 UTC+0]"))
    print(get_times("[00:00 UTC+0 [00:00 UTC+0]"))
    print(get_usernames("usr:96NC9yqb usr:bruh"))  # -> ['96NC9yqb']

    print(get_errors("error 404 erRor 502"))  # -> [404]

    print(get_endpoints("//this/oks"))

    print(
        create_table_string("""[08:30 UTC+2] usr:john error 500 127.0.0.1 /home"))
            "[14:15 UTC-3] usr:admin error 404 192.168.1.1 /api/users  "
    [02:25 UTC+0] usr:john error 404 127.0.0.1 /api/login""")
    )
    print(" ")
    print(
        create_table_string("""[-1b35 UTC-4] errOR 741
[24a48 UTC+0] 776.330.579.818
[02:53 UTC+5] usr:96NC9yqb /aA?Y4pK
[5b05 UTC-5] ERrOr 700 268.495.856.225
[24-09 UTC+10] usr:uJV5sf82_ eRrOR 844 715.545.485.989
[04=54 UTC+3] eRROR 452
[11=57 UTC-6] 15.822.272.473 error 9
[15=53 UTC+7] /NBYFaC0 468.793.214.681
[23-7 UTC+12] /1slr8I
[07.46 UTC+4] usr:B3HIyLm 119.892.677.533

[0:60 UTC+0] bad
[0?0 UTC+0] ok
[0.0 UTC+0] also ok"))""")
    )
    print(" ")
    print(create_table_string(logs))
    # time     | 5:36 AM, 2:48 PM
    # user     | kasutaja
    # error    | 418
    # ipv4     | 192.168.0.255
    # endpoint | /tere
