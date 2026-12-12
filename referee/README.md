# Referee record

- **Round 1:** a blind clean-room referee (Claude Opus, empty identity, repository files only) ran on 2026-12-12.
  - Prompt: `REFEREE_PROMPT_R1.txt`.
  - Report: `REFEREE_REPORT_R1.md`.
  - Verdict: REVISE, with two FATAL issues: (1) ACE-1 was mis-transcribed in FREEZE and was numerically equal to ACE; (2) "at least ~3,400" was not defensible.
  - Both were fixed (DEVIATIONS D5, D6 and the framing change), along with all nine NON-FATAL items.
- **Round 2:** a fresh blind clean-room referee (same setup) audited the revised bundle (commit c00047d) on 2026-12-12.
  - Prompt: `REFEREE_PROMPT_R2.txt`. Report: `REFEREE_REPORT_R2.md`.
  - Verdict: ACCEPT_WITH_EDITS, no FATAL issues. It re-pulled the PBDB snapshot (identical), re-derived the genus set (identical) and confirmed the corrected ACE-1 against SPECIES and against WD06's printed equation.
  - All seven NON-FATAL edits (N1–N7) were applied (DEVIATIONS D3, D5, D7; README; PRIOR_ART).
