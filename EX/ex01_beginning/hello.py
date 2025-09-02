"""EX01 Hello."""

name = input("What is your name? ")

print("Hello, " + name + "!", end=" ")

number_one = input("Enter a random number: ")

number_two = input("Great! Now enter a second random number: ")

sum = int(number_one) + int(number_two)

print(f"{number_one} * {number_two} is {sum}.")
