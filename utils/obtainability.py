#!/usr/bin/env python3
"""Audit which species can be obtained without breeding. Read-only.

Usage: python3 utils/obtainability.py [--repo PATH] [--out FILE]
"""
import argparse
import glob
import os
import re
import sys
from collections import defaultdict

ONE_TIME = {"gift", "egg", "static", "trade", "prize"}
ITEM_MACROS = {"itemball", "verbosegiveitem", "giveitem", "hiddenitem",
               "verbosegiveitemvar"}
# data files that hand items out (tier 1)
ITEM_DATA = ["marts.asm", "bargain_shop.asm", "buena_prizes.asm",
             "rooftop_sale.asm", "mystery_gift_items.asm"]
# data files that only describe items (never count as a source)
ITEM_DESC = {"names.asm", "descriptions.asm", "attributes.asm", "pocket_names.asm",
             "catch_rate_items.asm", "mail_items.asm", "heal_status.asm",
             "x_stats.asm", "apricorn_balls.asm"}

WORD = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")


class Repo:
    def __init__(self, root):
        self.root = root

    def p(self, *a):
        return os.path.join(self.root, *a)

    def lines(self, rel):
        try:
            with open(self.p(rel), encoding="utf-8", errors="replace") as f:
                return f.read().splitlines()
        except OSError:
            return []

    def glob(self, pat):
        return sorted(glob.glob(self.p(pat)))

    def rel(self, path):
        return os.path.relpath(path, self.root)


def code(line):
    return line.split(";", 1)[0].strip()


def norm(s):
    return re.sub(r"[^A-Z0-9]", "", s.upper())


# ---------------------------------------------------------------- constants
def parse_species(repo):
    """Return (ordered species list, set of variant names)."""
    species, variants = [], []
    mode = None
    for ln in repo.lines("constants/pokemon_constants.asm"):
        c = code(ln)
        if mode is None and c.startswith("const_def 1"):
            mode = "base"
            continue
        if c.startswith("DEF NUM_POKEMON EQU"):
            mode = "gap"
            continue
        if c.startswith("DEF VARIANTS_START"):
            mode = "var"
            continue
        if c.startswith("DEF NUM_VARIANTS"):
            break
        m = re.match(r"const\s+([A-Z0-9_]+)", c)
        if m and mode in ("base", "var"):
            n = m.group(1)
            if n.startswith("NUM_") or n == "EGG":
                continue
            (species if mode == "base" else variants).append(n)
    return species + variants, set(variants)


def parse_consts(repo, rel, pat=r"const\s+([A-Z0-9_]+)"):
    return [m.group(1) for ln in repo.lines(rel)
            for m in [re.match(pat, code(ln))] if m]


def parse_maps(repo):
    """map constant -> region name via maps.asm landmark."""
    lm = parse_consts(repo, "constants/landmark_constants.asm")
    bounds = {}
    for ln in repo.lines("constants/landmark_constants.asm"):
        m = re.match(r"DEF (\w+_LANDMARK(?:_LAST)?) EQU", code(ln))
    # recompute by walking the file
    region_of = {}
    cur = None
    for ln in repo.lines("constants/landmark_constants.asm"):
        c = code(ln)
        m = re.match(r"DEF (JOHTO|KANTO|OTHER|ORANGE)_LANDMARK EQU", c)
        if m:
            cur = m.group(1).lower()
        m = re.match(r"DEF (JOHTO|KANTO|ORANGE)_LANDMARK_LAST", c)
        if m:
            cur = "other"
        m = re.match(r"const\s+(LANDMARK_[A-Z0-9_]+)", c)
        if m and cur:
            region_of[m.group(1)] = cur
    reg_by_norm = {}
    for ln in repo.lines("data/maps/maps.asm"):
        m = re.match(r"map\s+(\w+),\s*\w+,\s*\w+,\s*(LANDMARK_\w+)", code(ln))
        if m:
            reg_by_norm[norm(m.group(1))] = region_of.get(m.group(2), "other")
    consts = {}
    for n in parse_consts(repo, "constants/map_constants.asm",
                          r"map_const\s+([A-Z0-9_]+)"):
        consts[n] = reg_by_norm.get(norm(n), "?")
    return consts


# ---------------------------------------------------------------- sources
class Sources:
    def __init__(self, species):
        self.sp = set(species)
        self.src = defaultdict(list)  # species -> [(kind, region, text)]
        self.trades = []              # (received, requested, text)
        self.unparsed = []
        self.debug = []

    def add(self, s, kind, region, text):
        if s in self.sp:
            if (kind, region, text) not in self.src[s]:
                self.src[s].append((kind, region, text))
        else:
            self.unparsed.append("unknown species %s in %s" % (s, text))


def wild_files(repo, S, mapreg):
    """Scan data/wild/*.asm generically with map/time/label context."""
    fishmaps = defaultdict(list)
    groups = parse_consts(repo, "constants/map_data_constants.asm",
                          r"const\s+(FISHGROUP_[A-Z0-9_]+)")
    order = [g for g in groups if g != "FISHGROUP_NONE"]
    for ln in repo.lines("data/maps/maps.asm"):
        m = re.match(r"map\s+(\w+),.*,\s*(FISHGROUP_\w+)\s*$", code(ln))
        if m:
            fishmaps[m.group(2)].append(m.group(1))
    # region by map CamelCase name
    def reg_of_name(camel):
        for k, v in mapreg.items():
            if norm(k) == norm(camel):
                return v
        return "?"
    fish_labels = []
    for ln in repo.lines("data/wild/fish.asm"):
        m = re.match(r"\s*fishgroup\s+[^,]+,\s*\.(\w+?)_Old,", ln)
        if m:
            fish_labels.append(m.group(1))

    treesets = defaultdict(list)
    section = None
    for ln in repo.lines("data/wild/treemon_maps.asm"):
        c = code(ln)
        if c.startswith("RockMonMaps"):
            section = "rock"
        m = re.match(r"treemon_map\s+(\w+),\s*TREEMON_SET_(\w+)", c)
        if m and m.group(2) != "NONE":
            treesets[m.group(2)].append((m.group(1), section or "tree"))

    for path in repo.glob("data/wild/*.asm"):
        fn = os.path.basename(path)
        rel = repo.rel(path)
        if fn in ("probabilities.asm", "roammon_maps.asm", "flee_mons.asm",
                  "treemon_maps.asm", "treemons_asleep.asm",
                  "unlocked_unowns.asm", "season_grass.asm",
                  "season_water.asm"):
            continue
        base_region = {"johto": "johto", "kanto": "kanto", "orange": "orange"}
        freg = next((v for k, v in base_region.items() if fn.startswith(k)), None)
        kind = "wild"
        if fn.startswith("season"):
            kind = "season"
        elif fn.startswith("swarm"):
            kind = "swarm"
        elif fn.startswith("wild_hunt"):
            kind = "hunt"
        elif fn == "fish.asm":
            kind = "fish"
        elif fn == "treemons.asm":
            kind = "tree"
        elif fn == "bug_contest_mons.asm":
            kind = "contest"
        water = "water" in fn
        curmap, tod, label, sreg = None, "", "", freg
        for i, ln in enumerate(repo.lines(rel), 1):
            cm = ln.split(";", 1)[1].strip().lower() if ";" in ln else ""
            if fn.startswith("season") and cm in ("kanto", "johto", "orange"):
                sreg = cm
            if cm in ("morn", "day", "nite", "common", "rare"):
                tod = cm
            c = code(ln)
            if not c:
                continue
            m = re.match(r"(?:def_(?:grass|water)_wildmons|map_id|"
                         r"def_season_grass|def_season_water)\s+(\w+)", c)
            if m:
                curmap, tod = m.group(1), ""
                continue
            m = re.match(r"(\.?\w+):\s*$", c)
            if m:
                label = m.group(1)
                tod = ""
                continue
            toks = [t.strip() for t in c.split(None, 1)]
            if len(toks) < 2:
                continue
            mac, args = toks[0], [a.strip() for a in toks[1].split(",")]
            if mac.startswith("seasonmon"):
                cols = ["spring", "summer", "autumn", "winter"]
                for k, col in enumerate(cols):
                    sp = args[1 + 2 * k] if 1 + 2 * k < len(args) else ""
                    if sp in S.sp:
                        r = sreg or mapreg.get(curmap, "?")
                        S.add(sp, "season", r, "%s %s %s" % (
                            col, "water" if "water" in fn else "grass",
                            curmap))
                continue
            if not mac.startswith("db"):
                continue
            for a in args:
                if a in S.sp:
                    if kind == "fish":
                        gi = fish_labels.index(label.split("_")[0].lstrip(".")) \
                            if label.lstrip(".").split("_")[0] in fish_labels else -1
                        reg = set()
                        ex = "TimeFishGroups" if label == "" else label
                        if gi >= 0 and gi < len(order):
                            maps = fishmaps.get(order[gi], [])
                            reg = {reg_of_name(x) for x in maps}
                            ex = "%s (%s, %d maps)" % (label, order[gi], len(maps))
                        S.add(a, "fish", "/".join(sorted(reg)) or "?",
                              "%s:%s" % (fn, ex))
                    elif kind == "tree":
                        ms = treesets.get(label.replace("TreeMonSet_", "")
                                          .upper(), [])
                        reg = {mapreg.get(x[0], "?") for x in ms}
                        kinds = {x[1] for x in ms}
                        S.add(a, "tree", "/".join(sorted(reg)) or "?",
                              "%s %s [%s] on %s" % (
                                  "rocksmash" if "rock" in kinds else "headbutt",
                                  label, tod,
                                  ",".join(x[0] for x in ms) or "no maps"))
                    elif kind == "contest":
                        S.add(a, "contest", "johto", "bug contest")
                    else:
                        r = freg or mapreg.get(curmap, "?")
                        S.add(a, kind, r, "%s %s %s" % (
                            fn, "water" if water else "grass", curmap))
    # unlocked unowns
    if any("unown_set" in ln for ln in repo.lines("data/wild/unlocked_unowns.asm")):
        S.add("UNOWN", "wild", "johto", "unlocked_unowns.asm (Ruins of Alph sets)")


def static_and_gifts(repo, S, mapreg):
    for path in repo.glob("maps/*.asm"):
        fn = os.path.basename(path)[:-4]
        reg = mapreg_by_file(fn, mapreg)
        L = repo.lines(repo.rel(path))
        stack = []
        for i, ln in enumerate(L):
            c = code(ln)
            lc = c.lower()
            if lc.startswith("if "):
                stack.append(lc.replace(" ", "") == "ifdef(_debug)")
            elif lc == "else" and stack:
                stack[-1] = False
            elif lc == "endc" and stack:
                stack.pop()
            if any(stack):
                if re.match(r"(givepoke|giveegg|loadwildmon)\s", c):
                    S.debug.append("%s: %s" % (fn, c))
                continue
            m = re.match(r"givepoke\s+(\w+)\s*,\s*(\w+)", c)
            if m:
                S.add(m.group(1), "gift", reg, "givepoke in %s" % fn)
                continue
            if c.startswith("giveegg"):
                m = re.match(r"giveegg\s+(\w+)", c)
                S.add(m.group(1) if m else "?", "egg", reg, "giveegg in %s" % fn)
                continue
            m = re.match(r"loadwildmon\s+(\w+)\s*,\s*(\w+)", c)
            if m:
                bt = ""
                for j in range(max(0, i - 6), i):
                    mm = re.search(r"VAR_BATTLETYPE,\s*(\w+)", L[j])
                    if mm:
                        bt = mm.group(1)
                if m.group(1) == "UNOWN":
                    S.add("UNOWN", "static", reg, "loadwildmon in %s %s" % (fn, bt))
                else:
                    S.add(m.group(1), "static", reg,
                          "loadwildmon in %s%s" % (fn, " [%s]" % bt if bt else ""))
    # engine-level gifts / roamers
    for path in repo.glob("engine/events/*.asm") + repo.glob("engine/events/*/*.asm"):
        L = repo.lines(repo.rel(path))
        if not any("TryAddMonToParty" in x for x in L):
            continue
        if path.endswith("npc_trade.asm"):
            continue
        for i, ln in enumerate(L[:-1]):
            m = re.match(r"\s*ld hl, ([A-Z0-9_]+)\s*$", ln)
            if m and "GetPokemonIDFromIndex" in L[i + 1]:
                S.add(m.group(1), "gift", "johto",
                      "engine gift in %s" % repo.rel(path))
    L = repo.lines("engine/overworld/wildmons.asm")
    on = False
    for i, ln in enumerate(L[:-1]):
        if ln.startswith("InitRoamMons:"):
            on = True
        elif on and re.match(r"^\w+:", ln):
            break
        m = re.match(r"\s*ld hl, ([A-Z0-9_]+)\s*$", ln)
        if on and m and "GetPokemonIDFromIndex" in L[i + 1]:
            S.add(m.group(1), "roam", "johto", "InitRoamMons (Johto roaming)")
    if not any(k == "roam" for v in S.src.values() for k, _, _ in v):
        S.unparsed.append("no roamers found in InitRoamMons")


_FILE_MAP = {}


def mapreg_by_file(fn, mapreg):
    if not _FILE_MAP:
        for k, v in mapreg.items():
            _FILE_MAP[norm(k)] = v
    return _FILE_MAP.get(norm(fn), "?")


def npc_trades(repo, S, mapreg):
    consts = parse_consts(repo, "constants/npc_trade_constants.asm",
                          r"const\s+(NPC_TRADE_[A-Z0-9_]+)")
    where = defaultdict(list)
    for path in repo.glob("maps/*.asm"):
        for ln in repo.lines(repo.rel(path)):
            m = re.match(r"\s*trade\s+(NPC_TRADE_\w+)", ln)
            if m:
                where[m.group(1)].append(os.path.basename(path)[:-4])
    rows = []
    for ln in repo.lines("data/events/npc_trades.asm"):
        m = re.match(r"\s*npctrade\s+\w+,\s*(\w+),\s*(\w+),", ln)
        if m:
            rows.append((m.group(1), m.group(2)))
    for i, (req, got) in enumerate(rows):
        name = consts[i] if i < len(consts) else "#%d" % i
        loc = ",".join(where.get(name, [])) or "no map uses it"
        reg = mapreg_by_file(where[name][0], mapreg) if where.get(name) else "?"
        S.trades.append((got, req, "trade %s in %s (give %s)" % (name, loc, req), reg))
    if not rows:
        S.unparsed.append("no NPC trades parsed")


# ---------------------------------------------------------------- items
def item_sources(repo):
    items = set(parse_consts(repo, "constants/item_constants.asm"))
    t1, t2 = set(), set()
    for path in repo.glob("maps/*.asm"):
        for ln in repo.lines(repo.rel(path)):
            c = code(ln)
            mac = c.split(None, 1)[0] if c else ""
            if mac in ITEM_MACROS:
                a = c.split(None, 1)[1].split(",")[0].strip()
                t1.add(a)
            elif mac == "loaditemindex":
                t1.add(c.split(",")[-1].strip())
    for f in ITEM_DATA:
        for ln in repo.lines("data/items/" + f):
            t1.update(WORD.findall(code(ln)))
    # weaker evidence: item named in any other asm
    for path in (repo.glob("engine/**/*.asm") + repo.glob("data/**/*.asm")):
        if os.path.basename(path) in ITEM_DESC and "data/items" in path:
            continue
        if path.endswith("npc_trades.asm") or "/pokemon/" in path:
            continue
        for ln in repo.lines(repo.rel(path)):
            t2.update(WORD.findall(code(ln)))
    return items, t1 & items, (t2 & items) - t1


# ---------------------------------------------------------------- evolutions
def parse_evos(repo, species):
    pointers = []
    for ln in repo.lines("data/pokemon/evos_attacks_pointers.asm"):
        m = re.match(r"\s*dw\s+(\w+EvosAttacks)\s*$", ln)
        if m:
            pointers.append(m.group(1))
    notes = []
    sp_set = set(species)
    by_norm = {norm(s): s for s in species}
    label_sp = {}
    for lab in pointers:
        base = lab[:-len("EvosAttacks")]
        label_sp[lab] = by_norm.get(norm(base))
    unmapped = [l for l, s in label_sp.items() if s is None]
    # positional cross-check
    if len(pointers) != len(species):
        notes.append("pointer table has %d entries, species list %d" %
                     (len(pointers), len(species)))
    mism = []
    for i, lab in enumerate(pointers):
        if i < len(species):
            if label_sp[lab] and label_sp[lab] != species[i]:
                mism.append("%s at slot %d but species is %s" % (lab, i + 1, species[i]))
            if label_sp[lab] is None:
                label_sp[lab] = species[i]
    notes += ["label/slot mismatch: " + x for x in mism]
    evos = defaultdict(list)  # species -> [(target, type, params, gate)]
    for path in repo.glob("data/pokemon/evos_attacks*.asm"):
        cur, gate, inevo = None, None, False
        L = repo.lines(repo.rel(path))
        i = 0
        while i < len(L):
            ln = L[i]
            i += 1
            m = re.match(r"(\w+EvosAttacks):", ln)
            if m:
                cur = label_sp.get(m.group(1))
                if cur is None and m.group(1) not in unmapped:
                    unmapped.append(m.group(1))
                inevo, gate = True, None
                continue
            if not inevo or cur is None:
                continue
            c = code(ln)
            if not c:
                continue
            if re.match(r"db\s+0\s*$", c) or ln.strip().startswith("db 0"):
                inevo = False
                continue
            m = re.match(r"db\s+EVOLVE_REGION,\s*(\w+)", c)
            if m:
                gate = ("region", m.group(1))
                continue
            if re.match(r"db\s+EVOLVE_LOCATION", c):
                while i < len(L):
                    mm = re.match(r"\s*map_id\s+(\w+)", code(L[i]))
                    i += 1
                    if mm:
                        gate = ("map", mm.group(1))
                        break
                continue
            m = re.match(r"db\w+\s+(EVOLVE_\w+)\s*,\s*(.*)$", c)
            if m:
                args = [a.strip() for a in m.group(2).split(",") if a.strip()]
                evos[cur].append((args[-1], m.group(1), args[:-1], gate))
                gate = None
                continue
            if c.startswith("dbbw") or c.startswith("dbww") or c.startswith("dbbbw"):
                notes.append("unparsed evo line in %s: %s" % (os.path.basename(path), c))
            # moves section begins; stop scanning this block
            if re.match(r"dbw\s+\d+,", c):
                inevo = False
    return evos, unmapped, notes


# ---------------------------------------------------------------- analysis
def collect(repo):
    """Direct sources (no trades): returns (species, variants, Sources, mapreg)."""
    species, variants = parse_species(repo)
    mapreg = parse_maps(repo)
    S = Sources(species)
    wild_files(repo, S, mapreg)
    static_and_gifts(repo, S, mapreg)
    return species, variants, S, mapreg


def analyse(repo):
    species, variants, S, mapreg = collect(repo)
    npc_trades(repo, S, mapreg)
    evos, unmapped, notes = parse_evos(repo, species)
    items, t1, t2 = item_sources(repo)
    regions = set(parse_consts(repo, "constants/landmark_constants.asm",
                               r"const\s+([A-Z]+_REGION)\b"))

    blocked = []
    trade_src = defaultdict(list)
    for got, req, txt, reg in S.trades:
        trade_src[got].append((req, txt, reg))

    def evo_possible(src, e):
        tgt, typ, par, gate = e
        why = None
        if tgt not in S.sp:
            why = "target %s is not a species" % tgt
        if typ == "EVOLVE_ITEM" and par:
            it = par[-1]
            if it not in items:
                why = "item %s not in item_constants" % it
            elif it not in t1 and it not in t2:
                why = "item %s has no source" % it
        if gate:
            if gate[0] == "region" and gate[1] not in regions:
                why = "region %s missing" % gate[1]
            if gate[0] == "map" and gate[1] not in mapreg:
                why = "map %s missing" % gate[1]
        if typ not in ("EVOLVE_LEVEL", "EVOLVE_ITEM", "EVOLVE_HAPPINESS",
                       "EVOLVE_STAT", "EVOLVE_TRADE"):
            notes.append("unknown evo type %s on %s" % (typ, src))
        return why

    weak_items = set()
    obtain = {s for s in S.src}
    via = {}
    for src, es in evos.items():
        for e in es:
            why = evo_possible(src, e)
            if why:
                blocked.append("%s -> %s (%s): %s" % (src, e[0], e[1], why))
            elif e[1] == "EVOLVE_ITEM" and e[2] and e[2][-1] in t2:
                weak_items.add(e[2][-1])
    ok_evos = defaultdict(list)
    bl = set(blocked)
    for src, es in evos.items():
        for e in es:
            if not evo_possible(src, e):
                ok_evos[src].append(e)
    changed = True
    trade_ok = set()
    while changed:
        changed = False
        for got, lst in trade_src.items():
            for req, txt, reg in lst:
                if req in obtain and (got, txt) not in trade_ok:
                    trade_ok.add((got, txt))
                    S.src[got].append(("trade", reg, txt))
                    obtain.add(got)
                    changed = True
        for src in list(obtain):
            for tgt, typ, par, gate in ok_evos.get(src, []):
                if tgt not in obtain:
                    obtain.add(tgt)
                    via[tgt] = "%s via %s%s%s" % (
                        src, typ.replace("EVOLVE_", "").lower(),
                        " " + ",".join(par) if par else "",
                        " gate " + ":".join(gate) if gate else "")
                    changed = True
    for got, lst in trade_src.items():
        for req, txt, reg in lst:
            if (got, txt) not in trade_ok:
                S.unparsed.append("trade never usable (requested %s unobtainable): %s" % (req, txt))
    direct = {s for s in S.src}
    for v in S.src.values():
        v.sort()
    return dict(species=species, variants=variants, S=S, evos=evos, obtain=obtain,
                direct=direct, via=via, blocked=sorted(set(blocked)),
                unmapped=unmapped, notes=notes, weak=sorted(weak_items),
                items=(items, t1, t2))


def lines_of(sp, evos):
    pre = defaultdict(list)
    for s, es in evos.items():
        for e in es:
            pre[e[0]].append(s)
    return pre


def line_str(sp, evos, pre):
    root = sp
    seen = set()
    while pre.get(root) and root not in seen:
        seen.add(root)
        root = pre[root][0]
    out, todo, seen = [], [root], set()
    while todo:
        x = todo.pop(0)
        if x in seen:
            continue
        seen.add(x)
        out.append(x)
        todo += [e[0] for e in evos.get(x, [])]
    return " > ".join(out)


def report(R):
    S, evos = R["S"], R["evos"]
    species, ob, direct = R["species"], R["obtain"], R["direct"]
    pre = lines_of(species, evos)
    out = []
    w = out.append
    bases = [s for s in species if not pre.get(s)]
    w("== a. Species NOT obtainable (%d)" % sum(1 for s in species if s not in ob))
    for s in species:
        if s not in ob:
            w("  %-16s line: %s" % (s, line_str(s, evos, pre)))
    miss = [s for s in bases if s not in direct]
    w("")
    w("== b. Base forms not directly obtainable (%d)" % len(miss))
    for s in miss:
        later = [x for x in species if x in ob and x != s and
                 line_str(x, evos, pre) == line_str(s, evos, pre)]
        w("  %-16s line: %s" % (s, line_str(s, evos, pre)))
        if later:
            w("      later stages obtainable: " + "; ".join(
                "%s [%s]" % (x, R["via"].get(x) or "direct") for x in later))
    w("")
    one = [s for s in species if s in direct and
           all(k in ONE_TIME for k, _, _ in S.src[s]) and len(S.src[s]) == 1]
    w("== c. Only ONE one-time direct source (%d)" % len(one))
    for s in one:
        k, r, t = S.src[s][0]
        w("  %-16s %s/%s: %s" % (s, k, r, t))
    w("")
    late = [s for s in species if s in direct and
            all(r in ("kanto", "orange", "other") or k in ONE_TIME
                for k, r, _ in S.src[s]) and
            not all(k in ONE_TIME for k, _, _ in S.src[s])]
    ev = [s for s in species if s in direct and
          all(k in ONE_TIME or k in ("roam", "swarm", "hunt") for k, _, _ in S.src[s])]
    w("== d1. Direct sources all Kanto/Orange/other (wild or one-time) (%d)" % len(late))
    for s in late:
        w("  %-16s %s" % (s, "; ".join("%s/%s %s" % x for x in S.src[s][:4])))
    w("== d2. Only event-like sources: gift/static/trade/roam/swarm/hunt (%d)" % len(ev))
    for s in ev:
        w("  %-16s %s" % (s, "; ".join("%s/%s %s" % x for x in S.src[s][:3])))
    w("")
    w("== Blocked evolutions (%d)" % len(R["blocked"]))
    for b in R["blocked"]:
        w("  " + b)
    w("== Evo items with only weak evidence (not in maps/marts): " +
      (", ".join(R["weak"]) or "none"))
    w("== Unmapped evo labels: " + (", ".join(R["unmapped"]) or "none"))
    w("== Debug-only gives ignored (%d): %s" % (
        len(S.debug), "; ".join(S.debug[:20])))
    w("== Parser notes / unparsed:")
    for n in R["notes"] + S.unparsed:
        w("  " + n)
    w("")
    w("== e. Counts")
    w("  species total: %d (variants %d)" % (len(species), len(R["variants"])))
    w("  directly obtainable: %d" % len(direct))
    w("  obtainable incl. evolutions: %d" % len(ob))
    w("  NOT obtainable: %d" % sum(1 for s in species if s not in ob))
    w("  base forms: %d, not directly obtainable: %d" % (len(bases), len(miss)))
    w("")
    w("== Full per-species sources")
    for s in species:
        tag = "OK " if s in ob else "NO "
        if s in S.src:
            w("%s%s" % (tag, s))
            for k, r, t in S.src[s]:
                w("      %s/%s: %s" % (k, r, t))
        else:
            w("%s%s  (%s)" % (tag, s, R["via"].get(s, "no source")))
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=os.getcwd())
    ap.add_argument("--out")
    a = ap.parse_args()
    text = report(analyse(Repo(a.repo)))
    print(text)
    if a.out:
        with open(a.out, "w") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    sys.exit(main())
