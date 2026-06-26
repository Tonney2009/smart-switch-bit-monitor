"""
My Smart Switch Bit Monitor

Each bit in a number is treated as a smart home switch (ON=1, OFF=0).
This script provides utilities to inspect and manipulate bits using bitwise
operators, masks, and helpers suitable for teaching students.

Usage:
- Run `python main.py demo` to run the demo and examples.
- Run `python main.py` to use the interactive monitor.

Functions:
- get_bit, set_bit, clear_bit, toggle_bit
- apply_mask, switches_on
- print_switches: display a human-friendly view of bits as switches
"""

from typing import List
import sys


def format_binary(value: int, bits: int) -> str:
    return format(value, f'0{bits}b')


def get_bit(value: int, bit_index: int) -> int:
    """Return 1 if the bit at bit_index is set, otherwise 0.
    bit_index: 0 is least-significant bit (LSB).
    """
    if bit_index < 0:
        raise ValueError("bit_index must be non-negative")
    return (value >> bit_index) & 1


def set_bit(value: int, bit_index: int) -> int:
    """Return value with bit_index set to 1."""
    return value | (1 << bit_index)


def clear_bit(value: int, bit_index: int) -> int:
    """Return value with bit_index cleared to 0."""
    return value & ~(1 << bit_index)


def toggle_bit(value: int, bit_index: int) -> int:
    """Flip the bit at bit_index."""
    return value ^ (1 << bit_index)


def apply_mask(value: int, mask: int) -> int:
    """Return value & mask (useful to extract selected switches)."""
    return value & mask


def switches_on(value: int, bits: int) -> List[int]:
    """Return a list of bit indices that are ON (1)."""
    return [i for i in range(bits) if get_bit(value, i) == 1]


def print_switches(value: int, bits: int = 8) -> None:
    """Print a human-friendly view showing bit index, switch label, and state."""
    b = format_binary(value, bits)[::-1]  # LSB first for display
    print(f"Value: {value}  (binary {format_binary(value, bits)})")
    print("Index : ", end="")
    for i in range(bits):
        print(f"{i:>2}", end=" ")
    print()
    print("State : ", end="")
    for ch in b:
        print(f" {ch}", end="")
    print()
    print("ON bits: ", switches_on(value, bits))


def parse_int_or_binary(s: str) -> int:
    s = s.strip()
    if s.startswith("0b"):
        return int(s, 2)
    if set(s) <= {"0", "1"}:
        # treat as binary if only 0/1 chars
        return int(s, 2)
    return int(s, 0)


def demo() -> None:
    print("=== My Smart Switch Bit Monitor — Demo ===")
    bits = 8
    value = 0b01011010
    print_switches(value, bits)

    print('\nSetting switch 0 (LSB) ON:')
    value = set_bit(value, 0)
    print_switches(value, bits)

    print('\nClearing switch 4:')
    value = clear_bit(value, 4)
    print_switches(value, bits)

    print('\nToggling switch 7:')
    value = toggle_bit(value, 7)
    print_switches(value, bits)

    print('\nUsing a mask to extract switches (mask 0b11110000):')
    mask = 0b11110000
    extracted = apply_mask(value, mask)
    print(f"Mask: {format_binary(mask, bits)} -> Extracted value: {format_binary(extracted, bits)}")
    print_switches(extracted, bits)

    print('\nDemo complete.')


def interactive(bits: int = 8) -> None:
    value = 0
    help_text = ("Commands:\n"
                 "  show                - display current switches\n"
                 "  set <i>             - set switch i (0 = LSB)\n"
                 "  clear <i>           - clear switch i\n"
                 "  toggle <i>          - toggle switch i\n"
                 "  mask <binary|int>   - apply mask and show extracted value\n"
                 "  value <int|bin>     - set current value directly\n"
                 "  demo                - run demo examples\n"
                 "  bits <n>            - change display bit-width (default 8)\n"
                 "  help                - show this help\n"
                 "  quit                - exit\n")
    print("My Smart Switch Bit Monitor — interactive mode. Type 'help'.")

    while True:
        try:
            line = input('> ').strip()
        except (EOFError, KeyboardInterrupt):
            print('\nExiting.')
            break
        if not line:
            continue
        parts = line.split()
        cmd = parts[0].lower()
        if cmd == 'help':
            print(help_text)
        elif cmd == 'show':
            print_switches(value, bits)
        elif cmd == 'set' and len(parts) >= 2:
            idx = int(parts[1])
            value = set_bit(value, idx)
            print_switches(value, bits)
        elif cmd == 'clear' and len(parts) >= 2:
            idx = int(parts[1])
            value = clear_bit(value, idx)
            print_switches(value, bits)
        elif cmd == 'toggle' and len(parts) >= 2:
            idx = int(parts[1])
            value = toggle_bit(value, idx)
            print_switches(value, bits)
        elif cmd == 'mask' and len(parts) >= 2:
            mask = parse_int_or_binary(parts[1])
            extracted = apply_mask(value, mask)
            print(f"Mask: {format_binary(mask, bits)} -> Extracted: {format_binary(extracted, bits)}")
            print_switches(extracted, bits)
        elif cmd == 'value' and len(parts) >= 2:
            value = parse_int_or_binary(parts[1])
            print_switches(value, bits)
        elif cmd == 'demo':
            demo()
        elif cmd == 'bits' and len(parts) >= 2:
            bits = int(parts[1])
            print(f"Display bits set to {bits}")
        elif cmd == 'quit' or cmd == 'exit':
            print('Bye')
            break
        else:
            print("Unknown command. Type 'help'.")


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1].lower() in ('demo', '--demo'):
        demo()
    else:
        try:
            interactive()
        except Exception as e:
            print(f"Error: {e}")
