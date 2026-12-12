# Referee report, round 2: "How many dinosaurs are still in the ground? Scoring the 2006 forecast, 20 years on"

Referee: blind, independent, clean-room audit. All work was done inside `./`. My scripts and downloads are in `./_referee_audit/`: `rederive.py`, `spot.py`, `myest.py`, `fits.py`, `boot.py`, `cmp_snapshot.py`, `dl/`, `papers/` and `species/`.
Date: 2026-12-12.

## 1. Executive assessment

### What holds up

- **The snapshot is faithful.** Today I re-pulled all five PBDB API queries in MANIFEST.txt. They are record-for-record identical to `data/raw`: 4,231 taxa, 919 Avialae, 6,722 Aves, 29 Silesauridae and 23,620 occurrences, with 0 added, removed or changed. The SHA-256 sums match.
- **The genus counts.** I wrote my own parser and filters. My valid non-avian genus set matches `results/genera_V.csv` exactly: same names, same years, empty symmetric difference.
  - Counts: 330 (≤1989), 593 (≤2005), 616 (≤2006), 703 named 2006–2025, 1,296 (≤2025) and 26 named in 2026.
  - The annual counts for 2016–2025 match the README.
- **The main result, the scored forecast (T1).** Discovery since 2006 ran far ahead of Wang & Dodson's (2006, "WD06") forecasts. Against curve W the ratio stays between 1.44× and 2.77× under every fair alternative I tried, including counting from May 2006 (2.59×). Every variant is above the frozen 1.25 bar.
  - The curves and the "≈12 genera per year" sentence are transcribed correctly from PMC1564218. I checked the β values, the 50/75/90% years and Fig. 3.
- **The corrected ACE-1 (D5) is right.** I checked it three ways:
  - Against the SPECIES source (`ChaoLee1992.R`, fetched from the CRAN mirror).
  - Against WD06's own printed equation (Methods, display equation 2). This is stronger evidence than the bundle cites.
  - Against my own code.

  My values: 783 / 1,980 / 5,439 at 1989 / 2005 / 2025. WD06's exact printed form, which uses (Σ i f_i)² in γ̂², gives 782 / 1,978 / 5,436.
- **The reframing of the re-estimate.** The re-estimate is now presented as a non-converging range (about 3,070–7,000) and explicitly not as a total. This is the right reading, and my additional analysis (§2e) supports it more strongly than the bundle itself does.
- **The round-1 fixes.** All 11 required fixes from round 1 have been made (§2j). Every number in the README matches the results files, and I recomputed every one independently.

### What is still overstated or imperfect (none of it FATAL)

1. **"1,844 is too low. This needs no estimator."** The count (1,296) is still below 1,844. The count-based argument is an extrapolation: 70% of the total is reached, the rate is about 35 a year with no slowdown (34.6/yr in 2006–15, 35.7/yr in 2016–25), and the count passes 1,844 around 2040. That makes 1,844 *implausible*, not refuted by observation.
   - The frozen T2 rejection itself rests on the ACE-1 lower bound, which the README says it does not trust as a total.
   - The wording should be "implausibly low", or "rejected under the frozen rule; the count trend makes it implausible independently of any estimator".
2. **The "estimator chases discovery" mechanism is under-documented.** I ran a test the bundle does not: fix the set of genera known at a cut and let their occurrences accumulate in the later literature. The estimates then *fall* sharply:

   | Genera known at | Abundances from the literature to | ACE-1 |
   |---|---|---|
   | 2005 | 2005 | 1,980 |
   | 2005 | 2015 | 1,302 |
   | 2005 | 2025 | 1,135 |
   | 1989 | 1989 | 783 |
   | 1989 | 2025 | 530 |

   So a large part of the rise is the immaturity of the occurrence proxy at each cut: young genera are singletons because nobody has reported them again *yet*.
   - With matured abundances the estimator falls *below* counts already observed (1,135 < 1,296). This is the downward bias that C0 found.
   - The proxy therefore biases the estimate in both directions, strongly. That supports "not identifiable" and undercuts the README's "Part is real" sentence, which should be tempered.
3. **Tennant et al. (2018) is over-described.** They studied how *through-time* (stage-level, raw and SQS) diversity curves change with publication history, 1991–2015. They did not study total-richness estimators. "Show the same dependence of diversity estimates on research effort" (README) is too strong. Their actual finding is that "historical changes in database compilation can often substantially influence our interpretations of dinosaur diversity".
4. **Small items:**
   - D3's text still quotes ACE lower bounds (3,120 and 2,727) as if they were the primary estimator's. After D5 the ACE-1 lower bounds are 4,710 (SE) and 3,957 (percentile).
   - `genera_V.csv` contains *Nipponopelta* with year 2027, a future-dated attribution in PBDB. It is outside every window, but should be flagged.
   - The strict set omits some equally borderline paravians, such as *Zhongornis* (usually treated as an avialan), *Pedopenna* and *Overoraptor*. The effect is ≤0.01× on the ratio.
   - Bootstrap replicate means sit 15–20% below the point estimates. The ± 1.96 SE intervals are model-based sampling intervals only; this is labelled, but worth a sentence.

Overall, the forecast-scoring result is correct, robust and honestly reported. The re-estimate is now framed appropriately. The remaining issues are wording and one added analysis that would strengthen the paper.

## 2. Detailed audit

### (a) Pre-registration and deviations

- **Ordering.** FREEZE.txt was committed alone in 4b66eb3 at 13:03:38 −0500. MANIFEST shows the data pull at 18:03:49Z, 11 s later. Code and results followed in aa36226 (13:08:47) and the R1 revision in c00047d (13:20:51).
  - `git diff 4b66eb3 HEAD -- FREEZE.txt` is empty, so the pre-registration has not been edited after the fact.
  - Git timestamps are author-controlled, so this is supporting evidence, not proof. Intermediate run logs are git-ignored, so the stated order C0 → C1 → T is not independently checkable.
- **D1 (birds = Avialae ∪ Aves).** I verified it from the snapshot:
  - Aves' parent is txn:64113 (Paraves), not Avialae.
  - *Archaeopteryx*, *Ichthyornis*, *Aurornis*, *Alcmonavis* and *Fujianvenator* are in Avialae. *Confuciusornis*, *Jeholornis*, *Vegavis* and *Asteriornis* are in Aves.

  Excluding only Avialae would have kept most Mesozoic birds, against the frozen phrase "all birds excluded". Honest and outcome-neutral.
- **D2 (C0 failure).** Honestly reported. The explanation (non-parametric lower-bound behaviour under strong heterogeneity) is correct. It is now backed by σ = 0 runs and ACE-1 in `control_c0.json`.
- **D3 (bootstrap: percentile → est ± 1.96 SE).**
  - I reproduced the motivation with my own iNEXT-style bootstrap. At 2005, the ACE percentile interval is 1,010–1,284, which excludes the 1,334 point estimate. At 2025 the ACE-1 replicate mean is 4,533 against a point estimate of 5,439.
  - The SE magnitudes reproduce: ACE-1 2025 SE 340 (mine) against 372 (theirs).
  - The change is outcome-neutral for T2 under both conventions.
  - The text is stale after D5 (see fix N3).
- **D4 (*Saurornithoides* duplicate).** Verified: Osborn 1924 and Nopcsa 1928. The earliest year is kept.
- **D5 (ACE-1 corrected).** Verified (see c). It is properly logged as a deviation from a mis-transcribed frozen formula, and every frozen verdict is unchanged. The C0 worked example (ACE-1 20.5114) is arithmetically correct. But it checks arithmetic with the same formula, not the transcription. The independent confirmation comes from SPECIES and WD06's printed equation.
- **D6 (post-hoc sensitivities).** All are labelled post hoc in DEVIATIONS, in `analysis.py` comments and in the README ("Post hoc: strict set…", "(post hoc, `results.json` T3_singletons_posthoc)"). The silesaurid subtree file was added later and is flagged as such in MANIFEST.
- **Framing change.** Logged. "Floor" and "at least ~3,400" are gone from the README; I grepped for them.

### (b) Genus sets, re-derived independently

- **Filters.** Rank 5; `tdf` empty (this excludes 420 subjective synonyms, 236 nomina dubia, 35 replaced names, 14 nomina nuda, 8 objective synonyms and 2 nomina vana); `flg` without I or F (380 removed); not in Avialae ∪ Aves; de-duplicated by name.
- **Year parsing.** My parser takes the last 4-digit year bounded by word boundaries. It agrees with theirs on every V record.
  - Only one valid non-avian genus lacks a year: *Sauraechmodon*, which has no attribution.
  - The other 20 attributions without a year are birds or ichno/oo-taxa.
- **Results:** 330 / 593 / 616 / 1,296. 703 genera were named in 2006–2025, by year from 2006: 23, 35, 21, 41, 53, 44, 29, 37, 37, 26, 30, 39, 35, 45, 40, 37, 32, 25, 37, 37.
- **Spot checks.** I checked 70 famous or recent genera. All valid post-2006 genera are present with the correct year, including:
  - *Gigantoraptor* 2007, *Concavenator* 2010, *Kosmoceratops* 2010, *Yutyrannus* 2012, *Siats* 2013, *Dreadnoughtus* 2014, *Chilesaurus* 2015;
  - *Patagotitan* 2017, *Zuul* 2017, *Borealopelta* 2017, *Ledumahadi* 2018, *Thanatotheristes* 2020, *Spicomellus* 2021;
  - *Meraxes* 2022, *Mbiresaurus* 2022, *Lokiceratops* 2024, *Garumbatitan* 2024, *Tameryraptor* 2025, *Duonychus* 2025, *Enigmacursor* 2025, *Ahvaytum* 2025.

  Correctly excluded: *Arkharavia* and *Ugrosaurus* (nomina dubia). *Australotitan* is excluded because PBDB codes it nomen dubium, a debatable PBDB opinion of the kind the "names coined" bracket covers. *Furcatoraptor* is not in PBDB. A random sample of 30 genera from 2006–2025 contained only genuine dinosaur genera with correct years.
- **Leaks.**
  - *Himeoolithus* (oogenus) and *Sauropus* Hitchcock (ichnogenus) lack PBDB flags. They are listed as JUNK and handled in the post-hoc strict set.
  - 12 silesaurids are in V.
  - Borderline paravians are in V; the strict set covers 11 of them, but *Zhongornis*, *Pedopenna* and *Overoraptor* are not covered.
  - *Nipponopelta* carries a 2027 attribution year in PBDB. It is in `genera_V.csv` but in no scored window.
  - None of these affects any verdict.

### (c) Estimators, re-implemented

I re-implemented ACE, ACE-1 (three forms) and Chao1 from scratch (`_referee_audit/myest.py`). The reference implementation is SPECIES `ChaoLee1992.R`, which I read:

- `gama2 = gama*(1 + total*(1-C)*sum(i(i-1)f_i/total/(total-1)/C))`, that is γ̃² = γ̂²[1 + (1−C) Σ i(i−1)f_i / ((n_rare−1) C)].
- `chao30 = good + total*(1-C)/C*gama2`. Since n_rare(1−C) = f1, this equals the bundle's S_rare/C + (f1/C) γ̃².

WD06's own printed equation (PMC image `zpq03706-3354-m02.jpg`) is γ̃² = max{max[(D_rare/Ĉ) Σ i(i−1)f_i / (Σ i f_i)² − 1, 0] · (1 + (1−Ĉ)/Ĉ · Σ i(i−1)f_i / (Σ i f_i − 1)), 0}. Its correction term is the same as SPECIES and D5. This is the best possible confirmation that D5 is WD06's estimator. WD06 computed it with their own R code, not EstimateS, so the "EstimateS form" sensitivity is of secondary relevance.

Results (occurrence unit, floored at 1):

| Cut | S_obs | n | f1 | f2 | ACE | **ACE-1 (SPECIES / D5)** | ACE-1 (WD06 printed) | ACE-1 (EstimateS form) | Chao1 | genera floored 0→1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1989 | 330 | 1,832 | 160 | 44 | 597.3 | **783.0** | 781.8 | 738.4 | 612.7 | 27 |
| 2005 | 593 | 3,709 | 329 | 81 | 1,333.9 | **1,980.4** | 1,978.2 | 1,773.3 | 1,251.0 | 36 |
| 2025 | 1,296 | 6,275 | 811 | 166 | 3,415.9 | **5,438.7** | 5,435.6 | 4,684.2 | 3,262.8 | 34 |

All of these match `results.json` to the decimal.

- **Abundance proxy.** Occurrences with reference year ≤ cut is a defensible "what was in the literature by then", and it is honestly labelled as a departure from WD06's "individuals".
- **Floor at 1.** It has a modest upward effect: the 2025 ACE-1 is 5,029 without the floor against 5,439 with it. It is shown in `total_2025_sensitivity.csv`, which I recomputed. It is not harmful as long as it is disclosed.
- **Bootstrap.** Reasonable as a sampling-only interval and now labelled as such. The replicate means sit well below the point estimates (ACE-1 2025: 4,533 against 5,439), so the symmetric SE interval should not be read as a centred uncertainty statement. See N5.

### (d) Forecast scoring

- **Transcription.** Verified against the PMC text and Fig. 3:
  - U: β = (0.23, 0.024, 2066), with 50/75/90% by 2056/2102/2148.
  - W: β = (−1.05, 0.034, 2006), with 2037/2069/2102. Recomputing the dates from the β values gives the same years.
  - "1,133 additional genera be discovered in less than a century or ≈12 genera per year": verbatim.
  - Henderson (2026) independently calls W's values "their preferred fitted parameters", which supports the README's "preferred curve (W)".
- **Increments versus levels.** Both curves sit below 527 at 2006 (W 478, U 424). Scoring increments therefore forgives WD06's level offset, which makes it the fair primary choice. The bundle also reports levels.
- **Robustness (my computations, curve W):**

  | Variant | Ratio |
  |---|---|
  | Frozen: calendar 2006–2025 | 703/272.2 = **2.58** |
  | From May 2006 (5/12 of 2006's 23 genera removed; curve increment from 2005.42) | 693/267.2 = 2.59 |
  | Including 2026 to date | 729/(W(2026)−W(2005)) = 2.54 |
  | Post-hoc strict set | 685/272 = 2.52 |
  | Rescaled to WD06 criteria (×527/593) | 2.30 |
  | "Names coined" (brackets names valid in 2006) | 2.77 |
  | Levels in 2025 | 1.76 |
  | Levels in WD06 units | 1.44 |
  | U curve | 4.04 |
  | R line | 2.93 |

  W's mean slope over 2006–2025 is 13.6 genera per year, so R = 240 is a fair reading. The headline "2.3–2.6×" is correctly qualified in the README as the W-curve increment figure, with levels at 1.4–1.8×.
- **Names valid in 2006.** This cannot be rebuilt from PBDB. But N_all brackets it, and the rate is flat across both decades, so the result is not an artefact of today's taxonomy. The verdict survives every variant.

### (e) "1,844 not credible" and "the estimator chases discovery"

- **The verdict on 1,844 is correct; the wording overreaches slightly.** The frozen rule rejects it via the ACE-1 lower bound (4,710), and every variant in the sensitivity table (≥3,067) agrees. The strongest argument is the count trajectory: 1,296 genera, 35/yr with no deceleration, and 70% of 1,844 already reached when WD06's own W curve put 70% at about 2060.
  - "This needs no estimator" is fine for implausibility, but should not read as an observational refutation (fix N1).
- **"Chases discovery" is right descriptively, but the mechanism is mostly the proxy.**
  - The estimate rises by cut (ACE-1 311 at 1950, 783 at 1989, 1,980 at 2005, 5,439 at 2025).
  - My maturation test (table in §1, point 2) shows that for a *fixed* set of genera the estimate falls by 33–43% as their occurrences accrue: 1989 genera 783 → 530; 2005 genera 1,980 → 1,302 (to 2015) → 1,135 (to 2025).
  - By naming cohort, as of 2025: the share of genera with ≤1 occurrence is 0.26 for pre-1970 genera, 0.45 for 1970–89, 0.52 for the 1990s, 0.62 for the 2000s, 0.76 for 2010–15, 0.83 for 2016–20 and 0.88 for 2021–25. The median is 1 occurrence for every cohort after 1990.
  - Singletons at any cut are therefore dominated by "not yet re-reported", not by intrinsic rarity. The README attributes "part" of the rise to this, citing the young-genus singleton share, which I verified: 51–57% of f1, and 83% singletons for 2011–2025 genera.
  - It also says "part is real", based on old-genus singleton shares of 35, 42 and 48%, which I verified. That old-genus trend is equally compatible with the 1995–2010 boom cohort (which sits in the "old" class at 2025) being immature. I recommend adding the maturation analysis and softening "real" (fix N2).
  - PBDB entry lag is a further, separate issue. Only 62% of pre-2005 literature occurrences had been entered by 2006, and 92% by 2020. This does not affect past cuts, since they are computed from today's database, but the most recent literature behind the 2025 cut is probably under-entered. This is another upward push on f1 at 2025.
- **The re-estimate wording.** "Range about 3,070 to 7,000, none converging, not a reliable total" is the correct statement. It replaces the indefensible "at least ~3,400", and I endorse it.

### (f) Controls

- **C0.** I reproduced it from the JSON. At σ = 2.5, n = 15,000: ACE 1,155, Chao1 1,168, ACE-1 1,287, all about 36–42% low. At σ = 1.5: ACE −11.6%, Chao1 −11.1%, ACE-1 −9.4%. At σ = 0: about 2,000. The worked example passes.
  - FAIL is honestly reported. The explanation is correct, and the README's "Under true random sampling these estimators read low" is accurate.
  - The worked example checks arithmetic, not the transcription. That is now covered independently by SPECIES and WD06's equation.
- **C1.**
  - a: 593, PASS.
  - b: (593−330)/16 = 16.44, PASS.
  - c: ACE-1 1,980, within 1,229–2,766, PASS.
  - d: I re-fitted with my own least-squares code and got 2053.4/2102.8/2152.1 unweighted and 2050.4/2097.7/2145.1 weighted, both exact matches.
  - The unweighted refit nearly reproduces WD06's U years, and the count is on WD06's scale (+12.5%, attributable to their exclusion of tooth and single-element genera). That suffices to score WD06's *count* forecasts with PBDB.
  - C1c's closeness (1,980 against 1,844) should not be over-read as validating the abundance proxy, because the matured 2005 estimate is 1,135.
- **C2.** Reproduced. With K = 783 the 1990–2005 prediction is 66.0 genera unweighted and 62.6 weighted, against 263 actual, giving 3.99× and 4.20×. The naive 6.8/yr gives 108.8, or 2.42×. "No skill" is robust.

### (g) Prior art

- **Henderson (2026, PeerJ 14:e21351).** I read the full text via Europe PMC (PMC13221989). Every quote in PRIOR_ART is accurate:
  - 1,259 species "as of end of 2025";
  - Jones (2026) "as of early 2024", plus Wikipedia year pages for 2024–25;
  - W's rate peak in 2037 (to the minute);
  - "before the abrupt increase in discoveries that came in the immediately following decade and half";
  - "we are well past the halfway mark";
  - "A repeat of the Wang & Dodson (2006) analysis using more recent data would be most interesting, but is beyond the scope".

  Henderson does **not** compare the forecast with observed counts or re-estimate the total. PRIOR_ART correctly concedes that both headline directions were anticipated qualitatively.
- **Tennant, Chiarenza & Baron (2018, PeerJ 6:e4417).** The citation is correct. The characterisation is too strong (fix N4).
- **Searches.** Europe PMC queries and web searches found no formal scoring of WD06's forecast and no new total genus-level estimate since Starrfelt & Liow (2016, species). The 2024 hits on dinosaur diversity concern decline before the K-Pg extinction, which is not relevant.
- **Other details.** PRIOR_ART says WD06 "call their total probably conservative". WD06 actually say "likely to be a lower bound", which is equivalent. The Russell (1995) value of 3,400 is quoted in WD06 too. Fine.

### (h) README numbers against results files

I recomputed every README number independently. All match:

- 703, 35/yr, 272/174/240, 2.58/4.04/2.93, 2.30, 1.44–1.76;
- 1,296, 70%, 35.7/yr, 2040;
- 5,439, 3,263, 3,416, 3,067–7,002;
- 783/1,980/5,439 and the 1989 totals 597–783 passed by 2011 (cumulative count 810 in 2011, 766 in 2010);
- the C0 medians, 593 (616), 16.4, 1,980/1,334/1,251, the C1d and C2 years;
- 754 (2.77), 818 (3.01), 685 (2.52), the T2 intervals, collections ACE-1 5,971;
- T3 ratios 2.75/2.56/2.61;
- T4: 2057–2061, 2114–2123, 363–403 genera in 2026–2035, and 2037–2042 under the ACE and Chao1 asymptotes;
- the annual counts and the singleton percentages.

"13% above 527" is 12.5% rounded; acceptable.

### (i) Release hygiene

- No local paths, secrets or credentials appear in tracked files. The commit email is a GitHub noreply address, and the author name appears only in the MIT copyright line, which is intentional. The User-Agent is generic.
- `.gitignore` has been tidied and `requirements.txt` is pinned. Those versions match the audit venv.
- Licences: CC BY 4.0 for text, data and figures, which is consistent with PBDB's CC BY 4.0 and attributed in Credits with the access date. MIT covers `src/`.
- The `referee/` directory exists and contains the R1 prompt and report.

### (j) Round-1 required fixes

1. **FATAL, ACE-1: resolved.** D5 matches SPECIES and WD06's printed equation. My own recomputation gives 783 / 1,980 / 5,439. Downstream results (C1c, C2, T2, T3, T4, the figure) are all updated.
2. **FATAL, "at least ~3,400": resolved.** Replaced by a non-converging range with the proxy's two-sided biases stated. See N1 and N2 for residual over-reach.
3. **"Each total was later passed": resolved.** It is now limited to the 1989 totals, which is true.
4. **T1 as 2.3–2.6× in increments and 1.4–1.8× in levels, with a robustness entry: resolved.** It is in `robustness_W`.
5. **616, the `referee/` link, σ = 0 in C0: resolved.**
6. **C0 with ACE-1 and a γ² > 0 worked example: resolved.** I verified the arithmetic by hand.
7. **Junk names and a strict sensitivity: resolved** as a labelled post-hoc set. Coverage of borderline paravians is minor-incomplete (N6).
8. **Floor and references-unit sensitivity: resolved.** I recomputed `total_2025_sensitivity.csv`.
9. **PRIOR_ART on Henderson, Jones and Tennant: resolved.** The Tennant wording is overstated (N4).
10. **Bootstrap "sampling error only" plus WD06's quote: resolved.**
11. **`.gitignore`, pinned versions, MIT for code: resolved.**

### (k) New numbers and claims in this revision

- **Robustness table (`robustness_W`).** 2.58 / 2.30 / 1.76 / 1.44, all reproduced.
- **`total_2025_sensitivity.csv`.** 24 rows covering 3 units × floor on/off × 4 estimators. I spot-recomputed the occurrence and collection rows, which match. The minimum is 3,067 (Chao1, occurrences, no floor) and the maximum 7,002 (ACE-1, references, floored).
- **T3_singletons_posthoc.** Reproduced: 0.51/0.57/0.54, 0.35/0.42/0.48, 0.79/0.73/0.83. The interpretation needs tempering (N2).
- **T4 variants.** Reproduced with an independent optimiser.
- **C0 extension.** Reproduced from the JSON. The worked example is correct by hand.
- **PRIOR_ART additions.** The Henderson quotes are verbatim. The Tennant citation is correct but over-characterised.
- **DEVIATIONS D3.** The text now refers to ACE bounds that are no longer the primary estimator's (N3).

## 3. Required fixes

No FATAL issues remain.

- **N1, NON-FATAL.** README: change "1,844 is too low. This needs no estimator" to say that the count trajectory makes 1,844 implausible (70% reached, no slowdown, passed around 2040 at the current rate), and that the frozen T2 rejection comes from the estimator bound. The count has not yet exceeded 1,844.
- **N2, NON-FATAL.** Add the abundance-maturation analysis: hold the cut's genera fixed and extend the occurrence literature (2005 genera: 1,980 → 1,302 → 1,135; 1989 genera: 783 → 530). Soften "Part is real". Say instead that the occurrence proxy's immaturity at each cut drives much of the rise, and that matured abundances push the estimator below already-observed counts. This strengthens "not identifiable".
- **N3, NON-FATAL.** Update D3's parenthesis to the post-D5 primary bounds: ACE-1 4,710 (SE) and 3,957 (percentile). ACE's 3,120 and 2,727 can be kept as secondary.
- **N4, NON-FATAL.** README and PRIOR_ART: describe Tennant et al. (2018) accurately. They show that stage-level (raw and SQS) dinosaur diversity patterns are volatile with publication and database history. They did not show that total-richness estimates rise with effort.
- **N5, NON-FATAL.** Note that bootstrap replicate means sit 15–20% below the point estimates, so the ± 1.96 SE intervals are nominal.
- **N6, NON-FATAL.** Flag *Nipponopelta* (PBDB year 2027) in the genus file. Consider adding *Zhongornis*, *Pedopenna* and *Overoraptor* to the borderline list. The effect is negligible.
- **N7, NON-FATAL.** In D5 and PRIOR_ART, cite WD06's own printed ACE-1 equation (Methods) as confirmation of the corrected form. Its γ̂² uses (Σ i f_i)², which gives 1,978 against 1,980 at 2005.

VERDICT: ACCEPT_WITH_EDITS
