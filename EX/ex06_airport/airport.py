"""Airport schedule."""


def destinations_and_times(flights: list) -> dict:
    """
    Create a dictionary containing destinations with the departure times for this destination today.

    Flights in the list are in the format: "Tallinn,08:00,01h30m,OWL1234"
    Where different parts are separated by comma:
    - destination
    - departure time
    - flight duration
    - flight number

    Result format: {destination1: [time1, time2, ...], destination2: [time1, time2, ...]}.

    The order of departure times and destinations are not important.

    :param flights: given list from database.
    :return: dictionary where keys are destinations and values are lists of departure times.
    """
    flights_imp = list(map(lambda c: c.split(",")[:2], flights))

    flights_dict = {}
    for i in flights_imp:
        if i[0] not in flights_dict:
            flights_dict[i[0]] = [i[1]]
        else:
            flights_dict[i[0]].append(i[1])

    return flights_dict


def sort_dict_values(dictionary: dict) -> dict:
    """
    Sort dictionary values in ascending order.

    This function should be applied to the previous function's result to get the departure times ordered.

    Return a dictionary where all the values are in ascending order.
    The order of the keys is not important.
    """
    # for i in dictionary:
    #     # dictionary[i] = list(map(lambda i: int(i.replace(":", "")), dictionary[i]))
    #     # dictionary[i].sort()
    #     # dictionary[i] = list(
    #     #     map(lambda i: f"{str(i)[:-2]}:{str(i)[-2:]}", dictionary[i])
    #     # )
    #
    #     # dictionary[i] = sorted(list(map(lambda i: i.replace(":", ""), dictionary[i])))
    #     # dictionary[i] = list(map(lambda i: f"{i[:-2]}:{i[-2:]}", dictionary[i]))
    #
    #     dictionary[i] = sorted(dictionary[i])
    #
    # return dictionary

    return {i: sorted(dictionary[i]) for i in dictionary}


def flights_to_destination(flights: list, destination: str) -> list:
    """
    Return flight times for the given destination.

    People want to know when flights for their chosen destination take off today.
    Using the functions written before, find and return the list of departure times
    (in ascending order) for that destination today.

    If there are no flights to the chosen destination, return empty list.

    :param flights: given list from database (the same as in destinations_and_times).
    :param destination: chosen destination for which we want to know the departure times.
    :return: list of departures (sorted in ascending order) for that destination.
    """
    dest_times = sort_dict_values(destinations_and_times(flights))

    # return dest_times[destination] if dest_times[destination] else []

    return dest_times.get(destination, [])


def flights_schedule(flights: list) -> dict:
    """
    Return flight schedule by departure times.

    Create a dictionary containing the flight schedule for the day, where the keys are the departure times
    and the values are tuples which contain the destination and the flight number
    {time1: (destination, flight_number), time2: (destination, flight_number), ...}.

    The order of the keys (departure times) is not important.

    :param flights: given list from database (the same as in destinations_and_times).
    :return: dictionary where the keys are departure times and values are tuples containing the destination and
    flight number.
    """
    flights_imp = list(map(lambda c: c.split(","), flights))

    return {i[1]: (i[0], i[3]) for i in flights_imp}


def destinations_list(schedule: dict) -> list:
    """
    Return a list of unique destinations for the day from the given flight schedule, sorted alphabetically.

    :param schedule: Dictionary containing the flight schedule (the result of flights_schedule function).
    :return: Alphabetically sorted list of unique destinations.
    """
    listed = {i[0] for i in schedule.values()}

    return sorted(list(listed))


def airlines_operating_today(schedule: dict, airline_names: dict) -> set:
    """
    Return a set of unique airline names that have flights operating today.

    Schedule is the result of the flights_schedule function.
    Airline names are presented as a dictionary where the key is the airline code
    and the value is the corresponding airline name.

    Flight code contains 3 letters and 4 numbers. The 3-letter code indicates the airline code.
    So, the 3-letter code should be taken from the airline_names dictionary (key).

    :param schedule: Dictionary containing the flight schedule (the result of flights_schedule function).
    :param airline_names: Dictionary containing airline codes and corresponding names.
    :return: Set of unique airline names operating today.
    """
    # formatted_schedule: set[str] = {i[1][:3] for i in schedule.values()}

    # temp_list = []
    # for i in airline_names:
    #     for y in formatted_schedule:
    #         if i in y:
    #             temp_list.append(airline_names[i])

    # return set(airline_names[i] for i in airline_names if i == formatted_schedule)

    return set(
        map(
            lambda i: airline_names[i],
            {i[1][:3] for i in schedule.values()} & set(airline_names.keys()),
        )
    )


def destinations_by_airline(schedule: dict, airline_names: dict) -> dict:
    """
    Return a dictionary of destinations by airline names.

    Returns a dictionary where the keys are airline names and the values are sets of unique destinations
    that the airline is flying to today.

    Airline names is in the same format as in airlines_operating_today.
    The 3-letter code from the flight number can be used to find the airline name.

    :param schedule: Dictionary containing the flight schedule (the result of flights_schedule function).
    :param airline_names: Dictionary containing mapping of airline codes to airline names.
    :return: Dictionary of airline names to sets of destinations.
    """
    # formatted_schedule = [i for i in schedule.values()]
    #
    # temp_dict = {airline_names[i[1][:3]]: set() for i in formatted_schedule}
    #
    # for i in formatted_schedule:
    #     for y in airline_names:
    #         if y == i[1][:3]:
    #             temp_dict[airline_names[y]].add(i[0])
    #
    # return temp_dict

    formatted_schedule = ((i[0], airline_names[i[1][:3]]) for i in schedule.values())

    dic = dict()
    for i in formatted_schedule:
        if i[1] not in dic:
            dic[i[1]] = set()

        dic[i[1]].add(i[0])

    return dic


if __name__ == "__main__":
    flights = [
        "Tallinn,08:00,01h30m,OWL1234",
        "Helsinki,10:35,01h00m,BHM5678",
        "Tallinn,09:00,01h30m,OWL1235",
    ]

    print(destinations_and_times(flights))
    # {'Tallinn': ['08:00', '09:00'], 'Helsinki': ['10:35']}

    flights_dict = {"Tallinn": ["10:00", "09:00"], "Helsinki": ["10:35"]}
    print(sort_dict_values(flights_dict))
    # {'Tallinn': ['09:00', '10:00'], 'Helsinki': ['10:35']}

    print(flights_to_destination(flights, "Tallinn"))
    # ['08:00', '09:00']

    print(flights_schedule(flights))
    # {'08:00': ('Tallinn', 'OWL1234'), '10:35': ('Helsinki', 'BHM5678'), '09:00': ('Tallinn', 'OWL1235')}

    schedule = {
        "08:00": ("Tallinn", "OWL1234"),
        "10:35": ("Helsinki", "BHM5678"),
        "09:00": ("Tallinn", "OWL1235"),
    }
    print(destinations_list(schedule))
    # ['Helsinki', 'Tallinn']

    airlines = {"OWL": "Owlbear Airlines", "BHM": "Beholder's Majesty Airlines"}

    print(airlines_operating_today(schedule, airlines))
    # {'Owlbear Airlines', "Beholder's Majesty Airlines"}

    print(destinations_by_airline(schedule, airlines))
    # {'Owlbear Airlines': {'Tallinn'}, "Beholder's Majesty Airlines": {'Helsinki'}}
