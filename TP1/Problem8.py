# (a) Write describe(*numbers, decimals=2, label="Data") that accepts any number of values, prints their count, min, max and mean (rounded to decimals), and returns them as a tuple. With no values it prints "<label>: no values" and returns None.
def describe(*number, decimals=2, label="Data"):
    """ Describe the data in number with a label and a number of decimals. """
    if len(number)==0:
        print(f"{label}: No Values")
        return None
    else:
        print(f"{label}: n = {len(number)} min = {min(number)} max = {max(number)} mean = {sum(number)/len(number):.{decimals}f}")
        return (len(number), min(number), max(number), sum(number)/len(number))

# (b) Write make_tag(text, **style) that builds an HTML-like string from keyword arguments: make_tag("Hello", color="red", size=14) returns <span color="red" size="14">Hello</span>.
def make_tag(text, **style):
    """Wrap text in an HTML-like tag built from keyword arguments."""
    attrs = ""
    for key, value in style.items():
        attrs += f' {key}="{value}"'
    return f"<span{attrs}>{text}</span>"

# (c) Write two lambdas: square (returns x²) and is_adult (returns True when age ≥ 18).
square = lambda x: x ** 2
is_adult = lambda age: age >= 18

describe(12, 7, 30, 4)
describe(3.14159, 2.71828, decimals=3, label="Constants")
describe()
print(make_tag("Hello", color="red", size=14))
print(square(9), is_adult(17), is_adult(21))