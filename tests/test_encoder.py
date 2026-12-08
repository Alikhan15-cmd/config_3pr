"""Checks for machine code and the assembler output file."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from src.assembler import parse_file
from src.cli import main
from src.encoder import encode_program


EXAMPLE = Path("examples/specification.yaml")
EXPECTED = bytes.fromhex(
    "44 2c 00 58 7b 80 04 00 a6 61 00 00 ba 70 00 00"
)


class EncoderTests(unittest.TestCase):
    """Compare all four specification byte sequences exactly."""

    def test_specification_bytes(self):
        """Encode every example as a four-byte little-endian word."""
        self.assertEqual(encode_program(parse_file(EXAMPLE)), EXPECTED)

    def test_cli_writes_binary_and_reports_size(self):
        """Exercise the complete source-to-file command-line path."""
        with TemporaryDirectory() as directory:
            output = Path(directory) / "program.bin"
            screen = StringIO()
            with redirect_stdout(screen):
                result = main([str(EXAMPLE), str(output), "--test"])
            self.assertEqual(result, 0)
            self.assertEqual(output.read_bytes(), EXPECTED)
            self.assertIn("Binary size: 16 bytes", screen.getvalue())
            self.assertIn("0x44, 0x2C, 0x00, 0x58", screen.getvalue())
            self.assertIn("0xBA, 0x70, 0x00, 0x00", screen.getvalue())


if __name__ == "__main__":
    unittest.main()
