import copy

from agora_receipts import status, validate

GOOD = {"claim": "A-005", "checker": "N. N.", "relation_to_author": "none", "date": "2026-12-13",
        "environment": "Linux", "command": "make eval", "code_version": "abc1234", "result": "REPRODUCED"}


def test_good_receipt():
    assert validate(GOOD) == []


def test_problems():
    r = copy.deepcopy(GOOD); r["result"] = "OK"; r["date"] = "13.12.2026"; r["extra"] = "x"
    assert validate(r) == ["unknown member extra"]
    del r["extra"]
    assert validate(r) == ["date must be YYYY-MM-DD", "result must be one of REPRODUCED, NOT REPRODUCED, INSUFFICIENT DATA"]
    assert validate({"claim": "A-1"})[0] == "missing checker"


def test_status_rules():
    author = dict(GOOD, relation_to_author="author")
    failed = dict(GOOD, result="NOT REPRODUCED")
    assert status([("a.json", author)])["status"] == "AUTHOR ONLY"
    assert status([("a.json", author), ("b.json", GOOD), ("c.json", GOOD)])["status"] == "INDEPENDENTLY REPRODUCED (2)"
    assert status([("b.json", GOOD), ("f.json", failed)])["status"] == "DISPUTED"
    assert status([("b.json", GOOD), ("f.json", failed)], {"f.json"})["status"] == "INDEPENDENTLY REPRODUCED (1)"


def test_relations():
    assert status([("d.json", dict(GOOD, relation_to_author="none (no employment or funding)"))])["status"] == "INDEPENDENTLY REPRODUCED (1)"
    assert status([("i.json", dict(GOOD, relation_to_author="external reviewer"))])["status"] == "INDEPENDENTLY REPRODUCED (1)"
    s = status([("c.json", dict(GOOD, relation_to_author="colleague of the author"))])
    assert s["status"] == "AUTHOR ONLY" and s["relation_to_decide"] == ["c.json"]
