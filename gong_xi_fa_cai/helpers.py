def get_nearest_number(numbers: list[int], chosen: int) -> int:
    """Return the number from the list closest to the chosen value.

    >>> get_nearest_number([100, 200, 300], 150)
    100
    >>> get_nearest_number([100, 200, 300], 250)
    200
    """
    return min(numbers, key=lambda n: abs(n - chosen))


def get_prefix(price: int) -> str:
    """Extract the significant digits by removing trailing zeros.

    >>> get_prefix(5000)
    '5'
    >>> get_prefix(1200)
    '12'
    >>> get_prefix(123)
    '123'
    """
    return str(price).rstrip("0") or "0"
