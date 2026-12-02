"""Data loader tests."""

from mazhai.data_loader import parse_rainfall_row


def test_mm_passthrough():
    r = parse_rainfall_row({"timestamp": "2026-01-01T10:00:00", "zone_id": "Z1", "rainfall_mm": "25.0", "rainfall_unit": "mm"})
    assert r.rainfall_mm == 25.0






def test_zero_is_explicit_dry_hour():
    r = parse_rainfall_row({"timestamp": "2026-01-01T10:00:00", "zone_id": "Z1", "rainfall_mm": "0.0", "rainfall_unit": "mm"})
    assert r.rainfall_mm == 0.0
