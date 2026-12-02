"""Monte-Carlo simulation of zone risk and portfolio loss."""

from __future__ import annotations

import numpy as np

from mazhai.data_loader import Zone

PAYOUT_PER_TRIGGER = 500.0
TRIGGER_WEEKLY_MM = 80.0  # weekly rainfall proxy for a trigger week


def run_monte_carlo(
    zones: list[Zone],
    n_simulations: int = 200,
    n_weeks: int = 52,
    seed: int = 42,
) -> dict:
    """Simulate portfolio payouts over ``n_weeks``.

    Returns per-zone mean/p95 payouts and portfolio-level summary.
    """
    rng = np.random.default_rng(seed)
    zone_results: dict[str, dict] = {}
    portfolio_totals = np.zeros(n_simulations)

    for zone in zones:
        mean_mm = zone.risk_score * 60.0
        weekly = rng.normal(mean_mm, 25.0, size=(n_simulations, n_weeks))
        weekly = np.clip(weekly, 0, None)
        triggers = (weekly > TRIGGER_WEEKLY_MM).sum(axis=1)
        payouts = triggers * PAYOUT_PER_TRIGGER
        portfolio_totals += payouts
        zone_results[zone.zone_id] = {
            "mean_payout": float(payouts.mean()),
            "p95_payout": float(np.percentile(payouts, 95)),
            "mean_triggers": float(triggers.mean()),
        }

    return {
        "n_simulations": n_simulations,
        "n_weeks": n_weeks,
        "zones": zone_results,
        "portfolio": {
            "mean_payout": float(portfolio_totals.mean()),
            "p95_payout": float(np.percentile(portfolio_totals, 95)),
            "max_payout": float(portfolio_totals.max()),
        },
        "assumptions": [
            "independent zones",
            "stationary rainfall distribution",
            "weekly rainfall ~ Normal(risk*60, 25), truncated at 0",
        ],
    }
