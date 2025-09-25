"""Phone inventory vol 2."""


def add_phone_quantity(phone_info: tuple, update: tuple) -> tuple:
    """
    Update tuple, if updated data brand and model exist.

    Given a tuple containing a phone brand, its models, and quantities,
    and an update tuple, return the updated data or empty tuple if brand and/or model doesn't exist.
    """
    brand, model, quantity = phone_info

    if brand == update[0] and update[1] in model:
        updated_quant = list(quantity)

        updated_quant[model.index(update[1])] += update[2]

        return (brand, model, tuple(updated_quant))
    else:
        return ()


def highest_quantity_brand(phones: list[tuple]) -> str:
    """
    Find brand with most models.

    Given a tuple containing phone brand data, return the brand with the highest total quantity of models.
    If there is a tie, return the one that appears first in the input list.
    """
    quantities = []
    for i in phones:
        quantities.append(sum(i[2]))

    if quantities == []:
        return ""

    return phones[quantities.index(max(quantities))][0]


def phone_list_as_string(phone_list: list) -> str:
    """
    Create a list of phones.

    The input list is in the same format as the result of phone_brand_and_models function.
    The order of the elements in the string is the same as in the list.
    """
    temp: list[str] = []
    for i in range(len(phone_list)):
        for y in phone_list[i][1]:
            temp.append(phone_list[i][0] + " " + y)

    return ",".join(temp)


# debug
if __name__ == "__main__":
    print(
        add_phone_quantity(
            ("Apple", ["iPhone 11", "iPhone 12"], (500, 300)), ("Apple", "iPhone 11", 1)
        )
    )
    # ("Apple", ["iPhone 11", "iPhone 12"], (501, 300))
    print(
        add_phone_quantity(
            ("Apple", ["iPhone 11", "iPhone 12"], (500, 300)), ("Nokia", "3310", 10)
        )
    )
    # ()

    print(
        highest_quantity_brand(
            [
                ("Apple", ["iPhone 11", "iPhone 12"], (500, 300)),
                ("Samsung", ["Galaxy S20", "Galaxy S21"], (600, 400)),
                ("Google", ["Pixel 4", "Pixel 5"], (200, 100)),
            ]
        )
    )
    # Samsung
    print(
        highest_quantity_brand(
            [
                ("Apple", ["iPhone 11", "iPhone 12"], (100, 50)),
                ("Samsung", ["Galaxy S20", "Galaxy S21"], (110, 40)),
                ("Google", ["Pixel 4", "Pixel 5"], (70, 30)),
            ]
        )
    )
    # Apple

    print(phone_list_as_string([["IPhone", ["11"]], ["Google", ["Pixel"]]]))
    # IPhone 11,Google Pixel
    print(phone_list_as_string([["IPhone", ["11"]], ["Google", ["Pixel"]]]))
    # IPhone 11,Google Pixel
    print(phone_list_as_string([["HTC", ["one"]]]))
    # HTC one
