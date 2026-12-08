"""Command-line interface for the UVM assembler."""

import argparse
from pathlib import Path
import sys

from src.assembler import AssemblyError, parse_file


def main(argv: list[str] | None = None) -> int:
    """Parse a program and optionally show its intermediate form."""
    parser = argparse.ArgumentParser(description="UVM assembler")
    parser.add_argument("source", type=Path, help="YAML source file")
    parser.add_argument("output", type=Path, help="binary output path")
    parser.add_argument(
        "--test", action="store_true", help="show instruction fields"
    )
    args = parser.parse_args(argv)
    try:
        instructions = parse_file(args.source)
    except AssemblyError as exc:
        print(f"Assembly error: {exc}", file=sys.stderr)
        return 2
    if args.test:
        for item in instructions:
            print(f"A={item.a}, B={item.b}, C={item.c}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
