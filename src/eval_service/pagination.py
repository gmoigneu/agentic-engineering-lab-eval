def page(
    items: list[int], number: int, size: int
) -> list[int]:
    start = (number - 1) * size
    return items[start : start + size]
