"""Tests for TPA-01 provisional part guard."""

from twinpart.provisional import evaluate_part_variant


def test_provisional_part_never_confirms_supplier_or_cost():
    res = evaluate_part_variant(
        part_id="bolt-m8",
        source="fixture:bom",
        version="1.0.0",
        provisional=True,
        supplier="Tentative Vendor",
        cost_minor=500,
    )
    assert res["provisional"] is True
    assert res["confirmed_supplier"] is None
    assert res["confirmed_cost_minor"] is None
    assert res["status"] == "PROVISIONAL_UNCONFIRMED"


def test_non_provisional_part_with_supplier_and_cost_confirms():
    res = evaluate_part_variant(
        part_id="bolt-m8",
        source="fixture:bom",
        version="1.0.0",
        provisional=False,
        supplier="Verified Vendor",
        cost_minor=500,
    )
    assert res["status"] == "CONFIRMED"
    assert res["confirmed_supplier"] == "Verified Vendor"
    assert res["confirmed_cost_minor"] == 500
