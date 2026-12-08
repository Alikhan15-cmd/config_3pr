"""Checks for the specification's intermediate representation."""

import unittest

from src.assembler import AssemblyError, Instruction, parse_text


PROGRAM = """program:
  - command: load_const
    B: 354
    C: 11
  - command: read_mem
    B: 3
    C: 288
  - command: write_mem
    B: 13
    C: 24
  - command: shift_left
    B: 5
    C: 28
"""


class AssemblyTests(unittest.TestCase):
    """Verify every example and reject invalid fields."""

    def test_specification_fields(self):
        """Translate all four supplied commands to A, B and C."""
        self.assertEqual(
            parse_text(PROGRAM),
            [
                Instruction(4, 354, 11),
                Instruction(27, 3, 288),
                Instruction(6, 13, 24),
                Instruction(26, 5, 28),
            ],
        )

    def test_rejects_out_of_range_field(self):
        """Keep values within the bit widths in the specification."""
        source = "program:\n  - command: read_mem\n    B: 32\n    C: 0\n"
        with self.assertRaisesRegex(AssemblyError, "B must fit"):
            parse_text(source)

    def test_rejects_duplicate_field(self):
        """Avoid silently replacing an operand."""
        source = "program:\n  - command: read_mem\n    B: 1\n    B: 2\n"
        with self.assertRaisesRegex(AssemblyError, "duplicate B"):
            parse_text(source)


if __name__ == "__main__":
    unittest.main()
