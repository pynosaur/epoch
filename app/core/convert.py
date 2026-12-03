#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Conversions between Unix timestamps and calendar dates."""

from datetime import datetime, timezone

# Timestamps at or above this magnitude are read as milliseconds.
MILLIS_THRESHOLD = 10 ** 11


def now(millis: bool = False) -> int:
    """Return the current Unix time in seconds, or milliseconds."""
    stamp = datetime.now(timezone.utc).timestamp()
    return int(stamp * 1000) if millis else int(stamp)


def is_timestamp(text: str) -> bool:
    """True when the text is a plain number rather than a date."""
    try:
        float(text)
    except ValueError:
        return False
    return True


def to_datetime(text: str) -> datetime:
    """Turn a Unix timestamp (seconds or milliseconds) into a UTC datetime."""
    value = float(text)
    if abs(value) >= MILLIS_THRESHOLD:
        value /= 1000
    try:
        return datetime.fromtimestamp(value, timezone.utc)
    except (OverflowError, OSError, ValueError):
        raise ValueError(f"timestamp out of range: {text}") from None


def to_timestamp(text: str, assume_utc: bool = False) -> float:
    """Turn an ISO 8601 date into a Unix timestamp in seconds.

    A date without an offset is read as local time, or as UTC when
    assume_utc is set.
    """
    cleaned = text.strip()
    if cleaned.endswith(("Z", "z")):
        cleaned = cleaned[:-1] + "+00:00"
    try:
        moment = datetime.fromisoformat(cleaned)
    except ValueError:
        raise ValueError(
            f"not a timestamp or an ISO 8601 date: {text}"
        ) from None
    if moment.tzinfo is None:
        if assume_utc:
            moment = moment.replace(tzinfo=timezone.utc)
        else:
            moment = moment.astimezone()
    return moment.timestamp()


def format_iso(moment: datetime) -> str:
    """ISO 8601 text, with milliseconds only when they are not zero."""
    precision = "milliseconds" if moment.microsecond else "seconds"
    return moment.isoformat(timespec=precision)
