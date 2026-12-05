#!/usr/bin/env python3
"""Q187-NameVault — division name bank (names). Pure stdlib, offline, deterministic."""
import hashlib, json, os, sys
from pathlib import Path

WS = Path(os.environ.get("Q187_WS", Path.home() / "workspace"))

DIVS = None

def load_divisions():
    global DIVS
    if DIVS is None:
        src = WS / "q187x51"
        sys.path.insert(0, str(src))
        import divisions_data, divisions_data2, divisions_data3, divisions_data4
        DIVS = (divisions_data.DIVISIONS_A + divisions_data2.DIVISIONS_B
                + divisions_data3.DIVISIONS_C + divisions_data4.DIVISIONS_D)
    return DIVS

def names():
    return [d["name"] for d in load_divisions()]

def normalize(name):
    return "".join(ch for ch in name.lower() if ch.isalnum())

def check_name(candidate):
    bank = names()
    exact = candidate in bank
    lower = {x.lower() for x in bank}
    ci = candidate.lower() in lower
    norm = {normalize(x) for x in bank}
    nz = normalize(candidate) in norm
    return {"candidate": candidate, "exact": exact, "case_insensitive": ci,
            "normalized": nz, "free": not (exact or ci or nz)}

def run_checks():
    items = []
    bank = names()
    items.append(("bank holds exactly 9537 names", len(bank) == 9537))
    items.append(("bank names unique (exact)", len(set(bank)) == 9537))
    items.append(("bank names unique (case-insensitive)",
                  len({x.lower() for x in bank}) == 9537))
    items.append(("known name flagged as taken", check_name(bank[0])["exact"]))
    items.append(("case variant flagged", check_name(bank[0].upper())["case_insensitive"]))
    items.append(("fresh name is free", check_name("QuantumZzTestName-Lab")["free"]))
    items.append(("search finds QuantumAnnealer-Lab",
                  "QuantumAnnealer-Lab" in search("Annealer")))
    return items

def search(term):
    t = term.lower()
    return [x for x in names() if t in x.lower()]

def main(argv):
    mode = argv[1] if len(argv) > 1 else "checks"
    if mode == "checks":
        items = run_checks()
        ok = sum(1 for _, v in items if v)
        for label, v in items:
            print(("PASS " if v else "FAIL ") + label)
        print(f"CHECKS {ok}/{len(items)}")
        return 0 if ok == len(items) else 1
    if mode == "check":
        print(json.dumps(check_name(argv[2]), indent=1))
        return 0
    if mode == "search":
        hits = search(argv[2])
        print(f"{len(hits)} match(es) for {argv[2]!r}")
        for h in hits[:50]:
            print("  " + h)
        return 0
    if mode == "count":
        print(f"reserved names: {len(names())}")
        return 0
    print(__doc__)
    return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
