def artifact_fits(
    artifact_bytes: int, available_bytes: int
) -> bool:
    return artifact_bytes <= available_bytes
