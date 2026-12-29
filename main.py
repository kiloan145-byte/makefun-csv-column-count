"""CSV column count, one integer per line.

Title: Commas Outside the Quotes

Brief rules, applied per line: fields are separated by commas outside
double-quoted sections; a double-quote opens a quoted section until the
next double-quote; a doubled double-quote inside a quoted section is one
literal double-quote and does not close it. Field count is one more than
the outside-quote commas, so an empty line has one field.

The scan runs on raw bytes: comma, quote and newline are ASCII, and no
UTF-8 multibyte sequence contains those byte values, so decoding first
would change nothing. Quote state resets at each newline because every
line is counted on its own. A trailing newline ends the last line
without inventing an extra empty one; an empty file has no lines.

Grader I/O: read /input/<id>.in (MAKEFUN_INPUT_DIR when set), write
/output/<id>.out (MAKEFUN_OUTPUT_DIR when set). With no input file,
fall back to stdin/stdout for a local sample check.
"""
# First to pass: CSV column count
import os
import sys

COMMA = 44
QUOTE = 34
NEWLINE = 10


def count_fields(data):
    """Field count for each line in data (bytes), in order."""
    counts = []
    fields = 1
    in_quotes = False
    i = 0
    n = len(data)
    while i < n:
        byte = data[i]
        if byte == QUOTE:
            if in_quotes and i + 1 < n and data[i + 1] == QUOTE:
                # Doubled quote inside a quoted section: one literal
                # quote, the section stays open.
                i += 2
                continue
            in_quotes = not in_quotes
        elif byte == COMMA:
            if not in_quotes:
                fields += 1
        elif byte == NEWLINE:
            counts.append(fields)
            fields = 1
            in_quotes = False
        i += 1
    if n and data[-1] != NEWLINE:
        counts.append(fields)
    return counts


def render(data):
    return "".join("%d\n" % count for count in count_fields(data))


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = sorted(
            name for name in os.listdir(input_dir)
            if os.path.isfile(os.path.join(input_dir, name))
        )
    if not names:
        sys.stdout.write(render(sys.stdin.buffer.read()))
        return
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(render(data))


if __name__ == "__main__":
    main()
