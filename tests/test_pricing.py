"""Pricing tests."""

from mazhai import pricing
from mazhai.data_loader import Zone


def _zone(zone_id="Z1", members=1000, risk=0.5):
    return Zone(
        zone_id=zone_id,
        zone_name="Test",
        city="Chennai",
        risk_score=risk,
        base_premium_monthly=150.0,
        weekly_payout_cap=50000.0,
        members=members,
    )


def test_base_premium_formula():
    z = _zone(members=1000)
    assert pricing.calculate_base_premium(z, 10000.0) == round(12000 / 1000 + 30, 2)






