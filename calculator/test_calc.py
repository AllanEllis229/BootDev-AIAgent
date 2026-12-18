from pkg.calculator import Calculator

c = Calculator()
cases = [
    "3 + 7 * 2",   # should be 17
    "2 * 3 + 4",   # should be 10
    "10 - 2 * 3",  # should be 4
    "2 + 3 * 4 - 5",  # should be 9
    "8 / 4 * 2",   # should be 4
    "1 + 2 + 3",   # should be 6
    "5 - 3 - 1",   # should be 1
]
for expr in cases:
    print(f"{expr} = {c.evaluate(expr)}")
