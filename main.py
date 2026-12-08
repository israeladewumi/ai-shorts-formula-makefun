"""Entry for the make.fun bounty 'Best AI Shorts Formula'.

The program writes one compact AI Shorts formula to entry.txt in
the output directory. The gate allows at most 280 characters, so
the formula is telegraphic: labelled H/C/R/T/S segments carry the
hook lock, caption system, retention beat map, tool chain and
series rule, with the example Short's testnet beats folded into
the retention timestamps. The hook line keeps the slept-overnight
premise and the first re-hook is spelled out so the second can
stay abbreviated. The text is fixed, so every run produces
byte-identical output.
"""

import os

ENTRY_PARTS = [
    "H0-2 alarm06:00+wallet up;'My AI farmed overnight-1 fail';",
    "loop:fail+$;",
    "C per-word Montserrat mid;$/time yellow=proof;",
    "R2-8 02:00 claim;8-14 03:30 swap rehook-cost;",
    "14-20 05:00 stake;20-25 RH-fail;25-30 $now+tmrwQ->alarm;",
    "T Kling1080x1920,11Labs1.05x,CapCut,cut2s;",
    "S locks set,swap fail",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 280

REQUIRED_FRAGMENTS = [
    "alarm06:00+wallet up",
    "'My AI farmed overnight-1 fail'",
    "loop:fail+$",
    "per-word Montserrat mid",
    "$/time yellow=proof",
    "02:00 claim",
    "03:30 swap rehook-cost",
    "05:00 stake",
    "RH-fail",
    "$now+tmrwQ->alarm",
    "Kling1080x1920",
    "11Labs1.05x",
    "CapCut,cut2s",
    "S locks set,swap fail",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 280 characters that is not
    only whitespace. The judge brief also wants a complete Shorts
    formula, so the hook frame and loop, the caption highlight
    rule, the three testnet beats, the payoff ending and the
    tool settings are checked here too.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if not text.isascii():
        raise ValueError("entry must stay plain ASCII")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
