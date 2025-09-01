# Andmetüübid ja muutujad

word: str = "spider"

thousand: str = "1000"

ten: int = 10

first_half: str = "full"

second_half: str = "moon"

complete: str = first_half + second_half

score: float = 7.5

result: str = f"{score} out of {ten}"

# Matemaatilised tehted
sum_numbers: int = 126 + 92

difference: int = 34 - 90

division: float = 192 / 4

floor_division: int = 10 // 4

multiply_numbers = 123 * 678

power = 92**42

remainder = 15 % 6

average = (32 + 24) / 2

## kontroll
a, b = 45, 45
c, d = 12, 6
e, f = 100, 99
g, h = 3, 7
i = 5
j = 8
k, m, n = 10, 15, 20

is_equal = a == b

is_not_equal = c != d  # type: ignore

is_greater = e > f

is_smaller = g < h

is_at_least = i >= 5

is_at_most = j <= k

in_range = k < m < n

if __name__ == "__main__":
    print("Testing, Testing, 1 2 3!")

    print(result)

    print("Hello There!\nGeneral Kenobi!")

    num_a = input("Please enter a number:")

    num_b = input("Please enter another number:")

    print(f"Sum is {int(num_a) + int(num_b)}")
