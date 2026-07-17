def page(items: list[int], number: int, size: int) -> list[int]:
    start = number * size
    return items[start : start + size]
