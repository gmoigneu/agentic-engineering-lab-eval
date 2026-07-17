def resource_status(can_read: bool) -> str:
    if not can_read:
        raise PermissionError("permission denied while reading environment resource")
    return "ready"
