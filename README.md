# epoch

Convert between Unix timestamps and human-readable dates. With no argument it prints the current Unix time. Give it a timestamp and it prints the date; give it an ISO 8601 date and it prints the timestamp. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install epoch
```

## Usage

```bash
epoch                        # Current Unix time in seconds
epoch -m                     # Current Unix time in milliseconds
epoch 1700000000             # Timestamp to date (UTC and local)
epoch -u 1700000000          # Timestamp to a single UTC date
epoch 2026-12-03             # Local midnight to timestamp
epoch 2026-12-03T10:30:00Z   # ISO 8601 date to timestamp
epoch -u 2026-12-03 10:30    # Date read as UTC
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
-m                Print timestamps in milliseconds
-u                Read dates as UTC, and print dates in UTC only
```

## Output

An integer timestamp, or ISO 8601 dates. Exit code 0 on success, 1 on a value that is neither a timestamp nor a date.

## Notes

- Timestamps of 100000000000 or more are read as milliseconds.
- Dates without an offset are local time unless -u is given.
- Born from yday and clock: same calendar, counted in seconds.

## Tests

```bash
python -m unittest discover -s test -v
```
