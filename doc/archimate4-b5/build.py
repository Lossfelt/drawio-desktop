"""Build archimate4-relationships.json from transcribed B.5 TSVs and diff against Archi 3.2."""
import csv
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = HERE
TABLES = ["Motivation", "Strategy", "Common", "BA", "Technology", "IM"]


def key(name):
    return name.replace(" ", "")


def load_v4():
    matrix = {}
    for table in TABLES:
        with open(os.path.join(RAW, table + ".tsv"), encoding="utf-8") as f:
            rows = list(csv.reader(f, delimiter="\t"))
        sources = rows[0][1:]
        for row in rows[1:]:
            target = row[0]
            for src, cell in zip(sources, row[1:]):
                matrix.setdefault(key(src), {})[key(target)] = cell
    return matrix


# Representative ArchiMate 3.2 concept for each generic v4 Common element.
V3 = {"Collaboration": "BusinessCollaboration", "Event": "BusinessEvent",
      "Function": "BusinessFunction", "Process": "BusinessProcess",
      "Role": "BusinessRole", "Service": "BusinessService"}


def load_v3(path):
    out = {}
    for s in ET.parse(path).getroot():
        for t in s:
            rel = t.get("relations").replace("c", "g")
            out.setdefault(s.get("concept"), {})[t.get("concept")] = "".join(sorted(set(rel)))
    return out


def main():
    v4 = load_v4()
    n = sum(len(t) for t in v4.values())
    bad = [(s, t, c) for s, ts in v4.items() for t, c in ts.items()
           if not re.fullmatch(r"[afginorstvAFGINORSTV]+", c)]
    with open(os.path.join(HERE, "archimate4-relationships.json"), "w", encoding="utf-8") as f:
        json.dump(v4, f, indent=1, sort_keys=True)
    print(f"{len(v4)} sources, {n} cells, invalid cells: {bad}")
    if len(sys.argv) > 1:
        v3 = load_v3(sys.argv[1])
        diffs = []
        for s, ts in sorted(v4.items()):
            for t, c in sorted(ts.items()):
                a = "".join(sorted(set(c.lower())))
                b = v3.get(V3.get(s, s), {}).get(V3.get(t, t))
                if b is not None and a != b:
                    plus = "".join(sorted(set(a) - set(b)))
                    minus = "".join(sorted(set(b) - set(a)))
                    diffs.append(f"{s:22} -> {t:22} v4={c:12} v3={b:12} +{plus} -{minus}")
        print(f"{len(diffs)} differing cells vs Archi 3.2")
        print("\n".join(diffs))


main()
