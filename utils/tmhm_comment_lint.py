#!/usr/bin/env python3
"""Keep the TM/HM/Tutor comments in data/pokemon/evos_attacks_*.asm in sync
with the `tmhm` lines in data/pokemon/base_stats/*.asm.

Each *EvosAttacks label gets a comment block directly below it:

    AbraEvosAttacks:
    ; TM: HEADBUTT, CURSE, TOXIC, ...
    ; HM: FLASH
    ; Tutor: TELEPORT, SEISMIC_TOSS

Moves are listed in TM/HM/tutor number order; "-" means none. Long lists wrap
onto indented ";" continuation lines.

Labels are matched to base_stats files by position: the evos_attacks pointer
table and the base_stats.asm INCLUDE list are in the same species order.

Usage:
    tmhm_comment_lint.py          check only, exit 1 if any comment is stale
    tmhm_comment_lint.py --fix    rewrite the comments from base_stats
"""

import argparse
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ITEM_CONSTANTS = "constants/item_constants.asm"
BASE_STATS = "data/pokemon/base_stats.asm"
POINTERS = "data/pokemon/evos_attacks_pointers.asm"
EVOS_FILES = [
    "data/pokemon/evos_attacks_lines1.asm",
    "data/pokemon/evos_attacks_lines2.asm",
    "data/pokemon/evos_attacks_legendaries.asm",
]
WRAP = 100

HEAD_RE = re.compile(r"^; (TM|HM|Tutor): ")
CONT_RE = re.compile(r"^;\s{2,}\S")
LABEL_RE = re.compile(r"^(\w+EvosAttacks):")


def read(path):
    with open(os.path.join(REPO, path)) as f:
        return f.read().split("\n")


def tmhm_order():
    """Move -> (category, number) from the add_tm/add_hm/add_mt lists."""
    order = {}
    counts = {"tm": 0, "hm": 0, "mt": 0}
    for line in read(ITEM_CONSTANTS):
        m = re.match(r"^\s*add_(tm|hm|mt)\s+(\w+)", line)
        if m:
            kind, move = m.groups()
            counts[kind] += 1
            order[move] = (kind, counts[kind])
    return order


def base_stats_files():
    files = []
    for line in read(BASE_STATS):
        m = re.match(r'^INCLUDE "(data/pokemon/base_stats/\w+\.asm)"', line)
        if m:
            files.append(m.group(1))
    return files


def pointer_labels():
    labels = []
    for line in read(POINTERS):
        m = re.match(r"^\s*dw (\w+EvosAttacks)\b", line)
        if m:
            labels.append(m.group(1))
    return labels


def tmhm_moves(path):
    """Moves on the tmhm line(s) of one base_stats file."""
    moves = []
    for line in read(path):
        code = line.split(";", 1)[0]
        m = re.match(r"^\s*tmhm\b(.*)", code)
        if m:
            moves += [x.strip() for x in m.group(1).split(",") if x.strip()]
    return moves


def is_block_line(lines, j, first=0):
    """Is lines[j] part of a block (a head, or a continuation after one)?"""
    if HEAD_RE.match(lines[j]):
        return True
    return (CONT_RE.match(lines[j]) is not None and j > first
            and is_block_line(lines, j - 1, first))


def wrap(head, moves):
    if not moves:
        return [head + "-"]
    indent = ";" + " " * (len(head) - 1)
    lines, cur = [], head
    for i, move in enumerate(moves):
        piece = move + ("," if i < len(moves) - 1 else "")
        if cur not in (head, indent) and len(cur) + 1 + len(piece) > WRAP:
            lines.append(cur.rstrip())
            cur = indent
        cur += ("" if cur in (head, indent) else " ") + piece
    lines.append(cur)
    return lines


def build_comment(path, order, problems):
    groups = {"tm": [], "hm": [], "mt": []}
    for move in tmhm_moves(path):
        if move not in order:
            problems.append(f"{path}: {move} is not a TM, HM, or tutor move")
            continue
        groups[order[move][0]].append(move)
    for kind in groups:
        groups[kind] = sorted(set(groups[kind]), key=lambda mv: order[mv][1])
    return (wrap("; TM: ", groups["tm"])
            + wrap("; HM: ", groups["hm"])
            + wrap("; Tutor: ", groups["mt"]))


def main():
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fix", action="store_true",
                    help="rewrite stale comments instead of reporting them")
    args = ap.parse_args()

    problems = []
    order = tmhm_order()
    labels = pointer_labels()
    files = base_stats_files()
    if len(labels) != len(files):
        print(f"{POINTERS} has {len(labels)} entries but {BASE_STATS} "
              f"includes {len(files)} files; can't pair them", file=sys.stderr)
        return 1

    wanted = {lab: build_comment(f, order, problems)
              for lab, f in zip(labels, files)}
    source = dict(zip(labels, files))
    seen = set()
    stale = 0

    for path in EVOS_FILES:
        lines = read(path)
        out = []
        changed = False
        i = 0
        while i < len(lines):
            line = lines[i]
            i += 1
            m = LABEL_RE.match(line)
            if not m or m.group(1) not in wanted:
                out.append(line)
                continue
            label = m.group(1)
            seen.add(label)
            # A block left above the label is misplaced; drop it.
            start = len(out)
            while start > 0 and is_block_line(out, start - 1):
                start -= 1
            misplaced = start < len(out)
            del out[start:]
            # The block belongs directly under the label.
            end = i
            while end < len(lines) and is_block_line(lines, end, i):
                end += 1
            old = lines[i:end]
            i = end
            new = wanted[label]
            if old != new or misplaced:
                stale += 1
                changed = True
                if not args.fix:
                    problems.append(
                        f"{path}: {label} comment differs from {source[label]}"
                        if not misplaced else
                        f"{path}: {label} comment is above the label")
            out.append(line)
            out.extend(new)
        if changed and args.fix:
            with open(os.path.join(REPO, path), "w") as f:
                f.write("\n".join(out))

    for label in labels:
        if label not in seen:
            problems.append(f"{label} is in {POINTERS} but not defined in "
                            f"any evos_attacks file")

    for p in problems:
        print(p, file=sys.stderr)
    if args.fix and stale:
        print(f"updated {stale} comment block(s)")
    if problems:
        if not args.fix and stale:
            print(f"{stale} stale; run utils/tmhm_comment_lint.py --fix",
                  file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
