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
    check_season_comments.py            check only, exit 1 on problems
    check_season_comments.py --fix      base tables -> comments
    check_season_comments.py --to-base  comments -> base tables
    check_season_comments.py --sync     per row, whichever side changed since
                                        git HEAD wins; both changed = conflict

None of the modes touch the season columns themselves.
"""

import argparse
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEASONS = ["SPRING", "SUMMER", "AUTUMN", "WINTER"]
SPECIES_FILE = "constants/pokemon_constants.asm"

PAIRS = [
    ("data/wild/season_grass_data.asm", "grass",
     ["data/wild/johto_grass.asm", "data/wild/kanto_grass.asm",
      "data/wild/orange_grass.asm"]),
    ("data/wild/season_water_data.asm", "water",
     ["data/wild/johto_water.asm", "data/wild/kanto_water.asm",
      "data/wild/orange_water.asm"]),
]


class Files:
    """Line lists for the working tree, edited in place and written on save()."""

    def __init__(self):
        self.lines = {}
        self.dirty = set()

    def get(self, path):
        if path not in self.lines:
            full = os.path.join(REPO, path)
            if not os.path.exists(full):
                return None
            with open(full) as f:
                self.lines[path] = f.read().split("\n")
        return self.lines[path]

    def set(self, path, idx, text):
        self.lines[path][idx] = text
        self.dirty.add(path)

    def save(self):
        for path in sorted(self.dirty):
            with open(os.path.join(REPO, path), "w") as f:
                f.write("\n".join(self.lines[path]))
        return sorted(self.dirty)


class HeadFiles:
    """Same interface as Files.get, reading from git HEAD."""

    def __init__(self):
        self.cache = {}

    def get(self, path):
        if path not in self.cache:
            r = subprocess.run(["git", "-C", REPO, "show", f"HEAD:{path}"],
                               capture_output=True, text=True)
            self.cache[path] = r.stdout.split("\n") if r.returncode == 0 else None
        return self.cache[path]


def strip_comment(line):
    return line.split(";", 1)[0]


def parse_base(files, paths, kind, problems=None):
    """map id -> {path, rate, rate_line, mons: [(level, species, line)]}."""
    out = {}
    for p in paths:
        lines = files.get(p)
        if lines is None:
            continue
        cur = None
        for i, line in enumerate(lines):
            code = strip_comment(line).strip()
            m = re.match(rf"def_{kind}_wildmons\s+(\w+)", code)
            if m:
                cur = {"name": m.group(1), "path": p, "start": i,
                       "rate": None, "rate_line": None, "mons": []}
                continue
            if cur is None:
                continue
            if code.startswith(f"end_{kind}_wildmons"):
                name = cur["name"]
                if name in out:
                    if problems is not None:
                        problems.append(
                            f"{p}:{cur['start'] + 1}: {name} also defined in "
                            f"{out[name]['path']} -- only the first one is ever used")
                else:
                    out[name] = cur
                cur = None
                continue
            m = re.match(r"db\s+(\d+)\s+percent", code)
            if m:
                cur["rate"], cur["rate_line"] = int(m.group(1)), i
                continue
            m = re.match(r"dbw\s+(\d+)\s*,\s*(\w+)", code)
            if m:
                cur["mons"].append((int(m.group(1)), m.group(2), i))
    return out


def parse_season(files, colpath, kind):
    """List of seasonal entries with their rate/mon line indices and comments."""
    lines = files.get(colpath)
    if lines is None:
        return []
    entries, cur = [], None
    for i, line in enumerate(lines):
        code = strip_comment(line).strip()
        m = re.match(rf"def_season_{kind}\s+(\w+)\s*,\s*(.*)", code)
        if m:
            cur = {"name": m.group(1), "mask": m.group(2), "line": i,
                   "rate": None, "rate_comment": None, "rows": []}
            continue
        if cur is None:
            continue
        if code.startswith(f"end_season_{kind}"):
            entries.append(cur)
            cur = None
        elif code.startswith("seasonrate"):
            m = re.search(r";\s*(\d+)\s*$", line)
            cur["rate"] = i
            cur["rate_comment"] = int(m.group(1)) if m else None
        elif code.startswith("seasonmon"):
            m = re.search(r";\s*(\d+)\s*,\s*(\w+)\s*$", line)
            cur["rows"].append((i, (int(m.group(1)), m.group(2)) if m else None))
    return entries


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


def set_dbw(line, level, species):
    return re.sub(r"dbw\s+\d+\s*,\s*\w+", f"dbw {level}, {species}", line, count=1)


def set_rate(line, rate):
    return re.sub(r"db\s+\d+\s+percent", f"db {rate} percent", line, count=1)


def check(files, colpath, kind, basepaths):
    """Return (problems, mismatches). Mismatches are fixable in either direction."""
    problems, mismatches = [], []
    base = parse_base(files, basepaths, kind, problems)
    lines = files.get(colpath)
    entries = parse_season(files, colpath, kind)
    if not entries:
        return [f"{colpath}: no def_season_{kind} entries found -- has the format changed?"], []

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
        row_idx = [idx for idx, _ in e["rows"]]
        for idx in ([e["rate"]] if e["rate"] is not None else []) + row_idx:
            code = strip_comment(lines[idx]).strip()
            toks = [t.strip() for t in code.split(None, 1)[1].split(",")]
            step = 1 if code.startswith("seasonrate") else 2
            label = "rate" if step == 1 else f"row {row_idx.index(idx) + 1}"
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
        b = base[name]

        if e["rate"] is None:
            problems.append(f"{where}: {name}: no seasonrate row")
        elif e["rate_comment"] != b["rate"]:
            mismatches.append({
                "what": "rate", "name": name, "n": 0, "kind": kind,
                "spath": colpath, "sline": e["rate"], "comment": e["rate_comment"],
                "bpath": b["path"], "bline": b["rate_line"], "base": b["rate"]})

        if len(e["rows"]) != len(b["mons"]):
            problems.append(f"{where}: {name}: {len(e['rows'])} seasonmon rows but "
                            f"{b['path']} has {len(b['mons'])} -- the comment column "
                            f"cannot line up")
            continue
        for n, ((sidx, said), (blvl, bspc, bidx)) in enumerate(zip(e["rows"], b["mons"]), 1):
            if said != (blvl, bspc):
                mismatches.append({
                    "what": "mon", "name": name, "n": n, "kind": kind,
                    "spath": colpath, "sline": sidx, "comment": said,
                    "bpath": b["path"], "bline": bidx, "base": (blvl, bspc)})
    return problems, mismatches


def fmt(v):
    if v is None:
        return "nothing"
    return f"{v[0]}, {v[1]}" if isinstance(v, tuple) else str(v)


def describe(m):
    label = "rate" if m["what"] == "rate" else f"row {m['n']}"
    return (f"{m['spath']}:{m['sline'] + 1}: {m['name']} {label}: comment says "
            f"{fmt(m['comment'])} -- {m['bpath']}:{m['bline'] + 1} says {fmt(m['base'])}")


def head_values(head, m, cache):
    """(comment, base) for mismatch m as they were at HEAD; None if absent."""
    key = (m["spath"], m["kind"])
    if key not in cache:
        basepaths = next(b for c, k, b in PAIRS if c == m["spath"])
        cache[key] = (
            {e["name"]: e for e in parse_season(head, m["spath"], m["kind"])},
            parse_base(head, basepaths, m["kind"]))
    seasons, base = cache[key]
    e, b = seasons.get(m["name"]), base.get(m["name"])
    if m["what"] == "rate":
        return (e["rate_comment"] if e else None), (b["rate"] if b else None)
    n = m["n"] - 1
    hc = e["rows"][n][1] if e and n < len(e["rows"]) else None
    hb = b["mons"][n][:2] if b and n < len(b["mons"]) else None
    return hc, hb


def load_species():
    with open(os.path.join(REPO, SPECIES_FILE)) as f:
        return set(re.findall(r"^\s*const\s+(\w+)", f.read(), re.M))


def to_comment(files, m):
    files.set(m["spath"], m["sline"],
              set_comment(files.get(m["spath"])[m["sline"]], fmt(m["base"])))


def to_base(files, m, species):
    """Write the comment into the base table. Returns an error string or None."""
    if m["comment"] is None:
        return f"{describe(m)} -- no readable comment to copy"
    if m["what"] == "mon" and m["comment"][1] not in species:
        return (f"{describe(m)} -- {m['comment'][1]} is not a species in "
                f"{SPECIES_FILE}; not copied")
    line = files.get(m["bpath"])[m["bline"]]
    if m["what"] == "rate":
        files.set(m["bpath"], m["bline"], set_rate(line, m["comment"]))
    else:
        files.set(m["bpath"], m["bline"], set_dbw(line, *m["comment"]))
    return None


def main():
    ap = argparse.ArgumentParser(
        description=__doc__.split("\n")[0],
        formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--fix", action="store_true",
                   help="rewrite stale comments from the base tables")
    g.add_argument("--to-base", action="store_true",
                   help="rewrite the base tables from the comments")
    g.add_argument("--sync", action="store_true",
                   help="per row, copy whichever side changed since git HEAD")
    args = ap.parse_args()

    files = Files()
    problems, mismatches = [], []
    for colpath, kind, basepaths in PAIRS:
        p, m = check(files, colpath, kind, basepaths)
        problems += p
        mismatches += m

    if not args.fix and not args.to_base and not args.sync:
        if not problems and not mismatches:
            print("Seasonal fallback comments match the base tables.")
            return 0
        print("Seasonal fallback comments are out of date:\n")
        for line in [describe(m) for m in mismatches] + problems:
            print(f"  {line}")
        print(f"\n{len(mismatches) + len(problems)} problem(s).")
        if mismatches:
            print("Fix with --fix (base -> comments), --to-base (comments -> base) or "
                  "--sync (whichever side you edited).")
        return 1

    species = load_species()
    head, cache = HeadFiles(), {}
    log, unresolved = [], []
    for m in mismatches:
        if args.fix:
            direction = "comment"
        elif args.to_base:
            direction = "base"
        else:
            hc, hb = head_values(head, m, cache)
            comment_changed = m["comment"] != hc
            base_changed = m["base"] != hb
            if base_changed and not comment_changed:
                direction = "comment"
            elif comment_changed and not base_changed:
                direction = "base"
            else:
                why = "both sides changed" if comment_changed else "neither side changed"
                unresolved.append(f"{describe(m)} -- {why} since HEAD; pick one with "
                                  f"--fix or --to-base")
                continue
        if direction == "comment":
            to_comment(files, m)
            log.append(f"comment <- base   {describe(m)}")
        else:
            err = to_base(files, m, species)
            if err:
                unresolved.append(err)
            else:
                log.append(f"base <- comment   {describe(m)}")

    for path in files.save():
        print(f"wrote {path}")
    for line in log:
        print(f"  {line}")
    if any(l.startswith("comment") for l in log):
        print("Base rows changed: check whether the seasonal columns should follow.")

    leftover = unresolved + problems
    if not leftover:
        if not log:
            print("Seasonal fallback comments match the base tables.")
        return 0
    print("\nNot fixed:\n")
    for line in leftover:
        print(f"  {line}")
    print(f"\n{len(leftover)} problem(s).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
