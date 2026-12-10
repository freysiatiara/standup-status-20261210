#!/usr/bin/env python3
import os

TEXT = (
    "Shipped nightly reconciliation of 1.2M rows; variance $0.03. "
    "Working: explaining the 3 cents to Finance. "
    "Blocked: Finance wants a meeting. With me."
)


def main():
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in TEXT or "#" in TEXT or TEXT != TEXT.strip():
        raise ValueError("entry must be one clean line")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
