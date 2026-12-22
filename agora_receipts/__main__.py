"""python -m agora_receipts check FILE... | status DIR [--answered NAME ...]"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from .receipt import load, validate
from .status import status


def main(argv=None) -> int:
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) >= 2 and a[0] == "check":
        bad = 0
        for f in a[1:]:
            errs = validate(load(f))
            print(f"{f}: " + ("ok" if not errs else "; ".join(errs)))
            bad += bool(errs)
        return 1 if bad else 0
    if len(a) >= 2 and a[0] == "status":
        answered = set(a[a.index("--answered") + 1:]) if "--answered" in a else set()
        d = Path(a[1])
        rs = []
        for f in sorted(d.glob("*.json")):
            r = load(f)
            errs = validate(r)
            if errs:
                print(f"{f}: not counted: " + "; ".join(errs), file=sys.stderr)
                continue
            rs.append((f.name, r))
        print(json.dumps(status(rs, answered), indent=1))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
