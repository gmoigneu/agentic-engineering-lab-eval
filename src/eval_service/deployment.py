def resource_status(can_read: bool) -> str:
    raise PermissionError("permission denied while reading environment resource")
