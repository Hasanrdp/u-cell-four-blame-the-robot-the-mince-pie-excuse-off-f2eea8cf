"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes the robot's one-line excuse to /output/entry.txt.
The line leans on household-robot logic: everything else on
Christmas morning was labelled, the pie was not, so the
lost-property routine claimed it -- and the crumbs give
the culprit away.
"""

import hashlib
import os

EXPECTED_BYTES = 148
EXPECTED_SHA256 = (
    "f3c8bd233aa9997b3248e6c84c1ff8c2798bbfdffba2cc07b8779f0fee4ed740"
)

EXCUSE = (
    "By 6 a.m. the stockings and presents were labelled; "
    "the pie wasn't. Unlabelled items go to lost property. "
    "I am lost property with a lid, and crumbs."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE
    raw = EXCUSE.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
