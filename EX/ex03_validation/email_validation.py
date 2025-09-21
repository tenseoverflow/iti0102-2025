"""Email validation."""


def has_at_symbol(email: str) -> bool:
    """Check if there is an @ symbol duh.

    :param str email: _description_
    :return bool: _description_
    """
    return "@" in email


# has_at_symbol = lambda email: "@" in email


def is_valid_username(email: str) -> bool:
    """Is valid username.

    :param str email: _description_
    :return bool: _description_
    """
    for i in "@".join(email.split("@")[0:-1]):
        if not i.isalpha() and ord(i) != 46:
            return False

    return True


def find_domain(email: str) -> str:
    """Find the domain and return it."""
    return email.split("@")[-1]


# sexy oneliner lambda fn (but not good use case)
# find_domain = lambda email: email.split("@")[-1]


def is_valid_domain(email: str) -> bool:
    """Is valid domain.

    :param str email: _description_
    """
    raw_domain = find_domain(email)

    domain = raw_domain.split(".")

    temp: list[bool] = []
    if len(domain) <= 2 and 3 <= len(domain[0]) <= 10 and 2 <= len(domain[1]) <= 5:
        for i in raw_domain:
            if i.isalpha() or ord(i) == 46:
                temp.append(True)
            else:
                temp.append(False)

    return all(temp) if len(temp) > 0 else False


def is_valid_email_address(email: str) -> bool:
    """Check if valid.

    :param str email: _description_
    :return bool: _description_
    """
    return has_at_symbol(email) and is_valid_username(email) and is_valid_domain(email)


# is_valid_email_address = (
#     lambda email: has_at_symbol(email)
#     and is_valid_username(email)
#     and is_valid_domain(email)
# )


def create_email_address(domain: str, user: str) -> str:
    """Create new email address.

    :param str domain: _description_
    :param str user: _description_
    :return str: _description_
    """
    email = user + "@" + domain

    return (
        email
        if is_valid_email_address(email)
        else "Cannot create a valid email address using the given parameters!"
    )


if __name__ == "__main__":
    print("Email has the @ symbol:")
    print(has_at_symbol("joonas.kivi@gmail.com"))  # -> True
    print(has_at_symbol("joonas.kivigmail.com"))  # -> False

    print("\nUsername has no special symbols:")
    print(is_valid_username("martalumi@taltech.ee"))  # -> True
    print(is_valid_username("marta.lumi@taltech.ee"))  # -> True
    print(is_valid_username("marta lumi@taltech.ee"))  # -> False
    print(is_valid_username("marta&lumi@taltech.ee"))  # -> False
    print(is_valid_username("marta@lumi@taltech.ee"))  # -> False

    print("\nFind the email domain name:")
    print(find_domain("karla.karu@saku.ee"))  # -> saku.ee
    print(find_domain("karla.karu@taltech.ee"))  # -> taltech.ee
    print(find_domain("karla.karu@yahoo.com"))  # -> yahoo.com
    print(find_domain("karla@karu@yahoo.com"))  # -> yahoo.com

    print("\nCheck if the domain is correct:")
    print(is_valid_domain("pihkva.pihvid@ttu.ee"))  # -> True
    print(is_valid_domain("metsatoll@&gmail.com"))  # -> False
    print(is_valid_domain("ewewewew@i.u.i.u.ewww"))  # -> False
    print(is_valid_domain("pannkook@m.oos"))  # -> False

    print("\nIs the email valid:")
    print(is_valid_email_address("DARJA.darja@gmail.com"))  # -> True
    print(is_valid_email_address("DARJA=darjamail.com"))  # -> False

    print("\nCreate your own email address:")
    print(create_email_address("hot.ee", "vana.ema"))  # -> vana.ema@hot.ee
    print(create_email_address("jaani.org", "lennakuurma"))  # -> lennakuurma@jaani.org
    print(
        create_email_address("koobas.com", "karu&pojad")
    )  # -> Cannot create a valid email address using the given parameters!
