"""Phone inventory."""


def list_of_phones(all_phones: str) -> list:
    """
    Return list of phones.

    The input string contains of phone brands and models, separated by comma.
    Both the brand and the model do not contain spaces (both are one word).

    Example:
        "Google Pixel,Honor Magic5,Google Pixel" => ["Google Pixel', 'Honor Magic5', 'Google Pixel"]
    """
    return all_phones.rstrip(",").split(",") if all_phones != "" else []


def phone_brands(all_phones: str) -> list:
    """
    Return list of unique phone brands.

    The order of the elements should be the same as in the input string (first appearance).

    Example:
        ("Google Pixel,Google Pixel 2,Samsung Galaxy") == ["Google, Samsung"]
    """
    return list(dict.fromkeys(i.split()[0] for i in list_of_phones(all_phones)))


def phone_models(all_phones: str) -> list:
    """
    Return list of unique phone models.

    The order of the elements should be the same as in the input string (first appearance).

    Example:
        (Samsung Galaxy S23,IPhone 14 Pro Max) =>['Galaxy S23', '14 Pro Max']
    """
    return list(
        dict.fromkeys(
            " ".join(i.split()[1::])
            for i in list_of_phones(all_phones)
            if len(i.split()) > 1
        )
    )


def model_and_brand_tuple(all_phones: str) -> tuple:
    """
    Return a tuple of 2 tuples with unique brands in one and unique models in the other one and in the same order they appear.

    Example:
        "Google Pixel,Honor Magic5,Samsung Galaxy S23"
        => (("Google", "Honor", "Samsung"), ("Pixel", "Magic5", "Galaxy S23"))
    """
    return (tuple(phone_brands(all_phones)), tuple(phone_models(all_phones)))


def search_by_brand(all_phones: str, brand: str) -> list:
    """
    Search for phones by brand.

    The search is case-insensitive.

    Example:
        all phones: "IPhone 14,iphone 7,IPHONE 11 Pro,Google Pixel,IPhone 14"
        brand: "IPhone" or "IPHONE"
        result: ['IPhone 14', 'iphone 7', 'IPHONE 11 Pro', 'IPhone 14']
    """
    # return [*filter(lambda x: brand.lower() in x.lower(), list_of_phones(all_phones))]
    return [
        i for i in list_of_phones(all_phones) if i.split()[0].lower() == brand.lower()
    ]


def search_by_model(all_phones: str, model: str) -> list:
    """
    Search for phones by model.

    The search is case-insensitive.

    Example:
        all phones: "IPhone X,IPhone 12 Pro,IPhone 14 pro Max"
        model: "Pro" or "pro"
        result: ["IPhone 12 Pro", "IPhone 14 pro Max"].
    """
    # return [*filter(lambda x: model.lower() in x.lower(), list_of_phones(all_phones))]
    return [
        i for i in list_of_phones(all_phones) if model.lower() in i.lower().split()[1::]
    ]


if __name__ == "__main__":
    print(search_by_model("IPhone X,IPhone 12 Pro,IPhone 14 pro Max", "Pro"))
