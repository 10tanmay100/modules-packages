PI = 3.14

def add(a, b):
    """Returns the sum of two numbers."""
    return a + b

def multiply(a, b):
    """Returns the product of two numbers."""
    return a * b

def divide(a, b):
    """Returns the division of two numbers."""
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a / b


def substract(a, b):
    """Returns the difference of two numbers."""
    return a - b

def circle_area(radius):
    """Returns the area of a circle given its radius."""
    return PI * radius * radius