"""EX01 ATM."""

"""
Create a machine that dispenses money using 1€, 5€, 10€, 20€, 50€ and 100€ banknotes.

Given the sum, one must print out how many banknotes does it take to cover the sum. Task is to cover the sum with as little
banknotes as possible.

Example
The sum is 72€
We use four banknotes to cover it. (The banknotes are 50€, 20€, 1€ and 1€.)

Output
Amount of banknotes needed: 4

Hint: To use the fewest banknotes possible, start with the highest denomination (e.g. €100) and move down to smaller denominations.
"""

amount = int(input("Enter a sum: "))
banknotes = 0

# note = amount // 100
# banknotes += note
# amount -= note * 100

# note = amount // 50
# banknotes += note
# amount -= note * 50

# note = amount // 20
# banknotes += note
# amount -= note * 20

# note = amount // 10
# banknotes += note
# amount -= note * 10

# note = amount // 5
# banknotes += note
# amount -= note * 5

# note = amount // 1
# banknotes += note
# amount -= note * 1

# OR

for i in (100, 50, 20, 10, 5, 1):
    note, amount = divmod(amount, i)
    banknotes += note

print(f"Amount of banknotes needed: {banknotes}")
