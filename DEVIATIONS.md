# Deviations from FREEZE.txt

Each change made after the FREEZE commit (4b66eb3), when it was made, and why.

- **D1 (before any counts): birds are Avialae ∪ Aves.** FREEZE defined non-avian as "not inside Avialae". The first
  look at the subtrees (sizes and membership of a few named genera only) showed that PBDB places Aves *outside*
  Avialae (under Paraves). Archaeopteryx, Ichthyornis and Hesperornis sit in Avialae, while Confuciusornis, Jeholornis and Vegavis sit in Aves.
  The two subtrees share no taxa. "Inside Avialae" alone would have kept most Mesozoic birds, against the frozen intent ("all birds excluded").
  V therefore excludes both subtrees. V_aves (sensitivity) is unchanged: it excludes only Aves.
- **D2 (C0 result, before real data): C0 fails its frozen bar, and the code is not changed.** With σ = 2.5 log-normal abundances,
  Chao1 and ACE recover only about 58% of the true 2,000 genera at 15,000 draws. At σ = 1.5 they are within 12%. The code was
  checked by hand on a worked example (f1=10, f2=5, f3=3, two abundant genera: ACE 29.47 and Chao1 27.5, both exact) and is
  unbiased when abundances are equal (σ = 0: 1,996 to 2,037). The shortfall is the known lower-bound behaviour of
  these non-parametric estimators under strong heterogeneity, not a bug. C0 is reported as FAIL. **Consequence: every total in
  this study, and WD06's 1,844, is a lower bound.**
- **D3 (after the first run, before any result was written up): bootstrap interval.** FREEZE specified percentile intervals from the
  iNEXT-style bootstrap. Its bootstrap assemblage is built around the Chao1 total, so the percentile interval for ACE/ACE-1
  sits below, and at 2005 *excludes*, its own point estimate (1,334 vs 995–1,302). The primary interval is now the iNEXT
  convention, estimate ± 1.96 bootstrap SE. Percentile intervals are kept in results.json (`*_pct_lo/hi`).
  No verdict depends on the choice: T2's rejection of 1,844 holds under both. After D5 the 2025 ACE-1 lower bounds are 4,710 (SE) and 3,957 (percentile); for ACE they are 3,120 and 2,727. The bootstrap replicate means sit 15–20% below the point estimates, so these intervals are nominal.
- **D4 (after the first run): one duplicate name.** *Saurornithoides* appears twice in PBDB (Osborn 1924 and Nopcsa 1928 records).
  V and V_aves are de-duplicated by name, keeping the earliest year. This changes counts by 1 (1,297 → 1,296 by 2025; 594 → 593 by 2005).
  No verdict changes.
- **D5 (2026-12-12, after referee round 1, after the data had been opened): ACE-1 formula corrected.** FREEZE said γ̃² = γ̂² [1 + (1 − C) Σ i(i−1) f_i / (n_rare (n_rare − C))]. The ACE-1 term in FREEZE.txt was mis-transcribed: its modified-CV
  correction was about n_rare times too small, so "ACE-1" came out numerically identical to ACE. Neither C0 (which tested only ACE and Chao1) nor the
  D2 worked example (γ² = 0) could catch it. The referee found it. ACE-1 now uses the Chao & Lee (1992) form as implemented in the R package
  SPECIES (`ChaoLee1992`): γ̃² = γ̂² [1 + (1 − C) Σ i(i−1) f_i / ((n_rare − 1) C)]. The EstimateS user-guide form,
  1 + (1 − C) Σ i(i−1) f_i / (n_rare − C), is kept as a sensitivity (`WD_estimates_form`). Referee round 2 confirmed the corrected form against WD06's own printed equation (Methods). WD06's γ̂² there uses (Σ i f_i)², which gives 782 / 1,978 / 5,436, within 3 of ours. C0 now also runs ACE-1, σ = 0, and a worked
  example with γ² > 0, checked by hand (`results/control_c0.json`). Every frozen verdict is unchanged. The numbers change: ACE-1 is 783 at 1989,
  1,980 at 2005 and 5,439 at 2025 (previously 597, 1,334, 3,416, which were plain ACE values, now reported as ACE).
- **D6 (after referee round 1): post-hoc sensitivities, labelled as such.**
  - The 2025 total over estimator × unit (occurrences, collections, distinct references) × floor-at-1 on/off: `results/total_2025_sensitivity.csv`.
  - T1 against a strict set without 2 junk names (the oogenus *Himeoolithus* and the ichnogenus *Sauropus* Hitchcock, which lack PBDB's F/I flags), the Silesauridae
    subtree and 11 borderline paravians.
  - T1 robustness by levels and by rescaling PBDB to WD06's criteria (× 527/593).
  - T4 years with ACE and Chao1 asymptotes.
- **Framing change (after referee round 1).** The README no longer calls the re-estimate "a floor" or "at least ~3,400". C0's downward bias holds
  for true multinomial sampling, but the PBDB occurrence proxy also has upward biases. Recently named genera are mostly singletons, the floor at 1 adds
  genera, and occurrences are coarser than WD06's individuals. The re-estimate is reported as a range across choices, and the total is described as not identifiable from these data.
- **D7 (after referee round 2): post-hoc additions.**
  - The abundance-maturation check (`T3_matured_posthoc`): genera known at a cut, with abundances taken from later literature.
  - Three more borderline paravians (*Zhongornis*, *Pedopenna*, *Overoraptor*) in the strict sensitivity set.
  - A note that *Nipponopelta* has the PBDB year 2027.
  - Wording: 1,844 is "implausibly low" by the count trend (an extrapolation), and the T2 rejection rests on the estimator bound.
