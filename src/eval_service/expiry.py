def expired(now: int, expires_at: int) -> bool:
    return now >= expires_at
