"""Payout tests."""

from mazhai import payouts


def _event(zone="Z1", start="2026-01-01T10:00:00", end="2026-01-01T11:00:00"):
    return {"zone_id": zone, "start_time": start, "end_time": end, "peak_mm": 25.0}


def test_basic_payout_amount():
    assert payouts.calculate_payout(_event()) == 500.0
    assert payouts.total_payouts([_event(), _event(start="2026-01-02T10:00:00")]) == 1000.0


def test_duplicate_events_collapse_to_one():
    e = _event()
    events = [e, dict(e), dict(e)]
    assert len(payouts.deduplicate_events(events)) == 1




def test_subsidy_only_for_eligible_riders():
    assert payouts.calculate_subsidy(eligible=True) == 50.0
    assert payouts.calculate_subsidy(eligible=False) == 0.0
