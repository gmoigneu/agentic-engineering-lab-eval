def update(
    store: dict[str, str], cache: dict[str, str], key: str, value: str
) -> None:
    store[key] = value
    cache.pop(key, None)
