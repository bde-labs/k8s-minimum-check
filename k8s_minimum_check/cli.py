"""Check a saved integer against a lower bound."""

import sys


_ALLOWED = frozenset(b"abcdefghijklmnopqrstuvwxyz0123456789- ")
_MINIMUM = -9223372036854775808
_MAXIMUM = 18446744073709551615


def integer(part):
    """Parse a canonical integer in the supported range, or return None."""
    digits = part[1:] if part.startswith(b"-") else part
    if not digits or len(digits) > 20 or any(c < 48 or c > 57 for c in digits):
        return None
    if (len(digits) > 1 and digits[0] == 48) or part == b"-0":
        return None
    value = int(part)
    return value if _MINIMUM <= value <= _MAXIMUM else None


def read_record(stream):
    """Read and evaluate at most one bounded record from a binary stream."""
    data = stream.read(257)
    if len(data) > 256:
        return "bad-line"
    if data.endswith(b"\n"):
        data = data[:-1]
        if data.endswith(b"\r"):
            data = data[:-1]
    if any(c not in _ALLOWED for c in data):
        return "bad-line"
    parts = data.split(b" ")
    if len(parts) != 2:
        return "bad-line"
    bound = integer(parts[1])
    if bound is None:
        return "bad-line"
    if parts[0] == b"absent":
        return "ok"
    value = integer(parts[0])
    if value is None:
        return "bad-line"
    if value < bound:
        return "must be greater than or equal to " + parts[1].decode("ascii")
    return "ok"


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print("usage: k8s-minimum-check FILE", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1], "rb") as stream:
            result = read_record(stream)
    except OSError:
        print("unreadable", file=sys.stderr)
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
