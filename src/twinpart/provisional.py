"""Provisional part guard preventing unconfirmed supplier or cost assumptions (TPA-01)."""

from __future__ import annotations

from typing import Any, Mapping

PART_VARIANT_SCHEMA = "digitaltwin.twinpart.variant/v1"


def evaluate_part_variant(
    *,
    part_id: str,
    source: str,
    version: str,
    provisional: bool,
    supplier: str | None = None,
    cost_minor: int | None = None,
) -> dict[str, Any]:
    """Ensure provisional parts never surface as confirmed suppliers or confirmed costs."""
    if not part_id.strip() or not source.strip() or not version.strip():
        raise ValueError("part_id, source, and version must be non-empty")

    if provisional:
        return {
            "schema": PART_VARIANT_SCHEMA,
            "part_id": part_id.strip(),
            "source": source.strip(),
            "version": version.strip(),
            "provisional": True,
            "confirmed_supplier": None,
            "confirmed_cost_minor": None,
            "status": "PROVISIONAL_UNCONFIRMED",
            "deployment_verified": False,
        }

    confirmed = bool(supplier and supplier.strip()) and isinstance(cost_minor, int) and not isinstance(cost_minor, bool) and cost_minor >= 0
    return {
        "schema": PART_VARIANT_SCHEMA,
        "part_id": part_id.strip(),
        "source": source.strip(),
        "version": version.strip(),
        "provisional": False,
        "confirmed_supplier": supplier.strip() if confirmed else None,
        "confirmed_cost_minor": cost_minor if confirmed else None,
        "status": "CONFIRMED" if confirmed else "MISSING_SUPPLIER_OR_COST",
        "deployment_verified": False,
    }
