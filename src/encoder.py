"""Encode UVM instructions as four-byte little-endian machine words."""

from src.assembler import Instruction, LOAD_CONST_OPCODE


def encode_instruction(instruction: Instruction) -> bytes:
    """Place A, B and C in their specified bit positions."""
    c_shift = 27 if instruction.a == LOAD_CONST_OPCODE else 10
    word = instruction.a | (instruction.b << 5)
    word |= instruction.c << c_shift
    return word.to_bytes(4, byteorder="little")


def encode_program(instructions: list[Instruction]) -> bytes:
    """Concatenate encoded instructions in source order."""
    return b"".join(encode_instruction(item) for item in instructions)
