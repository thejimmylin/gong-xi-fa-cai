"""Special lucky amounts with cultural significance in Chinese tradition."""

# Common lucky amounts and their meanings
LUCKY_AMOUNTS: dict[int, str] = {
    66: "Everything goes smoothly (六六大顺)",
    88: "Double prosperity (双发)",
    99: "Long-lasting (长长久久)",
    168: "Prosperity all the way (一路发)",
    188: "Definitely prosperous (一定发)",
    288: "Easy prosperity (易发发)",
    366: "Every day smooth sailing (生生六六)",
    388: "Life prosperity (生发发)",
    520: "I love you (我爱你)",
    666: "Everything smooth (六六六大顺)",
    800: "Prosperity (发)",
    888: "Triple prosperity (发发发)",
    999: "Eternal (久久久)",
    1314: "Forever and ever (一生一世)",
    1588: "Definitely prosperous forever (一定发发)",
    1666: "Smooth all the way (一路六六)",
    1688: "Prosperity all the way (一路发发)",
    6666: "Extra smooth (六六六六)",
    8888: "Quadruple prosperity (发发发发)",
    9999: "Eternally long-lasting (久久久久)",
}


def get_lucky_amounts() -> dict[int, str]:
    """Return a dictionary of lucky amounts and their meanings.

    >>> 168 in get_lucky_amounts()
    True
    >>> get_lucky_amounts()[520]
    'I love you (我爱你)'
    """
    return LUCKY_AMOUNTS.copy()


def is_lucky_amount(price: int) -> bool:
    """Check if a price is a special lucky amount.

    >>> is_lucky_amount(168)
    True
    >>> is_lucky_amount(888)
    True
    >>> is_lucky_amount(100)
    False
    """
    return price in LUCKY_AMOUNTS


def get_lucky_meaning(price: int) -> str | None:
    """Get the cultural meaning of a lucky amount.

    >>> get_lucky_meaning(1314)
    'Forever and ever (一生一世)'
    >>> get_lucky_meaning(100) is None
    True
    """
    return LUCKY_AMOUNTS.get(price)


def get_lucky_amounts_in_range(min_price: int = 1, max_price: int = 10000) -> list[int]:
    """Return all lucky amounts within a price range.

    >>> get_lucky_amounts_in_range(100, 500)
    [168, 188, 288, 366, 388]
    >>> get_lucky_amounts_in_range(1000, 2000)
    [1314, 1588, 1666, 1688]
    """
    return sorted([
        amount for amount in LUCKY_AMOUNTS
        if min_price <= amount <= max_price
    ])
