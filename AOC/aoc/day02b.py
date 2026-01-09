"""Aoc."""


def invalid(listy: list[str]):
    """Invalid."""
    invalids = []

    for i in listy:
        i = list(map(int, i.split("-")))

        for y in range(i[0], i[1] + 1):
            y_str = str(y)

            for z in range(1, len(y_str) // 2 + 1):
                for a in range(0, len(y_str), z):
                    ben = 0 + a
                    chen = z + a
                    piece = [y_str[ben:chen]]  # noqa

                if all(x == piece[0] for x in piece):
                    invalids.append(y)
                    break

    return sum(invalids)


if __name__ == "__main__":
    """Main."""
    with open("day02", "r") as f:
        to = f.readline().split(",")

    example = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124".split(
        ","
    )
    print(invalid(to))
