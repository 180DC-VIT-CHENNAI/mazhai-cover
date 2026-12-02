"""Trigger tests."""

from mazhai.triggers import detect_events


def test_normal_two_hour_event_triggers(make_record):
    rows = [
        make_record("2026-01-01T10:00:00", mm=25.0),
        make_record("2026-01-01T11:00:00", mm=25.0),
    ]
    assert len(detect_events(rows)) >= 1


def test_no_trigger_below_threshold(make_record):
    rows = [
        make_record("2026-01-01T10:00:00", mm=5.0),
        make_record("2026-01-01T11:00:00", mm=5.0),
    ]
    assert len(detect_events(rows)) == 0




