"""Zone premiums and portfolio metrics."""

from __future__ import annotations

from statistics import mean

from mazhai.data_loader import Zone

PREMIUM_CAP_MULTIPLIER = 2.5


def calculate_base_premium(zone: Zone, expected_monthly_payouts: float) -> float:
    per_member = expected_monthly_payouts / max(zone.members, 1)
    return round(per_member * 1.2 + 30.0, 2)


def enforce_premium_cap(premiums: dict[str, float]) -> dict[str, float]:
    if not premiums:
        return {}
    cap = PREMIUM_CAP_MULTIPLIER * mean(premiums.values())
    return {zid: round(min(p, cap), 2) for zid, p in premiums.items()}


def calculate_zone_premiums(
    zones: list[Zone], payouts_by_zone: dict[str, float]
) -> dict[str, float]:
    premiums = {
        z.zone_id: calculate_base_premium(z, payouts_by_zone.get(z.zone_id, 0.0))
        for z in zones
    }
    return enforce_premium_cap(premiums)


def compute_loss_ratio(
    total_payouts: float, zones: list[Zone], premiums: dict[str, float]
) -> float:
    if not zones:
        return 0.0
    avg_members = sum(z.members for z in zones) / len(zones)
    earned = sum(premiums.get(z.zone_id, 0.0) for z in zones) * avg_members
    return total_payouts / earned if earned > 0 else 0.0


def find_optimal_premium(
    base_premium: float,
    expected_monthly_payouts: float,
    members: int,
    elasticity: float = -0.8,
    baseline_members: int | None = None,
) -> float:
    per_member = expected_monthly_payouts / max(members, 1)
    return round(per_member * 1.2 + 30.0, 2)


def premium_with_subsidy(premium: float, subsidy: float) -> float:
    return max(premium - subsidy, 0.0)
