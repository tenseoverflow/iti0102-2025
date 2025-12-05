"""LinnanMäki."""

from enum import Enum
from math import ceil
from typing import List


class RideType(Enum):
    """Enumeration representing the available ride types in the amusement park."""

    RAKETTI = "Raketti"
    VIIKINKILAIVA = "Viikinkilaiva"
    MUKSUPUKSU = "Muksupuksu"
    HELIKOPTERI = "Helikopteri"


class Ride:
    """Represent a ride in the amusement park."""

    def __init__(
        self,
        ride_type: RideType,
        capacity: int,
        duration: int,
        height_requirement: int,
        linnanmaki: "LinnanMaki",
    ):
        """
        Initialize a Ride object.

        :param ride_type: Type of the ride.
        :param capacity: Maximum number of riders.
        :param duration: Duration of the ride in seconds.
        :param height_requirement: Minimum height required to ride.
        :param linnanmaki: Reference to the LinnanMaki park.
        """
        self.__ride_type = ride_type
        self.__capacity = capacity
        self.__duration = duration
        self.__height_req = height_requirement
        self.__linnanmaki = linnanmaki
        self.__current_riders: dict[Visitor, Ticket] = {}

    def add_rider(self, visitor, ticket):
        """
        Add a visitor to the ride if requirements are met.

        :param visitor: The visitor attempting to ride.
        :param ticket: The ticket used for the ride.
        :return: True if added successfully, False otherwise.
        """
        if ticket.get_ride() == self and visitor not in self.__current_riders.keys():
            self.__current_riders.update({visitor: ticket})

            if self.__capacity <= len(self.__current_riders):
                self.start_and_finish_ride()

            return True

        return False

    def start_and_finish_ride(self):
        """Complete the ride: removes used tickets, updates history, and clears riders."""
        for i, y in self.__current_riders.items():
            i.add_ticket_to_history(y)

        self.clear_current_riders()

    def clear_current_riders(self):
        """Clear current riders after the ride ends."""
        for i in self.__current_riders:
            self.__linnanmaki.add_visitor(i)

        self.__current_riders = {}

    def get_linnanmaki(self):
        """Return the LinnanMaki park this ride belongs to."""
        return self.__linnanmaki

    def get_height_requirement(self):
        """Return the minimum height requirement for this ride."""
        return self.__height_req

    def get_ride_name(self):
        """Return the internal ride name (enum name)."""
        return self.__ride_type.name

    def get_current_riders(self):
        """Return a dictionary of current riders and their tickets."""
        return self.__current_riders

    def get_ride_duration(self):
        """Return the ride duration in seconds."""
        return self.__duration

    def __str__(self) -> str:
        """
        Return a string representation of the attraction.

        The attraction is presented in the format:
        ride_name (ride_type) - Capacity: {capacity}, Duration: {duration} seconds
        """
        return f"{self.get_ride_name()} ({self.__ride_type.value}) - Capacity: {self.__capacity}, Duration: {self.get_ride_duration()} seconds"


class Visitor:
    """Represent a visitor to the amusement park."""

    def __init__(self, name: str, age: int, balance: int, height: int):
        """
        Initialize a Visitor object.

        :param name: Visitor's name.
        :param age: Visitor's age.
        :param balance: Money balance (in euros).
        :param height: Visitor's height (in cm).
        """
        self.__name = name
        self.__age = age
        self.__balance = balance
        self.__height = height
        self.__tickets: list[Ticket] = []
        self.__ticket_history: list[Ticket] = []

    def buy_ticket(self, ticket):
        """
        Purchase a ticket if balance and height requirements are met.

        :param ticket: The ticket to buy.
        :return: True if purchase successful, else False.
        """
        if (
            self.__balance >= ticket.get_price()
            and self.__height >= ticket.get_ride().get_height_requirement()
        ):
            self.__tickets.append(ticket)
            self.__balance -= ticket.get_price()
            return True

        return False

    def get_balance(self):
        """Return the current balance of the visitor."""
        return self.__balance

    def get_tickets(self):
        """Return the list of tickets owned by the visitor."""
        return self.__tickets

    def get_ticket_history(self):
        """Return the ticket history of the visitor."""
        return self.__ticket_history

    def get_name(self):
        """Return the name of the visitor."""
        return self.__name

    def get_age(self):
        """Return the age of the visitor."""
        return self.__age

    def get_height(self):
        """Return the height of the visitor."""
        return self.__height

    def add_ticket_to_history(self, ticket):
        """
        Add a used ticket to the visitor's history.

        :param ticket: Ticket that was used.
        """
        self.__tickets.remove(ticket)
        self.__ticket_history.append(ticket)

        return ticket

    def total_spent(self):
        """Return the total amount spent on tickets."""
        return sum(list(map(lambda x: x.get_price(), self.__ticket_history))) + sum(
            list(map(lambda x: x.get_price(), self.__tickets))
        )

    def __lt__(self, other) -> bool:
        """
        Compare two visitors primarily by the number of rides taken (len(self)).

        If the number of rides is the same, compare total amount spent (total_spent()).
        Return True if self is "less" — meaning fewer rides or the same number of rides but less spent.
        """
        ticket_hist = len(self.get_ticket_history())
        other_ticket_hist = len(other.get_ticket_history())

        if (
            ticket_hist == other_ticket_hist
            and self.total_spent() < other.total_spent()
        ) or ticket_hist < other_ticket_hist:
            return True

        return False

    def __gt__(self, other) -> bool:
        """
        Work like __lt__, but return True if self is "greater" — meaning more rides.

        Or the same number of rides but more spent.
        """
        ticket_hist = len(self.get_ticket_history())
        other_ticket_hist = len(other.get_ticket_history())

        return (
            ticket_hist == other_ticket_hist
            and self.total_spent() > other.total_spent()
        ) or ticket_hist > other_ticket_hist

    def __eq__(self, other) -> bool:
        """
        Check if two visitors are equal based on name, age, height, and account balance.

        Return True if all these attributes are equal, otherwise False.
        """
        return (
            self.get_name() == other.get_name()
            and self.get_age() == other.get_age()
            and self.get_height() == other.get_height()
            and self.get_balance() == other.get_balance()
        )

    def __len__(self) -> int:
        """Return the number of rides the visitor has taken."""
        return len(self.get_ticket_history())

    def __hash__(self):
        """
        Enable instances of Visitor to be used as keys in hash-based collections like dictionaries and sets.

        Required for compatibility with data structures such as map (dictionary),
        which rely on object hash values for storage and lookup efficiency.
        The hash should be consistent with __eq__ to ensure correct behavior.
        """
        return hash(self.__name)

    def __str__(self) -> str:
        """
        Return a brief description of the visitor.

        Format the string as: "{name}, Age: {age}, Balance: €{balance}"
        """
        return f"{self.__name}, Age: {self.__age}, Balance: €{self.__balance}"


class Ticket:
    """Represent a ride ticket."""

    _counter = 0  # class-wide var hmm

    def __init__(self, ride: Ride, price):
        """
        Initialize a Ticket object.

        :param ride: Ride this ticket is for.
        :param price: Price of the ticket.
        """
        self.__ride = ride
        self.__price = price
        Ticket._counter += 1
        self.__id = Ticket._counter

    def get_price(self):
        """Return the price of the ticket."""
        return self.__price

    def get_ride(self):
        """Return the associated ride."""
        return self.__ride

    def get_id(self):
        """Return the unique ticket ID."""
        return self.__id

    @staticmethod
    def create_discount_ticket(ride: Ride):
        """
        Create a discount ticket based on ride duration and name length.

        :param ride: The ride for which to create the discount ticket.
        :return: A new Ticket object with the discount price.
        """
        ticket_price = ceil(
            len(ride.get_ride_name()) * (ride.get_ride_duration() / 100)
        )

        return Ticket(ride, ticket_price)

    def __str__(self) -> str:
        """
        Return the ticket description.

        Format the string as: "Ticket #{id} for {ride_name} (€{price})"
        """
        return f"Ticket #{self.get_id()} for {self.get_ride().get_ride_name()} (€{self.get_price()})"


class LinnanMaki:
    """Represent the amusement park, managing rides and visitors."""

    def __init__(self, rides: List[Ride]):
        """
        Initialize a LinnanMaki amusement park.

        :param rides: A list of rides available in the park.
        """
        self.__rides = rides
        self.__visitors: list[Visitor] = []

    def add_ride(self, ride):
        """
        Add a ride to the amusement park.

        :param ride: Ride to be added.
        """
        self.__rides.append(ride)

        return ride

    def get_visitors(self):
        """Return the list of visitors who have taken at least one ride."""
        return list(filter(lambda x: len(x.get_ticket_history()) > 0, self.__visitors))

    def add_visitor(self, visitor: Visitor):
        """
        Add a visitor to the park if they have a ride history.

        :param visitor: Visitor to add.
        """
        if len(visitor) > 0 and visitor not in self.__visitors:
            self.__visitors.append(visitor)

    def most_active_visitors(self):
        """
        Return a list of visitors sorted by number of rides (desc).

        Breaking ties by money spent.
        """
        return sorted(
            self.__visitors,
            key=lambda x: (len(x.get_ticket_history()), x.total_spent()),
            reverse=True,
        )

    def __str__(self):
        """
        Return a string representation of the amusement park.

        The format is:
            "Park with {number of rides} rides and {number of visitors} visitors."

        Returns:
            str: A textual description of the park including the number of rides and the number of visitors.
        """
        return (
            f"Park with {len(self.__rides)} rides and {self.get_visitors()} visitors."
        )


if __name__ == "__main__":
    park = LinnanMaki([])
    ride = Ride(
        RideType.RAKETTI,
        capacity=2,
        duration=30,
        height_requirement=120,
        linnanmaki=park,
    )
    visitor1 = Visitor("Alice", 25, balance=100, height=150)
    visitor2 = Visitor("Bob", 30, balance=5, height=150)
    visitor3 = Visitor("Bob", 30, balance=5, height=60)
    ticket = Ticket(ride, price=20)
    visitor4 = Visitor("Dana", 28, balance=50, height=160)
    ticket4 = Ticket(ride, price=20)
    park.add_ride(ride)
    print(ticket4)

    print(visitor1.buy_ticket(ticket))  # True
    print(visitor2.buy_ticket(ticket))  # False #Not enough money
    print(visitor3.buy_ticket(ticket))  # False #Not tall enough

    ticket2 = Ticket.create_discount_ticket(ride)
    print(ticket2.get_price())  # 3  #2.1 but rounded up

    print(ride.add_rider(visitor1, ticket))  # True - added successfully
    print(ride.get_current_riders())  # Should show visitor1

    visitor4.buy_ticket(ticket4)
    print(ride.add_rider(visitor4, ticket4))  # True

    # After ride starts, current riders should be empty
    print(len(ride.get_current_riders()))  # 0

    # Ride history updates after ride
    print(visitor1.get_ticket_history()[0] == ticket)  # True
    print(visitor4.get_ticket_history()[0] == ticket4)  # True

    # Balance update test
    print(visitor1.get_balance())  # Should be 80 (100 - 20)
    print(visitor4.get_balance())  # Should be 30 (50 - 20)

    # Ride history and total spent
    print(visitor1.total_spent())  # 20
    print(len(visitor1))  # 1

    # Test LinnanMaki and visitor sorting

    print(len(park.get_visitors()))  # 2

    # Should return [visitor1, visitor4] based on rides taken
    most_active = park.most_active_visitors()
    print([v.get_name() for v in most_active])  # ['Alice', 'Dana']
