# Reproducing data in "Polyphenols Investigation and Antioxidant and Anticholinesterase Activities of Rosmarinus officinalis L. Species from Southwest Romania Flora" with a random number generator

**Summary**
- The standard deviations printed in Tables 1 and 2, and the chlorogenic acid means of Table 2, are reproduced by NumPy's legacy generator with seed 0: **104 of 108 cells** in nine columns (4 cells do not reproduce, see *Not explained*).
- The nine columns are consecutive blocks of 12 draws from one stream (positions 0-119, one block per sample Ro_1 to Ro_12), each mapped to a plain range such as `10 + 20 * u`.
- The paper presents these values as measurements: "TPC and in vitro activities (antioxidant and anti-AChE) with SDs over the 12-month period". It does not say that any value was simulated or generated.
- The other 7 columns of means (Table 1 and Table 2) are not reproduced by any indexed generator. Table 3's 17 correlation coefficients are the Pearson r of the printed means.

## Paper

Bejenaru L. E., Biţă A., Mogoşanu G. D., Segneanu A.-E., Radu A., Ciocîlteu M. V., Bejenaru C.
"Polyphenols Investigation and Antioxidant and Anticholinesterase Activities of Rosmarinus
officinalis L. Species from Southwest Romania Flora." *Molecules* 2024; 29(18): 4438.
[doi:10.3390/molecules29184438](https://doi.org/10.3390/molecules29184438) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11434282).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Rosemary leaves "were collected over a 12-month period (February 2022 to January 2023)" in Dolj
County (Section 4.1), giving samples Ro_1 (February 2022) to Ro_12 (January 2023).
- **Table 1**, "TPC and in vitro activities (antioxidant and anti-AChE) with SDs over the 12-month
  period": total phenolic content, DPPH IC50 and AChE IC50, each printed as `mean ± SD`.
- **Table 2**, "Concentrations of the main polyphenolic acids with SDs over the 12-month period":
  rosmarinic, caffeic, ferulic, protocatechuic and chlorogenic acid, printed as `mean ± SD`.
- **Table 3** gives Pearson correlations between these (Section 4.9: "Descriptive statistics,
  including means and SDs, were calculated for each month").
- Section 4.3: "Extraction was performed once for each sample". Sections 4.4-4.6 say TPC, DPPH and
  AChE measurements were done "in triplicate". Section 4.7 (UHPLC/MS) gives no replicate number.
- The Data Availability Statement says "Publicly available datasets were analyzed in this study.
  These data can be found here: [https://gofile.me/7rkqY/O1HMF0PLS] (accessed on 30 July 2024)."
  We did not open that link.

`rosemary_tables.csv` is Tables 1 and 2 transcribed with the paper's column names, split into
mean and SD columns; `table3_correlations.csv` is Table 3.

## Finding

Seed once, then draw in order:

```python
import numpy as np

np.random.seed(0)
tpc_sd        = np.random.uniform(10, 30, 12)     # Table 1 TPC SD            positions   0-11
dpph_sd       = np.random.uniform(5, 15, 12)      # Table 1 DPPH IC50 SD                 12-23
ache_sd       = np.random.uniform(0.1, 0.5, 12)   # Table 1 AChE IC50 SD                 24-35
rosmarinic_sd = np.random.uniform(1, 5, 12)       # Table 2 rosmarinic acid SD           36-47
protocat_sd   = np.random.uniform(0.1, 2.0, 12)   # Table 2 protocatechuic acid SD       48-59
_unused       = np.random.random_sample(12)       # no table column                      60-71
ferulic_sd    = np.random.uniform(1, 5, 12)       # Table 2 ferulic acid SD              72-83
caffeic_sd    = np.random.uniform(5, 15, 12)      # Table 2 caffeic acid SD              84-95
chlorogenic_m = np.random.uniform(0.1, 4.0, 12)   # Table 2 chlorogenic acid mean        96-107
chlorogenic_sd= np.random.uniform(0.05, 0.5, 12)  # Table 2 chlorogenic acid SD         108-119
```

- Row i of each table is draw i of the block (Ro_1 first). Each printed value is the draw rounded
  to the printed number of decimals (1 for TPC SD, 2 for DPPH SD, 3 otherwise).
- **Cells reproduced** (of 12 per column): TPC SD 12, DPPH SD 12, AChE SD 12, rosmarinic SD 12,
  protocatechuic SD 10, ferulic SD 12, caffeic SD 12, chlorogenic mean 11, chlorogenic SD 11.
- By screen finding: Table 1 (DPPH and AChE SDs) 24 of 24; Table 2 68 of 68. The 12 TPC SD cells
  (positions 0-11) were found by re-screening all columns of both tables, and are not in the
  screen's findings.
- The bounds are the roundest ones consistent with every reproduced cell, found by the screen's fit
  (for example `10 + 20 * u`, not `10.10 + 19.84 * u`). The TPC SD column has one decimal, so its
  bounds are the least constrained.
- The reproduced SDs bear no relation to the printed means (Supporting observation 4).
- Block order is TPC, DPPH, AChE, rosmarinic, protocatechuic, (skipped), ferulic, caffeic,
  chlorogenic. That is not the order of Table 2's columns.

Run `python replay.py` (NumPy only). It writes `compare.csv` and exits non-zero on any mismatch.
Its last line is:

    104 of 104 cells reproduced (9 columns of Tables 1 and 2; 4 more cells of these columns not reproduced, listed above).

## Published vs generated values

Generated values are rounded as printed; the exact values and the differences are in `compare.csv`.
† marks the four cells that do not reproduce.

<table>
<tr><th rowspan="2">Sample</th><th colspan="2">TPC (mg GAE/g d.w.) SD</th><th colspan="2">DPPH IC50 (μg/mL) SD</th><th colspan="2">AChE IC50 (mg/mL) SD</th><th colspan="2">Rosmarinic Acid (mg/g) SD</th><th colspan="2">Protocatechuic Acid (μg/g) SD</th><th colspan="2">Ferulic Acid (μg/g) SD</th><th colspan="2">Caffeic Acid (μg/g) SD</th><th colspan="2">Chlorogenic Acid (μg/g) mean</th><th colspan="2">Chlorogenic Acid (μg/g) SD</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>Ro_1</td><td>21.0</td><td>21.0</td><td>10.68</td><td>10.68</td><td>0.147</td><td>0.147</td><td>3.448</td><td>3.448</td><td><b>0.069</b></td><td><b>0.699</b>†</td><td>4.907</td><td>4.907</td><td>10.666</td><td>10.666</td><td>2.387</td><td>2.387</td><td>0.150</td><td>0.150</td></tr>
<tr><td>Ro_2</td><td>24.3</td><td>24.3</td><td>14.26</td><td>14.26</td><td>0.356</td><td>0.356</td><td>3.468</td><td>3.468</td><td>0.791</td><td>0.791</td><td>3.419</td><td>3.419</td><td>7.654</td><td>7.654</td><td>0.178</td><td>0.178</td><td>0.479</td><td>0.479</td></tr>
<tr><td>Ro_3</td><td>22.1</td><td>22.1</td><td>5.71</td><td>5.71</td><td>0.157</td><td>0.157</td><td>4.775</td><td>4.775</td><td>1.183</td><td>1.183</td><td>3.957</td><td>3.957</td><td>10.232</td><td>10.232</td><td>3.333</td><td>3.333</td><td>0.251</td><td>0.251</td></tr>
<tr><td>Ro_4</td><td>20.9</td><td>20.9</td><td>5.87</td><td>5.87</td><td>0.478</td><td>0.478</td><td>3.727</td><td>3.727</td><td>0.933</td><td>0.933</td><td>1.157</td><td>1.157</td><td>5.939</td><td>5.939</td><td>0.118</td><td>0.118</td><td><b>0.043</b></td><td><b>0.431</b>†</td></tr>
<tr><td>Ro_5</td><td>18.5</td><td>18.5</td><td>5.20</td><td>5.20</td><td>0.309</td><td>0.309</td><td>2.438</td><td>2.438</td><td>1.978</td><td>1.978</td><td>2.131</td><td>2.131</td><td>10.759</td><td>10.759</td><td>2.743</td><td>2.743</td><td>0.365</td><td>0.365</td></tr>
<tr><td>Ro_6</td><td>22.9</td><td>22.9</td><td>13.33</td><td>13.33</td><td>0.266</td><td>0.266</td><td>2.748</td><td>2.748</td><td>0.294</td><td>0.294</td><td>1.481</td><td>1.481</td><td>14.293</td><td>14.293</td><td>1.153</td><td>1.153</td><td>0.184</td><td>0.184</td></tr>
<tr><td>Ro_7</td><td>18.8</td><td>18.8</td><td>12.78</td><td>12.78</td><td>0.206</td><td>0.206</td><td>3.791</td><td>3.791</td><td>0.497</td><td>0.497</td><td>2.185</td><td>2.185</td><td>8.186</td><td>8.186</td><td><b>4.251</b></td><td><b>2.967</b>†</td><td>0.416</td><td>0.416</td></tr>
<tr><td>Ro_8</td><td>27.8</td><td>27.8</td><td>13.70</td><td>13.70</td><td>0.410</td><td>0.410</td><td>1.241</td><td>1.241</td><td>0.406</td><td>0.406</td><td>1.475</td><td>1.475</td><td>11.674</td><td>11.674</td><td>3.853</td><td>3.853</td><td>0.228</td><td>0.228</td></tr>
<tr><td>Ro_9</td><td>29.3</td><td>29.3</td><td>14.79</td><td>14.79</td><td>0.282</td><td>0.282</td><td>3.667</td><td>3.667</td><td>1.341</td><td>1.341</td><td>2.272</td><td>2.272</td><td>6.318</td><td>6.318</td><td>1.070</td><td>1.070</td><td>0.446</td><td>0.446</td></tr>
<tr><td>Ro_10</td><td>17.7</td><td>17.7</td><td>12.99</td><td>12.99</td><td>0.327</td><td>0.327</td><td>3.683</td><td>3.683</td><td>0.581</td><td>0.581</td><td>2.657</td><td>2.657</td><td>12.163</td><td>12.163</td><td>2.347</td><td>2.347</td><td>0.312</td><td>0.312</td></tr>
<tr><td>Ro_11</td><td>25.8</td><td>25.8</td><td>9.61</td><td>9.61</td><td>0.108</td><td>0.108</td><td>1.842</td><td>1.842</td><td>0.986</td><td>0.986</td><td>1.257</td><td>1.257</td><td>7.894</td><td>7.894</td><td>2.409</td><td>2.409</td><td>0.447</td><td>0.447</td></tr>
<tr><td>Ro_12</td><td>20.6</td><td>20.6</td><td>12.81</td><td>12.81</td><td>0.347</td><td>0.347</td><td>1.516</td><td>1.516</td><td><b>0.056</b></td><td><b>0.564</b>†</td><td>3.770</td><td>3.770</td><td>6.832</td><td>6.832</td><td>2.332</td><td>2.332</td><td>0.362</td><td>0.362</td></tr>
</table>

## Technical notes

- `np.random.uniform(low, high, n)` on the legacy `RandomState` is `low + (high - low) * u` with
  `u` from `random_sample`, one 53-bit double per draw. Stream position k is the k-th double after
  `np.random.seed(0)`; the screen calls this `numpy_legacy:uniform`. No MATLAB or R replay is
  provided: `rng(0)` in MATLAB and `set.seed(0)` in R start different streams.
- A column is accepted when every printed value equals the draw rounded to its printed decimals.
  The screen's fit and `replay.py` agree on all 104 cells.

## Supporting observations (`python checks.py`)

1. **Table 3 follows the printed means, including the one that does not reproduce.**
   All 17 of Table 3's r values equal Pearson r of the printed monthly means (n = 12) to three
   decimals. Replacing the printed chlorogenic acid mean 4.251 for Ro_7 by the generated 2.967
   gives r = -0.001, 0.342, -0.235 instead of the published -0.097, 0.353, -0.405.
2. **A printed value is repeated.** 4.251 is the Ro_3 protocatechuic acid mean and the Ro_7
   chlorogenic acid mean. It is the only repeated value among the 96 printed means.
3. **Seasonal averages in the text mostly do not follow from the tables.** Sections 2.4 and 2.7
   give a highest and a lowest seasonal average for each measurement. Averaging the printed
   monthly means over Dec-Feb, Mar-May, Jun-Aug and Sep-Nov reproduces 4 of the 16 stated figures.
   11 of the other 12 equal the average of no group of 2, 3 or 4 months. The ranges in Sections 2.1-2.3
   (for example TPC 137.2 to 232.3) do match Table 1.
4. **SD does not depend on the mean.** Within each column the SD and the mean are weakly related
   (Pearson r from -0.23 to +0.59, n = 12), and the coefficient of variation ranges up to 269%
   (chlorogenic acid). Ro_2 chlorogenic acid is printed as 0.178 ± 0.479. A non-negative sample
   of n values has SD at most sqrt(n) times its mean, so this needs 8 or more replicates; the
   paper reports triplicates for TPC, DPPH and AChE, and none for UHPLC/MS.
5. **Trailing zeros.** In Table 1, DPPH means end in 0 in 11 of 12 rows and AChE means in 8 of 12;
   the SDs end in 0 in 2 and 1 of 12. Many of the means look like one-decimal values printed to
   two or three places; the generated SDs do not.

## Not explained

- **Four SD and mean cells in reproduced columns.** Published against generated:
  Ro_1 protocatechuic acid SD 0.069 vs 0.699; Ro_12 protocatechuic acid SD 0.056 vs 0.564;
  Ro_4 chlorogenic acid SD 0.043 vs 0.431; Ro_7 chlorogenic acid mean 4.251 vs 2.967.
  The first three are close to one tenth of the generated value (0.0699, 0.0564, 0.0431), and the
  last two of those round to the printed digits; 0.0699 would round to 0.070, not 0.069. The
  Ro_7 value is a repeat of another printed cell (observation 2). We have no explanation.
- **The seven other columns of means** (TPC, DPPH, AChE, and rosmarinic, caffeic, ferulic and
  protocatechuic acid; 84 cells) are not reproduced. `screen/` holds the
  `rngdetect screen --deep` output for all columns of both tables (28 sequences); its only hits
  are the nine columns above. A neighbouring stream, another seed or a derived column could
  still exist below the screen's threshold.
- **Stream positions 60-71.** The block between protocatechuic and ferulic SDs matches no column.
- **The data link.** The Data Availability link was not opened, so we do not know whether it holds
  per-replicate values.

## Open checks

- Whether the data at the Data Availability link match the tables.
- Whether the plotted bars in Figures 1 and 2 use these SDs.
- Whether an earlier version of this work (thesis, preprint) by the same authors prints the tables.
- The replicate counts behind the UHPLC/MS values.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that
language), so you do not need to trust any detection tool: run them and compare the output with
the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this
write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell
it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output.
It does not show how they got there. There can be innocent explanations, such as a placeholder
table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The
sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1, column 'DPPH IC50 (μg/mL) [2nd]' | `np.random.seed(0)`, then `5 + 10 * np.random.random_sample(24)` | — | 12–23 | 12 of 12 |
| F1B2 | Table 1, column 'AChE IC50 (mg/mL) [2nd]' | `np.random.seed(0)`, then `0.1 + 0.4 * np.random.random_sample(36)` | — | 24–35 | 11 of 11 |
| F2B1 | Table 2, column 'Rosmarinic Acid (mg/g) [2nd]' | `np.random.seed(0)`, then `1 + 4 * np.random.random_sample(48)` | — | 36–47 | 12 of 12 |
| F2B2 | Table 2, column 'Caffeic Acid (μg/g) [2nd]' | `np.random.seed(0)`, then `5 + 10 * np.random.random_sample(96)` | — | 84–95 | 12 of 12 |
| F2B3 | Table 2, column 'Ferulic Acid (μg/g) [2nd]' | `np.random.seed(0)`, then `1 + 4 * np.random.random_sample(84)` | — | 72–83 | 12 of 12 |
| F2B4 | Table 2, column 'Chlorogenic Acid (μg/g)' | `np.random.seed(0)`, then `0.1 + 3.9 * np.random.random_sample(108)` | — | 96–107 | 11 of 11 |
| F2B5 | Table 2, column 'Chlorogenic Acid (μg/g) [2nd]' | `np.random.seed(0)`, then `0.05 + 0.45 * np.random.random_sample(120)` | — | 108–119 | 11 of 11 |
| F2B6 | Table 2, column 'Protocatechuic Acid (μg/g) [2nd]' | `np.random.seed(0)`, then `0.1 + 1.9 * np.random.random_sample(59)` | — | 49–58 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `rosemary_tables.csv` | Tables 1 and 2 as printed, mean and SD columns separate |
| `table3_correlations.csv` | Table 3 as printed |
| `replay.py` | regenerates the nine columns with NumPy, writes `compare.csv`, exits non-zero on a mismatch |
| `compare.csv` | published, generated (exact) and diff for each reproduced column |
| `checks.py` | recomputes Table 3, the seasonal averages and other checks from the printed values |
| `screen/` | `rngdetect screen` output for all columns of Tables 1 and 2 |
| `requirements.txt` | `numpy` |
| `sources/` | the article XML (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research received no external funding."
