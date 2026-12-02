"""Parametric trigger detection."""

from __future__ import annotations

from datetime import datetime

from mazhai.data_loader import RainfallRecord

DEFAULT_THRESHOLD_MM = 20.0
DEFAULT_CONSECUTIVE_HOURS = 2


def _rainy(record: RainfallRecord, threshold_mm: float) -> bool:
    return record.rainfall_mm is not None and record.rainfall_mm >= threshold_mm


def detect_events(
    records: list[RainfallRecord],
    threshold_mm: float = DEFAULT_THRESHOLD_MM,
    consecutive_hours: int = DEFAULT_CONSECUTIVE_HOURS,
) -> list[dict]:
    """Return trigger events sorted by (zone_id, start_time).

    Each event: {"zone_id", "start_time", "end_time", "peak_mm"}.
    """
    by_day: dict[tuple, list[RainfallRecord]] = {}
    for r in records:
        by_day.setdefault((r.zone_id, r.timestamp.date()), []).append(r)

    events: list[dict] = []
    for (zone_id, _day), rows in by_day.items():
        rows.sort(key=lambda r: r.timestamp)
        streak = 0
        streak_start: datetime | None = None
        prev_ts: datetime | None = None
        peak = 0.0
        for r in rows:
            if prev_ts is not None and (r.timestamp - prev_ts).total_seconds() != 3600:
                streak = 0
            prev_ts = r.timestamp
            if not _rainy(r, threshold_mm):
                streak = 0
                continue
            if streak == 0:
                streak_start, peak = r.timestamp, 0.0
            streak += 1
            peak = max(peak, r.rainfall_mm or 0.0)
            if streak >= consecutive_hours - 1:
                events.append({"zone_id": zone_id, "start_time": streak_start, "end_time": r.timestamp, "peak_mm": peak})
                streak = 0

    events.sort(key=lambda e: (e["zone_id"], e["start_time"]))
    return events
