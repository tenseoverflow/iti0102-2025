"""Vehicle rental project."""

from enum import Enum


class Type(Enum):
    """Type."""

    SPORTSCAR = "SPORTSCAR"
    CONVERTIBLE = "CONVERTIBLE"
    VAN = "VAN"
    OTHER = "OTHER"


def get_price(vehicle) -> int:
    """Get price."""
    if isinstance(vehicle, Motorcycle):
        return 100
    elif vehicle.get_type() == Type.OTHER:
        return 50
    elif vehicle.get_type() == Type.VAN:
        return 100
    elif vehicle.get_type() == Type.CONVERTIBLE:
        return 150
    elif vehicle.get_type() == Type.SPORTSCAR:
        return 200
    else:
        return 0


def date_checker(date: str) -> bool:
    """Date checker."""
    import re

    pattern = re.search(r"^(\d{2})\.(\d{2})\.(\d{4})$", date)

    if not pattern:
        return False

    return all(
        [
            1 <= int(pattern.group(1)) <= 31,
            1 <= int(pattern.group(2)) <= 12,
            1900 <= int(pattern.group(3)) <= 9999,
        ]
    )


class Car:
    """Car class."""

    def __init__(self, make: str, model: str, year: int, type_of_car: Type) -> None:
        """Init."""
        if type_of_car not in Type.__members__.values():
            raise ValueError("Invalid type of car provided.")

        self.__make = make
        self.__model = model
        self.__year = year
        self.__type_of_car = type_of_car

    def __repr__(self) -> str:
        """Repr."""
        return (
            f"Car({self.__make}, {self.__model}, {self.__year}, {self.__type_of_car})"
        )

    def __hash__(self) -> int:
        """Hash."""
        return hash((self.__make, self.__model, self.__year, self.__type_of_car))

    def __eq__(self, value: object) -> bool:
        """Eq."""
        return hash(self) == hash(value)

    def get_make(self) -> str:
        """Get make."""
        return self.__make

    def get_model(self) -> str:
        """Get model."""
        return self.__model

    def get_type(self) -> Type:
        """Get type."""
        return self.__type_of_car

    def get_year(self) -> int:
        """Get year."""
        return self.__year

    def get_price(self) -> int:
        """Get price."""
        return get_price(self)


class Motorcycle:
    """Motorcycle."""

    def __init__(self, make: str, model: str, year: int) -> None:
        """Init."""
        self.__make = make
        self.__model = model
        self.__year = year
        self.__price = get_price(self)

    def __repr__(self) -> str:
        """Repr."""
        return f"Motorcycle({self.__make}, {self.__model}, {self.__year})"

    def __hash__(self) -> int:
        """Hash."""
        return hash((self.__make, self.__model, self.__year))

    def __eq__(self, value: object) -> bool:
        """Eq."""
        return hash(self) == hash(value)

    def get_make(self) -> str:
        """Get make."""
        return self.__make

    def get_model(self) -> str:
        """Get model."""
        return self.__model

    def get_year(self) -> int:
        """Get year."""
        return self.__year

    def get_price(self) -> int:
        """Get price."""
        return self.__price


class Client:
    """Client."""

    def __init__(self, name: str, budget: int = 0) -> None:
        """Init."""
        self.__name = name
        self.budget = budget
        self.__bookings: list[Car | Motorcycle] = []

    def __repr__(self) -> str:
        """Repr."""
        return f"Client({self.__name}, {self.budget})"

    def book_vehicle(
        self, vehicle: Car | Motorcycle, date: str, vehicle_rental
    ) -> bool:
        """Book vehicle."""
        return vehicle_rental.rent_vehicle(vehicle, date, self)

    def total_spent(self) -> int:
        """Total spent."""
        return sum(vehicle.get_price() for vehicle in self.__bookings)

    def get_name(self) -> str:
        """Get name."""
        return self.__name

    def get_budget(self) -> int:
        """Get budget."""
        return self.budget

    def get_bookings(self) -> list[Car | Motorcycle]:
        """Get bookings."""
        return self.__bookings

    def buy_car(self, car_price: int) -> None:
        """Buy car."""
        if car_price <= self.budget:
            self.budget -= car_price

    def add_booking(self, vehicle: Car | Motorcycle) -> None:
        """Add booking."""
        self.__bookings.append(vehicle)


class VehicleRental:
    """Vehiclerental."""

    def __init__(self) -> None:
        """Init."""
        self.__earned_money = 0
        self.__motorcycles: list[Motorcycle] = []
        self.__cars: list[Car] = []
        self.__bookings: dict[Car | Motorcycle, list[str]] = {}
        self.__clients: list[Client] = []

    def get_money(self) -> int:
        """Get money."""
        return self.__earned_money

    def get_motorcycles(self) -> list[Motorcycle]:
        """Get motorcycles."""
        return self.__motorcycles

    def get_cars(self) -> list[Car]:
        """Get cars."""
        return self.__cars

    def get_vehicle_bookings_dict(self) -> dict[Car | Motorcycle, list[str]]:
        """Get vehicle bookings dict."""
        return self.__bookings

    def get_clients(self) -> list[Client]:
        """Get clients."""
        return self.__clients

    def add_vehicle(self, vehicle: Car | Motorcycle) -> bool:
        """Add vehicle."""
        if isinstance(vehicle, Car) and vehicle not in self.__cars:
            self.__cars.append(vehicle)
            return True
        elif isinstance(vehicle, Motorcycle) and vehicle not in self.__motorcycles:
            self.__motorcycles.append(vehicle)
            return True

        return False

    def is_vehicle_available(self, vehicle: Car | Motorcycle, date: str) -> bool:
        """Is vehicle available."""
        if vehicle not in (self.__cars + self.__motorcycles):
            return False

        if vehicle in self.__bookings and date in self.__bookings[vehicle]:
            return False

        return True

        # return (
        #     vehicle in self.__bookings.keys() and date not in self.__bookings[vehicle]
        # ) or (
        #     vehicle not in self.__bookings
        #     and vehicle in (self.__cars + self.__motorcycles)
        # )

    def rent_vehicle(
        self, vehicle: Car | Motorcycle, date: str, client: Client
    ) -> bool:
        """Rent vehicle."""
        if not isinstance(client, Client):
            return False

        if (
            not isinstance(vehicle, (Car, Motorcycle))
            or not date
            or not date_checker(date)
        ):
            return False

        if client.get_budget() < vehicle.get_price():
            return False

        if vehicle not in self.__cars and vehicle not in self.__motorcycles:
            return False

        if not self.is_vehicle_available(vehicle, date):
            return False

        if client not in self.__clients:
            self.__clients.append(client)

        client.buy_car(vehicle.get_price())
        client.add_booking(vehicle)

        if vehicle not in self.__bookings:
            self.__bookings[vehicle] = [date]
        else:
            self.__bookings[vehicle].append(date)

        self.__earned_money += vehicle.get_price()

        return True

    def get_most_rented_vehicle(self) -> list[Motorcycle | Car]:
        """Get most rented vehicle."""
        if self.__bookings:
            max_rental: list[Motorcycle | Car] = [
                max(self.__bookings, key=lambda x: len(self.__bookings[x]))
            ]
            for i, y in self.__bookings.items():
                if i != max_rental[0] and len(y) == len(self.__bookings[max_rental[0]]):
                    max_rental.append(i)

            return max_rental

        return []

    def find_vehicle_by_make(self, make: str) -> list[Car | Motorcycle]:
        """Find vehicle by make."""
        return list(
            filter(
                lambda v: v.get_make().lower() == make.lower(),
                self.__cars + self.__motorcycles,
            )
        )

    def find_car_by_type(self, type_of_car: Type) -> list[Car]:
        """Find car by type."""
        return list(filter(lambda c: c.get_type() == type_of_car, self.__cars))

    def get_best_client(self) -> Client | None:
        """Get best client."""
        return max(
            self.__clients,
            key=lambda c: (len(c.get_bookings()), c.total_spent()),
            default=None,
        )

    def get_sorted_vehicles_list(self) -> list[Car | Motorcycle]:
        """Get sorted vehicles list."""
        return sorted(
            self.__cars + self.__motorcycles,
            key=lambda x: (len(self.__bookings.get(x, [])), x.get_price()),
            reverse=True,
        )

    def get_vehicles_by_year_range(
        self, start_year: int, end_year: int
    ) -> list[Car | Motorcycle] | ValueError:
        """Get vehicles by year range."""
        if not isinstance(start_year, int) or not isinstance(end_year, int):
            raise ValueError("Start year and end year must be integers.")
        elif start_year > end_year:
            raise ValueError("Start year cannot be greater than end year.")

        return list(
            filter(
                lambda x: start_year <= x.get_year() <= end_year,
                self.__cars + self.__motorcycles,
            )
        )


if __name__ == "__main__":
    rental = VehicleRental()
    car1 = Car("Hyundai", "Solaris", 2022, Type.OTHER)
    motorcycle1 = Motorcycle("Kawasaki", "Ninja", 2019)
    client1 = Client("Kaspar", 200)

    print("def get_price(vehicle) -> int:")
    print("-" * 30)
    print(str(get_price(Motorcycle("Kawasaki", "Ninja", 2019))) + "  # " + "100")  # 100
    print(
        str(get_price(Car("Hyundai", "Solaris", 2022, Type.OTHER))) + "  # " + "50"
    )  # 50
    print("")

    print("def date_checker(date: str) -> bool:")
    print("-" * 36)
    print(str(date_checker("02.12.2025")) + "  # " + "True")  # True
    print(str(date_checker("32.13.1899")) + "  # " + "False")  # False
    print(str(date_checker("02/12/2025")) + "  # " + "False")  # False
    print(str(date_checker("2.12.2025")) + "  # " + "False")  # False
    print(str(date_checker(" 02.12.2025 ")) + "  # " + "False")  # False
    print(str(date_checker(" ")) + "  # " + "False")  # False
    print(str(date_checker("")) + "  # " + "False")  # False
    print("")

    print("Car")
    print("===")
    print("")

    print("def __repr__(self) -> str:")
    print("-" * 26)
    print(car1.__repr__() + "  # " + "Car(Hyundai, Solaris, 2022, Type.OTHER)")
    # 'Car(Hyundai, Solaris, 2022, Type.OTHER)'
    print("")

    print("def get_make(self) -> str:")
    print("-" * 26)
    print(str(car1.get_make()) + "  # " + "Hyundai")  # Hyundai
    print("")

    print("def get_model(self) -> str:")
    print("-" * 27)
    print(str(car1.get_model()) + "  # " + "Solaris")  # Solaris
    print("")

    print("def get_type(self) -> Type:")
    print("-" * 27)
    print(str(car1.get_type()) + "  # " + "Type.OTHER")  # Type.OTHER
    print("")

    print("def get_year(self) -> int:")
    print("-" * 26)
    print(str(car1.get_year()) + "  # " + "2022")  # 2022
    print("")

    print("def get_price(self) -> int:")
    print("-" * 27)
    print(str(car1.get_price()) + "  # " + "50")  # 50
    print("")

    print("Motorcycle")
    print("==========")
    print("")

    print("def __repr__(self) -> str:")
    print("-" * 26)
    print(motorcycle1.__repr__() + "  # " + "Motorcycle(Kawasaki, Ninja, 2019)")
    # 'Motorcycle(Kawasaki, Ninja, 2019)'
    print("")

    print("def get_make(self) -> str:")
    print("-" * 26)
    print(str(motorcycle1.get_make()) + "  # " + "Kawasaki")  # Kawasaki
    print("")

    print("def get_model(self) -> str:")
    print("-" * 27)
    print(str(motorcycle1.get_model()) + "  # " + "Ninja")  # Ninja
    print("")

    print("def get_year(self) -> int:")
    print("-" * 26)
    print(str(motorcycle1.get_year()) + "  # " + "2019")  # 2019
    print("")

    print("def get_price(self) -> int:")
    print("-" * 27)
    print(str(motorcycle1.get_price()) + "  # " + "100")  # 100
    print("")

    print("VehicleRental")
    print("=============")
    print("")

    print("def add_vehicle(self, vehicle: Car | Motorcycle) -> bool:")
    print("-" * 57)
    print(str(rental.add_vehicle(car1)) + "  # " + "True")  # True
    print(str(rental.add_vehicle(motorcycle1)) + "  # " + "True")  # True
    print(str(rental.add_vehicle(motorcycle1)) + "  # " + "False")  # False

    lets = Motorcycle("Kawasakiro", "Ninja", 2019)
    ben = Motorcycle("Kawasakiro", "Ninja", 2019)

    print(str(rental.add_vehicle(ben)) + "  # " + "False")  # False
    print(str(rental.add_vehicle(lets)) + "  # " + "False")  # False

    print("")

    print("Client")
    print("======")
    print("")

    print("def __repr__(self) -> str:")
    print("-" * 27)
    print(client1.__repr__() + "  # " + "Client(Kaspar, 200)")
    # 'Client(Kaspar, 200)'
    print("")

    print(
        "def book_vehicle(self, vehicle: Car|Motorcycle, date: str, vehicle_rental) -> bool:"
    )
    print("-" * 83)
    print(
        str(client1.book_vehicle(car1, "31.12.2025", rental)) + "  # " + "True"
    )  # True
    print(
        str(client1.book_vehicle(motorcycle1, "01.01.2026", rental)) + "  # " + "True"
    )  # True
    print("")

    print("def total_spent(self) -> int:")
    print("-" * 29)
    print(str(client1.total_spent()) + "  # " + "150")  # 150
    print("")

    print("def get_name(self) -> str:")
    print("-" * 26)
    print(str(client1.get_name()) + "  # " + "Kaspar")  # Kaspar
    print("")

    print("def get_budget(self) -> int:")
    print("-" * 28)
    print(str(client1.get_budget()) + "  # " + "50")  # 50
    print("")

    print("def get_bookings(self) -> list[Car | Motorcycle]:")
    print("-" * 49)
    print(
        str(client1.get_bookings())
        + "  # "
        + "\n"
        + "[Car(Hyundai, Solaris, 2022, Type.OTHER), Motorcycle(Kawasaki, Ninja, 2019)]"
    )
    # [Car(Hyundai, Solaris, 2022, Type.OTHER), Motorcycle(Kawasaki, Ninja, 2019)]
    print("")

    print("VehicleRental")
    print("=============")
    print("")

    print("def get_money(self) -> int:")
    print("-" * 27)
    print(str(rental.get_money()) + "  # " + "150")  # 150
    print("")

    print("def get_motorcycles(self) -> list[Motorcycle]:")
    print("-" * 46)
    print(
        str(rental.get_motorcycles()) + "  # " + "[Motorcycle(Kawasaki, Ninja, 2019)]"
    )
    # [Motorcycle(Kawasaki, Ninja, 2019)]
    print("")

    print("def get_cars(self) -> list[Car]:")
    print("-" * 32)
    print(str(rental.get_cars()) + "  # " + "[Car(Hyundai, Solaris, 2022, Type.OTHER)]")
    # [Car(Hyundai, Solaris, 2022, Type.OTHER)]
    print("")

    print("def get_vehicle_bookings_dict(self) -> dict[Car | Motorcycle, list[str]]:")
    print("-" * 73)
    print(str(rental.get_vehicle_bookings_dict()) + "  # ")
    print(
        "{Car(Hyundai, Solaris, 2022, Type.OTHER): ['31.12.2025'], "
        + "Motorcycle(Kawasaki, Ninja, 2019): ['01.01.2026']}"
    )
    # {Car(Hyundai, Solaris, 2022, Type.OTHER): ['31.12.2025'], Motorcycle(Kawasaki, Ninja, 2019): ['01.01.2026']}
    print("")

    print("get_clients(self) -> list[Client]:")
    print("-" * 34)
    print(
        str(rental.get_clients()) + "  # " + "[Client(Kaspar, 50)]"
    )  # [Client(Kaspar, 50)]
    print("")

    print(
        "def is_vehicle_available(self, vehicle: Car | Motorcycle, date: str) -> bool:"
    )
    print("-" * 77)
    print(
        str(rental.is_vehicle_available(car1, "31.12.2025")) + "  # " + "False"
    )  # False
    print(
        str(rental.is_vehicle_available(car1, "02.01.2026")) + "  # " + "True"
    )  # True
    print("")

    print(
        "def rent_vehicle(self, vehicle: Car | Motorcycle, date: str, client: Client) -> bool:"
    )
    print("-" * 85)
    print(
        str(rental.rent_vehicle(car1, "02.01.2026", client1)) + "  # " + "True"
    )  # True
    print(
        str(rental.rent_vehicle(car1, "31.12.2025", client1)) + "  # " + "False"
    )  # False
    print("")

    print("def get_most_rented_vehicle(self) -> list[Motorcycle | Car]:")
    print("-" * 60)
    print(
        str(rental.get_most_rented_vehicle())
        + "  # "
        + "[Car(Hyundai, Solaris, 2022, Type.OTHER)]"
    )
    # [Car(Hyundai, Solaris, 2022, Type.OTHER)]
    print("")

    print("def find_vehicle_by_make(self, make: str) -> list[Car|Motorcycle]:")
    print("-" * 66)
    print(
        str(rental.find_vehicle_by_make("Hyundai"))
        + "  # "
        + "[Car(Hyundai, Solaris, 2022, Type.OTHER)]"
    )
    # [Car(Hyundai, Solaris, 2022, Type.OTHER)]
    print("")

    print("def find_car_by_type(self, type_of_car: Type) -> list[Car]:")
    print("-" * 59)
    print(
        str(rental.find_car_by_type(Type.OTHER))
        + "  # "
        + "[Car(Hyundai, Solaris, 2022, Type.OTHER)]"
    )
    # [Car(Hyundai, Solaris, 2022, Type.OTHER)]
    print("")

    print("def get_best_client(self) -> Client | None:")
    print("-" * 43)
    print(
        str(rental.get_best_client()) + "  # " + "Client(Kaspar, 50)"
    )  # Client(Kaspar, 50)
    print("")

    print("def get_sorted_vehicles_list(self) -> list[Car | Motorcycle]:")
    print("-" * 61)
    print(
        str(rental.get_sorted_vehicles_list())
        + "  # "
        + "\n"
        + "[Car(Hyundai, Solaris, 2022, Type.OTHER), Motorcycle(Kawasaki, Ninja, 2019)]"
    )
    # [Car(Hyundai, Solaris, 2022, Type.OTHER), Motorcycle(Kawasaki, Ninja, 2019)]
    print("")

    print(
        "def get_vehicles_by_year_range(self, start_year: int, end_year: int) -> "
        + "list[Car | Motorcycle] | ValueError:"
    )
    print("-" * 108)
    print(
        str(rental.get_vehicles_by_year_range(2018, 2020))
        + "  # "
        + "[Motorcycle(Kawasaki, Ninja, 2019)]"
    )
    # [Motorcycle(Kawasaki, Ninja, 2019)]
    print("")
