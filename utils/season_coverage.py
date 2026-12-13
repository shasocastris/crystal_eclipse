#!/usr/bin/env python3
"""Which first-form species are wild in Johto, per season. Read-only.

Usage: python3 utils/season_coverage.py [--repo PATH] [--out FILE]
Johto = RegionCheck (landmark < KANTO, or Victory Road up to Orange).
"""
import argparse
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import obtainability as ob  # noqa: E402

SEASONS = ["SPRING", "SUMMER", "AUTUMN", "WINTER"]
TODS = ["morn", "day", "nite"]
TYPES = ["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST",
         "STEEL", "FIRE", "WATER", "GRASS", "ELECTRIC", "PSYCHIC_TYPE", "ICE",
         "DRAGON", "DARK", "FAIRY"]


def landmarks(repo):
    names = []
    for ln in repo.lines("constants/landmark_constants.asm"):
        m = re.match(r"const\s+(LANDMARK_\w+)", ob.code(ln))
        if m:
            names.append(m.group(1))
            if m.group(1) == "LANDMARK_SHAMOUTI_CAVE":
                break
    ix = {n: i for i, n in enumerate(names)}
    return ix


class World:
    """Per-map landmark, environment, fish group and both region rules."""

    def __init__(self, repo):
        self.lm = landmarks(repo)
        L = self.lm
        self.kanto = L["LANDMARK_PALLET_TOWN"]
        self.vr = L["LANDMARK_VICTORY_ROAD"]
        self.ship = L["LANDMARK_FAST_SHIP"]
        self.orange = L["LANDMARK_VALENCIA_ISLAND"]
        self.info = {}
        by_norm = {}
        for ln in repo.lines("data/maps/maps.asm"):
            m = re.match(r"map\s+(\w+),\s*\w+,\s*(\w+),\s*(LANDMARK_\w+),"
                         r".*,\s*(FISHGROUP_\w+)\s*$", ob.code(ln))
            if m:
                by_norm[ob.norm(m.group(1))] = (m.group(1), m.group(2),
                                                L.get(m.group(3), -1), m.group(4))
        self.unmatched = []
        for c in ob.parse_consts(repo, "constants/map_constants.asm",
                                 r"map_const\s+([A-Z0-9_]+)"):
            e = by_norm.get(ob.norm(c))
            if e:
                self.info[c] = e
            else:
                self.unmatched.append(c)

    def region_check(self, m):
        i = self.info[m][2]
        if i >= self.orange:
            return "orange"
        if i < self.kanto:
            return "johto"
        return "kanto" if i < self.vr else "johto"

    def get_region(self, m):
        i = self.info[m][2]
        if i >= self.orange:
            return "orange"
        if i == self.ship:
            return "johto"
        return "kanto" if i >= self.kanto else "johto"


def parse_tables(repo, sp):
    """Base tables: (file region, kind, map) -> (rate, [(tod, lvl, species)])."""
    out = {}
    for path in repo.glob("data/wild/*_grass.asm") + repo.glob("data/wild/*_water.asm"):
        fn = os.path.basename(path)
        if fn.startswith(("swarm", "wild_hunt", "season")):
            continue
        freg = fn.split("_")[0]
        kind = "water" if fn.endswith("water.asm") else "grass"
        cur, tod, rate, slots = None, "", None, []
        for ln in repo.lines(repo.rel(path)):
            cm = ln.split(";", 1)[1].strip().lower() if ";" in ln else ""
            if cm in TODS:
                tod = cm
            c = ob.code(ln)
            m = re.match(r"def_(?:grass|water)_wildmons\s+(\w+)", c)
            if m:
                cur, tod, rate, slots = m.group(1), "", None, []
                continue
            if cur is None:
                continue
            m = re.match(r"db\s+(\d+)\s+percent", c)
            if m:
                rate = int(m.group(1))
                continue
            m = re.match(r"dbw\s+(\d+),\s*(\w+)", c)
            if m:
                slots.append((tod, int(m.group(1)), m.group(2)))
                continue
            if c.startswith("end_"):
                out[(freg, kind, cur)] = (rate, slots)
                cur = None
    return out


def parse_seasonal(repo):
    """(kind, map) -> {season: (rate, [(tod, lvl, species)])} for defined seasons."""
    out = {}
    for kind in ("grass", "water"):
        cur, mask, tod, cols = None, 0, "", {}
        for ln in repo.lines("data/wild/season_%s_data.asm" % kind):
            cm = ln.split(";", 1)[1].strip().lower() if ";" in ln else ""
            if cm in TODS:
                tod = cm
            c = ob.code(ln)
            m = re.match(r"def_season_%s\s+(\w+),\s*(.*)$" % kind, c)
            if m:
                cur, tod = m.group(1), ""
                e = m.group(2).replace(" ", "")
                mask = 15
                if e == "ANYSEASON&~SUMMER":
                    mask = 0b1101
                elif e != "ANYSEASON":
                    print("unknown season mask %r on %s" % (m.group(2), cur), file=sys.stderr)
                cols = {s: [None, []] for s in range(4)}
                continue
            if cur is None:
                continue
            if c.startswith("seasonrate"):
                a = [x.strip() for x in c.split(None, 1)[1].split(",")]
                for s in range(4):
                    cols[s][0] = None if a[s] == "-" else int(a[s])
                continue
            if c.startswith("seasonmon"):
                a = [x.strip() for x in c.split(None, 1)[1].split(",")]
                for s in range(4):
                    if a[2 * s] != "-":
                        cols[s][1].append((tod, int(a[2 * s]), a[2 * s + 1]))
                continue
            if c.startswith("end_season"):
                out[(kind, cur)] = {SEASONS[s]: tuple(cols[s]) for s in range(4)
                                    if mask >> s & 1}
                cur = None
    return out


def parse_fish(repo):
    """group label -> rod -> [(level or None, species, tag)]; plus fish group order."""
    L = repo.lines("data/wild/fish.asm")
    timeg = []
    on = False
    for ln in L:
        if ln.startswith("TimeFishGroups"):
            on = True
            continue
        if on:
            m = re.match(r"\s*dbwbw\s+\d+,\s*(\w+),\s*\d+,\s*(\w+)", ob.code(ln))
            if m:
                timeg.append((m.group(1), m.group(2)))
    order = []
    for ln in L:
        m = re.match(r"\s*fishgroup\s+[^,]+,\s*\.(\w+?)_Old,", ln)
        if m:
            order.append(m.group(1))
    tbl, cur = defaultdict(lambda: defaultdict(list)), None
    for ln in L:
        c = ob.code(ln)
        m = re.match(r"\.(\w+)_(Old|Good|Super):", c)
        if m:
            cur = (m.group(1), m.group(2).lower())
            continue
        if c.startswith("TimeFishGroups"):
            break
        m = re.match(r"dbbw\s+[^,]+,\s*(\d+),\s*(\w+)", c)
        if m and cur:
            lvl, sp = int(m.group(1)), m.group(2)
            if sp == "TIME_GROUP":
                if lvl < len(timeg):
                    d, n = timeg[lvl]
                    if d == n:
                        tbl[cur[0]][cur[1]].append((None, d, ""))
                    else:
                        tbl[cur[0]][cur[1]].append((None, d, "day"))
                        tbl[cur[0]][cur[1]].append((None, n, "nite"))
            else:
                tbl[cur[0]][cur[1]].append((lvl, sp, ""))
    return order, tbl


def parse_trees(repo):
    sets = defaultdict(list)
    maps = []
    section = "tree"
    for ln in repo.lines("data/wild/treemon_maps.asm"):
        c = ob.code(ln)
        if c.startswith("RockMonMaps"):
            section = "rock"
        m = re.match(r"treemon_map\s+(\w+),\s*TREEMON_SET_(\w+)", c)
        if m and m.group(2) != "NONE":
            maps.append((m.group(1), m.group(2), section))
    cur, grp = None, ""
    mons = defaultdict(list)
    for ln in repo.lines("data/wild/treemons.asm"):
        c = ob.code(ln)
        cm = ln.split(";", 1)[1].strip().lower() if ";" in ln else ""
        m = re.match(r"TreeMonSet_(\w+):", c)
        if m:
            cur = m.group(1).upper()
            continue
        if cm in ("common", "rare"):
            grp = cm
        m = re.match(r"dbbw\s+\d+,\s*(\d+),\s*(\w+)", c)
        if m and cur:
            mons[cur].append((int(m.group(1)), m.group(2), grp))
    return maps, mons


def parse_types(repo, species):
    by = {}
    for path in repo.glob("data/pokemon/base_stats/*.asm"):
        n = os.path.basename(path)[:-4]
        for ln in repo.lines(repo.rel(path)):
            m = re.match(r"\s*db\s+(\w+),\s*(\w+)\s*;\s*type", ln)
            if m:
                by[ob.norm(n)] = (m.group(1), m.group(2))
                break
    return {s: by.get(ob.norm(s)) for s in species}


def conditional(repo, sp, world):
    out = defaultdict(list)
    cur = None
    for ln in repo.lines("data/wild/swarm_grass.asm"):
        c = ob.code(ln)
        m = re.match(r"map_id\s+(\w+)", c)
        if m:
            cur = m.group(1)
        m = re.match(r"dbw\s+(\d+),\s*(\w+)", c)
        if m and cur:
            out[m.group(2)].append("swarm grass %s Lv%s" % (cur, m.group(1)))
    cur = None
    for ln in repo.lines("data/wild/wild_hunt_grass.asm"):
        c = ob.code(ln)
        m = re.match(r"map_id\s+(\w+)", c)
        if m:
            cur = m.group(1)
        m = re.match(r"dbw\s+(\d+),\s*(\w+)", c)
        if m and cur:
            out[m.group(2)].append("wild hunt %s Lv%s" % (cur, m.group(1)))
    for ln in repo.lines("data/wild/bug_contest_mons.asm"):
        m = re.match(r"dbwbb\s+-?\d+,\s*(\w+),\s*(\d+),", ob.code(ln))
        if m:
            out[m.group(1)].append("bug contest Lv%s+" % m.group(2))
    for k in out:
        out[k] = sorted(set(out[k]))
    return out


def tod_tag(tods):
    t = {x for x in tods if x}
    if not t or len(t) == 3:
        return ""
    return "/".join(x for x in TODS if x in t) + " only"


def build(repo):
    species, variants = ob.parse_species(repo)
    sp = set(species)
    W = World(repo)
    base = parse_tables(repo, sp)
    seas = parse_seasonal(repo)
    order, ftbl = parse_fish(repo)
    tmaps, tmons = parse_trees(repo)
    notes = []

    johto = {m for m in W.info if W.region_check(m) == "johto"}
    # entries[(species, season)] -> [(method, map, level, tag, table)]
    ent = defaultdict(list)

    def add(s, season, method, m, lvl, tag, tbl):
        ent[(s, season)].append((method, m, lvl, tag, tbl))

    def eff(kind, m, season):
        """Table the engine would use: season override, else region base."""
        so = seas.get((kind, m), {}).get(season)
        if so is not None:
            return so, "season"
        for freg in ("johto", "kanto", "orange"):
            t = base.get((freg, kind, m))
            if t and freg == W.get_region(m):
                return t, freg
        return None, None

    for kind in ("grass", "water"):
        maps = {k[2] for k in base if k[1] == kind} | \
               {k[1] for k in seas if k[0] == kind}
        for m in sorted(maps):
            if m not in W.info:
                notes.append("map %s (%s table) not in maps.asm" % (m, kind))
                continue
            if m not in johto:
                continue
            for season in SEASONS:
                t, src = eff(kind, m, season)
                if not t or not t[0]:
                    continue
                by = defaultdict(lambda: [999, set()])
                for tod, lvl, s in t[1]:
                    if s not in sp:
                        continue
                    e = by[s]
                    e[0] = min(e[0], lvl)
                    e[1].add(tod)
                for s, (lvl, tods) in by.items():
                    tag = tod_tag(tods)
                    if src == "kanto":
                        tag = (tag + " kanto-table").strip()
                    add(s, season, "surf" if kind == "water" else "grass",
                        m, lvl, tag, src)
    # dead rows: Johto-by-RegionCheck map whose data sits in the wrong region file
    for (freg, kind, m) in base:
        if m in W.info and W.region_check(m) == "johto" and W.get_region(m) != freg:
            notes.append("dead table: %s %s %s (GetRegion says %s)" %
                         (freg, kind, m, W.get_region(m)))

    # fishing: outdoor Johto maps by header fish group
    fmaps = defaultdict(list)
    for m in johto:
        _, env, _, fg = W.info[m]
        if fg != "FISHGROUP_NONE" and env != "INDOOR":
            fmaps[fg].append(m)
    groups = ob.parse_consts(repo, "constants/map_data_constants.asm",
                             r"const\s+(FISHGROUP_[A-Z0-9_]+)")
    groups = [g for g in groups if g != "FISHGROUP_NONE"]
    fish_used = []
    for gi, g in enumerate(groups):
        if g not in fmaps or gi >= len(order):
            continue
        lab = order[gi]
        ms = sorted(fmaps[g])
        fish_used.append((g, len(ms)))
        for rod, rows in ftbl[lab].items():
            for lvl, s, tag in rows:
                if s in sp:
                    for season in SEASONS:
                        add(s, season, rod + " rod", "%s(%d maps: %s)" % (
                            g.replace("FISHGROUP_", ""), len(ms), ",".join(ms[:3])),
                            lvl, tag, "fish")
    # headbutt / rock smash
    for m, tset, sec in tmaps:
        if m not in johto:
            continue
        for lvl, s, grp in tmons.get(tset, []):
            if s in sp:
                for season in SEASONS:
                    add(s, season, "headbutt" if sec == "tree" else "rock smash",
                        m, lvl, "rare" if grp == "rare" else "", "tree")
    return dict(species=species, variants=variants, W=W, ent=ent,
                cond=conditional(repo, sp, W), notes=notes, fish=fish_used,
                types=parse_types(repo, species), johto=johto)


def johto_pairs(repo):
    """species -> {(map, method)} over all seasons; fish counts per group."""
    ent = build(repo)["ent"]
    out = defaultdict(set)
    for (s, _), es in ent.items():
        for me, m, *_ in es:
            out[s].add((m, "fish" if me.endswith("rod") else me))
    return out


def first_forms(repo, species):
    evos, unmapped, _ = ob.parse_evos(repo, species)
    tg = {e[0] for es in evos.values() for e in es}
    return [s for s in species if s not in tg], unmapped


def report(repo):
    B = build(repo)
    species, ent = B["species"], B["ent"]
    ff, unmapped = first_forms(repo, species)
    A = ob.analyse(repo)
    types = B["types"]
    w, out = None, []
    w = out.append

    def seasons_of(s):
        return [x for x in SEASONS if ent.get((s, x))]

    def minlvl(s, x):
        v = [e[2] for e in ent.get((s, x), []) if e[2] is not None]
        return min(v) if v else None

    def short(es):
        seen = []
        for me, m, lvl, tag, tbl in es:
            t = "%s %s%s%s" % (me, m, " L%s" % lvl if lvl is not None else "",
                               " (%s)" % tag if tag else "")
            if t not in seen:
                seen.append(t)
        return "; ".join(seen[:4]) + (" +%d" % (len(seen) - 4) if len(seen) > 4 else "")

    all4 = [s for s in ff if len(seasons_of(s)) == 4]
    some = [s for s in ff if 0 < len(seasons_of(s)) < 4]
    none = [s for s in ff if not seasons_of(s)]
    w("== 1. Summary (first forms; fishing/headbutt/rock smash are not seasonal)")
    w("  first forms total: %d (of %d species)" % (len(ff), len(species)))
    w("  wild in Johto all 4 seasons: %d" % len(all4))
    w("  wild in Johto 1-3 seasons: %d" % len(some))
    w("  never wild in Johto: %d" % len(none))
    w("")
    w("== 2. Never wild in Johto")
    cond = B["cond"]
    for s in none:
        srcs = A["S"].src.get(s, [])
        parts = ["%s/%s %s" % x for x in srcs[:3]]
        if len(srcs) > 3:
            parts.append("+%d more" % (len(srcs) - 3))
        if cond.get(s):
            parts.append("CONDITIONAL: " + ", ".join(cond[s][:3]))
        if not parts and s in A["via"]:
            parts.append("via evolution only: " + A["via"][s])
        w("  %-16s [%s] %s" % (s, "/".join(dict.fromkeys(types.get(s) or ("?",))),
                              " | ".join(parts) or "NOT OBTAINABLE"))
    w("")
    w("== 3. Season gaps")
    for s in some:
        have = seasons_of(s)
        miss = [x for x in SEASONS if x not in have]
        w("  %-16s missing %s; has %s" % (s, "/".join(x[:3] for x in miss),
                                       "/".join(x[:3] for x in have)))
        for x in have[:1]:
            w("      %s: %s" % (x[:3], short(ent[(s, x)])))
    w("")
    w("== 4. Single-source in Johto (one method+map, all 4 seasons)")
    for s in all4:
        keys = {(e[0], e[1]) for x in SEASONS for e in ent[(s, x)]}
        if len(keys) == 1:
            w("  %-16s %s" % (s, short(ent[(s, "SUMMER")])))
    w("")
    w("== 5. Type coverage (Johto-wild first forms)")
    ts = []
    for x in SEASONS:
        cnt = defaultdict(list)
        for s in ff:
            if ent.get((s, x)):
                for t in dict.fromkeys(types.get(s) or ()):
                    cnt[t].append(s)
        ts.append(cnt)
    alltypes = sorted({t for c in ts for t in c} |
                      {t for v in types.values() if v for t in v})
    w("  %-14s %7s %7s %7s %7s   lowest level (season, species)" % (
        "type", "SPR", "SUM", "AUT", "WIN"))
    thin = []
    for t in alltypes:
        row, best = [], None
        for i, x in enumerate(SEASONS):
            row.append(len(ts[i].get(t, [])))
            for s in ts[i].get(t, []):
                lv = minlvl(s, x)
                if lv is not None and (best is None or lv < best[0]):
                    best = (lv, x[:3], s)
            if row[-1] <= 2:
                thin.append("%s in %s: %d (%s)" % (t, x[:3], row[-1],
                                                  ", ".join(ts[i].get(t, [])) or "none"))
        w("  %-14s %7d %7d %7d %7d   %s" % (
            t, *row, "L%d %s %s" % best if best else "-"))
    w("  thin (<=2 options):")
    for t in thin:
        w("    " + t)
    w("")
    kt = []
    for s in ff:
        es = [e for x in SEASONS for e in ent.get((s, x), [])]
        if es and all("kanto-table" in e[3] for e in es):
            kt.append("%s (%s)" % (s, es[0][1]))
    w("== 6. Wild in Johto ONLY via Kanto-table maps (Route 26/27/28, Victory Road...): %d" % len(kt))
    w("  " + ", ".join(kt))
    w("")
    w("== 7. Conditional sources (not counted): swarms, wild hunt, bug contest")
    for s in sorted(cond):
        w("  %-16s %s" % (s, "; ".join(cond[s][:3])))
    w("")
    w("== Notes")
    w("  fish groups used by outdoor Johto maps: " +
      ", ".join("%s x%d" % x for x in B["fish"]))
    w("  Johto maps by RegionCheck: %d" % len(B["johto"]))
    for n in B["notes"] + ["unmatched map consts: " + ",".join(B["W"].unmatched[:10])]:
        w("  " + n)
    w("  unmapped evo labels: " + ", ".join(unmapped))
    w("")
    w("== Per-species detail (first forms)")
    for s in ff:
        w("%s [%s]" % (s, "/".join(dict.fromkeys(types.get(s) or ("?",)))))
        for x in SEASONS:
            es = ent.get((s, x))
            lv = minlvl(s, x)
            w("   %s: %s" % (x[:3], ("min L%s; " % lv if lv else "") + short(es) if es else "-"))
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=os.getcwd())
    ap.add_argument("--out")
    a = ap.parse_args()
    text = report(ob.Repo(a.repo))
    print(text)
    if a.out:
        with open(a.out, "w") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
