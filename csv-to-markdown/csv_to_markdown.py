"""Convert a CSV file into a GitHub-flavored Markdown table."""

import argparse
import csv
import sys


def escape_cell(value):
    """Escape pipe characters and line breaks so the cell stays valid Markdown."""
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = value.replace("\n", "<br>")
    return value.replace("|", "\\|")


def render_table(rows):
    """Return a Markdown table string for the given list of CSV rows."""
    rows = [row for row in rows if row]
    if not rows:
        return ""

    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]

    lines = []
    for index, row in enumerate(rows):
        cells = [escape_cell(cell) for cell in row]
        lines.append("| " + " | ".join(cells) + " |")
        if index == 0:
            lines.append("| " + " | ".join(["---"] * width) + " |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Convert a CSV file to a Markdown table."
    )
    parser.add_argument("csv_file", help="Path to the CSV file to convert")
    args = parser.parse_args()

    try:
        with open(args.csv_file, newline="", encoding="utf-8") as csv_file:
            rows = list(csv.reader(csv_file))
    except (OSError, csv.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    table = render_table(rows)
    if table:
        print(table)
    return 0


if __name__ == "__main__":
    sys.exit(main())
