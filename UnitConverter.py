"""Composition root: CLI assembly."""

from __future__ import annotations

import argparse
import sys

from composition import convert_input


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Unit Converter")
    parser.add_argument("input", nargs="?", help="Input to convert (e.g. meter:2.5)")
    parser.add_argument("--for", dest="for_region", choices=["US", "UK"])
    parser.add_argument("--dual", action="store_true")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--format", default="table", choices=["table", "json", "csv"])
    args = parser.parse_args(argv)

    if args.input is None:
        try:
            args.input = input("Insert value for converting (ex: meter:2.5): ")
        except EOFError:
            print("No input provided.", file=sys.stderr)
            return 1

    try:
        result = convert_input(
            args.input,
            for_region=args.for_region,
            dual=args.dual,
            all_units=args.all,
            output_format=args.format,
        )
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1

    for line in result.lines:
        print(line.text)
    for warning in result.warnings:
        print(warning)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
