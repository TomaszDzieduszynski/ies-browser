"""Generate synthetic IES (LM-63-2002) sample files for the repo (no manufacturer data).

python tools/make_samples.py  ->  samples/<group>/<name>.ies
"""
import math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "samples")


def write(path, title, V, H, fn, lumens=1000, watts=10):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rows = [[max(0.0, fn(v, h)) for v in V] for h in H]
    peak = max(max(r) for r in rows) or 1
    rows = [[1000 * x / peak for x in r] for r in rows]          # peak = 1000 cd
    def wrap(vals):
        out, line = [], []
        for x in vals:
            line.append(f"{x:.1f}" if isinstance(x, float) else str(x))
            if len(line) == 10: out.append(" ".join(line)); line = []
        if line: out.append(" ".join(line))
        return out
    L = ["IESNA:LM-63-2002",
         "[TEST] synthetic",
         "[MANUFAC] ies-browser sample (synthetic, CC0)",
         f"[LUMINAIRE] {title}",
         "[LAMP] generic",
         "TILT=NONE",
         f"1 {lumens} 1 {len(V)} {len(H)} 1 2 0.1 0.1 0",
         f"1.0 1.0 {watts}"]
    L += wrap(V) + wrap(H)
    for r in rows: L += wrap(r)
    with open(path, "w", newline="\r\n") as f:
        f.write("\n".join(L) + "\n")


def spot(half):                                   # cos^n beam with given half-angle at 50 %
    n = math.log(0.5) / math.log(math.cos(math.radians(half)))
    return lambda v, h: math.cos(math.radians(v)) ** n if v < 90 else 0.0


V90 = list(range(0, 91, 5))
V180 = list(range(0, 181, 5))
ALLH = list(range(0, 360, 15))

write(f"{OUT}/downlights/spot_12deg.ies", "Narrow spot 12 deg", V90, [0], spot(6))
write(f"{OUT}/downlights/flood_40deg.ies", "Flood 40 deg", V90, [0], spot(20))
write(f"{OUT}/downlights/wide_90deg.ies", "Wide 90 deg", V90, [0], spot(45))
write(f"{OUT}/downlights/ring_scallop.ies", "Spot with halo ring", V90, [0],
      lambda v, h: (math.cos(math.radians(v)) ** 30 + 0.35 * math.exp(-((v - 32) / 6) ** 2)) if v < 90 else 0)

def batwing(v, h):
    if v >= 90: return 0.0
    c = math.cos(math.radians(h)) ** 2                        # 1 in C0 (along the luminaire), 0 across
    wing = math.exp(-((v - 38) / 14) ** 2) + 0.35 * math.cos(math.radians(v))
    plain = math.cos(math.radians(v)) ** 1.5
    return c * wing + (1 - c) * 0.8 * plain
write(f"{OUT}/linear/batwing.ies", "Linear batwing (quadrant symmetric)", V90, list(range(0, 91, 15)), batwing)
write(f"{OUT}/linear/elliptical_beam.ies", "Elliptical beam 40x10 deg", list(range(0, 91, 1)), list(range(0, 91, 3)),
      lambda v, h: math.exp(-(math.radians(v) ** 2) * ((math.cos(math.radians(h)) / math.radians(20)) ** 2
                                                       + (math.sin(math.radians(h)) / math.radians(5)) ** 2)))

write(f"{OUT}/wall/wallwasher.ies", "Asymmetric wallwasher (throws toward C90)", V90, ALLH,
      lambda v, h: (0.08 * math.cos(math.radians(v))
                    + max(0, math.sin(math.radians(h))) ** 2 * (min(v, 68) / 68) ** 2.2 * (1 if v < 75 else 0)) if v < 90 else 0)
write(f"{OUT}/wall/kick_30deg.ies", "Spot aimed 30 deg toward C90", V90, ALLH,
      lambda v, h: math.exp(-(math.degrees(math.acos(max(-1, min(1,
          math.cos(math.radians(v)) * math.cos(math.radians(30)) + math.sin(math.radians(v)) * math.sin(math.radians(30)) * math.sin(math.radians(h)))))) / 9) ** 2))
write(f"{OUT}/wall/up_down.ies", "Up and down wall light", V180, [0],
      lambda v, h: math.cos(math.radians(v)) ** 40 if v < 90 else 0.6 * (-math.cos(math.radians(v))) ** 12)
print("ok")
