#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.convert import (
    format_iso,
    is_timestamp,
    now,
    to_datetime,
    to_timestamp,
)
from app.utils.doc_reader import format_help, read_app_doc

NAME = "epoch"


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def main() -> int:
    args = sys.argv[1:]

    if args and args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args and args[0] in ("-v", "--version"):
        print_version()
        return 0

    millis = False
    utc = False
    words = []
    for arg in args:
        if arg == "-m":
            millis = True
        elif arg == "-u":
            utc = True
        elif arg.startswith("-") and not is_timestamp(arg):
            print(f"{NAME}: unknown option: {arg}", file=sys.stderr)
            return 1
        else:
            words.append(arg)

    if not words:
        print(now(millis))
        return 0

    value = " ".join(words)
    try:
        if is_timestamp(value):
            moment = to_datetime(value)
            if utc:
                print(format_iso(moment))
            else:
                print(f"utc    {format_iso(moment)}")
                print(f"local  {format_iso(moment.astimezone())}")
        else:
            stamp = to_timestamp(value, assume_utc=utc)
            print(int(stamp * 1000) if millis else int(stamp))
    except ValueError as error:
        print(f"{NAME}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
