def status(timed_out: bool) -> str:
    if timed_out:
        raise ConnectionError("connection reset after upstream timeout")
    return "ok"
