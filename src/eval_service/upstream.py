def status(timed_out: bool) -> str:
    return "unavailable" if timed_out else "ok"
