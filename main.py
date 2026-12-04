import os
import sys


CODEPOINT = 0x1FA78
EXPECTED_BYTES = b"\xf0\x9f\xa9\xb8"


def encode_entry():
    emoji = chr(CODEPOINT)
    encoded = emoji.encode("utf-8")
    if encoded != EXPECTED_BYTES or len(emoji) != 1:
        raise ValueError("entry must be exactly one 4-byte emoji")
    return encoded


def write_entry(encoded):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(encoded)
    os.chmod(target, 0o644)


def main():
    try:
        encoded = encode_entry()
    except ValueError as exc:
        sys.stderr.write(str(exc) + "\n")
        return 1
    write_entry(encoded)
    return 0


if __name__ == "__main__":
    sys.exit(main())
