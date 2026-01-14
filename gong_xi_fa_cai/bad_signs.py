from .helpers import get_prefix


def needs_to_use_change(price: int) -> bool:
    """Check if the price requires change (not divisible by 100)."""
    min_bill = 100
    return price % min_bill != 0


def contains_4(price: int) -> bool:
    """Check if the price contains the digit 4 (unlucky in Chinese)."""
    return "4" in str(price)


def contains_8(price: int) -> bool:
    """Check if the price contains the digit 8 (lucky in Chinese)."""
    return "8" in str(price)


def prefix_is_odd(price: int, not_odd: list[int] = [1]) -> bool:
    """Check if the price prefix is an odd number (excluding those in not_odd)."""
    prefix = get_prefix(price)
    if int(prefix) % 2 == 0:
        return False
    if int(prefix) in not_odd:
        return False
    return True


def prefix_is_too_long(price: int, max_prefix_len: int = 2) -> bool:
    """Check if the price prefix exceeds the maximum allowed length."""
    prefix = get_prefix(price)
    return len(prefix) > max_prefix_len


def prefix_starts_with_big_odd(price: int, big_odd: list[int] = [5, 7, 9]) -> bool:
    """Check if the price prefix starts with a 'big odd' number (5, 7, or 9)."""
    prefix = get_prefix(price)
    return prefix.startswith(tuple(str(odd) for odd in big_odd))
