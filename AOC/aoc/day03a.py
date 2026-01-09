"""Aoc."""


def jolt(string: str):
    """Jolt."""
    stri = list(string)
    maxi = max(stri)
    maxi_place = stri.index(maxi)
    del stri[maxi_place]
    maxi_2 = max(stri[maxi_place:])

    if stri.index(maxi_2) < maxi_place:
        return int(maxi_2 + maxi)
    else:
        return int(maxi + maxi_2)


if __name__ == "__main__":
    with open("day03", "r") as f:
        read = f.read().splitlines()

    example = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111",
    ]

    print(list(jolt(i) for i in example))
