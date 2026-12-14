#!/usr/bin/env python3
"""Contact sheets previewing Clone/Rocket/Radiant variant colour filters."""
import argparse, math, re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent

# ---- candidates: tweak here ----
VARIANTS = {
  # round 2: A = round-1 pick, B/C = tweaks with a small per-mon hue wobble
  "clone": {
    "A": dict(hue=(-40, 40), sat=0.5, bright=0.7, tint=None),
    "B": dict(hue=(-25, 25), sat=0.6, bright=0.8, tint=None),
    "C": dict(hue=(-40, 40), sat=0.5, bright=0.75, tint=((8, 10, 20), 3)),
  },
  "rocket": {
    "A": dict(hue=(0, 0), sat=1.0, bright=0.8, tint=((20, 2, 6), 5)),
    "B": dict(hue=(-15, 15), sat=0.9, bright=0.75, tint=((20, 2, 6), 6)),
    "C": dict(hue=(-10, 10), sat=1.0, bright=0.8, tint=((18, 0, 8), 5)),
  },
  "radiant": {
    "A": dict(hue=(0, 0), sat=1.0, bright=1.1, tint=((31, 24, 6), 5)),
    "B": dict(hue=(-15, 15), sat=1.1, bright=1.15, tint=((31, 24, 6), 4)),
    "C": dict(hue=(-10, 10), sat=1.0, bright=1.1, tint=((31, 28, 12), 6)),
  },
}
# locked picks (2026-12-13); the ROM port must reproduce these exactly
FINAL = {
  "clone":   dict(hue=(-25, 25), sat=0.6, bright=0.8, tint=None),
  "rocket":  dict(hue=(0, 0), sat=1.0, bright=0.8, tint=((20, 2, 6), 5)),
  "radiant": dict(hue=(0, 0), sat=1.0, bright=1.1, tint=((31, 24, 6), 5)),
}
VARIANTS["final"] = FINAL
SPECIES = ["pikachu","charizard","blastoise","mewtwo","mew","geodude","onix","steelix",
  "gengar","gyarados","dragonite","snorlax","eevee","scizor","tyranitar","umbreon",
  "rattata","zubat","koffing","ekans","houndoom","murkrow","ditto","ho_oh","suicune","magikarp"]
# --------------------------------

PS = (0, 8, 15)
LR, LG, LB = 0.213, 0.715, 0.072
CELL_W, CELL_H, GAP, LABEL_W, HEAD_H = 112, 128, 4, 90, 36

def snap(a):
    step = 360 / 32
    return math.floor(a / step + 0.5) * step

def matrix(angle, sat, bright, name):
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    H = [[LR + c*(1-LR) + s*(-LR), LG + c*(-LG) + s*(-LG), LB + c*(-LB) + s*(1-LB)],
         [LR + c*(-LR) + s*0.143, LG + c*(1-LG) + s*0.140, LB + c*(-LB) + s*(-0.283)],
         [LR + c*(-LR) + s*(-(1-LR)), LG + c*(-LG) + s*LG, LB + c*(1-LB) + s*LB]]
    k = sat
    S = [[LR+(1-LR)*k, LG-LG*k, LB-LB*k],
         [LR-LR*k, LG+(1-LG)*k, LB-LB*k],
         [LR-LR*k, LG-LG*k, LB+(1-LB)*k]]
    M = [[sum(S[i][m]*H[m][j] for m in range(3))*bright for j in range(3)] for i in range(3)]
    q = []
    for row in M:
        for v in row:
            n = math.floor(v*64 + 0.5)
            if not -128 <= n <= 127:
                print(f"warning: {name}: coefficient {n} clamped", file=sys.stderr)
                n = max(-128, min(127, n))
            q.append(n)
    return q

def clamp(v):
    return max(0, min(31, v))

def apply(q, col, tint):
    out = [clamp((q[3*i]*col[0] + q[3*i+1]*col[1] + q[3*i+2]*col[2] + 32) >> 6) for i in range(3)]
    if tint:
        tc, t = tint
        out = [clamp(out[i] + (((tc[i] - out[i]) * t) >> 4)) for i in range(3)]
    return tuple(out)

def to8(c):
    return tuple((v << 3) | (v >> 2) for v in c)

def load_species(name):
    d = ROOT / "gfx/pokemon" / name
    im = Image.open(d / "front.png")
    im = im.convert("RGBA").convert("L")
    w = im.width
    im = im.crop((0, 0, w, w))
    vals = sorted(set(im.getdata()), reverse=True)
    if len(vals) == 4:
        m = {v: i for i, v in enumerate(vals)}
    else:
        m = {v: min(range(4), key=lambda i: abs((255, 170, 85, 0)[i] - v)) for v in vals}
    idx = Image.new("P", im.size)
    idx.putdata([m[v] for v in im.getdata()])
    raw = (d / "normal.gbcpal").read_bytes()
    pal = []
    for i in range(4):
        w16 = raw[2*i] | (raw[2*i+1] << 8)
        pal.append((w16 & 31, (w16 >> 5) & 31, (w16 >> 10) & 31))
    nums = [tuple(int(x) for x in r) for r in
            re.findall(r"RGB\s+(\d+),\s*(\d+),\s*(\d+)", (d / "shiny.pal").read_text())]
    if len(nums) < 2:
        raise ValueError("shiny.pal needs 2 RGB lines")
    shiny = [pal[0], nums[0], nums[1], pal[3]]
    return idx, pal, shiny

def cell(idx, pal):
    big = idx.resize((idx.width*2, idx.height*2), Image.NEAREST)
    lut = [to8(c) for c in pal]
    img = Image.new("RGB", (CELL_W, CELL_H), lut[0])
    rgb = Image.new("RGB", big.size)
    rgb.putdata([lut[v] for v in big.getdata()])
    img.paste(rgb, ((CELL_W - big.width)//2, (CELL_H - 16 - big.height)//2))
    d = ImageDraw.Draw(img)
    d.rectangle((4, CELL_H-14, 40, CELL_H-3), fill=lut[1], outline=(0, 0, 0))
    d.rectangle((44, CELL_H-14, 80, CELL_H-3), fill=lut[2], outline=(0, 0, 0))
    return img

def variant_pal(pal, q, tint):
    return [pal[0], apply(q, pal[1], tint), apply(q, pal[2], tint), pal[3]]

def angle_for(hue, p):
    return snap(hue[0] + (hue[1] - hue[0]) * p / 15)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--species", default=",".join(SPECIES))
    ap.add_argument("--out", default=str(ROOT / "docs/variant_preview"))
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    data = {}
    for n in a.species.split(","):
        try:
            data[n] = load_species(n)
        except Exception as e:
            print(f"failed to load {n}: {e!r}", file=sys.stderr)
    font = ImageFont.load_default()
    lines, paths = [], []
    for vname, cands in VARIANTS.items():
        # precompute matrices
        mats = {}
        for cn, c in cands.items():
            for p in PS:
                ang = angle_for(c["hue"], p)
                q = matrix(ang, c["sat"], c["bright"], f"{vname}/{cn}/p{p}")
                mats[cn, p] = q
                lines.append(f"{vname} {cn} p{p:<2} angle={ang:7.2f} q={q}")
        heads = ["normal", "shiny"] + [f"{cn} p{p}" for cn in cands for p in PS] \
                + [f"{cn} shiny p8" for cn in cands]
        W = LABEL_W + len(heads) * (CELL_W + GAP)
        H = HEAD_H + len(data) * (CELL_H + GAP)
        sheet = Image.new("RGB", (W, H), (40, 40, 40))
        d = ImageDraw.Draw(sheet)
        d.text((4, 4), f"variant: {vname}", fill=(255, 255, 255), font=font)
        for i, h in enumerate(heads):
            d.text((LABEL_W + i*(CELL_W+GAP) + 4, 20), h, fill=(255, 255, 0), font=font)
        for r, (n, (idx, pal, shiny)) in enumerate(data.items()):
            y = HEAD_H + r*(CELL_H+GAP)
            d.text((4, y + 4), n, fill=(255, 255, 255), font=font)
            pals = [pal, shiny]
            for cn, c in cands.items():
                for p in PS:
                    pals.append(variant_pal(pal, mats[cn, p], c["tint"]))
            for cn, c in cands.items():
                pals.append(variant_pal(shiny, mats[cn, 8], c["tint"]))
            for i, pl in enumerate(pals):
                sheet.paste(cell(idx, pl), (LABEL_W + i*(CELL_W+GAP), y))
        p = out / f"{vname}.png"
        sheet.save(p); paths.append((p, sheet.size))
    (out / "matrices.txt").write_text("\n".join(lines) + "\n")
    for p, sz in paths:
        print(p, sz)
    print(out / "matrices.txt")

main()
