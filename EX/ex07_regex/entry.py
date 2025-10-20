"""Entry."""

import re


def parse(row: str) -> tuple:
    """
    Parse string row into a tuple.

    The row has a first name, last name, ID code, phone number, date of birth and address.
    Only ID code is mandatory, other values may not be included.

    They can be found by the following rules:
    - Both the first name and last name begin with a capital letter and are followed by at least one lowercase letter
    - ID code is an 11-digit number
    - Phone number has the same rules applied as in the first part
    - Date of birth is in the form of dd-MM-YYYY
    - Address is everything else that's left

    :param row: given string to find values from
    :return: tuple of values found in given string
    """
    row_edit: list = [None] * 6

    regex = re.search(
        r"^([A-ZÖÄÜÕ][a-zöäüõ]+)?([A-ZÖÄÜÕ][a-zöäüõ]+)?(\d{11})(\+\d{3}\s?\d{7,8}|\d{7,8})?(\d{2}-\d{2}-\d{4})?(.*)$",
        row,
    )

    for i in range(6):
        row_edit[i] = regex.group(i + 1) if regex else None

    if regex.group(2) is None:
        row_edit[0] = None
        row_edit[1] = regex.group(1)

    if regex.group(6) == "":
        row_edit[5] = None

    return tuple(row_edit)


if __name__ == "__main__":
    print(parse("PriitPann39712047623+372 5688736402-12-1998Oja 18-2,Pärnumaa,Are"))
    # ('Priit', 'Pann', '39712047623', '+372 56887364', '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse("39712047623+372 5688736402-12-1998Oja 18-2,Pärnumaa,Are"))
    # (None, None, '39712047623', '+372 56887364', '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse("PriitPann3971204762302-12-1998Oja 18-2,Pärnumaa,Are"))
    # ('Priit', 'Pann', '39712047623', None, '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse("PriitPann39712047623+372 56887364Oja 18-2,Pärnumaa,Are"))
    # ('Priit', 'Pann', '39712047623', '+372 56887364', None, 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse("39712047623"))
    # (None, None, '39712047623', None, None, None)
    #
    print(parse("Pann39712047623"))
