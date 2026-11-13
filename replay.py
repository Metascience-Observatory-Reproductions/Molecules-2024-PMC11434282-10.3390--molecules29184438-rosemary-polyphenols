"""Regenerate the SD columns (and the chlorogenic acid means) of Tables 1 and 2 of
Bejenaru et al., Molecules 2024; 29(18): 4438, with NumPy's legacy generator, seed 0.

One seed, ten consecutive blocks of 12 uniform draws (stream positions 0-119), one per row
Ro_1..Ro_12. Nine blocks appear in the tables; the sixth (positions 60-71) does not.

Writes compare.csv (published, generated = the generator's exact output, diff = published -
generated) and exits non-zero if any cell listed as reproduced differs from the published value
at its printed precision. Needs only NumPy.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ---- the recipe: seed once, draw in order --------------------------------------------------
np.random.seed(0)
GEN = {}
GEN["TPC (mg GAE/g d.w.) SD"] = np.random.uniform(10, 30, 12)                # positions   0-11
GEN["DPPH IC50 (μg/mL) SD"] = np.random.uniform(5, 15, 12)                    # positions  12-23
GEN["AChE IC50 (mg/mL) SD"] = np.random.uniform(0.1, 0.5, 12)                 # positions  24-35
GEN["Rosmarinic Acid (mg/g) SD"] = np.random.uniform(1, 5, 12)                # positions  36-47
GEN["Protocatechuic Acid (μg/g) SD"] = np.random.uniform(0.1, 2.0, 12)        # positions  48-59
unused_60_71 = np.random.random_sample(12)                                    # positions  60-71: not in the tables
GEN["Ferulic Acid (μg/g) SD"] = np.random.uniform(1, 5, 12)                   # positions  72-83
GEN["Caffeic Acid (μg/g) SD"] = np.random.uniform(5, 15, 12)                  # positions  84-95
GEN["Chlorogenic Acid (μg/g) mean"] = np.random.uniform(0.1, 4.0, 12)         # positions  96-107
GEN["Chlorogenic Acid (μg/g) SD"] = np.random.uniform(0.05, 0.5, 12)          # positions 108-119

# cells that are NOT reproduced (row numbers 1-12 = Ro_1..Ro_12); see README "Not explained"
NOT_REPRODUCED = {
    ("Protocatechuic Acid (μg/g) SD", 1), ("Protocatechuic Acid (μg/g) SD", 12),
    ("Chlorogenic Acid (μg/g) SD", 4), ("Chlorogenic Acid (μg/g) mean", 7),
}

# ---- compare with the published values -----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "rosemary_tables.csv", encoding="utf-8")))
out, ok, n, bad = [], {}, {}, []
for i, r in enumerate(rows, start=1):
    rec = {"Sample": r["Sample"], "Month": r["Month"]}
    for col, g in GEN.items():
        text = r[col]
        dec = len(text.split(".")[1]) if "." in text else 0
        pub, gen = float(text), float(g[i - 1])
        same = round(gen, dec) == round(pub, dec) and abs(pub - gen) <= 0.5 * 10 ** -dec + 1e-12
        d = pub - gen
        rec[f"{col}_published"] = text
        rec[f"{col}_generated"] = repr(gen)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        if (col, i) in NOT_REPRODUCED:
            continue
        n[col] = n.get(col, 0) + 1
        ok[col] = ok.get(col, 0) + same
        if not same:
            bad.append((col, r["Sample"], text, gen))
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col in GEN:
    print(f"{col}: {ok[col]} of {n[col]} reproduced")
print("\nNot reproduced (published vs generated):")
for col, i in sorted(NOT_REPRODUCED, key=lambda t: (t[0], t[1])):
    text = rows[i - 1][col]
    gen = float(GEN[col][i - 1])
    extra = f" (generated / 10 = {gen / 10:.5f})" if col.endswith(" SD") else ""
    print(f"  {rows[i - 1]['Sample']} {col}: published {text}, generated {gen:.5f}{extra}")
for b in bad:
    print("MISMATCH", b)
tot_ok, tot_n = sum(ok.values()), sum(n.values())
print(f"\n{tot_ok} of {tot_n} cells reproduced ({len(GEN)} columns of Tables 1 and 2; "
      f"{len(NOT_REPRODUCED)} more cells of these columns not reproduced, listed above).")
sys.exit(0 if tot_ok == tot_n else 1)
