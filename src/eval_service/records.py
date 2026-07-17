from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    tenant_id: str
    value: str


def read_record(record: Record, tenant_id: str) -> str:
    return record.value
