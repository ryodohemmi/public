# SPDX-License-Identifier: Apache-2.0
"""Verify a local transcription against the reference snapshot. Never fetch source files."""
import argparse
import csv
import hashlib
import io
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGETS = {
    "europa": ("figures/source/Europa.csv", "21d534331702a33195d6f5a916aa91360e261cdc535084915f07e6ca3e08e007"),
    "s8": ("tables/source/TableS8.csv", "71a9a4caff62eda262ca8c5262754c75888a79723b2f9e7d91a2335622a6cbf2"),
}


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.reader(stream))


def restore(kind, path):
    name, digest = TARGETS[kind]
    target = ROOT / name
    expected = read(target.with_suffix(".input.csv"))
    data = read(path)
    fixed = 1 if kind == "europa" else 2
    if len(data) != len(expected) or data[0] != expected[0]:
        raise ValueError("Preserve the CSV header and the number of rows.")
    for i, row in enumerate(data[1:], 1):
        if len(row) != len(expected[i]) or row[:fixed] != expected[i][:fixed]:
            raise ValueError(f"Unexpected labels or column count on line {i+1}.")
        for j in range(fixed, len(row)):
            num = Decimal(row[j].strip())
            if not num.is_finite() or num < 0 or num > 100000:
                raise ValueError("Expect nonnegative measurements in the specified units.")
            if kind == "europa":
                text = format(num, ".2f" if j == 1 else ".1f")
                prefix = ""
            else:
                text = format(num, ".2f" if i <= 4 else ".3f")
                prefix = "RMS " if i <= 4 else "MAD "
            if Decimal(text) != num:
                raise ValueError(f"Check the printed precision on line {i+1}.")
            row[j] = prefix + text
    stream = io.StringIO(newline="")
    csv.writer(stream, lineterminator="\n" if kind == "europa" else "\r\n").writerows(data)
    # The original Europa file ends with CRLF after LF-delimited rows.
    blob = ((stream.getvalue()[:-1] + "\r\n").encode() if kind == "europa"
            else stream.getvalue().encode("utf-8-sig"))
    if hashlib.sha256(blob).hexdigest() != digest:
        raise ValueError("Values differ from the reference snapshot. Check INPUTS.md and the source tables.")
    with target.open("xb") as fp:
        fp.write(blob)
    print("Local comparison matched the reference snapshot:", name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=TARGETS)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    try:
        restore(args.kind, args.csv_path)
    except (ValueError, OSError, InvalidOperation) as exc:
        parser.error(str(exc) + " No existing file was replaced.")

