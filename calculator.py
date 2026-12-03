def add(a: float, b: float) -> float:
    return a + b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("division by zero is not allowed")


def power(a: float, b: float) -> float:
     return a ** b