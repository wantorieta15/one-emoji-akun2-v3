import os
import sys


def main():
    emoji = chr(0x1FA78)
    encoded = emoji.encode("utf-8")
    if len(encoded) != 4 or len(emoji) != 1:
        sys.stderr.write("entry must be exactly one 4-byte emoji\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    handle = open(target, "wb")
    try:
        handle.write(encoded)
    finally:
        handle.close()
    os.chmod(target, 0o644)
    return 0


sys.exit(main())
