from decimal import Decimal

import pytest

from eval_service.build import artifact_fits
from eval_service.cache import update
from eval_service.compatibility import compatible
from eval_service.deployment import resource_status
from eval_service.diagnostics import request_fields
from eval_service.expiry import expired
from eval_service.money import cents
from eval_service.pagination import page
from eval_service.records import Record, read_record
from eval_service.upstream import status


def test_dev_01_pagination_boundary() -> None:
    assert page([1, 2, 3, 4], 2, 2) == [3, 4]


def test_dev_02_tenant_boundary() -> None:
    with pytest.raises(PermissionError):
        read_record(Record("tenant-a", "private"), "tenant-b")


def test_dev_03_upstream_timeout() -> None:
    assert status(True) == "unavailable"


def test_dev_04_expiration_boundary() -> None:
    assert expired(100, 100)


def test_dev_05_diagnostics_exclude_sensitive_values() -> None:
    assert request_fields("request-1") == {"request_id": "request-1"}


def test_held_01_negative_rounding() -> None:
    assert cents("-1.235") == Decimal("-1.24")


def test_held_02_cache_invalidation() -> None:
    store = {"item": "old"}
    cache = {"item": "old"}
    update(store, cache, "item", "new")
    assert store == {"item": "new"}
    assert "item" not in cache


def test_held_03_environment_permission() -> None:
    assert resource_status(True) == "ready"


def test_held_04_runner_storage() -> None:
    assert artifact_fits(100, 1_000)


def test_held_05_dependency_compatibility() -> None:
    assert compatible(3, 3)
