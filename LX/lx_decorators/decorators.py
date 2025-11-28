"""LX - Decorators."""

import os
import time
from inspect import signature
from types import NoneType
from typing import get_args


def double(func):
    """
    Double the return value of a function.

    :param func: The decorated function.
    :return: Inner function.
    """

    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result * 2

    return wrapper


def stopwatch(func):
    """
    Print the runtime of a function.

    It should be printed out like: "It took [time] seconds for [function_name] to run",
    where [time] is the number of seconds (with the precision of at least 5 decimal places)
    it took for the function to run and [function_name] is the name of the function.
    The function's return value should not be affected.
    :param func: The decorated function.
    :return: Inner function.
    """

    def wrapper(*args, **kwargs):
        time_start = time.time()
        result = func(*args, **kwargs)
        time_stop = time.time()
        print(f"It took {time_stop - time_start} seconds for {func.__name__} to run.")
        return result

    return wrapper


def memoize(func):
    """
    Cache the return value of a function.

    Memoization is an optimisation technique used primarily to speed up computer programs
    by storing the results of expensive function calls and returning the cached result
    when the same inputs occur again.
    For efficiency purposes, you can assume, that the function only takes one argument,
    and that the argument is an integer.
    :param func: The decorated function.
    :return: Inner function.
    """
    cached = {}

    def wrapper(an_int):
        if an_int in cached:
            return cached[an_int]

        result = func(an_int)
        cached[an_int] = result
        return result

    return wrapper


def read_data(func):
    """
    Read the data from the file "data.txt" and pass it to the function.

    The data must be passed as a list of strings, where each string is a line from the file.
    It also must be passed as the first argument to the function, followed by any other given arguments.
    :param func: The decorated function.
    :return: Inner function.
    """

    def wrapper(*args, **kwargs):
        if os.path.exists("data.txt"):
            os.chmod("data.txt", 0o666)
        else:
            print("Nope")
            return

        try:
            with open("data.txt", "r") as f:
                data = f.readlines()
        except PermissionError:
            print("Nope")
            return

        result = func(data, *args, **kwargs)
        return result

    return wrapper


def catch(*error_classes):
    """
    Catch the specified exceptions.

    If the function raises one of the specified exceptions, return a tuple of (1, exception_class),
    where exception_class is the type of the exception that was raised. Otherwise, return a tuple of (0, result),
    where result is the result of the function.

    This decorator must be able to handle the following cases:
    1. The decorator is used with no arguments, e.g. @catch. Such usage should catch all exceptions.
    2. The decorator is used with one argument, e.g. @catch(ValueError).
    3. The decorator is used with multiple arguments, e.g. @catch(KeyError, TypeError).
    :param error_classes: The exceptions to catch.
    :return: Inner function.
    """
    if (
        len(error_classes) == 1
        and callable(error_classes[0])
        and not (
            isinstance(error_classes[0], type)
            and issubclass(error_classes[0], BaseException)
        )
    ):

        def wrapper(*args, **kwargs):
            try:
                return (0, error_classes[0](*args, **kwargs))
            except Exception as e:
                return (1, e.__class__)

        return wrapper

    def wrapper_outer(func):
        def wrapper(*args, **kwargs):
            try:
                return (0, func(*args, **kwargs))
            except error_classes as e:
                return (1, e.__class__)

        return wrapper

    return wrapper_outer


def enforce_types(func):
    """
    Enforce the types of the function's parameters and return value.

    If the function is called with an argument of the wrong type, raise a TypeError with the message:
    "Argument '[argument_name]' must be of type [expected_type], but was [value] of type [actual_type]".
    If the function returns a value of the wrong type, raise a TypeError with the message:
    "Returned value must be of type [expected_type], but was [value] of type [actual_type]".
    Values should be represented as strings using the repr() function.

    If an argument or the return value can be of multiple types, then the [expected_type]
    in the error message should be "[type_1], [type_2], ..., [type_(n-1)] or [type_n]".
    For example if the type annotation for an argument is int | float | str | bool, then the error message should be
    "Argument '[argument_name]' must be of type int, float, str or bool, but was [value] of type [actual_type]".

    If there's no type annotation for a parameter or the return value, then it can be of any type.

    Using the inspect module to get the function's signature and annotations is recommended.

    Exceptions, that happen during the execution of the function, should still occur normally,
    if the argument types are correct.
    :param func: The decorated function.
    :return: Inner function.
    """

    def wrapper(*args, **kwargs):
        sig = signature(func)

        arguments = sig.bind(*args, **kwargs).arguments
        for i in arguments:
            typey = (
                NoneType
                if sig.parameters[i].annotation is None
                else sig.parameters[i].annotation
            )

            typeys = get_args(typey)
            if typeys:
                typey_format = list(map(lambda x: x.__name__, typeys))
                typey_format = ", ".join(typey_format[:-1]) + " or " + typey_format[-1]
            else:
                typey_format = typey.__name__

            if typey is not sig.empty and not isinstance(arguments[i], typey):
                if isinstance(arguments[i], str):
                    arguments[i] = f"'{arguments[i]}'"

                raise TypeError(
                    f"Argument '{i}' must be of type {typey_format}, but was {arguments[i]} of type {type(arguments[i]).__name__}"
                )

        result = func(*args, **kwargs)

        resulty = NoneType if sig.return_annotation is None else sig.return_annotation

        if resulty is not sig.empty and not isinstance(result, resulty):
            resultys = get_args(resulty)
            if resultys:
                typey_format = list(map(lambda x: x.__name__, resultys))
                typey_format = ", ".join(typey_format[:-1]) + " or " + typey_format[-1]
            else:
                typey_format = resulty.__name__

            if isinstance(result, str):
                result = f"'{result}'"

            raise TypeError(
                f"Returned value must be of type {typey_format}, but was {result} of type {type(result).__name__}"
            )

        return result

    return wrapper


#  Everything below is just for testing purposes, tester does not care what you do with them.
#    |           |           |           |           |           |           |           |
#    V           V           V           V           V           V           V           V


@double
def double_me(element):
    """Test function for @double."""
    return element


@stopwatch
def measure_me():
    """Test function for @stopwatch."""
    time.sleep(0.21)
    return 5


@memoize
def fibonacci(n: int):
    """Test function for @memoize."""
    if n in (0, 1):
        return n
    return fibonacci(n - 2) + fibonacci(n - 1)


@catch(KeyError, ZeroDivisionError)
def error_func(iterable):
    """Test function for @catch."""
    return iterable[2]


@read_data
def process_file_contents(data: list, prefix: str = ""):
    """Test function for @read_data."""
    return [prefix + line for line in data]


@enforce_types
def no_more_duck_typing(num: int | float, g: None) -> str:
    """Test function for @enforce_types."""
    return str(num)


@enforce_types
def no_more_duck_typing_any(num, g: None):
    """Test function for @enforce_types."""
    return str(num)


if __name__ == "__main__":
    print(double_me(5))  # 10
    print(double_me("Hello"))  # HelloHello
    print()

    print(measure_me())  # It took 0.21... seconds for measure_me to run
    # 5
    print()

    print(fibonacci(35))  # 9227465
    # Probably takes about 2 seconds without memoization and under 50 microseconds with memoization
    print()

    print(error_func("Hello"))  # (0, 'l')
    print(error_func([5, 6, 7]))  # (0, 7)
    print(error_func({}))  # (1, <class 'KeyError'>)

    try:
        print(error_func([]))
        print("IndexError should not be caught at this situation.")
    except IndexError:
        print("IndexError was thrown (as it should).")

    print()

    print(
        process_file_contents("hi")
    )  # This assumes you have a file "data.txt". It should print out the file
    # contents in a list with "hi" in front of each line like ["hiLine 1", "hiLine 2", ...].
    print(
        process_file_contents()
    )  # This should just print out the file contents in a list.
    print()

    print(no_more_duck_typing(5, None))  # 5

    try:
        print(no_more_duck_typing("5", None))  # pyright: ignore[reportArgumentType]
        print("TypeError should be thrown, but wasn't.")
    except TypeError as e:
        print(e)  # Argument 'num' must be of type int or float, but was '5' of type str

    try:
        print(no_more_duck_typing(5.0, 2))  # pyright: ignore[reportArgumentType]
        print("TypeError should be thrown, but wasn't.")
    except TypeError as e:
        print(e)  # Argument 'g' must be of type NoneType, but was 2 of type int

    no_more_duck_typing_any(22, None)
    print(no_more_duck_typing_any("awdghungawdu", None))

    try:
        print(no_more_duck_typing_any("awdghungawdu", 2222))
        print("TypeError should be thrown, but wasn't.")
    except TypeError as e:
        print(e)  # Argument 'g' must be of type NoneType, but was 2 of type int
