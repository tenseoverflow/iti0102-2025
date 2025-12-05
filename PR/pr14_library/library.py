"""Library."""

from typing import List


class Book:
    """Represents a book in the library with a title, author, and number of copies in stock."""

    def __init__(self, title: str, author: str, stock: int):
        """
        Initialize a new book.

        :param title: Title of the book
        :param author: Author of the book
        :param stock: Number of copies available
        """
        self.__title = title
        self.__author = author
        self.__stock = stock

    def take_book(self) -> None:
        """Decrease the stock by one when a book is borrowed."""
        if self.__stock > 0:
            self.__stock -= 1

    def return_book(self) -> None:
        """Increase the stock by one when a book is returned."""
        self.__stock += 1

    def get_title(self) -> str:
        """:return: Title of the book."""
        return self.__title

    def get_stock(self) -> int:
        """:return: Current number of available copies."""
        return self.__stock

    def __str__(self) -> str:
        """
        Return a string representation of the book in the format.

        :return: Title by Author (x available).
        """
        return f"{self.__title} by {self.__author} ({self.__stock} available)"


class Reader:
    """Represents a library user who can borrow and return books and accumulate late fees."""

    def __init__(self, name: str, library: "Library"):
        """
        Initialize a new library user.

        :param name: Name of the user
        """
        self.__name = name
        self.__late_fees = 0
        self.__borrowed_books = []
        library.add_reader(self)

    def borrow_book(self, book: Book) -> bool:
        """
        Try to borrow a book if it is in stock.

        :param book: Book to borrow
        :return: True if successful, False otherwise
        """
        if book.get_stock() > 0:
            self.__borrowed_books.append(book)
            book.take_book()
            return True

        return False

    def return_book(self, book: Book, days_late: int) -> None:
        """
        Return a borrowed book and applies late fees if applicable.

        :param book: Book being returned
        :param days_late: Number of days the book is late
        """
        if book in self.__borrowed_books:
            self.__late_fees += Library.calculate_late_fee(self, days_late)

            self.__borrowed_books.pop(self.__borrowed_books.index(book))
            book.return_book()

    def get_name(self) -> str:
        """:return: User's name."""
        return self.__name

    def get_late_fees(self) -> float:
        """:return: Total late fees accumulated."""
        return self.__late_fees

    def get_borrowed_books(self) -> List[Book]:
        """:return: List of books currently borrowed."""
        return self.__borrowed_books

    def __lt__(self, other: object) -> bool:
        """
        Compare users by late fees (less than).

        :param other: Another LibraryUser
        :return: True if this user has fewer late fees
        """
        return True if self.__late_fees < other.get_late_fees() else False  # type: ignore

    def __gt__(self, other: object) -> bool:
        """
        Compare users by late fees (greater than).

        :param other: Another LibraryUser
        :return: True if this user has more late fees
        """
        return True if self.__late_fees > other.get_late_fees() else False  # type: ignore

    def __eq__(self, other: object) -> bool:
        """
        Users are considered equal if their names are equal.

        :param other: Another object to compare
        :return: True if names match
        """
        the_name = other.get_name()  # type: ignore
        return True if self.get_name() == the_name else False

    def __str__(self) -> str:
        """
        Return a string representation of the object in the format.

        :return: Name with X book(s) and €Y.YY late fees.
        """
        return f"{self.__name} with {len(self.__borrowed_books)} book(s) and €{self.__late_fees} late fees."

    def __len__(self) -> int:
        """Return len."""
        return len(self.__name)


class Library:
    """Utility class for calculating late fees for library users."""

    def __init__(self):
        """Initialize a new Library instance with a name and empty reader list."""
        self.__readers: list[Reader] = []

    def add_reader(self, reader: Reader):
        """
        Add a reader to the library's internal list if not already present.

        :param reader: Reader to add
        """
        if reader not in self.__readers:
            self.__readers.append(reader)

    def get_most_owed(self) -> List[Reader]:
        """
        Return a list of readers sorted by the amount they owe, in descending order.

        :return: List of readers, highest late fees first
        """
        return sorted(self.__readers, reverse=True)

    @staticmethod
    def calculate_late_fee(reader: Reader, days_late: int) -> float:
        """
        Calculate a late fee based on the user's name length and how many days late.

        :param reader: Reader who returned a book
        :param days_late: Number of days the book was late
        :return: Calculated fee as a float
        """
        return len(reader) + 0.5 * days_late if days_late > 0 else 0


if __name__ == "__main__":
    book1 = Book("1984", "George Orwell", 2)
    book2 = Book("The Hobbit", "J.R.R. Tolkien", 1)

    library = Library()
    alice = Reader("Alice", library)
    bob = Reader("Bob", library)

    print(book1)  # 1984 by George Orwell (2 available)
    alice.borrow_book(book1)
    alice.borrow_book(book2)

    print(book1)  # 1984 by George Orwell (1 available)

    alice.return_book(book1, days_late=3)
    print(alice)  # Alice with 1 book(s) and €6.5 late fees

    bob.borrow_book(book1)
    bob.return_book(book1, days_late=0)
    print(bob)  # Bob with 0 book(s) and €0.00 late fees

    # Comparisons
    print(alice > bob)  # True
    print(alice == Reader("Alice", library))  # True

    most_owed = library.get_most_owed()
    print("Readers sorted by most owed:")
    for reader in most_owed:
        print(reader)
        # Alice with 1 book(s) and €6.50 late fees
        # Bob with 0 book(s) and €0.00 late fees
