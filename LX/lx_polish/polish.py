"""Polish."""

from collections import deque


def infix_to_rpn(expr: str) -> str:
    """
    Convert infix expression to postfix expression (RPN).

    Every token in the input is guaranteed to be separated by a space.

    :param expr: infix expression to be converted to postfix
    :return: postfix expression
    """
    listy: list[str] = expr.split(" ")

    stack = deque()  # pop() keep in mind pls (OPERATORS STACK)
    que = deque()  # popleft() (NUMBERS QUEUE)

    expecting = True
    for i in listy:
        print(f"i: {i}, stack: {stack}, que: {que}, expecting: {expecting}")
        if i == "(":
            stack.append(i)
            expecting = True
        elif i == ")":
            for y in reversed(stack.copy()):
                if y != "(":
                    que.append(stack.pop())
                else:
                    stack.pop()
                    break
            expecting = False
        elif i in ("+", "-", "*", "/", "^"):
            que, stack, expecting = operations(que, stack, i, expecting)
        else:
            que.append(i)
            expecting = False

    for i in reversed(stack):
        if i != "(":
            que.append(i)

    return " ".join(list(que))


def operations(
    que: deque, stack: deque, i: str, expecting: bool
) -> tuple[deque, deque, bool]:
    """Operations."""
    if i == "-" and expecting:
        que.append("-1")
        stack.append("*")
    elif (
        len(que) > 1 and que[-1].lstrip("-").isdigit() and que[-2].lstrip("-").isdigit()
    ):
        if stack and stack[-1] == "^" and i == "^":
            stack.append(i)
            expecting = True
        elif stack and stack[-1] != "^" and i == "^":
            stack.append(i)
            expecting = True
        elif stack and stack[-1] in ("*", "/", "^") and i in ("+", "-"):
            while stack and stack[-1] in ("*", "/", "^", "+", "-"):
                que.append(stack.pop())
            stack.append(i)
            expecting = True
        elif stack and stack[-1] in ("+", "-") and i in ("/", "*"):
            stack.append(i)
            expecting = True
        else:
            if stack and stack[-1] != "(":
                que.append(stack.pop())
            stack.append(i)
            expecting = True
    else:
        while stack and stack[-1] == "*":
            que.append(stack.pop())

        stack.append(i)
        expecting = False

    return (que, stack, expecting)


def evaluate_rpn(expr: str) -> float:
    """
    Evaluate a space-separated postfix (RPN) expression.

    If the input is empty, return 0.

    :param expr: RPN expression
    :return: result after expression evaluation
    """
    if expr == "":
        return 0

    listy = expr.split(" ")

    final = deque()

    while listy.copy():
        i = listy.pop(0)
        if i in ("+", "-", "*", "/", "^"):
            b = float(final.pop())
            a = float(final.pop())
            if i == "+":
                final.append(a + b)
            elif i == "-":
                final.append(a - b)
            elif i == "*":
                final.append(a * b)
            elif i == "/":
                final.append(a / b)
            elif i == "^":
                final.append(a**b)
        else:
            final.append(i)

    return final[0]


if __name__ == "__main__":
    tests = [
        ("2 + 3 + 4", "2 3 + 4 +", 9),
        ("2 - 3 - 4", "2 3 - 4 -", -5),
        ("2 - -3 + 4", "2 -3 - 4 +", 9),
        ("( 2 * 2 ) - ( 4 * 8 )", "2 2 * 4 8 * -", -28),
        ("2 + 5 * 3", "2 5 3 * +", 17),
        ("2 ^ 3 ^ 4", "2 3 4 ^ ^", 2 ** (3**4)),
        ("2 / 8 * 8", "2 8 / 8 *", 2.0),
        ("16 / 4 / 2", "16 4 / 2 /", 2.0),
        ("- ( 4 + 5 ) - -3", "-1 4 5 + * -3 -", -6.0),
        ("-4 - -4", "-4 -4 -", 0.0),
        ("- -5", "-1 -5 *", 5.0),
        ("- - - ( -5 )", "-1 -1 -1 -5 * * *", 5.0),
        ("2.3 + 4.3", "2.3 4.3 +", 6.6),
        ("", "", 0.0),
        ("2 + 3 * 4 ^ 2 - 5 / 2", "2 3 4 2 ^ * + 5 2 / -", 49.5),
        ("3 + 4 * 2 / ( 1 - 5 ) ^ 2 ^ 3", "3 4 2 * 1 5 - 2 3 ^ ^ / +", 5),
    ]

    for expr, expected_rpn, expected_result in tests:
        rpn = infix_to_rpn(expr)
        result = evaluate_rpn(rpn)

        print(f"Expression: {expr}")
        print(f"RPN: {rpn}")
        print(f"Expected RPN: {expected_rpn}")
        print(f"RPN is correct: {rpn == expected_rpn}")
        print(f"Result: {result}")
        print(f"Result is correct: {result == expected_result}")
        print("")
