"""AOC 2."""


def rotate(listy):
    """Rotate list."""
    state = 50
    county = 0
    prev_state = False

    for i in listy:
        match i[0]:
            case "L":
                state -= int(i[1:])
            case "R":
                state += int(i[1:])

        if state == 0:
            county += 1

            prev_state = True

        while state < 0:
            state = 100 + state

            if not prev_state:
                county += 1
            else:
                prev_state = False

        while state > 99:
            state = state - 100

            if not prev_state:
                county += 1
            else:
                prev_state = False

        print(i, state, county)

    return county


if __name__ == "__main__":
    """Main."""
    with open("day01", "r") as f:
        to = f.read().splitlines()

    iffy = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]

    print(rotate(iffy))
