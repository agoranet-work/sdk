"""Derive a claim's status from its receipts, by the rules published on agoranet.work.

AUTHOR ONLY: only the author has reproduced it.
INDEPENDENTLY REPRODUCED (n): n receipts from people not connected to the author, and no unresolved failure.
DISPUTED: at least one NOT REPRODUCED receipt that the author has not answered with a published correction.

Whether a correction answers a failure is not in the receipt; pass the file names of
answered receipts in `answered`.
"""
from __future__ import annotations


INDEPENDENT_ROLES = ("external reviewer",)


def independent(r: dict):
    """True for "none" (also "none (...)" with an explanation) and for the role of external
    reviewer; False for "author"; None for any other stated relation, which an editor decides."""
    rel = r.get("relation_to_author", "").strip().lower()
    if rel == "author":
        return False
    if rel == "none" or rel.startswith("none ") or rel in INDEPENDENT_ROLES:
        return True
    return None


def status(receipts: list[tuple[str, dict]], answered: set[str] = frozenset()) -> dict:
    failed = [n for n, r in receipts if r.get("result") == "NOT REPRODUCED" and n not in answered]
    indep = [n for n, r in receipts if r.get("result") == "REPRODUCED" and independent(r) is True]
    review = [n for n, r in receipts if independent(r) is None]
    if failed:
        state = "DISPUTED"
    elif indep:
        state = f"INDEPENDENTLY REPRODUCED ({len(indep)})"
    else:
        state = "AUTHOR ONLY"
    return {"status": state, "independent_reproduced": indep, "unanswered_failures": failed,
            "relation_to_decide": review,
            "receipts": len(receipts)}
