# How many dinosaurs are still in the ground? Scoring the 2006 forecast, 20 years on

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25133724.svg)](https://doi.org/10.5281/zenodo.25133724)

In 2006, Wang & Dodson ([PNAS 103:13601](https://doi.org/10.1073/pnas.0606028103)) counted 527 valid non-avian dinosaur genera. They estimated about 1,844 genera in total (29% known) and forecast the pace of discovery. This repository scores that forecast against what was actually named from 2006 to 2025, using the Paleobiology Database (PBDB), and re-runs the same class of estimator on today's data.

**Result (pre-registered tests, [FREEZE.txt](FREEZE.txt); changes in [DEVIATIONS.md](DEVIATIONS.md)):**

- **Discovery ran about 2.3–2.6 times faster than forecast.** 703 valid genera were named in 2006–2025, about 35 a year. Wang & Dodson's preferred curve (W) forecast 272 for those 20 years (2.58×), their unweighted curve 174, and their "≈12 genera per year" line 240. Rescaling PBDB to their stricter counting gives 2.30×. Comparing levels instead of increments gives 1.4–1.8×. Every variant is above the frozen 1.25 bar.
- **The 2006 total of ~1,844 is implausibly low.** 1,296 valid genera were named by the end of 2025, 70% of 1,844, and naming shows no slowdown (34.6 a year in 2006–2015, 35.7 in 2016–2025). At that pace the count passes 1,844 around 2040. The count has not passed 1,844 yet, so this is an extrapolation. The frozen test T2 also rejects 1,844, but that rejection rests on the estimator's bound, which we don't trust as a total (next point).
- **The true total is not identifiable from these data.** Running the 2006 estimator (ACE-1) on today's data gives 5,439. Its relatives give 3,263 (Chao1) and 3,416 (ACE). Across estimators, abundance units and one coding choice the range is about 3,070 to 7,000 ([results/total_2025_sensitivity.csv](results/total_2025_sensitivity.csv)). None of them is converging. With data up to 1989, 2005 and 2025, ACE-1 gives 783, 1,980 and 5,439, and the 1989 totals (597–783) were passed by the real count by 2011. The bias also runs the other way. Take the genera known in 2005 and let their PBDB occurrences accumulate through later literature, and the same estimator falls from 1,980 to 1,135, below the 1,296 genera already named (post hoc, `T3_matured_posthoc`). We don't treat any single number as the total.

![Named genera vs the 2006 forecasts, and the estimated total with data up to each year](figures/forecast_vs_actual.png)

## Controls (run before the main tests were read)

| Control | Frozen bar | Result |
|---|---|---|
| C0 synthetic: estimators recover a known 2,000-genus assemblage | median Chao1 and ACE within 20% | **FAIL** at strong heterogeneity (σ=2.5, 15,000 draws: ACE 1,155, Chao1 1,168, ACE-1 1,287). Within 12% at σ=1.5; unbiased at σ=0. A worked example with γ²>0 matches a hand calculation. Under true random sampling these estimators read low ([DEVIATIONS.md](DEVIATIONS.md) D2, D5). |
| C1a PBDB count by 2005 vs 527 | 448–606 | **PASS**: 593 (616 by 2006) |
| C1b genera/yr 1990–2005 vs their 14.8 | 11.1–18.5 | **PASS**: 16.4 |
| C1c ACE-1 total at the 2005 cut vs 1,844 | 1,229–2,766 | **PASS**: 1,980 (ACE 1,334, Chao1 1,251) |
| C1d refit their logistic at 2005, asymptote 1,844 | descriptive | unweighted: 50/75/90% by 2053/2103/2152 (theirs U: 2056/2102/2148). Their weights are not published; our linear weights give 2050/2098/2145 (theirs W: 2037/2069/2102). |
| C2 hindcast: run the whole procedure in 1990 | skill if 0.75–1.25 | **No skill.** ACE-1 in 1989: 783. Logistic forecast for 1990–2005: 63–66 genera; actual 263 (4.0–4.2×). Even a flat 1980s rate (109) was 2.4× short. |

PBDB's 2005 count is 13% above Wang & Dodson's 527, which is plausible: they excluded genera based on isolated teeth or single bones, and PBDB applies today's taxonomy. The abundance unit also differs. They counted individuals per genus; PBDB has occurrences per genus, so we use those.

## All tests

| Test | Result | Pre-registered prediction |
|---|---|---|
| T1 forecast vs actual, 2006–2025 | 703 named; W 2.58×, U 4.04×, 12/yr 2.93×: "discovery outran the forecast" under all three. Frozen sensitivities: names coined, including later-sunk names, 754 (W 2.77×); keeping all avialans except Aves 818 (3.01×). Post hoc: strict set without 2 junk names, silesaurids and 14 borderline paravians, 683 (2.51×) | P1 Rat > 1.25: **right** |
| T2 is 1,844 credible? | Rejected as too low. ACE-1 5,439 (sampling-only 95% interval 4,710–6,168); ACE 3,416 (3,120–3,713); Chao1 3,263 (2,892–3,719); collections unit ACE-1 5,971 | P2 ≥ 2,305: **right** |
| T3 estimate 2025 / 2005 | ACE-1 2.75, ACE 2.56, Chao1 2.61 | P3 ≥ 1.5: **right** |
| T4 re-forecast | logistic with asymptote 5,439: 50% by 2057–2061, 90% by 2114–2123, about 360–400 more genera in 2026–2035. With asymptote 3,263–3,416: 50% by 2037–2042 | none |
| C2 hindcast | under-forecast 4.0–4.2× | P4 > 1.25: **right** |
| C1a | 593 | P5 passes: **right** |

Annual counts of new valid genera, 2016–2025: 30, 39, 35, 45, 40, 37, 32, 25, 37, 37.

The intervals above are nominal sampling intervals under the bootstrap model (its replicate means sit 15–20% below the point estimates). They leave out the choice of proxy, taxonomy and formula, which matter far more. Wang & Dodson gave no intervals for the same reason ("misleadingly narrow").

## What this is and isn't

- **The main result is the scored forecast.** The 2006 curves were pinned to a total from an estimator that rises with research effort, so they were bound to under-forecast once discovery sped up. Wang & Dodson already noted that the recent rates were high, "largely a result of burgeoning activity in China and Argentina". Much of the estimator's rise is the immaturity of the occurrence proxy at each cut. Genera named in the 15 years before a cut supply about half of all singletons, and 83% of those named 2011–2025 have one PBDB occurrence, because nobody has reported them again yet. When those abundances are allowed to mature, the estimate drops sharply (point 3 above). Some sparseness persists: among genera named at least 15 years before the cut, the share with one occurrence was 35% (1989), 42% (2005) and 48% (2025) (post hoc, `T3_singletons_posthoc`). Tennant et al. (2018) showed that stage-level dinosaur diversity curves shift with publication and database history. That is a related warning, not a test of total-richness estimators.
- **PBDB data quirks.** *Nipponopelta* carries the attribution year 2027 in PBDB. That is outside every window used, so no count changes. Two non-body-fossil names lack PBDB's trace flags and are removed only in the strict sensitivity.
- **Counts depend on PBDB's taxonomy today.** A genus named in 2010 and sunk in 2020 is not in the valid set. The "names coined" set brackets this, and every verdict is the same under it.
- **Henderson (2026, PeerJ) already said, qualitatively,** that discovery jumped after 2006 and that we are past the halfway mark of the published totals. What is new here is the pre-registered numerical scoring, the 1990 hindcast and the re-estimate ([PRIOR_ART.md](PRIOR_ART.md)).
- **It is not peer-reviewed.** A blind clean-room AI referee audited it and reproduced the counts and estimates independently; its round-1 report found the ACE-1 error fixed here, and round 2 returned ACCEPT_WITH_EDITS with nothing fatal; those edits are applied. See [`referee/`](referee/).

## Reproduce

`sh run_all.sh` (Python 3 with the pinned packages in requirements.txt) re-runs every control, test and the figure from `data/derived/`: author-free tables (genus, naming year, validity and trace flags, subtree membership; occurrence genus, reference year, collection and reference IDs) extracted from the PBDB snapshot by `src/derive.py`.

Raw PBDB snapshots (CC BY 4.0) are re-fetched with `src/fetch_pbdb.py` and verified against `data/raw/SHA256SUMS.txt`, with the API URLs in `data/raw/MANIFEST.txt`. The API served this same snapshot on 2026-12-12 (the second referee re-pulled it and found it identical). Later PBDB edits will change the hashes, and the script says so. `python src/fetch_pbdb.py && python src/derive.py` then rebuilds `data/derived/` from PBDB as it is now.

Outputs: `results/results.json`, `results/estimates_by_cut.csv`, `results/total_2025_sensitivity.csv`, `results/genera_per_year.csv`, `results/genera_V.csv`, `results/control_c0.json`.

## Credits

- **Data:** the [Paleobiology Database](https://paleobiodb.org) (CC BY 4.0) and its many contributors, accessed 2026-12-12 through the data1.2 API.
- **The forecast scored:** Steve C. Wang and Peter Dodson (2006).
- **How it was made:** AI agents (Claude) did the analysis; I directed it.

License: text, figures and derived data CC-BY-4.0 ([LICENSE](LICENSE)); code in `src/` MIT ([LICENSE-code](LICENSE-code)).

## Cite

Pinho, R. (2026). *How many dinosaurs are still in the ground? Scoring the 2006 Wang & Dodson discovery forecast, 20 years on* (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25133724 (all versions: https://doi.org/10.5281/zenodo.25133721)
