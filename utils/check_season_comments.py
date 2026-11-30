#!/usr/bin/env python3
"""Check the base-table comments in data/wild/season_*_data.asm.

Seasons whose column is the "-, -" sentinel fall through to the base
Johto/Kanto/Orange table. The trailing comment on each row records what that
fallback actually is, so the file can be read without cross-referencing.
Comments drift; this checks them.

Also verifies that:
- every sentinel column really is omitted from the map's season mask, and vice
  versa (a column of real data in a season the mask does not list is dead);
- a map using a sentinel has exactly one base entry to fall through to;
- the row count matches the base table, so the comments can line up at all.

Usage:
    python3 utils/check_season_comments.py          # check, exit 1 on problems
    python3 utils/check_season_comments.py --fix    # rewrite stale comments

--fix only rewrites the trailing "; level, SPECIES" / "; rate" comments. It
never touches the season columns; if a base species changed, decide yourself
whether the seasonal columns should follow.
"""

import argparse
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEASONS = ["SPRING", "SUMMER", "AUTUMN", "WINTER"]

PAIRS = [
    ("data/wild/season_grass_data.asm", "grass",
     ["data/wild/johto_grass.asm", "data/wild/kanto_grass.asm",
      "data/wild/orange_grass.asm"]),
    ("data/wild/season_water_data.asm", "water",
     ["data/wild/johto_water.asm", "data/wild/kanto_water.asm",
      "data/wild/orange_water.asm"]),
]


def read_lines(path):
    with open(os.path.join(REPO, path)) as f:
        return f.read().split("\n")


def strip_comment(line):
    return line.split(";", 1)[0]


def base_tables(paths, kind, problems):
    """map id -> (path, rate, [(level, species), ...])."""
    out = {}
    for p in paths:
        if not os.path.exists(os.path.join(REPO, p)):
            continue
        cur = None
        for ln, line in enumerate(read_lines(p), 1):
            code = strip_comment(line).strip()
            m = re.match(rf"def_{kind}_wildmons\s+(\w+)", code)
            if m:
                cur = [m.group(1), p, ln, None, []]
                continue
            if cur is None:
                continue
            if code.startswith(f"end_{kind}_wildmons"):
                name, path, start, rate, mons = cur
                if name in out:
                    problems.append(
                        f"{path}:{start}: {name} also defined in {out[name][0]} "
                        f"-- only the first one is ever used")
                else:
                    out[name] = (path, rate, mons)
                cur = None
                continue
            m = re.match(r"db\s+(\d+)\s+percent", code)
            if m:
                cur[3] = int(m.group(1))
                continue
            m = re.match(r"dbw\s+(\d+)\s*,\s*(\w+)", code)
            if m:
                cur[4].append((int(m.group(1)), m.group(2)))
    return out


def mask_seasons(mask):
    """Seasons a def_season_* mask defines, e.g. 'ANYSEASON & ~SUMMER'."""
    s = mask.replace(" ", "")
    defined = set(SEASONS) if "ANYSEASON" in s else set()
    for season in SEASONS:
        if f"~{season}" in s:
            defined.discard(season)
        elif re.search(rf"(?<![~\w]){season}(?!\w)", s):
            defined.add(season)
    return defined


def set_comment(line, text):
    """Replace the text after ';' while keeping the comment's column."""
    code, _, comment = line.partition(";")
    lead = comment[:len(comment) - len(comment.lstrip())] or " "
    return f"{code};{lead}{text}"


def check(colpath, kind, basepaths, fix):
    problems = []
    base = base_tables(basepaths, kind, problems)
    lines = read_lines(colpath)
    changed = False

    entries = []
    cur = None
    for i, line in enumerate(lines):
        code = strip_comment(line).strip()
        m = re.match(rf"def_season_{kind}\s+(\w+)\s*,\s*(.*)", code)
        if m:
            cur = {"name": m.group(1), "mask": m.group(2), "line": i,
                   "rate": None, "rows": []}
            continue
        if cur is None:
            continue
        if code.startswith(f"end_season_{kind}"):
            entries.append(cur)
            cur = None
        elif code.startswith("seasonrate"):
            cur["rate"] = i
        elif code.startswith("seasonmon"):
            cur["rows"].append(i)

    if not entries:
        return [f"{colpath}: no def_season_{kind} entries found -- has the format changed?"]

    seen = {}
    for e in entries:
        name = e["name"]
        where = f"{colpath}:{e['line'] + 1}"
        if name in seen:
            problems.append(f"{where}: {name} already has a seasonal entry at line {seen[name]}")
        seen[name] = e["line"] + 1
        defined = mask_seasons(e["mask"])

        # sentinel <-> mask agreement, for the rate row and every mon row
        uses_sentinel = False
        for idx in ([e["rate"]] if e["rate"] is not None else []) + e["rows"]:
            code = strip_comment(lines[idx]).strip()
            toks = [t.strip() for t in code.split(None, 1)[1].split(",")]
            step = 1 if code.startswith("seasonrate") else 2
            label = "rate" if step == 1 else f"row {e['rows'].index(idx) + 1}"
            for si, s in enumerate(SEASONS):
                tok = toks[si * step] if si * step < len(toks) else ""
                sentinel = tok == "-"
                uses_sentinel |= sentinel
                if sentinel and s in defined:
                    problems.append(f"{colpath}:{idx + 1}: {name} {label}: {s} is the "
                                    f"sentinel but {s} IS in the mask")
                if not sentinel and s not in defined:
                    problems.append(f"{colpath}:{idx + 1}: {name} {label}: {s} has data but "
                                    f"{s} is NOT in the mask -- that column is dead")

        if name not in base:
            if uses_sentinel or defined != set(SEASONS):
                problems.append(f"{where}: {name} has no base table entry; a sentinel "
                                f"column would fall through to nothing")
            continue
        bpath, brate, bmons = base[name]

        if e["rate"] is None:
            problems.append(f"{where}: {name}: no seasonrate row")
        else:
            idx = e["rate"]
            m = re.search(r";\s*(\d+)\s*$", lines[idx])
            if not m or int(m.group(1)) != brate:
                said = m.group(1) if m else "nothing"
                problems.append(f"{colpath}:{idx + 1}: {name}: rate comment says {said}, "
                                f"{bpath} says {brate}")
                if fix:
                    lines[idx] = set_comment(lines[idx], str(brate))
                    changed = True

        if len(e["rows"]) != len(bmons):
            problems.append(f"{where}: {name}: {len(e['rows'])} seasonmon rows but {bpath} "
                            f"has {len(bmons)} -- the comment column cannot line up")
            continue
        for n, (idx, (blvl, bspc)) in enumerate(zip(e["rows"], bmons), 1):
            m = re.search(r";\s*(\d+)\s*,\s*(\w+)\s*$", lines[idx])
            if m and (int(m.group(1)), m.group(2)) == (blvl, bspc):
                continue
            said = f"{m.group(1)}, {m.group(2)}" if m else "nothing"
            problems.append(f"{colpath}:{idx + 1}: {name} row {n}: comment says {said} "
                            f"-- {bpath} says {blvl}, {bspc}")
            if fix:
                lines[idx] = set_comment(lines[idx], f"{blvl}, {bspc}")
                changed = True

    if changed:
        with open(os.path.join(REPO, colpath), "w") as f:
            f.write("\n".join(lines))
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--fix", action="store_true",
                    help="rewrite stale fallback comments from the base tables")
    args = ap.parse_args()

    problems = []
    for colpath, kind, basepaths in PAIRS:
        problems += check(colpath, kind, basepaths, args.fix)

    if not problems:
        print("Seasonal fallback comments match the base tables.")
        return 0

    if args.fix:
        rerun = []
        for colpath, kind, basepaths in PAIRS:
            rerun += check(colpath, kind, basepaths, False)
        fixed = len(problems) - len(rerun)
        print(f"Fixed {fixed} comment(s).")
        if fixed:
            print("Check whether the seasonal columns on those rows should follow the "
                  "base change.")
        problems = rerun
        if not problems:
            return 0
        print("\nNot fixable automatically:\n")
    else:
        print("Seasonal fallback comments are out of date:\n")

    for p in problems:
        print(f"  {p}")
    print(f"\n{len(problems)} problem(s).")
    if not args.fix:
        print("Run with --fix to rewrite the '; level, SPECIES' comments from the "
              "base tables.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
