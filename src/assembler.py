"""Parse the supported YAML assembly language into UVM instructions."""

from dataclasses import dataclass
from pathlib import Path
import re


@dataclass(frozen=True)
class Instruction:
    """One instruction in the intermediate representation."""

    a: int
    b: int
    c: int


class AssemblyError(ValueError):
    """Report an invalid assembly program with a useful location."""


SPECS = {
    "load_const": (4, 22, 5),
    "read_mem": (27, 5, 10),
    "write_mem": (6, 5, 10),
    "shift_left": (26, 5, 5),
}

HEADER = re.compile(r"^program:$")
ITEM = re.compile(r"^  - command: ([a-z_]+)$")
FIELD = re.compile(r"^    ([BC]): (0|[1-9][0-9]*)$")


def make_instruction(command: str, fields: dict, line: int) -> Instruction:
    """Check a YAML item and convert it to an instruction."""
    if command not in SPECS:
        raise AssemblyError(f"line {line}: unknown command {command!r}")
    if set(fields) != {"B", "C"}:
        raise AssemblyError(f"line {line}: both B and C are required")
    opcode, b_bits, c_bits = SPECS[command]
    for name, bits in (("B", b_bits), ("C", c_bits)):
        if fields[name] >= 1 << bits:
            raise AssemblyError(
                f"line {line}: {name} must fit in {bits} bits"
            )
    return Instruction(opcode, fields["B"], fields["C"])


def parse_text(text: str) -> list[Instruction]:
    """Parse the documented, deliberately small subset of YAML."""
    instructions = []
    command = None
    fields = {}
    item_line = 0
    header_seen = False
    for line_no, raw in enumerate(text.splitlines(), start=1):
        line = raw.split("#", 1)[0].rstrip()
        if not line:
            continue
        if not header_seen:
            if not HEADER.fullmatch(line):
                raise AssemblyError(f"line {line_no}: expected program:")
            header_seen = True
            continue
        item = ITEM.fullmatch(line)
        if item:
            if command is not None:
                instructions.append(
                    make_instruction(command, fields, item_line)
                )
            command, fields, item_line = item.group(1), {}, line_no
            continue
        field = FIELD.fullmatch(line)
        if field and command is not None:
            name, value = field.groups()
            if name in fields:
                raise AssemblyError(f"line {line_no}: duplicate {name}")
            fields[name] = int(value)
            continue
        raise AssemblyError(f"line {line_no}: invalid YAML assembly line")
    if not header_seen:
        raise AssemblyError("expected program:")
    if command is not None:
        instructions.append(make_instruction(command, fields, item_line))
    return instructions


def parse_file(path: Path) -> list[Instruction]:
    """Read a UTF-8 YAML program from disk."""
    try:
        return parse_text(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise AssemblyError(str(exc)) from exc
