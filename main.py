"""Entry for the make.fun Bitcoin-next-Friday bounty.

Angle: one number needs one mechanism, and the mechanism chosen is
expiry gravity rather than momentum.  Friday 18 December is quad
witching, when index futures, index options, stock options, and
single-stock futures expire together; hedging flows around a round
$50k strike cluster tend to pin spot toward that cluster into the
close.  The call of $49,850 sits just under the pin, close enough
to respect the pull without pretending spot must tag the strike.

The second leg is positioning: the 10 December CPI dip to $46,693
already flushed weak longs, so the path up is not crowded with
trapped buyers waiting to sell the bounce.  A forecast that cannot
be wrong is worthless, so the line names its invalidation plainly:
if Coinbase loses $46,900 before Tuesday's 8:30 a.m. ET PPI print,
the pinning thesis is dead and the number should be discarded.
"""

import os
import sys
from pathlib import Path

ENTRY = "$49,850 next Friday: Dec 18 quad-witching pinning pulls spot toward the $50k strike cluster, and the Dec 10 CPI dip to $46,693 already flushed the weak longs; wrong if Coinbase loses $46,900 before Tuesday's 8:30 a.m. ET PPI."
EXPECTED_CHARS = 225

MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"


def validate_entry(text: str) -> str:
    """Return the entry unchanged after checking the brief's limits."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned, "entry must stay on one line"
    assert len(cleaned) <= MAX_CHARS, (
        f"entry is {len(cleaned)} chars, over the {MAX_CHARS} limit"
    )
    assert len(cleaned) == EXPECTED_CHARS, "entry text drifted from final"
    assert cleaned.startswith("$49,850"), "price call must lead the line"
    return cleaned


def output_path() -> Path:
    """Resolve where the platform expects the entry file."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / OUTPUT_NAME


def write_entry(text: str, destination: Path) -> Path:
    """Write the validated entry, creating the output folder first."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    return destination


def main() -> int:
    entry = validate_entry(ENTRY)
    destination = write_entry(entry, output_path())
    print(f"wrote {len(entry)} chars to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
