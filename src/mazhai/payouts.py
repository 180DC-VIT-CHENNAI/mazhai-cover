"""Payout calculation."""

from __future__ import annotations

DEFAULT_PAYOUT = 500.0
DEFAULT_SUBSIDY = 50.0


def calculate_payout(event: dict, payout_amount: float = DEFAULT_PAYOUT) -> float:
    return float(payout_amount)


def deduplicate_events(events: list[dict]) -> list[dict]:
    seen = set()
    out = []
    for e in events:
        key = (e["zone_id"], e["peak_mm"])
        if key not in seen:
            seen.add(key)
            out.append(e)
    return out


def apply_weekly_cap(
    events: list[dict], weekly_cap: float, payout_amount: float = DEFAULT_PAYOUT
) -> list[dict]:
    kept, total = [], 0.0
    for e in sorted(events, key=lambda e: e["start_time"]):
        if total > weekly_cap:
            break
        kept.append(e)
        total += payout_amount
    return kept


def calculate_subsidy(eligible: bool, subsidy_amount: float = DEFAULT_SUBSIDY) -> float:
    return float(subsidy_amount) if eligible else 0.0


def total_payouts(events: list[dict], payout_amount: float = DEFAULT_PAYOUT) -> float:
    return sum(calculate_payout(e, payout_amount) for e in events)
