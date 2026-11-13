"""Consistency checks on Tables 1-3 of Bejenaru et al., Molecules 2024; 29(18): 4438 that need no
random-number generator. Reads rosemary_tables.csv and table3_correlations.csv."""
import csv
import itertools
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "rosemary_tables.csv", encoding="utf-8")))
COLS = [c[:-5] for c in rows[0] if c.endswith(" mean")]
mean = {c: np.array([float(r[c + " mean"]) for r in rows]) for c in COLS}
sd = {c: np.array([float(r[c + " SD"]) for r in rows]) for c in COLS}
text = {c: [r[c + " mean"] for r in rows] for c in COLS}
SAMPLES = [r["Sample"] for r in rows]

print("1. Table 3: Pearson r recomputed from the monthly means of Tables 1 and 2 (n = 12)")
t3 = list(csv.DictReader(open(HERE / "table3_correlations.csv", encoding="utf-8")))
acts = {"TPC [mg GAE/g d.w.]": "TPC (mg GAE/g d.w.)", "DPPH IC50 [μg/mL]": "DPPH IC50 (μg/mL)",
        "AChE IC50 [mg/mL]": "AChE IC50 (mg/mL)"}
cmpd = {r["Phenolic Compound"]: r for r in t3}
names = {"Rosmarinic acid [mg/g]": "Rosmarinic Acid (mg/g)", "Caffeic acid [μg/g]": "Caffeic Acid (μg/g)",
         "Ferulic acid [μg/g]": "Ferulic Acid (μg/g)", "Protocatechuic acid [μg/g]": "Protocatechuic Acid (μg/g)",
         "Chlorogenic acid [μg/g]": "Chlorogenic Acid (μg/g)", "TPC [mg GAE/g d.w.]": "TPC (mg GAE/g d.w.)"}
hit = tot = 0
for rname, r in cmpd.items():
    for aname, acol in acts.items():
        if not r[aname]:
            continue
        rr = np.corrcoef(mean[names[rname]], mean[acol])[0, 1]
        tot += 1
        hit += round(rr, 3) == float(r[aname])
print(f"   {hit} of {tot} published r values equal r of the published means (3 decimals)")
chl = mean["Chlorogenic Acid (μg/g)"].copy()
chl[6] = 2.96725668627812   # the generated Ro_7 value (replay.py), in place of the printed 4.251
alt = [float(round(np.corrcoef(chl, mean[a])[0, 1], 3)) for a in acts.values()]
print(f"   chlorogenic acid with Ro_7 = 2.967 instead of 4.251: r = {alt} "
      f"(published {[float(cmpd['Chlorogenic acid [μg/g]'][a]) for a in acts]})")

print("\n2. Seasonal averages stated in the text (Sections 2.4, 2.7, 3.4) vs the Table means")
SEASON = {"winter": [10, 11, 0], "spring": [1, 2, 3], "summer": [4, 5, 6], "fall": [7, 8, 9]}
STATED = [("TPC (mg GAE/g d.w.)", "winter", "211.2"), ("TPC (mg GAE/g d.w.)", "summer", "152.4"),
          ("DPPH IC50 (μg/mL)", "winter", "111.73"), ("DPPH IC50 (μg/mL)", "fall", "155.15"),
          ("AChE IC50 (mg/mL)", "summer", "2.605"), ("AChE IC50 (mg/mL)", "winter", "3.356"),
          ("Rosmarinic Acid (mg/g)", "winter", "28.23"), ("Rosmarinic Acid (mg/g)", "summer", "15.69"),
          ("Caffeic Acid (μg/g)", "spring", "176.41"), ("Caffeic Acid (μg/g)", "summer", "132.31"),
          ("Ferulic Acid (μg/g)", "winter", "56.35"), ("Ferulic Acid (μg/g)", "fall", "34.95"),
          ("Protocatechuic Acid (μg/g)", "summer", "12.11"), ("Protocatechuic Acid (μg/g)", "winter", "1.68"),
          ("Chlorogenic Acid (μg/g)", "fall", "2.42"), ("Chlorogenic Acid (μg/g)", "spring", "1.21")]
n_match = n_none = 0
for col, season, s in STATED:
    dec = len(s.split(".")[1])
    v = mean[col][SEASON[season]].mean()
    m = round(v, dec) == float(s)
    n_match += m
    anysub = ["+".join(SAMPLES[j] for j in sub) for k in (2, 3, 4) for sub in itertools.combinations(range(12), k)
              if round(mean[col][list(sub)].mean(), dec) == float(s)]
    n_none += not anysub
    print(f"   {col:28s} {season:6s} stated {s:>7s}  3-month mean {v:.{dec + 1}f}  "
          f"{'matches' if m else 'differs'}"
          + ("" if m else "; no average of any 2-4 months matches" if not anysub
             else f"; equals the average of {', '.join(anysub)} only"))
print(f"   {n_match} of {len(STATED)} match the Dec-Feb / Mar-May / Jun-Aug / Sep-Nov means; "
      f"{n_none} match no average of any 2, 3 or 4 months")

print("\n3. SD larger than the mean (non-negative concentrations)")
print("   With n non-negative replicates the sample SD is at most sqrt(n) x mean (sqrt(3) = 1.732).")
for c in COLS:
    for i in range(12):
        if sd[c][i] > mean[c][i]:
            print(f"   {SAMPLES[i]} {c}: {text[c][i]} ± {rows[i][c + ' SD']}  (SD / mean = {sd[c][i] / mean[c][i]:.2f}"
                  f"; needs n >= {math.ceil((sd[c][i] / mean[c][i]) ** 2)} replicates)")

print("\n4. SDs vs means within each column (Pearson r of SD on mean, n = 12)")
for c in COLS:
    cv = sd[c] / mean[c] * 100
    print(f"   {c:28s} r = {np.corrcoef(mean[c], sd[c])[0, 1]:+.2f}   CV range {cv.min():.1f}-{cv.max():.1f}%")

print("\n5. Trailing zeros in the last printed digit (means vs SDs)")
for c in COLS:
    tm = sum(t.endswith("0") for t in text[c])
    ts = sum(r[c + " SD"].endswith("0") for r in rows)
    print(f"   {c:28s} means {tm:2d} of 12   SDs {ts:2d} of 12")

print("\n6. Repeated values")
allv = [(t, c, SAMPLES[i]) for c in COLS for i, t in enumerate(text[c])]
seen = {}
for t, c, s in allv:
    seen.setdefault(t, []).append(f"{s} {c} mean")
for t, where in seen.items():
    if len(where) > 1:
        print(f"   {t}: " + "; ".join(where))

print("\n7. Ranges stated in Sections 2.1-2.3 vs Table 1")
for c, lo, hi in (("TPC (mg GAE/g d.w.)", "137.2", "232.3"), ("DPPH IC50 (μg/mL)", "95.32", "172.80"),
                  ("AChE IC50 (mg/mL)", "1.716", "3.980")):
    print(f"   {c}: stated {lo}-{hi}, table {min(text[c], key=float)}-{max(text[c], key=float)}")
