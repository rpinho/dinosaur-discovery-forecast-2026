# Referee report: "How many dinosaurs are still in the ground? Scoring the 2006 forecast, 20 years on"

Referee: blind, independent, clean-room audit (work confined to `./`; scripts and outputs in `./_referee_audit/`).
Date: 2026-12-12.

## 1. Executive assessment

**What holds up**

- **The genus counts.** I re-derived them from `data/raw` with my own code: 593 valid non-avian genera by 2005, 330 by 1989, 703 named in 2006–2025 and 1,296 by 2025.
- **The snapshot.** A fresh pull of all four PBDB API queries today gives record-for-record identical content.
- **Reproducibility.** Their code reproduces every results file byte-for-byte.
- **The main result (T1).** Discovery since 2006 ran far ahead of Wang & Dodson's (2006, "WD06") forecast. This survives every fair alternative I tried. In increment terms, against curve W, the ratio is 2.3–2.6×. In level terms it is 1.4–1.8×. Every variant is above the frozen 1.25 bar.
- **The pre-registration** is credible and properly ordered (FREEZE commit 13:03:38, data pull 13:03:49, analysis commit 13:08:47). The deviations are disclosed, and the C0 failure is reported openly.
- **The observational argument against 1,844.** 1,296 valid genera are already known and about 35 are added each year, so the count passes 1,844 around 2040. This is sound and does not depend on any estimator.

**What fails or is overstated**

1. **The ACE-1 ("WD") estimator is mis-specified.** The error is in FREEZE.txt itself, and the code implements it faithfully. The modified-CV term is about n_rare times too small, so "ACE-1" is numerically identical to plain ACE: within 0.5 genera at every cut, as the results files show. The worked example in D2 has γ² = 0 and C0 tests only ACE and Chao1, so neither check could catch this.
   - With the Chao & Lee (1992) form as coded in the reference implementation (R package SPECIES, `ChaoLee1992`), ACE-1 is 783 (1989), 1,980 (2005) and **5,439 (2025)**. The bundle reports 597, 1,334 and 3,416.
   - The headline "the same estimator on today's data gives 3,416 (3,120–3,713)" is therefore not WD06's estimator. It is ACE.
2. **"At least ~3,400" is not a defensible statement.** C0 shows downward bias under heterogeneous true sampling. However, the PBDB occurrence proxy has several upward biases:
   - Recently named genera are overwhelmingly singletons: 83% of genera named within 15 years of the 2025 cut have one occurrence.
   - 34 genera are floored from 0 to 1.
   - Occurrences are coarser than WD06's "individuals".

   Across reasonable choices the 2025 total runs from about 3,070 (Chao1, zero-occurrence genera dropped) to about 5,400 (correct ACE-1), and around 7,000 with a references unit. The honest reading is "1,844 is too low, and the total cannot be pinned down with this proxy". A floor of ~3,400 is not supported.
3. **A false statement in the README.** "Each total was later passed by the real count" is untrue: the 2005-cut total (1,334) has not been reached (1,296 by 2025; 1,322 including 2026 to date).
4. **Smaller errors and omissions:**
   - The README says "617 by 2006"; the results file has 616.
   - The README links to a `referee/` directory that does not exist.
   - One egg taxon (*Himeoolithus*) and one ichnotaxon (*Sauropus* Hitchcock) leak into V.
   - PRIOR_ART understates how far Henderson (2026) already anticipates the qualitative conclusions.

Overall, the forecast-scoring result is publishable. The re-estimation half (T2/T3, the "3,416", "at least ~3,400" and the figure's "ACE-1" curve) needs to be corrected and re-framed before release.

## 2. Detailed audit

### (a) Pre-registration and deviations

- **Ordering.** `git log`: FREEZE.txt was committed alone in 4b66eb3 (2026-12-12 13:03:38 −0500). MANIFEST shows the PBDB pull at 18:03:49Z (13:03:49 −0500), 11 seconds later. Code, data and results arrived together in aa36226 at 13:08:47. The order is consistent with "frozen before any outcome". As always, git timestamps are author-controlled, so this is supporting evidence, not proof. The commit does not include any intermediate run logs (`results/log_*.txt` is git-ignored), so the claimed order of C0 → C1 → T1-T4 cannot be checked.
- **D1 (birds = Avialae ∪ Aves).** I verified this is correct for PBDB:
  - Aves (txn:36616) has parent Paraves (txn:64113), not Avialae. The two subtrees share no taxa.
  - *Archaeopteryx*, *Ichthyornis* and *Hesperornis* are in Avialae; *Confuciusornis*, *Jeholornis*, *Sapeornis* and *Vegavis* are in Aves.
  - Excluding only Avialae would have kept Mesozoic birds, against the frozen wording "all birds excluded". D1 honours the frozen intent and was reportedly made before any counts. I consider it honest and outcome-neutral.
  - The sensitivity set V_aves is oddly named: "keeping non-Aves avialans" keeps *Archaeopteryx*, the enantiornithines, *Hesperornis* and others (+276 genera). It is a crude upper bracket, not a minor variant.
  - Borderline paravians remain in V: *Anchiornis*, *Xiaotingia*, *Eosinopteryx*, *Serikornis*, *Caihong*, *Yi*, *Ambopteryx*, *Scansoriopteryx*, *Epidexipteryx*, *Rahonavis* and *Balaur*. Excluding them (with the silesaurids and two junk names, 27 in all) moves T1 from 2.58× to 2.51×.
- **D2 (C0 fails; code not changed).** Honestly reported. The explanation (known downward bias of non-parametric estimators under heavy heterogeneity) is correct as far as it goes. But FREEZE said "If C0 fails, the code is fixed before anything else is read". The authors instead decided there was no bug. They were right for ACE and Chao1 but wrong for ACE-1, which C0 never exercised. The "σ = 0: 1,996 to 2,037" check is not in `results/control_c0.json` or in any script, so it cannot be verified.
- **D3 (bootstrap interval).** This was made after the first run. I reproduced the motivating problem independently: the iNEXT bootstrap population is built around Chao1's f0, so resampled ACE is biased low. At 2005 my percentile interval is 1,020–1,306, which excludes the 1,334 point estimate. Switching to est ± 1.96 SE is a recognised convention, the change is disclosed, and both intervals are retained. It is outcome-neutral for T2: lower bounds 3,120 and 2,727 are both above 1,844. I accept it, with two caveats:
  - The intervals reflect only multinomial sampling error under the model. They ignore proxy, taxonomy and formula uncertainty, which (point 2 above) are an order of magnitude larger.
  - WD06 explicitly refused intervals as "misleadingly narrow".
- **D4 (*Saurornithoides* duplicate).** Verified (Osborn 1924 / Nopcsa 1928 records). Earliest year kept. Correct and harmless.
- **Post-hoc labelling.** The "names coined", V_aves and collection-unit sensitivities are all frozen. The level-based comparison is frozen as secondary. The README's "about 310–340 more genera in 2026–2035" is T4, which is frozen. I found no unlabelled post-hoc test. However, the README prose framing ("the estimate is a floor", "at least ~3,400") is interpretation, not a frozen test, and it is the overstated part.

### (b) Genus sets, re-derived independently

My own parser takes the last 4-digit year in `att` and agrees with theirs on all 4,231 records. 43 names have no year, and all but two are birds or invalid. From `data/raw` (rank 5, `tdf` empty, `flg` without I/F, not in Avialae ∪ Aves, de-duplicated by name):

| Quantity | Bundle | Referee |
|---|---|---|
| Valid non-avian genera ≤1989 | 330 | 330 |
| ≤2005 | 593 | 593 |
| ≤2006 | 616 (README says 617) | 616 |
| Named 2006–2025 | 703 | 703 |
| ≤2025 | 1,296 | 1,296 |
| Named in 2026 to date | 26 | 26 |

- **Filters.** `tdf` correctly excludes subjective/objective synonyms, nomina dubia/nuda/vana and replaced names. The I/F flags remove 380 ichno/form names.
- **Leaks into V:**
  - *Himeoolithus* Tanaka et al. 2020: an oogenus (egg) with no F flag in PBDB.
  - *Sauropus* Hitchcock 1845: a footprint ichnogenus with no I flag.
  - 12 silesaurids (*Silesaurus*, *Asilisaurus*, *Diodorus*, *Kwanasaurus* etc.). Whether these are dinosaurs is contested, and WD06 would not have counted them.

  None of this changes any verdict, but it should be documented. Upstream flag errors could be reported to PBDB.
- **Spot checks.** All of these are present with correct years: *Gigantoraptor* 2007, *Yutyrannus* 2012, *Dreadnoughtus* 2014, *Patagotitan* 2017, *Borealopelta* 2017, *Halszkaraptor* 2017, *Zuul* 2017, *Meraxes* 2022, *Lokiceratops* 2024, *Tameryraptor* 2025, *Duonychus* 2025, *Enigmacursor* 2025. *Arkharavia* (a nomen dubium) is correctly excluded.
- **Hindsight effects** are present, as the authors acknowledge. *Brontosaurus* (revalidated in 2015) and *Nanotyrannus* (valid in PBDB today) count in the 2005 set.
- **Comparison with WD06.** PBDB gives 593 by 2005 against WD06's 527 (+12.5%). This is consistent with WD06 excluding tooth-based and single-element genera, which PBDB keeps.

### (c) Estimators, re-implemented

ACE, the γ̂² term and Chao1 (bias-corrected, with the Chao 1987 log-normal CI) are correctly implemented. My values match the bundle's exactly: ACE 597.3 / 1,333.9 / 3,415.9 and Chao1 612.7 / 1,251.0 / 3,262.8 at 1989 / 2005 / 2025.

**ACE-1 is wrong.** FREEZE and `estimators.py` use

  γ̃² = γ̂² [1 + (1−C) Σ i(i−1)f_i / (n_rare (n_rare − C))].

The Chao & Lee (1992) bias-corrected CV, as implemented in SPECIES::ChaoLee1992 (`gama2 = gama*(1+total*(1-C)*sum(i(i-1)f_i)/total/(total-1)/C)`), is

  γ̃² = γ̂² [1 + (1−C) Σ i(i−1)f_i / ((n_rare − 1) C)].

The bundle's version is smaller by a factor of about n_rare. That is why their "WD" and "ACE" columns agree to within 0.6 genera everywhere, which no "variant for highly heterogeneous abundances" would do. A reading of the EstimateS-style form, with N_rare(1−C) in the numerator, also gives materially larger values. I could not retrieve the EstimateS text in the clean room, so I treat SPECIES as the reference.

Recomputed values (occurrence unit, floored as frozen):

| Cut | S_obs | f1 | f2 | ACE (= bundle "WD") | **ACE-1, Chao & Lee / SPECIES** | Chao1 |
|---|---|---|---|---|---|---|
| 1989 | 330 | 160 | 44 | 597 | **783** | 613 |
| 2005 | 593 | 329 | 81 | 1,334 | **1,980** | 1,251 |
| 2025 | 1,296 | 811 | 166 | 3,416 | **5,439** | 3,263 |

Consequences:

- C1c still passes, and better: 1,980 vs 1,844.
- T2 still rejects 1,844 as too low.
- T3: the ACE-1 ratio is 2.75, still ≥1.5.
- C2: logistic hindcasts with K = 783 predict 63–66 genera for 1990–2005, against 263 actual (4.0–4.2×). Still no skill.

So the verdicts survive, but the headline numbers, the figure's red "ACE-1" curve and the "fraction known 38%" (it would be 24%) are wrong as labelled.

**Abundance proxy.** Using occurrences with reference year ≤ cut is a defensible "what was in the literature by then". It is not WD06's "individuals", and it has these properties:

- Singletons are dominated by recently named genera. At each cut, 51–57% of f1 comes from genera named in the previous 15 years. 83–88% of genera named since 2015 have a single PBDB occurrence today.
- Most occurrences enter through a few compilations (e.g., Ostrom 1970, Foster 2003, Carrano 2005, Turner & Peterson 1999), so abundance grows in steps tied to publications.
- The floor at 1 affects 27, 36 and 34 genera at the three cuts. Dropping those genera instead lowers ACE from 1,334 to 1,156 at 2005 and from 3,416 to 3,219 at 2025. So the floor is not a major driver, but it is an upward nudge. Under "a name exists so at least one specimen exists" it is defensible, and should be shown as a sensitivity.
- Using distinct references as the unit gives 2025 ACE 4,102, ACE-1 7,002 and Chao1 3,755.

**Bootstrap.** See D3. The SE-based interval is reasonable as a sampling interval and badly understates total uncertainty.

### (d) Forecast scoring

- **Transcription.** I checked against PMC1564218. U: β = (0.23, 0.024, 2066), 50/75/90% by 2056/2102/2148. W: β = (−1.05, 0.034, 2006), 2037/2069/2102. The sentence "1,133 additional genera be discovered in less than a century or ≈12 genera per year" is verbatim. All correct.
- **The R line.** "~12/yr" is the century-average implied by the W curve's 90% date, not a near-term rate. W's own slope at 2006 is 12.0/yr and its 2006–2025 mean is 13.6/yr, so R = 240 is a fair and consistent reading.
- **Increments versus levels.** Both curves sit below 527 at 2006 (W 478, U 424). Scoring by increments therefore *favours* WD06, since it forgives their level offset. It is the fair primary choice.

Robustness of T1, all scored against W (the U curve gives larger ratios):

| Scoring variant | Actual | Forecast | Ratio |
|---|---|---|---|
| Frozen: increments, calendar 2006–2025 | 703 | 272 | 2.58 |
| From May 2006 (≈10 genera of early 2006 removed) | ~693 | 271 | 2.56 |
| Without egg, ichno, silesaurid and borderline paravian taxa | 684 | 272 | 2.51 |
| PBDB rescaled to WD06's criteria (×527/593) | ~625 | 272 | 2.30 |
| Names coined, including later-sunk names | 754 | 272 | 2.77 |
| Levels in 2025, PBDB vs curve | 1,296 | 738 | 1.76 |
| Levels in WD06 units: 1,296×527/593 vs 527+272 | ~1,152 | 799 | 1.44 |

Every variant exceeds 1.25, so "discovery outran the forecast" is robust. "2.6× faster" is the increment-based figure and should be written as about 2.3–2.6× in increment terms (1.4–1.8× in levels). "Names valid in 2006" cannot be reconstructed from PBDB, but N_all brackets it from above, and the observed rate is flat at about 35/yr over both decades (34.6 and 35.7). The result is not an artefact of today's taxonomy.

### (e) "1,844 no longer credible" and "the estimator chases discovery"

- **1,844 is not credible.** The robust argument is observational: 1,296 genera are known, with no slowdown in the rate, so 1,844 is passed around 2040. Every estimator, unit and formula variant I tried gives a 2025 total far above 1,844. **This claim holds.**
- **"Chases discovery".** The estimate does rise with the cut (ACE 266 → 597 → 1,334 → 3,416), and the fraction known falls. But a substantial part of this is mechanical under the proxy: f1 at any cut is roughly half "young" genera that have not yet accrued occurrences (or have not been entered into PBDB). So the estimate partly tracks the recent naming rate by construction.

  There is also a real component: genera named at least 15 years before the cut become *more* singleton-heavy over time (35%, 42%, 48% at 1989, 2005, 2025). New genera keep coming from new, thinly sampled faunas. The reading is therefore partly right, but it must be presented as a joint property of estimator and proxy, not as evidence about the estimator alone.
- **"Each total was later passed by the real count".** This is **false** for the 2005 total (1,334 vs 1,296 at end-2025).
- **"At least ~3,400".** Not justified. The lower-bound property from C0 applies to true multinomial sampling. The proxy biases run both ways, and the point value depends heavily on formula and unit: Chao1 3,263, ACE 3,416, collections ACE 3,614, references ACE 4,102, correct ACE-1 5,439. Recommended wording: "far above 1,844; non-parametric estimates on PBDB occurrence data range from ~3,000 to ~5,500 and are not converging; we do not regard any of them as a reliable total."

### (f) Controls

- **C0.** I checked the medians in `control_c0.json` against the README: σ = 2.5, n = 15,000 gives ACE 1,151 (−42%) and Chao1 1,166; σ = 1.5 gives −11.6% and −10.9%. The failure is honestly reported. The explanation is correct for ACE and Chao1. C0 should be extended to ACE-1 and the worked example to a case with γ² > 0. Either would have exposed the bug.
- **C1.**
  - a: 593, within 448–606, PASS ✓.
  - b: (593−330)/16 = 16.44, within 11.1–18.5, PASS ✓.
  - c: 1,334 PASS (correct ACE-1: 1,980, a closer PASS).
  - d: refits reproduced from the JSON: 2053/2103/2152 unweighted, 2050/2098/2145 weighted.

  C1 shows that PBDB's counts are on WD06's scale (+12.5%) and that their curve U is almost exactly recovered by an unweighted refit. This adequately supports scoring the *counts* with PBDB. It does not validate the abundance proxy, since C1c's band (factor 1.5) is wide.
- **C2.** I verified 597 (521–674), logistic predictions of 53–55, actual 263 (4.8–5.0×) and the naive rate of 6.8/yr giving 109 (2.4×). With the correct ACE-1 it is 4.0–4.2×. The conclusion "no skill" is robust.

### (g) Prior art

- **Henderson (2026, PeerJ 14:e21351; PMC13221989).** I read the full text via Europe PMC. Correct in PRIOR_ART: 1,259 species "as of end of 2025"; the derivation of a peak rate in 2037 from curve W; "a repeat of the Wang & Dodson (2006) analysis using more recent data would be most interesting, but is beyond the scope"; no predicted-versus-observed scoring and no re-estimate. Two corrections:
  1. Henderson's principal source (Jones 2026) is a tabulation "as of early 2024".
  2. Henderson already states qualitatively that WD06's equation predates "the abrupt increase in discoveries that came in the immediately following decade and half", and that at 1,259 "we are well past the halfway mark" of the 1,850 and 1,936 estimates. This anticipates both headline conclusions qualitatively. PRIOR_ART and README should say so: the novelty here is the quantitative, pre-registered scoring and the hindcast.
- **Other prior art.** My searches found no published formal scoring of WD06 and no new total genus-level estimate since Starrfelt & Liow (2016, species). Tennant et al. (2018, PeerJ 6:e4417, "How has our knowledge of dinosaur diversity through geologic time changed through research history?") is directly relevant to the "estimates track research effort" argument and should be cited.

### (h) README numbers against results files

Every number matches `results/*.json/csv` except:

- "593 (617 by 2006)": the results file has `a_N_V_2006` = 616.
- "Each total was later passed by the real count": false (see e).
- "unbiased at σ = 0 (1,996 to 2,037)" (D2): not present in any results file or script.

The following all match: 703, 35/yr, 272, 174, 240, 754, 2.8×, 1,296, 70%, 35.7, about 2040, 3,416 (3,120–3,713), Chao1 3,263 (2,892–3,719), 266/597/1,334/3,416, 65/44/38%, ~58%, C1/C2 table values, collections 3,614, T1–T4 table values, and the annual counts for 2016–2025. "ACE-1" labels on 3,416 are wrong in substance (see c).

### (i) Release hygiene

- No local paths, secrets or credentials found in tracked files. The commit author email is a GitHub noreply address. The fetch User-Agent is generic.
- `.gitignore` reveals internal workflow names (`CLEAN_ROOM_*`, `referee_r1_prompt.txt`, `LAUNCH_FACTS.md.cuts`). This is harmless, but should be tidied.
- The licence is CC BY 4.0 for the whole repository, which is consistent with redistributing PBDB data (CC BY 4.0, attributed in README Credits). CC BY is not ideal for code; consider MIT or BSD for `src/`. The PBDB citation should include the access date and API URLs; these are already in MANIFEST.
- The README links to `referee/`, which does not exist.
- `requirements.txt` is unpinned.

## 3. Required fixes

1. **FATAL: correct ACE-1.** Implement the Chao & Lee (1992) γ̃² (and cite the source of the formula). Log the change as a deviation from FREEZE, since the frozen formula itself was mis-transcribed. Rerun T2, T3, C1c, C2 and T4 and the figure. Alternatively, relabel every "ACE-1/WD" number as ACE and say plainly that WD06's estimator was not reproduced. The current README ("the same estimator ... 3,416") and the figure mislead.
2. **FATAL: replace "at least ~3,400" and "the estimate is a floor".** Use a range across estimator, unit and floor choices (about 3,000 to 5,500+), state that the PBDB occurrence proxy has upward as well as downward biases (singleton-heavy young genera, entry lag, the floor, occurrences ≠ individuals), and keep the conclusion to "1,844 is too low; the total is not identifiable from these data".
3. NON-FATAL: delete or correct "Each total was later passed by the real count" (false for the 2005 cut).
4. NON-FATAL: report T1 as about 2.3–2.6× in increments (1.4–1.8× in levels), with the robustness table. Keep 2.58× as the frozen primary.
5. NON-FATAL: fix "617 by 2006" to 616. Remove or create the `referee/` link. Add the σ = 0 C0 run to `control_c0.py` and its output.
6. NON-FATAL: extend C0 to ACE-1 and add a worked example with γ² > 0 to the tests.
7. NON-FATAL: remove *Himeoolithus* (oogenus) and *Sauropus* Hitchcock (ichnogenus) from V, or list them as known PBDB flag errors. Add a sensitivity excluding Silesauridae and borderline paravians (T1 2.51×).
8. NON-FATAL: show the floor-at-1 sensitivity (dropping zero-occurrence genera) and the references unit in the T2 table.
9. NON-FATAL: PRIOR_ART. Note that Henderson (2026) already says qualitatively that discovery accelerated after WD06's data and that we are "well past the halfway mark". Note that Jones (2026) data run to early 2024. Cite Tennant et al. (2018) PeerJ 6:e4417.
10. NON-FATAL: state alongside the bootstrap intervals that they cover sampling error only, and quote WD06's reason for giving none.
11. NON-FATAL: tidy `.gitignore` internals, pin `requirements.txt`, and consider a code licence (MIT) alongside CC BY 4.0 for data and text.

VERDICT: REVISE
