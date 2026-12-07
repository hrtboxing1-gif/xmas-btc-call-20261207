#!/usr/bin/env python3
"""Entry for the make.fun bounty "Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast".

One job: place the best-reasoned Christmas Day BTC forecast into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only; no network, no files read from outside this repo.
"""
import os
import sys
from pathlib import Path

ENTRY = "Bitcoin trades near $48,100 on 7 December, up 9.6% on 6 December after touching $40,953 over the weekend, its lowest since January 2024, on fears AI could break encryption. That fear is overstated: no working attack exists. But ETF demand is not driving the bounce: US spot ETFs lost a record $6.2B in November and $1.4B in December through 4 December, including a $715.6M outflow on 3 December. The rebound is dip-buying and short-covering into thin year-end liquidity. Assumptions: the encryption scare stays a slow risk, and ETF selling slows. Call: $50,000 on Christmas Day, range $44,000-$55,000, 55% confidence. Wrong if BTC closes below $43,000 before 20 December or December ETF outflows pass $3B."
MIN_CHARS = 1
MAX_CHARS = 800


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_shape(text):
    """Gate-shaped checks: the sealed scorer needs UTF-8 text of 1-800 chars."""
    if not text.strip():
        fail("the entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        fail(f"the entry is {len(text)} characters; the gate allows {MIN_CHARS}-{MAX_CHARS}")


def check_content(text):
    """Second pass: the forecast must read as a finished analysis, not a draft.

    No template placeholders or filler words, it must end on a full stop,
    and it must carry the concrete drivers the judge weighs: the price level,
    the ETF flow figures and the dated weekend low.
    """
    banned = ["{", "}", "TODO", "FIXME", "lorem", "placeholder", "XXX", "TBD"]
    for token in banned:
        if token in text:
            fail(f"the entry contains forbidden filler text: {token!r}")
    if not text.endswith("."):
        fail("the entry must end with a full stop")
    for anchor in ("$48,100", "$40,953", "$6.2B", "$715.6M", "Christmas Day"):
        if anchor not in text:
            fail(f"the entry lost a required figure or anchor: {anchor}")
    words = text.split()
    if len(words) < 50:
        fail(f"the entry is only {len(words)} words; too thin to reason from")


def check_call(text):
    """Third pass: the call itself must be complete and falsifiable.

    The judge's brief weighs a single headline price plus a range, a stated
    confidence, the assumptions behind it and the events that would prove it
    wrong. If any of those four is missing, the entry hedges into vagueness.
    """
    for anchor in ("$50,000", "$44,000-$55,000", "55% confidence"):
        if anchor not in text:
            fail(f"the entry lost part of its call: {anchor}")
    if "Assumptions:" not in text:
        fail("the entry does not state its assumptions")
    if "Wrong if" not in text:
        fail("the entry does not state what would prove it wrong")
    if text.count("Call:") != 1:
        fail("the entry must carry exactly one headline call")


def main():
    check_shape(ENTRY)
    check_content(ENTRY)
    check_call(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        fail("the file just written does not round-trip")
    shipped = Path(__file__).resolve().parent / "entry.txt"
    if shipped.read_text(encoding="utf-8") != ENTRY:
        fail("entry.txt shipped in this repository does not match the forecast")
    print(f"wrote the {len(ENTRY)}-character forecast to {target}")


if __name__ == "__main__":
    main()
