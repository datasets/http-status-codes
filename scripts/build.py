"""Build the HTTP status code and HTTP method registries from IANA:
  https://www.iana.org/assignments/http-status-codes/http-status-codes-1.csv
  https://www.iana.org/assignments/http-methods/methods.csv
Unassigned ranges are left out of the status codes. Writes data/status-codes.csv and data/methods.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
STATUS = "https://www.iana.org/assignments/http-status-codes/http-status-codes-1.csv"
METHODS = "https://www.iana.org/assignments/http-methods/methods.csv"
CLASSES = {"1": "Informational", "2": "Successful", "3": "Redirection", "4": "Client error", "5": "Server error"}


def fetch(url):
    text = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read().decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(text)))


def main():
    codes = []
    for r in fetch(STATUS):
        v, desc = r["Value"].strip(), " ".join(r["Description"].split())
        if desc == "Unassigned":  # ranges such as 105-199, and a few single codes
            assert v.isdigit() or re.fullmatch(r"\d+-\d+", v), r
            continue
        assert v.isdigit(), r
        status = "unused" if desc == "(Unused)" else "temporary" if "TEMPORARY" in desc else "assigned"
        name = re.sub(r"\s*\(TEMPORARY.*\)$", "", desc) if status == "temporary" else desc
        codes.append([int(v), name, f"{v[0]}xx", CLASSES[v[0]], status, " ".join(r["Reference"].split())])
    assert len(codes) > 60 and len({c[0] for c in codes}) == len(codes), len(codes)
    with open(ROOT / "data" / "status-codes.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "description", "class", "class_name", "status", "reference"])
        w.writerows(codes)
    methods = [[r["Method Name"].strip(), r["Safe"].strip(), r["Idempotent"].strip(), " ".join(r["Reference"].split())] for r in fetch(METHODS)]
    assert len(methods) > 35 and all(m[1] in ("yes", "no") and m[2] in ("yes", "no") for m in methods), methods[:2]
    with open(ROOT / "data" / "methods.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["method", "safe", "idempotent", "reference"])
        w.writerows(methods)
    print(f"{len(codes)} status codes, {len(methods)} methods")


if __name__ == "__main__":
    main()
