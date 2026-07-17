from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    tenant_id: str
    value: str


def read_record(record: Record, tenant_id: str) -> str:
    if record.tenant_id != tenant_id:
        raise PermissionError("record belongs to another tenant")
    return record.value
