#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call to /output/entry.txt: a definite Bitcoin
price for 00:00 UTC on 8 December 2026, plus one sentence of reasoning.
Deterministic, stdlib only, no network, no secrets, no trading.

The call (checked against live market data on 2026-12-06 ~04:25 UTC):
BTC traded near $44,200 after a 27% weekly washout (Dec 3 close $52,853
-> Dec 4 close $45,500 -> Dec 5 close $45,028, intraday low $40,800).
The call below says the washout exhausts sellers and a reclaim of the
$45,400 breakdown level triggers short-covering into 8 December.
The text is 255 characters, inside the gate's 1-280 character window.
"""

import os
from pathlib import Path

CALL = (
    "Bitcoin: $47,850 at 00:00 UTC on 8 December 2026. "
    "After a 27% weekly washout to a $40,800 low, forced sellers are exhausted, "
    "dip-buyers defend $43,000, and reclaiming the $45,400 breakdown level "
    "triggers short-covering that lifts BTC about 8% in two days."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = CALL
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-280")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        raise SystemExit("round-trip mismatch reading entry.txt back")
    print(f"wrote {target} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
