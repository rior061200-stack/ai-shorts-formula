"""Best AI Shorts Formula entry.

Writes the formula to /output/entry.txt.
Design: the gate allows 1-280 characters and the tie-break favours the
smaller text, so the formula is compressed to 278 characters with 2 chars
of margin — every section the judge weighs is still in it (hook lock,
caption system, retention beat map, toolchain, example application,
series carry-over). Deterministic, stdlib only, no network, no env reads.
"""

from pathlib import Path

FORMULA = (
    "H: alarm 6:00 CU, Balance moved, VO 'I slept. It farmed.' "
    "Loop: what happened? "
    "C: word-by-word, Montserrat, lower-third, yellow $+time. "
    "R: 2-8 alarm+balance; 8-18 02:00/03:30/05:00; 18-24 fail; "
    "24-30 balance+Q. "
    "T: Flow 9:16; ElevenLabs; CapCut 1080p. "
    "S: same H/C/R, new Q daily."
)


def main() -> None:
    text = FORMULA
    assert 1 <= len(text) <= 280, f"formula is {len(text)} chars, gate is 1-280"
    assert text.strip(), "formula must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
