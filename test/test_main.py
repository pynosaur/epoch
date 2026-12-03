#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
import unittest
from datetime import timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.convert import (
    format_iso,
    is_timestamp,
    now,
    to_datetime,
    to_timestamp,
)


class TestEpoch(unittest.TestCase):

    def test_now_is_recent(self):
        self.assertGreater(now(), 1_700_000_000)

    def test_now_millis_is_thousand_times_larger(self):
        self.assertGreater(now(millis=True), now() * 999)

    def test_is_timestamp(self):
        self.assertTrue(is_timestamp("1700000000"))
        self.assertTrue(is_timestamp("-5"))
        self.assertFalse(is_timestamp("2026-12-03"))

    def test_seconds_to_datetime(self):
        moment = to_datetime("1700000000")
        self.assertEqual(format_iso(moment), "2023-11-14T22:13:20+00:00")
        self.assertEqual(moment.tzinfo, timezone.utc)

    def test_milliseconds_are_detected(self):
        moment = to_datetime("1700000000123")
        self.assertEqual(format_iso(moment), "2023-11-14T22:13:20.123+00:00")

    def test_zero_is_the_epoch(self):
        self.assertEqual(
            format_iso(to_datetime("0")), "1970-01-01T00:00:00+00:00",
        )

    def test_out_of_range_timestamp(self):
        with self.assertRaises(ValueError):
            to_datetime("1e30")

    def test_date_with_z_suffix(self):
        self.assertEqual(to_timestamp("2023-11-14T22:13:20Z"), 1700000000)

    def test_date_with_offset(self):
        self.assertEqual(to_timestamp("2023-11-14T19:13:20-03:00"), 1700000000)

    def test_naive_date_as_utc(self):
        self.assertEqual(to_timestamp("1970-01-02", assume_utc=True), 86400)

    def test_round_trip(self):
        stamp = to_timestamp("2026-12-03 10:30:00", assume_utc=True)
        self.assertEqual(
            format_iso(to_datetime(str(stamp))), "2026-12-03T10:30:00+00:00",
        )

    def test_garbage_is_rejected(self):
        with self.assertRaises(ValueError):
            to_timestamp("yesterday")


if __name__ == "__main__":
    unittest.main()
