"""Taste of Home: One Line, One Trick entry.

Writes exactly one original home recipe line to /output/entry.txt
(or $OUTPUT_PATH when set). Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "Mum's beef rendang turns dark, glossy and spoon-tender because she "
    "toasts grated coconut nut-brown and stirs it in last; Dad hovers "
    "with rice, insisting quality control needs three tastings."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    LINE.encode("utf-8")
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
