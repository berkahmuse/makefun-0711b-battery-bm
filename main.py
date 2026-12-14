# SPDX-License-Identifier: MIT
"""Deterministic entry: a battery at 3% delivers its verdict.

The joke is one specific, recognisable choice -- running a hotspot
for three coworkers all day -- so the line needs no setup beyond it.
Standard library only; the same bytes are written on every run.
"""

LINE = (
    "At 3%: you hotspotted three coworkers all day. "
    "Being everyone's free Wi-Fi isn't generosity, it's my funeral."
)


def main() -> None:
    payload = LINE + "\n"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)


if __name__ == "__main__":
    main()
