"""Command-line interface for the UVM assembler."""

import argparse
from pathlib import Path
import sys

from src.assembler import AssemblyError, parse_file
from src.encoder import encode_instruction, encode_program


def main(argv: list[str] | None = None) -> int:
    """Assemble a program and optionally show fields and machine bytes."""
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
    binary = encode_program(instructions)
    try:
        args.output.write_bytes(binary)
    except OSError as exc:
        print(f"Output error: {exc}", file=sys.stderr)
        return 2
    print(f"Binary size: {len(binary)} bytes")
    if args.test:
        for item in instructions:
            print(f"A={item.a}, B={item.b}, C={item.c}")
            print(
                ", ".join(
                    f"0x{byte:02X}" for byte in encode_instruction(item)
                )
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
