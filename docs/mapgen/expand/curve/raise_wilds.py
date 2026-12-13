#!/usr/bin/env python3
"""Raise lagging Johto wild levels to stage bands. Run from the repo root.

Usage: raise_wilds.py [--dry-run]
"""
import re
import sys

sys.path.insert(0, "utils")
import obtainability as ob
import season_coverage as sc
import os
import shutil
import tempfile

W = "data/wild/"
E = "data/pokemon/"
# Engine adds +0..+3 at encounter time: table max + 3 is the rolled ceiling.
BANDS = {2: (8, 12), 3: (14, 16), 4: (18, 22), 5: (25, 28), 6: (31, 33),
         8: (40, 46), 9: (49, 52)}
WHIRL = ["WHIRL_ISLAND_NW", "WHIRL_ISLAND_NE", "WHIRL_ISLAND_SW",
         "WHIRL_ISLAND_SE", "WHIRL_ISLAND_B1F", "WHIRL_ISLAND_B2F",
         "WHIRL_ISLAND_LUGIA_CHAMBER", "WHIRL_ISLAND_CAVE"]
GRASS = {
    2: ["UNION_CAVE_1F", "ROUTE_32"],
    3: ["ILEX_FOREST", "ROUTE_34"],
    4: ["NATIONAL_PARK", "ROUTE_35"],
    5: ["MOUNT_MORTAR_1F_OUTSIDE", "MOUNT_MORTAR_1F_INSIDE", "ROUTE_42", "ROUTE_43"],
    6: ["UNION_CAVE_B2F", "SLOWPOKE_WELL_B2F"] + WHIRL + ["ROUTE_38", "ROUTE_39"],
    8: ["ICE_PATH_1F", "ICE_PATH_B1F", "ICE_PATH_B2F_MAHOGANY_SIDE",
        "ICE_PATH_B2F_BLACKTHORN_SIDE", "ICE_PATH_B3F"],
    9: ["MOUNT_MORTAR_2F_INSIDE", "DARK_CAVE_BLACKTHORN_ENTRANCE", "ROUTE_45"],
}
WATER = {
    5: ["ROUTE_43", "LAKE_OF_RAGE"],
    6: ["UNION_CAVE_B2F", "WHIRL_ISLAND_SW", "WHIRL_ISLAND_B2F",
        "WHIRL_ISLAND_LUGIA_CHAMBER", "OLIVINE_PORT", "ROUTE_40", "ROUTE_41",
        "CIANWOOD_CITY", "OLIVINE_CITY"],
    8: ["ROUTE_44"],
    9: ["MOUNT_MORTAR_2F_INSIDE", "DARK_CAVE_BLACKTHORN_ENTRANCE", "ROUTE_45"],
}
SWARM = {"ROUTE_35": 4, "DARK_CAVE_VIOLET_ENTRANCE": 2}
EXEMPT_SP = {"DRATINI", "MAGIKARP"}


def exempt(mapname, sp):
    return sp in EXEMPT_SP or (sp == "GIBLE" and mapname == "DARK_CAVE_BLACKTHORN_ENTRANCE")


def norm(s):
    return re.sub(r"[^A-Z0-9]", "", s.upper())


def load_evos():
    consts = []
    for l in open("constants/pokemon_constants.asm"):
        m = re.match(r"\s*const\s+(\w+)", l)
        if m:
            consts.append(m.group(1))
    byn = {}
    for c in consts:
        byn.setdefault(norm(c), c)
    evo, multi, unmapped = {}, set(), set()
    for f in ["evos_attacks.asm", "evos_attacks_lines1.asm",
              "evos_attacks_lines2.asm", "evos_attacks_legendaries.asm"]:
        cur = None
        gated = False
        for l in open(E + f):
            m = re.match(r"(\w+)EvosAttacks:", l)
            if m:
                key = norm(m.group(1))
                cur = byn.get(key)
                gated = False
                if cur is None:
                    unmapped.add(m.group(1))
                continue
            if re.match(r"\s*db\s+EVOLVE_(REGION|LOCATION)", l):
                gated = True
                continue
            if re.match(r"\s*dbbw\s", l) and not re.match(r"\s*dbbw\s+EVOLVE_LEVEL", l):
                gated = False
                continue
            m = re.match(r"\s*dbbw\s+EVOLVE_LEVEL,\s*(\d+),\s*(\w+)", l)
            if not m:
                continue
            was, gated = gated, False
            if cur and not was:
                if cur in evo:
                    multi.add(cur)
                else:
                    evo[cur] = (int(m.group(1)), m.group(2))
    return evo, multi, unmapped


EVO, MULTI, UNMAPPED = load_evos()


def evolve(sp, old, new):
    chain = []
    while sp in EVO:
        L, tgt = EVO[sp]
        if (old < L <= new or new >= L + 10) and tgt != sp:
            sp = tgt
            chain.append(sp)
        else:
            break
    return sp, chain


def plan(mapname, slots, band):
    """slots: [(level, species)] -> [(newlevel, newspecies)] for one table."""
    lo, hi = band
    live = [l for l, s in slots if not exempt(mapname, s)]
    if not live:
        return list(slots)
    shift = lo - min(live)
    if shift <= 0:
        return list(slots)
    out = []
    for l, s in slots:
        if exempt(mapname, s) or l >= lo:
            out.append((l, s))
            continue
        n = min(l + shift, hi)
        e = evolve(s, l, n)[0]
        if e != s and s in PROTECT:
            KEPT.setdefault(s, set()).add(mapname)
            e = s
        out.append((n, e))
    return out


REPORT = []
TOT = {"tables": 0, "slots": 0, "swaps": 0}
PROTECT = {}  # species -> reason
KEPT = {}
COUNT = {}  # (obtainability source text, species) -> [slots, swapped]


def src_key(label, mapname):
    m = re.match(r"(SEASON-)?(GRASS|WATER|SWARM-GRASS|SWARM-WATER)(?:\[(\w+)\])?", label)
    kind = m.group(2).lower().replace("swarm-", "")
    if label.startswith("SWARM"):
        return f"swarm_{kind}.asm {kind} {mapname}"
    if m.group(1):
        return f"{m.group(3).lower()} {kind} {mapname}"
    return f"johto_{kind}.asm {kind} {mapname}"


def reset():
    REPORT.clear()
    KEPT.clear()
    COUNT.clear()
    for k in TOT:
        TOT[k] = 0


def record(label, mapname, before, after):
    TOT["tables"] += 1
    key = src_key(label, mapname)
    for b, a in zip(before, after):
        c = COUNT.setdefault((key, b[1]), [0, 0])
        c[0] += 1
        c[1] += b[1] != a[1]
    ch = [(b, a) for b, a in zip(before, after) if b != a]
    if not ch:
        return
    lv = lambda t: f"{min(l for l, _ in t)}-{max(l for l, _ in t)}"
    REPORT.append(f"{label} {mapname}: Lv {lv(before)} -> {lv(after)}")
    for b, a in ch:
        TOT["slots"] += 1
        if b[1] != a[1]:
            TOT["swaps"] += 1
            REPORT.append(f"    {b[1]} Lv {b[0]} -> {a[1]} Lv {a[0]}")


def band_for(table, name):
    for st, names in table.items():
        if name in names:
            return BANDS[st]
    return None


def edit_base(path, kind, table, label):
    """def_<kind>_wildmons blocks, one table per block."""
    lines = open(path).read().split("\n")
    found = set()
    cur = None
    for i, l in enumerate(lines):
        m = re.match(rf"\s*def_{kind}_wildmons\s+(\w+)", l)
        if m:
            cur = (m.group(1), [])
            continue
        if cur is None:
            continue
        if re.match(rf"\s*end_{kind}_wildmons", l):
            name, idx = cur
            cur = None
            band = band_for(table, name)
            if band is None or name in found:
                continue
            found.add(name)
            slots = [re.match(r"\s*dbw\s+(\d+),\s*(\w+)", lines[j]).groups() for j in idx]
            slots = [(int(a), b) for a, b in slots]
            new = plan(name, slots, band)
            record(label, name, slots, new)
            for j, (nl, ns) in zip(idx, new):
                lines[j] = re.sub(r"dbw\s+\d+,\s*\w+", f"dbw {nl}, {ns}", lines[j], count=1)
            continue
        if re.match(r"\s*dbw\s+\d+,\s*\w+", l):
            cur[1].append(i)
    return lines, found


def edit_season(path, kind, table, label):
    lines = open(path).read().split("\n")
    found = set()
    cur = None
    cell = re.compile(r"(\d+), (\w+)(,?)( *)")
    for i, l in enumerate(lines):
        m = re.match(rf"\s*def_season_{kind}\s+(\w+)", l)
        if m:
            cur = (m.group(1), [])
            continue
        if cur is None:
            continue
        if re.match(rf"\s*end_season_{kind}", l):
            name, idx = cur
            cur = None
            band = band_for(table, name)
            if band is None:
                continue
            found.add(name)
            # per-row cell lists
            rows = []
            for j in idx:
                code, sc, cm = lines[j].partition(";")
                head = re.match(r"\s*seasonmon\s+", code).group(0)
                rest = code[len(head):]
                rows.append((j, head, rest, sc + cm))
            ncol = 4
            newcols = {}
            for c in range(ncol):
                col = []
                for j, head, rest, tail in rows:
                    cells = split_cells(rest)
                    col.append(cells[c])
                if any(x is None for x in col):
                    continue  # sentinel column
                slots = [(int(a), b) for a, b in col]
                new = plan(name, slots, band)
                record(f"{label}[{['SPRING','SUMMER','AUTUMN','WINTER'][c]}]", name, slots, new)
                newcols[c] = new
            for r, (j, head, rest, tail) in enumerate(rows):
                lines[j] = head + rebuild(rest, {c: newcols[c][r] for c in newcols}) + tail
            continue
        if re.match(r"\s*seasonmon\s", l):
            cur[1].append(i)
    return lines, found


def split_cells(rest):
    """Four cells: (level, species) or None for the '-, -' sentinel."""
    out = []
    for m in re.finditer(r"(-|\d+),\s*(-|\w+)", rest):
        out.append(None if m.group(1) == "-" else (m.group(1), m.group(2)))
    return out


def rebuild(rest, repl):
    """Replace cell c, keeping the padding width where it fits."""
    n = [-1]

    def sub(m):
        n[0] += 1
        if n[0] not in repl:
            return m.group(0)
        nl, ns = repl[n[0]]
        old = m.group(0)
        txt = f"{nl}, {ns}"
        oldtxt = f"{m.group(1)}, {m.group(2)}"
        if txt == oldtxt:
            return old
        pad = len(old) - len(oldtxt)
        sep = old[len(oldtxt):]
        comma = "," if sep.startswith(",") else ""
        spaces = sep[len(comma):]
        need = len(oldtxt) - len(txt)
        sp = max(1 if spaces else 0, len(spaces) + need) if spaces else 0
        return txt + comma + " " * sp
    return re.sub(r"(-|\d+), (-|\w+)(,? *)", lambda m: sub_wrap(m, sub), rest)


def sub_wrap(m, sub):
    class M:
        def group(self, k):
            if k == 0:
                return m.group(0)
            return m.group(k)
    return sub(M())


def edit_swarm(path, kind, label):
    lines = open(path).read().split("\n")
    cur = None
    found = set()
    for i, l in enumerate(lines + ["\tdb -1"]):
        m = re.match(r"\s*(map_id\s+(\w+)|db\s+-1)", l)
        if m:
            if cur:
                name, idx = cur
                band = BANDS.get(SWARM.get(name))
                if band:
                    found.add(name)
                    slots = [(int(a), b) for a, b in
                             (re.match(r"\s*dbw\s+(\d+),\s*(\w+)", lines[j]).groups() for j in idx)]
                    new = plan(name, slots, band)
                    record(label, name, slots, new)
                    for j, (nl, ns) in zip(idx, new):
                        lines[j] = re.sub(r"dbw\s+\d+,\s*\w+", f"dbw {nl}, {ns}", lines[j], count=1)
            cur = (m.group(2), []) if m.group(2) else None
            continue
        if cur and re.match(r"\s*dbw\s+\d+,\s*\w+", l):
            cur[1].append(i)
    return lines, found


def last_sources():
    """Species whose every direct source is a slot this run would swap."""
    _, _, S, _ = ob.collect(ob.Repo("."))
    swapped = {sp for (_, sp), c in COUNT.items() if c[1]}
    prot = set()
    for sp in swapped:
        left = [t for _, _, t in S.src.get(sp, [])
                if not (COUNT.get((t, sp)) and COUNT[(t, sp)][0] == COUNT[(t, sp)][1])]
        if not left:
            prot.add(sp)
    return prot


def johto_protect(out):
    """Species whose Johto (map, method) count would drop below min(2, before)."""
    before = sc.johto_pairs(ob.Repo("."))
    tmp = tempfile.mkdtemp()
    try:
        for n in os.listdir("."):
            if n not in ("data", ".git"):
                os.symlink(os.path.abspath(n), os.path.join(tmp, n))
        os.mkdir(os.path.join(tmp, "data"))
        for n in os.listdir("data"):
            if n != "wild":
                os.symlink(os.path.abspath("data/" + n), os.path.join(tmp, "data", n))
        os.mkdir(os.path.join(tmp, "data/wild"))
        for n in os.listdir("data/wild"):
            q = "data/wild/" + n
            dst = os.path.join(tmp, q)
            if q in out:
                open(dst, "w").write("\n".join(out[q]))
            else:
                os.symlink(os.path.abspath(q), dst)
        after = sc.johto_pairs(ob.Repo(tmp))
    finally:
        shutil.rmtree(tmp)
    swapped = {sp for (_, sp), c in COUNT.items() if c[1]}
    res = {}
    for sp in swapped:
        b, a = len(before.get(sp, ())), len(after.get(sp, ()))
        if a < min(2, b):
            res[sp] = f"johto sources ({b}->{a})"
    return res


def build(quiet):
    out = {}
    missing = []
    for fn, kind, tbl, lab in [("johto_grass.asm", "grass", GRASS, "GRASS"),
                               ("johto_water.asm", "water", WATER, "WATER")]:
        lines, found = edit_base(W + fn, kind, tbl, lab)
        out[W + fn] = lines
        missing += [f"{lab} {n} (base)" for ns in tbl.values() for n in ns if n not in found]
        sfn = f"season_{kind}_data.asm"
        lines, sfound = edit_season(W + sfn, kind, tbl, "SEASON-" + lab)
        out[W + sfn] = lines
        if not quiet:
            print(f"(no seasonal entry in {sfn}: " +
                  ", ".join(n for ns in tbl.values() for n in ns if n not in sfound) + ")")
    for kind in ("grass", "water"):
        fn = W + f"swarm_{kind}.asm"
        lines, found = edit_swarm(fn, kind, "SWARM-" + kind.upper())
        out[fn] = lines
        if kind == "grass":
            missing += [f"SWARM {n}" for n in SWARM if n not in found]
        elif not quiet and "map_id" not in "\n".join(lines):
            print("(swarm_water.asm has no map_id blocks)")
    return out, missing


def main():
    dry = "--dry-run" in sys.argv
    out1, _ = build(True)  # pass 1: unprotected, to find what would be lost
    last = last_sources()
    PROTECT.update(johto_protect(out1))
    for sp in last:
        PROTECT[sp] = "last source"
    reset()
    out, missing = build(False)
    print("\n".join(REPORT))
    for sp in sorted(KEPT):
        r = PROTECT[sp]
        tag = "last source" if r == "last source" else f"johto sources ({r.split('(')[1][:-1].replace('->', chr(8594))})"
        print(f"kept: {tag}: {sp} in {', '.join(sorted(KEPT[sp]))}")
    print(f"\nTotals: {TOT['tables']} tables, {TOT['slots']} slots changed, {TOT['swaps']} species swaps")
    if MULTI:
        print("Species with >1 ungated EVOLVE_LEVEL (first used): " + ", ".join(sorted(MULTI)))
    if UNMAPPED:
        print("Unmapped evos labels: " + ", ".join(sorted(UNMAPPED)))
    print("Not found: " + (", ".join(missing) or "none"))
    if not dry:
        for p, lines in out.items():
            new = "\n".join(lines)
            if new != open(p).read():
                open(p, "w").write(new)


main()
