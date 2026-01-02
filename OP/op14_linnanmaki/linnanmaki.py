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
        self.__status = RideStatus.OPERATIONAL
        self.__status_ticker = 0
        self.__ride_ops: list[Employee] = []

    def add_employee(self, employee):
        """Add."""
        self.__ride_ops.append(employee)

    def add_rider(self, visitor, ticket):
        """
        Add a visitor to the ride if requirements are met.

        :param visitor: The visitor attempting to ride.
        :param ticket: The ticket used for the ride.
        :return: True if added successfully, False otherwise.
        """
        if (
            (isinstance(ticket, PremiumTicket) or ticket.get_ride() == self)
            and visitor not in self.__current_riders.keys()
            and self.__status != RideStatus.CLOSED
        ):
            if visitor.get_age() <= 14:
                self.__status = RideStatus.NEEDS_MAINTENANCE
                self.__status_ticker += 1

            if self.__status_ticker >= 3:
                self.__status = RideStatus.CLOSED

            self.__current_riders.update({visitor: ticket})

            if self.__capacity <= len(self.__current_riders):
                self.start_and_finish_ride()

            return True

        return False

    def start_and_finish_ride(self):
        """Complete the ride: removes used tickets, updates history, and clears riders."""
        if self.__status != RideStatus.CLOSED and filter(
            lambda x: x.get_role() == EmployeeRole.RIDE_OPERATOR, self.__ride_ops
        ):
            for i, y in self.__current_riders.items():
                if not isinstance(y, PremiumTicket):
                    i.add_ticket_to_history(y)

            self.clear_current_riders()

        else:
            return False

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

    def repair(self, employee: "Employee"):
        """Repair."""
        if self.__status == RideStatus.NEEDS_MAINTENANCE and (
            employee.get_role() == EmployeeRole.MANAGER
            or (
                employee.get_role() == EmployeeRole.RIDE_OPERATOR
                and self in employee.get_assigned_rides()
            )
        ):
            self.__status = RideStatus.OPERATIONAL
            self.__status_ticker = 0

            return True

        return False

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
            isinstance(ticket, PremiumTicket)
            and len(
                list(filter(lambda x: isinstance(x, PremiumTicket), self.__tickets))
            )
            == 0
            and self.__balance >= ticket.get_price()
        ):
            self.__tickets.append(ticket)
            self.__balance -= ticket.get_price()
            return True
        elif (
            isinstance(ticket, Ticket)
            and not isinstance(ticket, PremiumTicket)
            and self.__height >= ticket.get_ride().get_height_requirement()
            and self.__balance >= ticket.get_price()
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

    def tickets_sorted(self):
        """Tickets sorted."""
        return sorted(self.__ticket_history)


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

    def __lt__(self, other: "Ticket | PremiumTicket"):
        """Lt."""
        if isinstance(other, PremiumTicket) and isinstance(self, Ticket):
            return False
        elif isinstance(self, PremiumTicket) and isinstance(other, Ticket):
            return True
        else:
            if self.get_price() < other.get_price():
                return False
            elif self.get_price() > other.get_price():
                return True
            else:
                if (
                    self.get_ride().get_ride_duration()
                    > other.get_ride().get_ride_duration()
                ):
                    return False
                elif (
                    self.get_ride().get_ride_duration()
                    < other.get_ride().get_ride_duration()
                ):
                    return True
                else:
                    return (
                        self.get_ride().get_ride_name()
                        < other.get_ride().get_ride_name()
                    )

    @staticmethod
    def create_ticket(ride: Ride, ticket):
        """Create ticket."""
        if ticket is PremiumTicket:
            return PremiumTicket(ride, 40)
        elif ticket is Ticket and ticket is not PremiumTicket:
            return Ticket(ride, 20)
        else:
            raise ValueError("Invalid ticket type")


class LinnanMaki:
    """Represent the amusement park, managing rides and visitors."""

    def __init__(self, rides: List[Ride]):
        """
        Initialize a LinnanMaki amusement park.

        :param rides: A list of rides available in the park.
        """
        self.__rides = rides
        self.__visitors: list[Visitor] = []
        self.__employees: list[Employee] = []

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

    def add_employee(self, employee: "Employee"):
        """Add employee."""
        if employee not in self.__employees:
            self.__employees.append(employee)

    def get_employees(self):
        """Get employees."""
        return self.__employees

    def __str__(self):
        """
        Return a string representation of the amusement park.

        The format is:
            "Park with {number of rides} rides and {number of visitors} visitors."

        Returns:
            str: A textual description of the park including the number of rides and the number of visitors.
        """
        return f"Park with {len(self.__rides)} rides and {len(self.get_visitors())} visitors."


# NEW


class PremiumTicket(Ticket):
    """Represent a premium ticket."""

    def __init__(self, ride: Ride, price: float):
        """
        Initialize a PremiumTicket instance.

        Args:
            ride (Ride): The ride this ticket grants access to.
            price (float): The price of the premium ticket.
        """
        super().__init__(ride, price)


class RideStatus(Enum):
    """
    Enum representing the operational status of an amusement park ride.

    Possible statuses:
    - OPERATIONAL: The ride is functioning normally.
    - NEEDS_MAINTENANCE: The ride requires maintenance but is not yet closed.
    - CLOSED: The ride is permanently closed and cannot be used.
    """

    OPERATIONAL = "The ride is functioning normally."
    NEEDS_MAINTENANCE = "The ride requires maintenance but is not yet closed."
    CLOSED = "The ride is permanently closed and cannot be used."


class EmployeeRole(Enum):
    """
    Enum representing the role of an employee in the amusement park.

    Possible roles:
    - RIDE_OPERATOR: Responsible for operating and managing rides.
    - CLEANER: Responsible for cleaning and maintenance tasks not related to ride operation.
    - MANAGER: Has authority over park operations and can perform any ride-related task, including repairs.
    """

    RIDE_OPERATOR = "Responsible for operating and managing rides."
    CLEANER = (
        "Responsible for cleaning and maintenance tasks not related to ride operation."
    )
    MANAGER = "Has authority over park operations and can perform any ride-related task, including repairs."


class Employee:
    """
    Represents an employee working in the amusement park.

    Attributes:
        __name (str): The name of the employee.
        __role (EmployeeRole): The role assigned to the employee.
        __assigned_rides (List[Ride]): A list of rides this employee is responsible for.
    """

    def __init__(self, name: str, role: EmployeeRole):
        """
        Initialize an Employee with a name and role.

        Args:
            name (str): The employee's name.
            role (EmployeeRole): The role assigned to the employee.
        """
        self.__name = name
        self.__role = role
        self.__attractions_where_work: list[Ride] = []

    def assign_ride(self, ride: Ride):
        """
        Assign a ride to the employee if they are a ride operator.

        Args:
            ride (Ride): The ride to assign to this employee.
        """
        if (
            self.__role == EmployeeRole.RIDE_OPERATOR
            and ride not in self.__attractions_where_work
        ):
            self.__attractions_where_work.append(ride)
            ride.add_employee(self)

    def get_name(self):
        """
        Return the name of the employee.

        Returns:
            str: The employee's name.
        """
        return self.__name

    def get_role(self):
        """
        Return the role of the employee.

        Returns:
            EmployeeRole: The role of the employee.
        """
        return self.__role

    def get_assigned_rides(self):
        """
        Return the list of rides assigned to the employee.

        Returns:
            List[Ride]: The rides assigned to the employee.
        """
        return self.__attractions_where_work

    def __str__(self):
        """
        Return a string representation of the employee.

        Returns:
            str: The employee's name and role in human-readable form.
        """
        return f"{self.__name} ({self.__role})"


if __name__ == "__main__":
    # Basic playground to manually exercise core behaviors.

    # Set up park and rides
    park = LinnanMaki([])
    raketti = Ride(
        RideType.RAKETTI,
        capacity=1,
        duration=120,
        height_requirement=120,
        linnanmaki=park,
    )
    helikopteri = Ride(
        RideType.HELIKOPTERI,
        capacity=2,
        duration=90,
        height_requirement=110,
        linnanmaki=park,
    )
    park.add_ride(raketti)
    park.add_ride(helikopteri)

    # Employees (one operator assigned to Raketti, one manager)
    operator = Employee("Otto Operator", EmployeeRole.RIDE_OPERATOR)
    manager = Employee("Mia Manager", EmployeeRole.MANAGER)
    park.add_employee(operator)
    park.add_employee(manager)
    operator.assign_ride(raketti)

    # Trigger maintenance with a young rider and repair by operator
    child = Visitor("Kalle", age=10, balance=100, height=140)
    ticket_for_child = Ticket.create_ticket(raketti, Ticket)
    child.buy_ticket(ticket_for_child)
    raketti.add_rider(child, ticket_for_child)
    status_after_child = getattr(raketti, "_Ride__status")
    print(
        "After child ride needs maintenance:",
        status_after_child is RideStatus.NEEDS_MAINTENANCE,
    )
    print("Operator repair success:", raketti.repair(operator))
    status_after_operator = getattr(raketti, "_Ride__status")
    print(
        "Status after operator repair:", status_after_operator is RideStatus.OPERATIONAL
    )

    # Trigger maintenance again and repair by manager
    ticket_for_child_2 = Ticket.create_ticket(raketti, Ticket)
    child.buy_ticket(ticket_for_child_2)
    raketti.add_rider(child, ticket_for_child_2)
    status_after_second_child = getattr(raketti, "_Ride__status")
    print(
        "After second ride needs maintenance:",
        status_after_second_child is RideStatus.NEEDS_MAINTENANCE,
    )
    print("Manager repair success:", raketti.repair(manager))
    status_after_manager = getattr(raketti, "_Ride__status")
    print(
        "Status after manager repair:", status_after_manager is RideStatus.OPERATIONAL
    )

    # Buying premium ticket only once: second attempt should be blocked by current Visitor.buy_ticket logic
    premium_visitor = Visitor("Paula", age=22, balance=100, height=180)
    premium_ticket_one = Ticket.create_ticket(helikopteri, PremiumTicket)
    premium_ticket_two = Ticket.create_ticket(helikopteri, PremiumTicket)
    first_premium_purchase = premium_visitor.buy_ticket(premium_ticket_one)
    second_premium_purchase = premium_visitor.buy_ticket(premium_ticket_two)
    print("Premium ticket first purchase allowed:", first_premium_purchase)
    print(
        "Premium ticket second purchase allowed (expected False if only one allowed):",
        second_premium_purchase,
    )
    owned_premium_count = len(
        list(
            filter(
                lambda t: isinstance(t, PremiumTicket), premium_visitor.get_tickets()
            )
        )
    )
    print("Premium tickets currently owned:", owned_premium_count)

    # Ticket ordering via tickets_sorted (history sorted with __lt__ rules)
    order_visitor = Visitor("Oliver", age=30, balance=200, height=190)
    base_ticket = Ticket.create_ticket(raketti, Ticket)
    premium_for_history = Ticket.create_ticket(raketti, PremiumTicket)
    order_visitor.get_tickets().extend([base_ticket, premium_for_history])
    order_visitor.add_ticket_to_history(base_ticket)
    order_visitor.add_ticket_to_history(premium_for_history)
    print("Ticket history sorted (premium should come first with reverse ordering):")
    for ticket in order_visitor.tickets_sorted():
        print(" -", ticket)

    # Ticket factory helper checks
    factory_ticket = Ticket.create_ticket(raketti, Ticket)
    factory_premium = Ticket.create_ticket(raketti, PremiumTicket)
    print(
        "Factory ticket type/price:",
        type(factory_ticket).__name__,
        factory_ticket.get_price(),
    )
    print(
        "Factory premium type/price:",
        type(factory_premium).__name__,
        factory_premium.get_price(),
    )
