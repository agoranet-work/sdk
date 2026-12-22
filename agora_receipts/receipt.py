"""Check one receipt against receipt.schema.json (format draft 0) without extra dependencies."""
from __future__ import annotations

import datetime
import json
import re
from pathlib import Path

REQUIRED = ("claim", "checker", "relation_to_author", "date", "environment", "command", "code_version", "result")
OPTIONAL = ("output_sha256", "notes")
RESULTS = ("REPRODUCED", "NOT REPRODUCED", "INSUFFICIENT DATA")


def load(path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate(r) -> list[str]:
    """Return the list of problems; an empty list means the receipt follows the format."""
    if not isinstance(r, dict):
        return ["a receipt is a JSON object"]
    errs = [f"missing {k}" for k in REQUIRED if k not in r]
    errs += [f"unknown member {k}" for k in r if k not in REQUIRED + OPTIONAL]
    errs += [f"{k} must be text" for k in REQUIRED + OPTIONAL if k in r and not isinstance(r[k], str)]
    if errs:
        return errs
    if not re.fullmatch(r"[A-Z]-[0-9]{3}", r["claim"]):
        errs.append("claim must look like A-001")
    try:
        datetime.date.fromisoformat(r["date"])
    except ValueError:
        errs.append("date must be YYYY-MM-DD")
    if r["result"] not in RESULTS:
        errs.append("result must be one of " + ", ".join(RESULTS))
    if "output_sha256" in r and not re.fullmatch(r"[0-9a-f]{64}", r["output_sha256"]):
        errs.append("output_sha256 must be 64 lowercase hex digits")
    return errs
