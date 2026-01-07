"""Meta-trees and meta-dragons with Turtle."""

from sys import setrecursionlimit
from turtle import Turtle

setrecursionlimit(10000)


def tree(length: int, origin=(0, 0)) -> None:
    """
    Draw a binary tree using recursion.

    Start with a trunk 200px tall.
    Each new branch should be 3/5 as big as its trunk.
    Minimum branch size is 5px.
    Move turtle with: t.forward(), t.left(), t.right(), tree()

    :param length: height of the trunk or leaf
    :param origin: starting point.
    """
    t.setpos(origin)

    if length == 5:
        return

    t.pendown()
    t.forward(length)
    t.left(60)
    tree(length * 3 // 5, t.position())
    t.right(120)
    tree(length * 3 // 5, t.position())
    t.left(60)
    t.back(length)

    return


def apply_dragon_rules(string: str) -> str:
    """
    Recursively replace 'a' and 'b' characters in a string according to dragon curve rules.

    Like so:
        "a" -> "aRbFR"
        "b" -> "LFaLb"
    apply_dragon_rules("a") -> "aRbFR"
    apply_dragon_rules("aa") -> "aRbFRaRbFR"
    apply_dragon_rules("FRaFRb") -> "FRaRbFRFRLFaLb"

    :param string: sentence with "a" and "b" characters that need to be replaced
    :return: new sentence with "a" and "b" characters replaced
    """
    if string == "":
        return string

    match string[0]:
        case "a":
            first = "aRbFR"
        case "b":
            first = "LFaLb"
        case _:
            first = string[0]

    return first + apply_dragon_rules(string[1:])


def curve(string: str, depth: int) -> str:
    """
    Recursively apply dragon rules to generate the instruction string at a given depth.

    Calls apply_dragon_rules() function `depth` times.
    curve("Fa", 2) -> "FaRbFRRLFaLbFR"

    :param string: current instruction string
    :param depth: how many times the rules are applied
    :return: instruction set for drawing the dragon at iteration 'depth'
    """
    if depth < 1:
        return string

    return curve(apply_dragon_rules(string), depth - 1)


def format_curve(string: str) -> str:
    """
    Use recursion to remove 'a' and 'b' symbols from the instruction string.

    format_curve("Fa") -> "F"
    format_curve("FaRbFR") -> "FRFR"

    :param string: instruction string
    :return: clean instructions with only "F", "R", and "L" characters
    """
    if string == "":
        return ""
    elif string[0] == "a" or string[0] == "b":
        first = ""
    else:
        first = string[0]

    return first + format_curve(string[1:])


def draw_dragon(string: str, length: float) -> None:
    """
    Draw the dragon curve by interpreting the instruction string recursively.

    Use t.right(), t.left(), t.forward() and draw_dragon() to move turtle.
        L - means turn 90 degrees to left and go forward
        R - means turn 90 degrees to right and go forward
        F - means don't turn just go forward

    :param string: instructions left to process
    :param length: how many pixels to move forward, left or right
    """
    if string == "":
        return

    input = string[0]

    match input:
        case "L":
            t.left(90)
            t.forward(length)
        case "R":
            t.right(90)
            t.forward(length)
        case "F":
            t.forward(length)

    return draw_dragon(string[1:], length)


def get_line_length(dragon_width: int, depth: int) -> float:
    """Return one Turtle step length if the width and depth are known."""
    return dragon_width / (2 ** (1 / 2)) ** depth


def save(turtle: Turtle) -> None:
    """Save the turtle graphic to a file which can be opened with an image editor like GIMP."""
    turtle.ht()  # hide him
    turtle.getscreen().getcanvas().postscript(file="turtles.ps")


if __name__ == "__main__":
    t = Turtle()
    t.getscreen().bgcolor("#1c262b")
    t.color("#96004f")
    t.speed(0)  # number > 0 will make the drawing go slower
    t.pensize(2)
    t.left(90)
    # use this to draw the binary tree
    tree(200)

    # s = curve("Fa", 8)
    # s = format_curve(s)
    # line_length = get_line_length(100, 8)
    # # use this to draw the dragon curve
    # draw_dragon(s, line_length)

    save(t)
    t.getscreen().exitonclick()
