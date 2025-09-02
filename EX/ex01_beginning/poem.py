"""EX01 Poem."""

"""
Ask for user's inputs and print out a poem in one line using f string and newline (\n)

Example input:
color = "orange"
objects = "balloons"
activity = "dance"

Example output:
The sky is orange,
Filled with balloons so bright, 
Let's go and dance,
From morning till night!
"""

# vihje, see ülesanne on sarnane "Hello" ülesandele
color = input()
objects = input()
activity = input()

print(
    f"The sky is {color},\n\
Filled with {objects} so bright,\n\
Let's go and {activity},\n\
From morning till night!"
)
