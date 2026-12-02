# Retirement Ledger — Essay 3 (Query 2, Part H; 2026-09-11)

The scripts below are removed from `run_all.py`, and the hardcoded values are marked retired. Nothing is deleted: every script and output stays on disk and in git history.

- **Retiring commit:** the Essay 3 Query 2 Stage 2 commit, which follows `8e18c4e`. Record its hash here once it exists: `git log --oneline -- outputs/RETIREMENT_LEDGER.md`.
- **Replacement:** the Query 2 chain, scripts 187 → 195 (frozen v2 classifier, `6f7be7a`) → 199 → 202 → 190/191 → 203. Results are in `outputs/ESSAY3_QUERY2_REPORT.md` and the assertion baseline is `outputs/essay3_q2/constants_essay3_q2.json`.

**Why these went.** The legacy Essay 3 chain has two problems:
- **Outcome.** It uses any Item 5.02 filing as the outcome, but Item 5.02 also covers appointments, elections and pay.
- **Treatment and sample.** It uses the SIC-era or 7/28-era treatment and the N = 646/651 samples. Both predate the v3 rebuild.

Query 1 (`outputs/ESSAY3_QUERY1_REPORT.md`) found that the essay prose describes a dependent variable that was never computed.

## Scripts removed from run_all.py

"Last commit" is the last commit touching the script. "Last committed output" is the last commit touching that output file.

| Script | Reason | Last commit | Main output(s) | Last committed output |
|---|---|---|---|---|
| 91m_essay3_h6_form499_corrected | 7/28-chain H6 on the any-5.02 outcome. Its MDE/TOST framing was retired (decision L4). | aa2ed2d (2026-07-28) | `outputs/h6_form499_corrected_regression_results.txt`, `h6_form499_corrected_ame_by_window.csv`, `h6_form499_corrected_power_analysis.csv` | none (untracked on disk) |
| 91_essay3_governance_regressions | SIC-era logit by window; includes the immediate_disclosure mediator (decision L3) | d3ef2fe (2026-06-30) | TABLE2_turnover_summary.csv, TABLE4_ownership_results.txt, with_mediator_model_coefficients.csv | — |
| 91b_essay3_reduced_form_mediation | Reduced form plus mediator first stage; source of the 14.52pp first stage | d3ef2fe (2026-06-30) | `essay3_governance/reduced_form_h6_results.csv`, `mediator_first_stage_results.csv` | aa2ed2d / afa618a |
| 91c_essay3_mediation_bootstrap | Mediation (decision L3: none) | d3ef2fe (2026-06-30) | `essay3_governance/mediation_bootstrap_indirect_effects.csv` | aa2ed2d |
| 91e_essay3_h6_tost_equivalence | TOST (decision L4: none). The run_all label "confirms FCC effect is economically negligible" is withdrawn. | 5abe766 (2026-07-22) | `essay3_governance/h6_tost_equivalence_results.csv`, `H6_TOST_Equivalence_Test.txt` | aa2ed2d |
| 91f_essay3_h6_firm_size_heterogeneity | Quartile heterogeneity on the legacy outcome | 5abe766 (2026-07-22) | `essay3_governance/h6_firm_size_heterogeneity_full.csv` | aa2ed2d |
| 91g_extract_reduced_form_controls | Controls table from the legacy reduced form | 5abe766 (2026-07-22) | `essay3_governance/h6_reduced_form_all_coefficients.csv` | aa2ed2d |
| 91h_essay3_cox_hazards | Cox HR 1.43 (post hoc; outcome includes appointments and pay). Robustness only; now retired with its chain. | aa2ed2d (2026-07-28) | `cox_model_all_turnover.csv`, `H6_Cox_Model_Results.txt` | aa2ed2d |
| 91j_essay3_ols_lpm_and_negbin | LPM and negative binomial on the legacy outcome | 5abe766 (2026-07-22) | `essay3_governance/ols_lpm_h6_results.csv`, `negative_binomial_h6_results.csv` | aa2ed2d |
| 91k_essay3_robustness_checks | Threshold and restricted-sample checks on the legacy outcome | 5abe766 (2026-07-22) | `essay3_governance/robustness_check{1,2,3}_*.csv` | 5abe766 |
| 102_extended_governance_windows | Entirely Essay 3: 30/90/180-day windows on the any-5.02 outcome with the SIC treatment | faae3ee (2026-06-30) | `outputs/tables/TABLE_EXTENDED_GOVERNANCE_WINDOWS_RESULTS.csv` | aa2ed2d |
| 91_essay3_mediation_analysis | Volatility → turnover mediation (decision L3) | d3ef2fe (2026-06-30) | TABLE_Mediation_Effects_Essay3.txt, Mediation_Summary_Essay3.txt | — |

These edits were also made in `run_all.py`:
- The 91m entry is removed from `critical_keys`.
- The legacy Essay 3 files are commented out of `verify_outputs` `critical_files`, and the Query 2 outputs are added.
- The docstring and the final banner now mark 16.71pp, 14.52pp and the 7/28 H6 figures as RETIRED.
- The Query 2 chain is added as its own category.
- `LONG_RUNNING_SCRIPTS` has entries for 187, 191 and 202.

**Script 46 stays in run_all.** Script 53 merges its committed output for the legacy Essay 1/2 scripts. Removing 46 is in Tim's parking lot, pending a check that `executive_changes.csv` is committed and that 53 runs without 46.

> **SUPERSEDED 2026-09-29 (Part H).** Both conditions were checked and both hold, so script 46 is retired. See the Part H entry below.

## Hardcoded values retired in scripts that stay

| Script | Location | Value | Action |
|---|---|---|---|
| 96_economic_significance | Section 3 (`turnover_prob_increase`), report text part C | 0.053 (+5.3pp) | Set to NaN; every turnover-cost figure now prints nan. The text is marked retired. |
| 97_heterogeneous_mechanisms | Section 5 (Table E) | LPM of executive_change_30d by size quartile | Gated off with `RETIRED_ESSAY3 = True` (the loop runs over an empty list) |
| 97_heterogeneous_mechanisms | Figure 3 | `fcc_turnover = [19.23, -20.08, -29.96, 11.72]`, `timing_turnover = [-22.53, -20.58, -20.27, 5.79]` | Gated off. The existing `Essay3_Heterogeneous_Turnover.png` on disk is a legacy artifact. |
| 161_old_vs_new_exhibit | line 68 | '+16.71pp descriptive' | Marked "[RETIRED 2026-09-11: no computed source; ESSAY3_QUERY1_REPORT C1]" |
| build_essay3_appendix_all_tables | lines 130, 162 | +14.52pp | Marked retired |
| create_essay3_appendix_word | line 253 | +14.52pp | Marked retired |
| create_essay3_appendix_docx | lines 197, 211 | 14.52 | Marked retired |
| create_essay3_appendix_sequential | lines 183, 193 | 14.52 | Marked retired |

**Not run.** Per the standing rules, neither `run_all.py` nor script 158 was run. Every edited script was checked with `py_compile`.

---

# Addendum — 2026-09-11 (repo hygiene, after the README rewrite)

## Script archived

| Script | Moved to | Reason |
|---|---|---|
| `scripts/update_readme.py` | `scripts/root_dev_archive/update_readme.py` | A one-off that rewrote `README.md` in place through a hardcoded absolute path (`C:\Users\mcobp\DISSERTATION_CLONE\README.md`), string-replacing audit-era H1 values (`0.57%` → `0.649%`, `p=0.539` → `p=0.443`). Those values match neither the old README nor the current one, and the README now carries no numbers at all. It was never in `run_all.py`, and nothing references it. Moved with `git mv`, so its history is preserved. |

## Stale pointers corrected

The line `outputs/tables/appendix_v3/` names a directory that has never existed. The Essay 1 appendix tables are in **`outputs/rebuild/appendix_v3/`**, written by `scripts/158` (Word build `scripts/160`).

- Corrected in 18 committed files: `outputs/SAMPLE_ATTRITION_LEDGER.md`, `outputs/ESSAY1_APPENDIX_TABLES_FORM499.md` and `outputs/ESSAY3_QUERY2_REPORT.md`, plus the 15 audit-era files that carry the same boilerplate tombstone block.
- `scripts/141_essay1_appendix_tables_form499.py` no longer exists. The two documents that still described it as live — `docs/DATA_QUALITY_DOCUMENTATION.md` and `outputs/STALE_RESULTS_MANIFEST.txt` — now say so and name the current generator.

None of these files is read by code: every reference is either the generator that writes it, a filename inside another script's printed output, or a line of banner text. None is a Git LFS pointer. The edits change documentation only.

---

# Addendum — 2026-09-29 (Run-All Follow-Up, Stage 2)

Tim's ruling of 2026-09-29: **v4 is authoritative for Essay 3.** Each part below is its own
commit. Nothing is deleted: every retired script and every output stays on disk and in git
history. Neither `run_all.py` nor `scripts/158` was executed.

## Part F1 — Essay 3 Query 2 retired; the v4 chain staged as authoritative

**Retired: the Essay 3 Query 2 chain** (scripts 187 → 195 → 199 → 202 → 190/191 → 203).

| | |
|---|---|
| **Reason** | Superseded. v4 changes the *sample*, not the method: the classifier functions are byte-identical by AST and the estimator is identical line for line, but v4 relinks CRSP point-in-time, which moves the sample from N = 338 / 107 treated / 12 parent CIKs to **N = 405 / 109 treated / 13 parent CIKs** (G = 119, G\* = 24.5). Two builds of the same hypothesis cannot both be citable. |
| **Ruling** | Tim, 2026-09-29: "v4 is authoritative for Essay 3. Record q2 as retired in `outputs/RETIREMENT_LEDGER.md`; keep its outputs." |
| **Last committed output** | `outputs/essay3_q2/` — kept, not deleted. It is the **v3 side of the `scripts/239` side-by-side**, which is why the category stays staged in `run_all.py` rather than being commented out. |
| **Not authoritative** | `outputs/essay3_q2/constants_essay3_q2.json`. The authoritative constants file is `outputs/essay3_v4/constants_essay3_v4.json`, written and asserted by `scripts/227`. |
| **Still names q2** | `docs/claude/ESSAY3_POST_RERUN_STATE.md` predates this ruling and still describes the q2 build as current. It is Tim's document; it is not edited here. |

**Added: the `ESSAY 3 — v4 CHAIN` category**, 24 live steps in `REPRODUCE_ESSAY3_V4.md` order —
212, 214, 215, 219, 234, 233, 230, 235, 237, 220, 238, 232, 224, 227, 229, 228, 239, 242,
243, 244, 246, 245, 217, 210.

The order is not numeric, deliberately, and two of the departures are load-bearing:

- **232 before 224** — 224's ledger reads the censoring result.
- **233 before 224** — 224 aborts unless every reconciliation row says `agree`.
- **210 last** — the freeze gate cannot see newly added files until they are staged.

**Does the chain assert against its own outputs?** Yes, at six points: `224` asserts its own
ledger closes; `227` asserts every ladder value against `constants_essay3_v4.json`; `229`
re-derives HC3, CV1 and CV3 and asserts equality with `f1_ladder.csv` at all three windows;
`242` asserts t and p reproduce `f1_ladder.csv` within its stored precision; `243` asserts
the control coefficients and the logit AMEs against `f1_ladder.csv` and `f1_logit_ame.csv`;
`244` carries 24 assertions and `245` thirty-six.

**Not staged, deliberately:** 211 and 216 (WRDS pulls, subscription), 213 and 231 (SEC
fetches, network plus a declared User-Agent), 221–223 and 225–226 (one-off blind validation
and audit draws), 236 and 218 (imported, not run), 241 (superseded by 227). Their outputs
are committed and are treated as inputs.

**Also added:** `scripts/160_appendix_v3_to_word.py` as a live step **immediately after
158**. It renders the 16 Essay 1 appendix tables that 158 writes, and it was never staged,
so the Word appendix was only ever built by hand.

## Part G1 — the 13 Essay 3 H6 keys are removed from `constants_v3.json`

**Retired: every Essay 3 value written by `scripts/158_rebuild_s8_regenerate.py`.**

| | |
|---|---|
| **Keys removed** | `N_essay3`, and for each window in {30, 90, 180}: `H6_{w}d_base_rate`, `H6_{w}d_ame_pp`, `H6_{w}d_p`, `H6_{w}d_mde80_pp`. Thirteen keys. |
| **Reason** | They were the **legacy any-Item-5.02 outcome** on the 338-event sample — the outcome the Query 2 retirement retired and that `ESSAY3_QUERY1_REPORT.md` found the essay prose never computed. They sat in the same JSON file as the live Essay 1 and Essay 2 constants, under `H6_` key names, with nothing marking them superseded. A reader taking "H6" from `constants_v3.json` got the retired figure. |
| **Removed from** | `scripts/158_rebuild_s8_regenerate.py`, a 21-line block. Replaced by a comment block naming the removed keys and the reason, so the absence is legible rather than silent. |
| **Where Essay 3 values live now** | `outputs/essay3_v4/constants_essay3_v4.json` only, written and asserted by `scripts/227`. Nothing in 158 may write an Essay 3 result again. |
| **Effect on the file** | `constants_v3.json` on disk still carries the 13 keys until 158 is next run. **158 was not run** — the standing rule holds. The keys disappear at the next 158 run, which is the same run as the pending Essay 1 rebaseline. |

## Part G2 — the HC3 status label may no longer read SIGNIFICANT

`scripts/158` set two status strings by comparing an **HC3** p-value to .05 and writing
`'SIGNIFICANT'`. HC3 is a **disqualified rung** on this project's inference ladder
(`run_all.py:77-78`; the placebo rejects at 12.1% under CV1, and HC3 is more
anticonservative still). A file consumed as the constants of record must not contain a
significance verdict from a rung that has been ruled out.

Both branches — the Essay 1 hypothesis loop and the H5 block — now read
`'HC3-ONLY, NOT A VERDICT (disqualified rung; see scripts/165)'`. The `BOUNDED NULL` and
`NULL-INCONCLUSIVE` branches are untouched: neither claims significance. A real verdict
needs CV3 or the wild cluster bootstrap, which 158 does not compute; Essay 2's inferential
frame is `scripts/165`.

## Part H — 28 steps retired from `run_all.py`

**The ruling.** Tim, 2026-09-29: "Retire the 31 live steps that read
`FINAL_DISSERTATION_DATASET*` and feed nothing downstream."

**The count is 28, not 31, and the correction is mine.** Re-testing the ruling's own
criterion mechanically against the list I had produced in Part A found **four** entries that
do not satisfy it:

| Script | What the re-test found | Outcome |
|---|---|---|
| `180_essay2_elevation_calibration` | Contains **no reference to `FINAL_DISSERTATION_DATASET`**. It reads `outputs/tables/essay2_v2/t42_final_sample_with_repairs.csv` — the **canonical** Essay 2 sample — and its own docstring names its output as the source for **Table 21 Panel C**. | **NOT retired.** It fails the criterion on both halves. |
| `181_essay2_spec_curve_permutation` | Same: no legacy reference. Reads `t1_final_sample.csv` and asserts `N == 333`, the canonical Essay 2 sample. | **NOT retired.** |
| `power_analysis_h3_h4` | Reads no data at all. It hardcodes **`n = 653`** (line 19), a pre-rebuild sample size, and computes an MDE from it. | Retired, on a **different reason**: a hardcoded pre-rebuild constant, feeding nothing, with an untracked output. |
| `extract_merge_fama_french` | Reads the raw Ken French files, not the legacy dataset. Writes `Data/wrds/fama_french_factors.csv`, which stays committed. | Retired, on a **different reason**: all nine scripts that read that file are themselves retired here, so no live step consumes it. |

**Criterion 2 was then re-tested for all 28** against (a) the 77 steps still live after this
part, (b) 87 cited documents — the essay appendices, the reports, the constants files and
`docs/` — matching on output filename. **No output of any of the 28 is read by a surviving
step or named in a cited document.**

### The 28

"Last commit" is the last commit touching the script. Their shared input is the pre-rebuild
`FINAL_DISSERTATION_DATASET*`, which is why they go.

| Script | Last commit | Result file(s) under `outputs/` | Last committed output |
|---|---|---|---|
| 99_add_cpni_hhi_variables | d3ef2fe (2026-06-30) | none - console and log output only | - |
| 70_summary_statistics | 163fc84 (2026-09-15) | none - console and log output only | - |
| h1_timing_fcc_interaction | b53541a (2026-07-24) | `outputs/H1_timing_fcc_interaction_results.csv` | b53541a (2026-07-24) |
| 82_clustered_vs_hc3_comparison | d3ef2fe (2026-06-30) | `outputs/tables/essay2/TABLE_B9_clustered_vs_hc3_comparison.txt` | afa618a (2026-07-23) |
| 90_essay2_volatility_regressions | aa2ed2d (2026-07-28) | none - console and log output only | - |
| 86_essay3_fcc_causal_identification | d3ef2fe (2026-06-30) | none - console and log output only | - |
| scm_mahalanobis_distance | afa618a (2026-07-23) | `outputs/scm_mahalanobis_results.csv`, `outputs/scm_mahalanobis_firm_level.csv`, `outputs/scm_mahalanobis_summary.csv` | afa618a (2026-07-23) |
| 00_data_validation_checks | d3ef2fe (2026-06-30) | none - console and log output only | - |
| 99_firm_fixed_effects_analysis | faae3ee (2026-06-30) | `outputs/tables/FE_H1_H4_RESULTS.txt` | - |
| 100_ransomware_heterogeneity | faae3ee (2026-06-30) | `outputs/tables/TABLE_RANSOMWARE_HETEROGENEITY_RESULTS.csv` | afa618a (2026-07-23) |
| 101_media_coverage_heterogeneity | faae3ee (2026-06-30) | `outputs/tables/TABLE_MEDIA_COVERAGE_HETEROGENEITY_RESULTS.csv` | afa618a (2026-07-23) |
| 103_breach_type_diversity | faae3ee (2026-06-30) | `outputs/tables/TABLE_DIVERSITY_HETEROGENEITY_RESULTS.csv` | afa618a (2026-07-23) |
| 104_restatement_summary | faae3ee (2026-06-30) | none - console and log output only | - |
| 106_information_environment_composite | d3ef2fe (2026-06-30) | `outputs/tables/TABLE_INFO_ENVIRONMENT_COMPOSITE_RESULTS.csv` | afa618a (2026-07-23) |
| 92_heterogeneity_analysis | d3ef2fe (2026-06-30) | none - console and log output only | - |
| 93_market_model_sensitivity | d3ef2fe (2026-06-30) | none - console and log output only | - |
| 95_low_r2_sensitivity | d3ef2fe (2026-06-30) | none - console and log output only | - |
| robustness_1_alternative_windows | d3ef2fe (2026-06-30) | none - console and log output only | - |
| power_analysis_h3_h4 | afa618a (2026-07-23) | `outputs/tables/essay1_null_sensitivity_analysis.txt` | - |
| overlap_audit_fcc_clustering | 7951379 (2026-07-24) | `outputs/overlap_audit_summary.csv` | aa2ed2d (2026-07-28) |
| corrected_longrun_car_clustering | 7951379 (2026-07-24) | `outputs/corrected_longrun_analysis_results.csv` | aa2ed2d (2026-07-28) |
| calendar_month_clustering_60_90 | 7951379 (2026-07-24) | `outputs/calendar_month_clustering_results.csv` | aa2ed2d (2026-07-28) |
| extract_merge_fama_french | 03c8ae6 (2026-07-24) | none - console and log output only | - |
| sample_composition_diagnostic | 03c8ae6 (2026-07-24) | none - console and log output only | - |
| ff3_simple_merge | 03c8ae6 (2026-07-24) | none - console and log output only | - |
| factor_model_carhart_ff5 | 03c8ae6 (2026-07-24) | `outputs/factor_model_robustness_results.csv` | aa2ed2d (2026-07-28) |
| extended_bhar_60d_90d | aa2ed2d (2026-07-28) | `outputs/extended_bhar_60d_90d_results.csv` | aa2ed2d (2026-07-28) |
| 46_executive_changes_item5_02_with_cache | aa2ed2d (2026-07-28) | none - console and log output only | - |

**Script 46 — the ledger's open item is now closed.** The 2026-09-11 entry above reads:
*"Removing 46 is in Tim's parking lot, pending a check that `executive_changes.csv` is
committed and that 53 runs without 46."* Both conditions are met.
`Data/enrichment/executive_changes.csv` is **tracked, real content, 779 rows**, with
`executive_change_180d` summing to **521** — not an LFS pointer and not empty. `scripts/53`
merges that committed file, so it runs whether or not 46 does. Script 46 is retired with
the other 27.

**Nothing was run.** Per the standing rules, neither `run_all.py` nor script 158 was
executed. Every edited file was parsed with `ast.parse`, and `run_all.py` was checked
structurally: 77 live steps, 24 of them v4, the 28 commented out, 180 and 181 still live,
`98_sox404_heterogeneity` declared live exactly once, and 158 < 160, 232 < 224, 233 < 224,
227 < 229, 210 last among the v4 steps.

## Part J1 — a duplicate step declaration removed

`scripts/98_sox404_heterogeneity.py` was declared **twice** in `run_all.py`: once in the
data-preparation category, where `scripts/121c` needs its output, and once again later. It
therefore ran twice on every pipeline invocation, the second run overwriting the first with
identical content.

The **second** declaration is commented out. The first stays, because 121c depends on it.
Nothing is retired: the script itself is unchanged and still live.

## Part J2 — retired strings removed from live script text

The retired rule-effective dates, the retired rule number and the "1,054 breaches" phrasing
appeared in **live** script docstrings and log output. In every case the text was a
*disclaimer* — it reproduced the retired string in order to deny it — but a purge grep
cannot distinguish a denial from a citation, and neither can a reader skimming log output.

Every claim is preserved; only the literals move to the inventory that already holds them,
`outputs/DEAD_DATE_PURGE_INVENTORY.md`.

| File | Sites | Change |
|---|---|---|
| `163_essay2_rerun_form499` | 4 (the ledger header, the DV-convention comment, the codebase-flags log, closing summary item 7) | The literals are replaced by a pointer to the inventory. The codebase-flags log also dropped its list of carrier scripts, which Part H and Part J3 have just made stale. |
| `robustness_1`–`robustness_5` | 1 each | "(1,054 breaches, N variables)" → "(1,054 **PRC notification records**, N variables)". 1,054 is the notification-record count, not a breach count; the two differ by the deduplication the rebuild introduced. |

`scripts/163` was verified by parsing both versions and comparing the ASTs with **every
string constant blanked out**: the skeletons are identical, so nothing but string literals
and comments moved.

**Left alone, as ruled:** the purge-detector fixtures in `scripts/168_essay3_audit.py`,
`scripts/217_v4_offline_tests.py` and `scripts/240_methods_toolkit_v4.py`. Those files must
contain the strings — they are what the detectors search for.

**Verified:** across the 77 live steps, excluding those three fixtures, the strings
"Rule 37.3", "September 28, 2007", "September 28 2007", "January 1, 2007",
"1,054 breaches" and "4813/4841/4899" now occur **zero** times.

## Part J3 — six dead commented-out tuples deleted

Six commented-out step tuples named script files that **no longer exist on disk**. A
commented tuple naming a missing file is worse than nothing: it reads as "this step is
temporarily off", when in fact the step cannot be restored without rewriting the script.
They are deleted from `run_all.py`; their history remains in git.

Five of the six had never been recorded as retired anywhere. They are recorded now.

| Script | Reason it went | Last commit touching it | Recorded before? |
|---|---|---|---|
| `142_sample_attrition_ledger` | Superseded by the live ledgers: `outputs/ESSAY2_SAMPLE_ATTRITION_LEDGER.md` (script 163, Phase A) and, for Essay 1, the Part K ledger. Its own note documented the retired rule date and treatment. | 0e75740 (2026-09-08), which deleted it | no — recorded here |
| `83_fcc_causal_identification` | Pre-rebuild FCC identification on the SIC-era treatment. | 0e75740 (2026-09-08), which deleted it | no — recorded here |
| `create_parallel_trends_figure` | Pre-rebuild parallel-trends figure on the retired sample. | 0e75740 (2026-09-08), which deleted it | no — recorded here |
| `create_balance_test_table` | Pre-rebuild balance table on the retired sample. | 0e75740 (2026-09-08), which deleted it | no — recorded here |
| `94_falsification_tests` | Pre-rebuild falsification tests; also a carrier of the retired rule date. | 0e75740 (2026-09-08), which deleted it | no — recorded here |
| `141_essay1_appendix_tables_form499` | Superseded by `scripts/158` (tables) and `scripts/160` (Word). Already recorded in the 2026-09-11 addendum under "Stale pointers corrected". | 0e75740 (2026-09-08), which deleted it | yes |

## Part L — TOMBSTONE on `outputs/tables/essay2_appendix/`

**Not a retirement of a script: a withdrawal of 41 committed artefacts as evidence.**
Nothing is deleted.

| | |
|---|---|
| **What** | The 41 CSV files in `outputs/tables/essay2_appendix/`, plus `manifest.csv`. |
| **Reason** | No committed script writes them. The only script naming the directory is `scripts/178_essay2_appendix_docx.py`, which merely renders them into `ESSAY2_APPENDIX.docx` (itself gitignored). The code that produced the numbers was a scratchpad file, `emit_appendix.py`, never committed. A figure here cannot be traced to its data or specification, cannot be regenerated from a clean clone, and cannot be checked. |
| **Not stale copies** | `163` and `164` write **61** files to `outputs/tables/essay2_v2/`. These two sets share **zero** filenames — verified, not assumed. This directory holds `channel_*`, `cluster_*`, `delay_*` names; the live directory holds `t1_*` through `t52_*`. So these are a **different set of tables**, not an out-of-date copy: a citation to a file here cannot be repaired by pointing at the same name in `essay2_v2/`, because there is no same name. |
| **Cite instead** | `outputs/tables/essay2_v2/` (written by 163 and 164, and since Part I2 asserted at N = 333 / 104 treated / 82 clusters on both write and read), `scripts/165` for the inferential frame, and `outputs/ESSAY2_SAMPLE_ATTRITION_LEDGER.md` for the chain. |
| **Marker on disk** | `outputs/tables/essay2_appendix/TOMBSTONE.md` |

## Tag moved — `v3-rebaseline-final`, 2026-10-01

| | |
|---|---|
| **From** | `f0bdf72` — "Part A5: full v3 re-freeze; the 13 pinned exceptions are retired" |
| **To** | `7e82edb` — "Part A5 follow-up: allowlist the two new Part B3/E documents, re-create the manifest" |
| **Authorised by** | Tim's ruling of 2026-10-01: "move `v3-rebaseline-final` to `7e82edb` (force-push the tag only)" |

**Why it moved.** `f0bdf72` is the commit that did the re-freeze, so it was the natural
place for the tag — but `scripts/210` still returned **FAIL** there. Two documents added
later in the same session, `docs/claude/REPRODUCE_ESSAY2.md` (Part B3) and
`docs/claude/KNOWN_LIMITATIONS.md` (Part E), were committed after the manifest had been
written, so the gate saw them as additions outside the v4 allowlist. `7e82edb` allowlists
both and re-creates the manifest, and is the first commit at which the gate actually
passes: 0 authorised exceptions declared, 0 sha changes, 0 blob changes, 0 deletions, 0
unallowlisted additions, exit 0.

A tag named `v3-rebaseline-final` that does not pass the freeze gate would misdescribe the
state it marks, which is the whole reason for the move.

**The ordering lesson, recorded so it is not repeated.** Run `scripts/210 --create` **last**,
after every file a change set adds has been committed. Writing the manifest mid-way means
re-creating it for each later commit — it was re-created three times in this session.

**Only the tag was force-pushed.** No branch history was rewritten; `rebuild-v4` is
append-only throughout. `essay3-v4-final` is untouched and remains at `8c0d09e`
(tag object `60ca75b`).

---

# PUBLISH-READY PRUNE OF run_all.py — 2026-10-01 (Part B)

`run_all.py` went from **78 live steps to 57**. Twenty-one steps are commented out in
place; **no script was deleted**, and `git diff --stat -- scripts/` is empty for this
change. Each retired tuple carries a one-line reason above it in `run_all.py`.

## The criterion applied

A step stays if any output it writes, directly or through a downstream step, reaches:
`constants_v3.json`, the Essay 1 attrition ledger, the 16 `appendix_v3` tables,
`constants_essay3_v4.json`, the 11 Essay 3 tables, the Essay 3 T-Mobile exhibits, or the
Essay 2 canonical chain (163–182 and their inputs). Guards and gates stay by ruling.

## Why this was decided by family and not path-by-path

A static resolver over the scripts' own path expressions was built first and **proposed two
retirements that would have broken the pipeline**:

| proposed | why it was wrong |
|---|---|
| `scripts/156` | writes `CANONICAL_V3.csv` through `out = Path(...)`, which a literal scan misses |
| `scripts/212` | writes `v4_212_links.csv` through `OUT / f"{PREFIX}{name}"` — read by **219, 224 and 227**, and 227 writes `constants_essay3_v4.json` |

Both were caught only by a text cross-check, and the second shows the failure mode is not
fixable by a better resolver: the filename does not exist anywhere in the source. A third
case pointed the same way — `scripts/239`, kept because 244 reads its output, genuinely
reads `outputs/essay3_q2/constants_essay3_q2.json`, so the Query 2 chain is **not** inert.

So **nothing in the analytical chains was pruned at all.** Kept whole: the v3 chain
(150–160), the Essay 2 canonical chain (163–182), the Query 2 chain (187–204), the v4 chain
(212–247), and the gates (`210`, `217`, `246`). What retired is two families where the
evidence is categorical rather than per-path.

## The test that justifies the retirement

Every kept script was searched for **any** reference to the retired families. Five hits,
all adjudicated:

| kept script | reference | verdict |
|---|---|---|
| `247` | a docstring saying it does **not** read `FINAL_DISSERTATION_DATASET*` | not a dependency |
| `214` | reads `FINAL_DISSERTATION_DATASET_DEDUPLICATED.csv` | **committed**; written by no live step, before or after |
| `163`, `164`, `166` | read `FINAL_DISSERTATION_DATASET_ENRICHED.csv` | **committed**; written by no live step, before or after |

The two files the kept scripts genuinely read are produced by **none of the 21 retired
steps** — verified by searching each retired script's write calls for them. They were
already committed inputs rather than pipeline products, so the prune cannot starve a kept
step in a fresh clone.

## Retired — pre-rebuild `FINAL_DISSERTATION_DATASET` lineage (11)

| step | why it goes |
|---|---|
| `53_merge_CONFIRMED_enrichments` | pre-rebuild enrichment merge; its output is committed and read by nothing live that it produces |
| `98_sox404_heterogeneity` | pre-rebuild governance merge; its heterogeneity table is a 7/28-era exhibit |
| `121a_form499_entity_matching` | pre-rebuild Form 499 matching; v3 treatment comes from `scripts/154` |
| `121b_form499_coverage_validation` | validates 121a's output, which nothing cited reads |
| `121c_merge_form499_classification` | merges 121a/b into the pre-rebuild dataset |
| `122_manual_form499_corrections` | the pre-rebuild two-clause correction; superseded by 154 |
| `86c_essay1_h1_h4_form499_corrected` | pre-rebuild Essay 1 H1–H4; superseded by `158`'s `appendix_v3` |
| `90b_essay2_h5_form499_corrected` | pre-rebuild Essay 2 H5; superseded by `scripts/165` |
| `80_essay1_car_regressions` | pre-rebuild Essay 1 CAR regressions, SIC-based |
| `143_essay1_results_supplements` | supplements to the pre-rebuild Essay 1 results |
| `144_residual_duplicate_audit` | audits the pre-rebuild dataset; v3 dedup is Gate 2 in `152`/`153` |

## Retired — presentation only (10)

| step | why it goes |
|---|---|
| `60_train_ml_model` | writes only `outputs/ml_models/` figures and importances |
| `61_ml_validation` | writes only `outputs/validation/` figures and robustness prose |
| `96_economic_significance` | writes only `outputs/economic_significance/` |
| `97_heterogeneous_mechanisms` | writes only `outputs/heterogeneous_analysis/` figures |
| `robustness_2_timing_thresholds` | writes only `outputs/robustness/` R02 |
| `robustness_3_sample_restrictions` | writes only `outputs/robustness/` R03 |
| `robustness_4_standard_errors` | writes only `outputs/robustness/` R04 |
| `robustness_5_fixed_effects` | writes only `outputs/robustness/` R05 |
| `defense_prep_all_tasks` | writes only `outputs/defense_prep/` text |
| `160_appendix_v3_to_word` | writes only `.docx`; **flagged** — see below |

## One flagged judgment call: `160`

`160` renders the kept 16 `appendix_v3` tables to `APPENDIX_V3_TABLES.docx` and
`INTEXT_TABLES_4_5.docx`. The criterion retires it: the keep-set names the **16 CSVs**, and
the Word files are not in it. It is recorded here as the single retirement that removes a
convenience rather than a dead end — un-commenting one line restores it, and the `.docx`
files remain committed. **This is reversible on one word from Tim.**

## Two `REQUIRED_INPUTS` entries removed as a consequence

The pre-flight guard enforced two inputs that only retired steps needed:

- `FINAL_DISSERTATION_DATASET_FORM499_CORRECTED.csv` — annotated "read by 5 live steps: 122,
  86c, 90b, 143, 144". **All five are now retired.**
- `Data/enrichment/executive_changes.csv` — merged by `scripts/53`, now retired.

Confirmed no live step reads either. Both files remain committed. The guard now holds 5
entries, and two stale annotations were corrected to the true live-reader counts
(`CANONICAL_V3.csv` 18, `constants_v3.json` 7).

## What the retired steps' committed outputs still do

Retiring a step **unstages its execution, not its output**. The committed artefacts of
retired steps stay in the repository and some are still read: `214`, `163`, `164` and `166`
read two pre-rebuild datasets, and `verify_outputs()` still lists
`outputs/economic_significance/` and `TABLE_GOVERNANCE_HETEROGENEITY_RESULTS.csv` among its
legacy files. All are committed, so a fresh clone has them and the check still passes.

---

# THE 2026-10-01 RULINGS ROUND

Five rulings on the Part C findings. Four are applied. **One is held**, because carrying it
out would change the Essay 3 sample, and the ruling's own stop rule says to stop and report.

## 160 — restored as a live step

Un-commented. `run_all.py` goes from 57 live steps to **58**. It renders the kept 16
`appendix_v3` tables to `APPENDIX_V3_TABLES.docx` and `INTEXT_TABLES_4_5.docx`.

## 212 — HELD, not applied

The ruling was to pass the output-prefix argument so 212 regenerates `v4_212_links.csv`,
then confirm the result is byte-identical to the committed file, and **stop and report if
not**. It was implemented and tested. It is not byte-identical, so it is held.

**What was found.** 212's `out()` is `OUT / f"{PREFIX}{name}"`, and `--out-prefix` defaults
to empty, so the staged step writes the unprefixed `212_*.csv` while **13 live steps read
`v4_212_links.csv`** — a file no live step produces. With the prefix supplied, 212 writes
it, deterministically: the prefixed and unprefixed outputs of the same run are
byte-identical (`9796a1b872967966`), so the prefix is purely a naming switch.

**But 4 of the 6 regenerated files differ from the committed ones, and the committed ones
are the stale side:**

| row | committed `v4_212_links.csv` | regenerated | `CANONICAL_V3` says |
|---|---|---|---|
| Lennar Corporation | CIK 920760, fully linked | CIK 58696, `no gvkey` | `final_cik = 58696` |
| Northrop Grumman Systems | CIK 1133421, fully linked | CIK 72945, `no gvkey` | `final_cik = 72945` |
| Sprint Nextel | `breach_date` 2009-01-01 | 2012-08-01 | 2009-02-01 and 2012-08-01 |

28 of 490 rows differ. The committed file predates the CIK re-parenting and the Sprint
anchor correction, so **the regeneration is the correct one** and the committed artefact is
a stale input the v4 chain has been consuming.

**Why it is held.** The v4 chain was re-run on the corrected linkage, in a throwaway clone,
to measure the consequence. `CANONICAL_V4` does **not** change. But the Essay 3 sample does:

| | committed | on the corrected linkage |
|---|---:|---:|
| `F1_30_n` | 405 | **380** |
| `F1_30_G` | 119 | **106** |
| `F1_30_coef` | 0.0040 | 0.0016 |
| `F1_30_p_hc3` | .8764 | .9519 |

`scripts/227` failed its own baseline assertion (`ASSERTION FAILURE vs Essay 3 baseline`),
which is the gate working as designed. Accepting the corrected linkage would re-derive
`constants_essay3_v4.json`, the 11 Essay 3 tables and the appendix — a sample and linkage
change, which the standing constraint forbids without a ruling.

The step is therefore left at two elements, with the finding recorded at the call site in
`run_all.py`. **Three ways forward, all Tim's call:** accept the corrected linkage and
re-baseline Essay 3; keep the status quo and document `v4_212_links.csv` as a committed
input that the pipeline does not reproduce; or investigate why the committed file carries
CIKs the canonical does not before deciding.

## 170 — recorded as SKIPPED, not failed

`DECLARED_SKIPS` in `run_all.py` maps the step to its licensed input
(`Data/wrds/crsp_quotes_topup.csv`), the document that declares it
(`docs/claude/REPRODUCE_ESSAY2.md`) and the reason. When the input is absent the step is
recorded as `'SKIPPED'` and the run prints the missing file, the reason, the declaring
document and the line `This is NOT a failure.` When the input **is** present the step runs
normally, so a licensed checkout still gets the full pipeline.

The summary now partitions three ways, by identity comparison (`is True`, `== 'SKIPPED'`,
`is False`) so the marker string can be miscounted neither by truthiness nor by falsiness.

### A latent bug this exposed

The pipeline's final gate read:

    critical_keys = ['H1-H4 Re-estimation with Form 499 ...', 'H5 Volatility ...']
    critical_scripts_succeeded = all(results.get(k, False) for k in critical_keys)

Those are the descriptions of **86c and 90b**, both retired by the prune. `results.get()` on
a step that no longer exists is `False`, so **every future run — even with zero failures —
would have fallen through to `[WARNING] Primary Form 499 analyses did not all succeed` and
returned `False`.** The exit-0 requirement could not have been met with it in place. It is
retired: the 2026-09-11 rule that any failure fails the pipeline already covers what it was
for, across all live steps rather than two hand-picked pre-rebuild ones.

## 210 — run artifacts exempted

The v4 allowlist could not solve this: it admits only newly **tracked** files, and these are
baseline files a live step **rewrites**. So `RUN_ARTIFACTS` is a new category — checked for
presence, never for content or blob id. **Eleven files added, each a progress log written by
one of the eight live Query 2 steps:**

| file | written by |
|---|---|
| `outputs/essay3_q2/187_fetch.log` | `scripts/187` |
| `outputs/essay3_q2/b_fetch_log.csv` | `scripts/187` (per-document fetch record) |
| `outputs/essay3_q2/188_classifier.log` | `scripts/195` |
| `outputs/essay3_q2/195_classifier.log` | `scripts/195` |
| `outputs/essay3_q2/190_case.log` | `scripts/190` |
| `outputs/essay3_q2/191_tmobile_proxy_periodic.log` | `scripts/191` |
| `outputs/essay3_q2/199_sample.log` | `scripts/199` |
| `outputs/essay3_q2/202_estimation.log` | `scripts/202` |
| `outputs/essay3_q2/203_case.log` | `scripts/203` |
| `outputs/essay3_q2/b_exhibits_log.csv` | `scripts/203` (per-exhibit record) |
| `outputs/essay3_q2/204_se_diagnostics.log` | `scripts/204` |

No analytic output is listed. Anything absent from the list is still compared byte for byte.
Only two of the eleven actually changed in the Part C run; the other nine are listed because
the same live steps write them and would trip the gate on a run that touched them.

## t24 — the deadline scan no longer reads its own output

`scripts/164`'s A4 scan globbed `outputs/*.md`, which the pipeline regenerates, and several
of those reports **quote the scan's own earlier hits**. One of them,
`ESSAY2_QUERY4_PARTS_ACJ.md`, is rewritten by 164 itself. So the scan was reading its own
output and t24 moved between runs — 102 rows in the clean clone against 101 committed — with
no change to any authored file.

Scope is now authored files only: `scripts/*.py`, `Dashboard/**/*.py`, `README.md`.
**t24 drops from 101 rows to 32** — 15 in `scripts/`, 16 in `Dashboard/`, and the header. All
69 removed rows were `outputs/*.md` self-references. **Two consecutive runs now produce a
byte-identical file** (`497db3937f7a3136` both times). Nothing is lost: the fix for a
mischaracterisation in a generated report is a fix to the script that writes it, and
`scripts/` remains fully in scope.

---

# THE 212 SECOND LINKER PASS — AND A MISDIAGNOSIS, CORRECTED

## What I got wrong

On 2026-10-01 I reported that the committed `outputs/rebuild_v4/v4_212_links.csv` was
**stale**, that regenerating it was the correct behaviour, and that doing so moved the
Essay 3 sample from N=405/G=119 to N=380/G=106. **Every part of that was wrong.** The
mistake was mine, in how I invoked the script, and it is recorded here because the wrong
version was reported as a finding and nearly became a ruling to re-baseline Essay 3.

I ran `scripts/212` with only `--out-prefix v4_`, leaving `--canonical` at its default of
`Data/processed/rebuild/CANONICAL_V3.csv`. I then compared the result with the committed
file, found 28 of 490 rows different, saw that `CANONICAL_V3.final_cik` agreed with *my*
output and not with the committed one, and concluded the committed file was stale.

The check I failed to run was the one that settles it: comparing against **`CANONICAL_V4`**.

| | | |
|---|---:|---|
| `CANONICAL_V4.final_cik` == the committed links CIK | **27 of 27** | the committed file is the re-parented one |
| `CANONICAL_V4.orig_cik` == the CIK I produced | **27 of 27** | my output was the pre-re-parenting one |

The 28th differing row is Sprint Nextel, which differs on `breach_date`, not CIK.

**Run as designed, 212 reproduces all five committed CSVs byte-identically:**

```
python scripts/212_pit_linker_v4.py \
    --canonical Data/processed/rebuild_v4/CANONICAL_V4.csv --out-prefix v4_
```

`v4_212_links.csv`, `v4_212_identity_review.csv`, `v4_212_no_gvkey.csv`,
`v4_212_unmatched_cusips.csv`, `v4_212_v3_disagreements.csv` — all five clean against
`git diff`. Only `v4_212_link_report.md` changes, on its `- run (UTC):` timestamp line;
that file is under the `outputs/rebuild_v4/` prefix the freeze manifest excludes, so it is
not a gate concern.

So the committed file was never stale, the "25 dropped events" were an artifact of feeding
the linker the wrong canonical, and the Essay 3 sample never moved. The 24 control events
that appeared to drop did so with `note = "no gvkey"` — which is precisely what `214`'s own
docstring predicts of a subsidiary CIK, and precisely what the re-parenting exists to
prevent.

## The design, which was documented all along

Commit `218d3d9`, "REBUILD V4: apply Stage 3+4 to CANONICAL_V4, re-link, and categorise
every loss", states it:

> **2. SECOND LINKER PASS.** 212 takes `--canonical` and `--out-prefix` ... The second pass
> writes `v4_`-prefixed outputs so it cannot overwrite `stage3_candidates.csv`, which is the
> evidence 213 was built on.

And `scripts/214`'s `apply_stage3` gives the reason:

> A subsidiary's own CIK has no Compustat gvkey, so the linker could never reach a permno
> through it. Stage 3 established, against an Exhibit 21 or a succession filing, which
> registrant the event belongs to; this points the event at that registrant **so the second
> linker pass can find it.**

**212 is meant to run twice.** `run_all.py` staged only pass 1, which is why
`v4_212_links.csv` — read by 13 live steps, among them `227`, which writes
`constants_essay3_v4.json` — was produced by no live step and survived only as a committed
artefact.

## What changed in run_all.py

| pass | canonical | writes | why it sits where it does |
|---|---|---|---|
| **1** | `CANONICAL_V3` (default) | unprefixed `212_*.csv`, incl. `stage3_candidates.csv` | that file is the Stage 3 worklist `213` verifies and `214`'s re-parenting is built on, so it must precede `214` |
| **2** | `CANONICAL_V4` | `v4_212_*.csv` | `CANONICAL_V4.final_cik` is the re-parented registrant, so this pass must follow `214`; the `v4_` prefix keeps it from overwriting `stage3_candidates.csv` |

No cycle: `214` reads only `CANONICAL_V3` and writes `CANONICAL_V4`; it never reads 212's
output. Live steps go 58 -> **59**. The two steps carry distinct descriptions, which
matters because `run_all.py` keys its `results` dict by description — identical text would
have made one pass silently overwrite the other's status.

## What this does not fix

Nothing about the samples, and nothing about Essays 1 and 2, which read
`CANONICAL_V3.final_cik` and so still carry the pre-re-parenting CIKs. Tim ruled the
samples frozen; the two consequences are disclosed as entries 7 and 8 of
`docs/claude/KNOWN_LIMITATIONS.md`:

- **Aon** is one firm under two CIKs inside both the Essay 1 340 and the Essay 2 333, so
  Essay 1 clusters 83 where 82 firms are present and Essay 2 clusters 82 where 81 are. All
  three Aon events are control. It is the only such case in either sample; Essay 3, on
  `CANONICAL_V4`, has none.
- **Sprint's 2012-08-01 breach date** postdates its own 2009-03-30 notification. It is in
  the Essay 1 CRSP 356 with a `car_30d` of 12.0426 but in **neither** the 340 **nor** the
  333, so it reaches no regression of record. v4 corrects it to 2009-01-01.

## The lesson

A script with a `--canonical` argument has more than one correct output, and "it does not
match what is committed" is not evidence that what is committed is wrong. Before concluding
a committed artefact is stale, reproduce it from **every** input the script accepts.

---

# verify_outputs() REBUILT — 2026-10-01

The prune made the old critical-file list unsatisfiable, and it was the last thing keeping
`run_all.py` from exiting 0 on a run where all 59 live steps succeeded. Of its 33 entries,
**2 were permanently MISSING** - written only by scripts 86c and 90b, retired by the prune
and never committed - and **~20 were permanently STALE**, outputs of other retired steps
that exist only because they are committed. The list is now three categories, written into
the function's docstring so the definition of a clean run is on the record.

**33 entries -> 54: 51 freshness-required, 3 presence-only, 22 dropped.**

## 1. Freshness required (51)

Every keep-set file a live step writes, plus the inputs live steps write for each other:
`CANONICAL_V3.csv`, `STAGE7_VERIFICATION.md`, `constants_v3.json`, the Essay 1 attrition
ledger and all 16 `appendix_v3` tables; Essay 2's `t1_final_sample`, `t51`, `t52`, `t53`;
Query 2's `c2_outcomes_events`, `e_analysis_sample`, `e_ledger`, `f1_ladder`,
`f1_se_diagnostics`, `tmobile_timeline`; and the v4 chain's `CANONICAL_V4.csv`,
`v4_212_links.csv`, `e_analysis_sample`, `e_ledger`, `f1_ladder`, `tmobile_timeline`,
`g6_case_table`, `g6_restatement_dated`, `essay3_q3/tmobile_case.csv`, the 11
`essay3_q4/table*.csv` and `ESSAY3_APPENDIX_TABLES.md`.

Each was confirmed written during the 2026-10-01 verification run before being listed, so a
failure here is a real regression rather than a stale list. Negative-tested: with
`run_start` set to now, all 51 report STALE and the function returns False.

## 2. Presence only (3)

| file | why freshness is the wrong test |
|---|---|
| `outputs/essay3_q2/constants_essay3_q2.json` | assertion baseline; `scripts/202` asserts against it and writes it only if absent |
| `outputs/essay3_v4/constants_essay3_v4.json` | assertion baseline; `scripts/227` asserts against it and writes it only if absent |
| `outputs/essay3_q4/tmobile_502_text.md` | an input, not an output - no live step writes it; `scripts/245` reads it (184 and 185 are retired) |

The two baselines are the mechanism that makes the Essay 3 verdicts reproducible rather
than re-derived on every run; demanding freshness would demand the opposite of their
purpose. **`outputs/rebuild/constants_v3.json` is deliberately NOT in this category** -
`scripts/158` rewrites it on every run, confirmed in the verification run, so it is held to
the freshness test even though it is also Essay 1's assertion baseline.

## 3. Dropped (22)

Written only by retired steps. The files stay committed; nothing live reads them.

| step | dropped entries |
|---|---|
| `86c` | `h1_h4_form499_corrected_summary.csv`, `h1_h4_form499_corrected_regression_results.txt` *(never committed)* |
| `90b` | `h5_form499_corrected_heterogeneity.csv`, `h5_form499_corrected_regression_results.txt` *(never committed)* |
| `96` | `economic_significance/economic_impact_summary.csv`, `economic_significance/economic_significance_report.txt` |
| `98` | `tables/TABLE_GOVERNANCE_HETEROGENEITY_RESULTS.csv` |
| pre-rebuild | `TABLE_RANSOMWARE_`, `TABLE_MEDIA_COVERAGE_`, `TABLE_DIVERSITY_HETEROGENEITY_RESULTS.csv`, `tables/TABLE1_COMBINED.txt`, `H1_timing_fcc_interaction_results.csv` |
| SIC-era Essay 2/3 | `essay2/TABLE2_baseline_disclosure.txt`, `TABLE3_fcc_regulation.txt`, `TABLE4_prior_breaches.txt`, `TABLE5_breach_severity.txt`, `TABLE_B8_post_2007_interaction.txt`, `TABLE_B9_clustered_vs_hc3_comparison.txt`, `H1_TOST_Equivalence_Test.txt`, `DIAGNOSTICS_VIF_summary.txt`, `essay3/TABLE2_volatility_changes.txt`, `essay3/TABLE3_information_asymmetry.txt` |

This is the third pre-prune gate the prune exposed, after the `critical_keys` gate and the
two obsolete `REQUIRED_INPUTS`. All three failed the same way: they asserted on steps that
no longer run.

---

# 2026-10-02 — CRSP TOP-UP DUPLICATE ROWS: FOUND, FIXED, RE-RUN

**Status: FIXED** (Tim's ruling, 2026-10-02: a computational defect, not a sample or
measurement change). Recorded here, not in `KNOWN_LIMITATIONS.md`, because it is fixed, not
disclosed.

## The defect

Two top-up return files repeat (permno, date) rows that `Data/wrds/crsp_daily_returns.csv`
already carries. Every repeated row has the same `ret` and `vol` as the main-file row; there
are no conflicts.

| top-up file | written by | duplicated rows | permno | dates |
|---|---|---|---|---|
| `Data/wrds/crsp_daily_topup.csv` | scripts/159 | 92 | 60599 (CenturyLink) | 2020-09-18 .. 2021-01-29 |
| `Data/wrds/crsp_daily_topup_dish.csv` | scripts/179 | 313 | 81696 (DISH) | 2022-10-03 .. 2023-12-29 |

The main file already covered DISH from 2005-05-02 to 2023-12-29, so the DISH top-up added
no new dates. Consumers concatenated main + top-ups without de-duplicating and then took
event windows **by row position**. A "31-trading-day" window that touched those dates
spanned about 16 distinct days, each counted twice. Found by the G8 rewrite of
scripts/252 (defense supplement) and reproduced by hand before any change was made.

**The other top-up files were checked** and are clean:
- `compustat_annual_topup.csv`: no (tic, datadate) overlap with the main file.
- The v4 `crsp_dsf_topup_*.csv` files (3): no overlap with `crsp_dsf.csv` or with each other.
- `ticker_permno_topup.csv` is a name map, not a return panel.

## The three affected events (all treated)

| event | car_30d before | car_30d after |
|---|---|---|
| CenturyLink Communications, breach 2020-08-20 | -9.9072 | -9.0422 |
| DISH Network, LLC, breach 2023-02-22 | -44.2702 | -40.6017 |
| DISH Network, LLC, breach 2023-05-17 | **+27.9390** | **-2.3845** |

Their Essay 2 volatility measures moved too (`e2_vol_change`): CenturyLink -0.891 -> -0.289,
DISH 2023-05-15 -1.472 -> +1.260, DISH 2023-05-17 +1.206 -> +0.773.

## Which scripts loaded the files

**Concatenated without de-duplicating (fixed):**
- 155: Essay 1 CARs.
- 158: the Table 16 leakage panel; it read `crsp_daily_topup.csv` only.
- 163, 166, 169, 180, 181: Essay 2.
- 251, 252: defense supplement.

All of them now load through ONE shared helper, `scripts/254_crsp_daily.py`. The helper
concatenates main first, drops duplicate (permno, date) rows keeping the main-file row,
stops if any duplicated pair disagrees on a loaded value, and asserts (permno, date) is
unique. The raw data files are untouched.

**Already de-duplicated, keeping the main row (unchanged):**
- 199: Essay 3 Query 2, `drop_duplicates(['permno','date'])` after main + both top-ups.
- 224: Essay 3 v4, its own v4 files, which do not overlap.

**Read the main file only:**
- 158: the turnover panel (`vol`/`shrout`).
- 174, 175: the earnings side.

## Before -> after (verdict gate: PASSED - no status, governing-rung, BH or TOST call changed)

**Essay 1** (N = 340; 106 treated events; 12 treated parent CIKs; HC3):

| | before | after |
|---|---|---|
| H1 timing | +1.4143 [-0.6117, 3.4402] p .1712, MDE 2.8942, TOST .2538 | +1.1500 [-0.8200, 3.1200] p .2526, MDE 2.8143, TOST .1726 |
| H2 Form 499 | -0.4994 [-3.3642, 2.3653] p .7326, MDE 4.0926, TOST .1371 | -0.8051 [-3.5541, 1.9438] p .5659, MDE 3.9272, TOST .1783 |
| H3 prior | +0.0258 [-0.1015, 0.1530] p .6916, MDE 0.1818, TOST <.001 | +0.0332 [-0.0931, 0.1594] p .6063, MDE 0.1804, TOST <.001 |
| H4 health | -0.9405 [-6.0366, 4.1556] p .7176, MDE 7.2803, TOST .3280 | -1.0247 [-6.1370, 4.0875] p .6944, MDE 7.3034, TOST .3402 |

- **Status labels unchanged:** H1, H2, H4 NULL-INCONCLUSIVE; H3 BOUNDED NULL.
- **Turnover unchanged:** Form 499 +0.1064, p .0446. It reads the main file only.
- **Leakage (Table 16):**
  - breach-anchored [-10, -1] difference p .0506 -> .0506 (unchanged)
  - announcement-anchored [-10, -1] difference p .0401 -> .0301
  - announcement-anchored [-20, -11] difference p .0739 -> .0580
- **Descriptive CAR stats:**
  - car_30d mean -0.2052 -> -0.2810
  - car_30d median 0.1911 -> 0.1423
  - Table 3 filer median -0.2416 -> -0.4370
- **Other models:**
  - ROA +7.7592 p .1533 -> +7.3530 p .1750
  - op-margin amendment +7.8076 p .0773 -> +8.2816 p .0580
  - treated-only timing +0.5562 p .7835 -> -0.2202 p .9071
  - interaction -1.6411 p .4754 -> -2.3776 p .2769

**Essay 2** (N = 333; 104 treated events; G = 82; G1 = 12):

| | before | after |
|---|---|---|
| volatility change coefficient | +0.1863 | +0.2119 |
| HC3 p | .1673 | .1215 |
| CV1 p | .3530 | .2983 |
| **CV3 p** (governing) | **.4359** | **.3863** |
| WCR p | .3942 | .3325 |
| WCU p | .5415 | .5302 |
| Webb p | .3964 | .3325 |
| CV3 95% CI | [-0.2870, 0.6596] | [-0.2721, 0.6959] |
| MDE80 | 0.6745 daily (10.71 ann.) | 0.6898 daily (10.95 ann.) |

**Announcement-window elevation** (N = 331, G = 81, G1 = 12):

| | before | after |
|---|---|---|
| coefficient | +0.4475 | +0.4717 |
| CV1 p | .0063 | .0040 |
| CV3 p | .0260 | .0208 |
| WCR p | .0093 | .0060 |
| BH in the 4-test family | reject | **reject** (unchanged) |

- **Other Essay 2 values:**
  - Breach elevation -0.0935 -> -0.0857.
  - S1 +0.1358 [-0.2370, 0.5086] -> +0.1757 [-0.2137, 0.5650].
  - The placebo comparison in scripts/180 now reads the actual differential from t50; it had been typed in as 0.4475.

**Defense supplement:**
- **E2 delay** (raw days): +25.692 CV3 p .6065 / WCR .5719 -> +25.509 CV3 .6083 / WCR .5742. It moved because `e2_pre_sd` is a control.
- **E1 notification-anchored:** no HC3 or CV1 p below .05 before or after, and 0 of 16 TOST calls flip. H2 (0, +30) -1.0416 p .4436 -> -1.7521 p .1564.
- **E3 randomization inference:** byte-identical.
- **Deck exhibits:**
  - H2 at the median market cap: -$180.1M -> -$290.4M.
  - E2 volatility coefficient as a share of pre-window SD: 10.87% -> 12.39%.

**Essay 3: no verdict and no estimate moves.**
- No Essay 3 estimation script reads the changed CAR or volatility columns.
- `CANONICAL_V4.csv` carries them from `CANONICAL_V3` (scripts/214), so its 3 rows change and nothing downstream reads them.
- `constants_essay3_v4.json` and `constants_essay3_q2.json` assert unchanged.

## Rebaselined

- `outputs/rebuild/constants_v3.json` was re-written by scripts/158 from the fixed data. Its own baseline mechanism: the file was moved aside, 158 wrote it, and later runs assert against it. The key set is identical apart from the 7 H5 keys removed under G1.
- `outputs/defense_supplement/constants_defense_supplement.json` was first written by scripts/253 after the fix.
- Essay 3 baselines unchanged.

---

# 2026-10-02 — SYNTHETIC CONTROL (SCM): RETIRED

**Ruling (Tim, 2026-10-02):** retire the SCM scripts and outputs. The dissertation is descriptive
and post-2007 cross-sectional by ruling, and it makes no causal claims. SCM is a causal design that
belongs to none of the three essays. No essay or deck cites it. Retiring a file here unstages it
from use; it does not delete it. All of the files below stay committed for audit.

**History, for the record.** SCM was framed in June-July 2026 as Essay 1's primary causal
identification for H2 (n=41 FCC firms, -4.03%, p=0.003). Those figures are from the SIC era,
before the audit and before the rebuild, so they are stale. On 7/28 the claim that SCM was
"Affuso-locked" was found to be wrong. A rebuild under scpi with Form 499 membership was
left pending. The last SCM step in run_all.py (`scm_mahalanobis_distance.py`) was retired
on 2026-09-29 (Part H) because it read the pre-rebuild dataset.

## Not called by any live step (verified 2026-10-02)

- No live run_all.py step is an SCM script. The only SCM tuple is already commented out, in the
  category 'CAUSAL IDENTIFICATION: SYNTHETIC CONTROL METHOD' (retired 2026-09-29).
- No live script reads any file below. A grep of all live steps for scm / synth /
  data_prepared_for_scm finds only two prose sentences, and neither reads a file:
  - scripts/164:667 "DiD and synthetic control are ..."
  - scripts/165:261 "synthetic control unavailable (no treated pre-period)"
- **Changed in this commit:** run_all.py's end-of-run summary still printed an "Essay 1 - Synthetic
  Control Matching (PRIMARY CAUSAL ID for H2)" block with the stale n=41 / -4.03% / p=0.003 figures.
  It also printed an "SCM: rebuild under scpi ... or drop (pending Lambert)" line. Both now point
  here. No step was commented out, because no SCM step was live.

## Scripts (11) — last commit that touched each

| script | last commit | date |
|---|---|---|
| `scripts/firm_by_firm_scm_analysis.py` | `869e2e9` | 2026-07-22 |
| `scripts/firm_by_firm_scm_analysis_BROKEN_June22.py` | `587cfe5` | 2026-06-30 |
| `scripts/firm_by_firm_scm_simple_working.py` | `5abe766` | 2026-07-22 |
| `scripts/scm_breach_event_level.py` | `afa618a` | 2026-07-23 |
| `scripts/scm_breach_event_nearest_neighbor.py` | `afa618a` | 2026-07-23 |
| `scripts/scm_breach_event_numpy.py` | `afa618a` | 2026-07-23 |
| `scripts/scm_breach_event_numpy_fast.py` | `afa618a` | 2026-07-23 |
| `scripts/scm_data_preparation.py` | `587cfe5` | 2026-06-30 |
| `scripts/scm_data_preparation_BROKEN_June22.py` | `d3ef2fe` | 2026-06-30 |
| `scripts/scm_mahalanobis_distance.py` | `afa618a` | 2026-07-23 |
| `scripts/scpi_scm_implementation.py` | `afa618a` | 2026-07-23 |

## Outputs and data (32) — last commit that touched each

| file | last commit | date |
|---|---|---|
| `Data/processed/data_prepared_for_scm.csv` | `f62fe6f` | 2026-06-30 |
| `outputs/AUDIT_SCM_PVALUE_RESOLUTION.txt` | `91ff277` | 2026-09-11 |
| `outputs/ESSAY1_SCM_CAUSAL_ID_SUMMARY.txt` | `91ff277` | 2026-09-11 |
| `outputs/defense_prep/task5_scm_vs_ols_summary.txt` | `91ff277` | 2026-09-11 |
| `outputs/retired_originals_20260902/AUDIT_SCM_PVALUE_RESOLUTION.txt` | `6e0fbb9` | 2026-09-02 |
| `outputs/retired_originals_20260902/ESSAY1_SCM_CAUSAL_ID_SUMMARY.txt` | `6e0fbb9` | 2026-09-02 |
| `outputs/retired_originals_20260902/task5_scm_vs_ols_summary.txt` | `6e0fbb9` | 2026-09-02 |
| `outputs/scm_breach_event_nn_results.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_crsp_comprehensive/firm_effects_with_controls.csv` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_crsp_comprehensive/scm_crsp_firm_results.csv` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_crsp_with_sprint/consolidated_by_company.csv` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_crsp_with_sprint/scm_crsp_sprint_proxy_results.csv` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_firm_by_firm/TABLE_SCM_AGGREGATE_RESULTS.csv` | `5abe766` | 2026-07-22 |
| `outputs/scm_firm_by_firm/TABLE_SCM_GAPS_BY_YEAR.csv` | `5abe766` | 2026-07-22 |
| `outputs/scm_firm_by_firm/TABLE_SCM_TOP_20_FIRMS.csv` | `5abe766` | 2026-07-22 |
| `outputs/scm_firm_by_firm/scm_aggregate_effect.png` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_firm_by_firm/scm_aggregate_gaps_over_time.png` | `5abe766` | 2026-07-22 |
| `outputs/scm_firm_by_firm/scm_aggregate_statistics.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_firm_by_firm/scm_all_firm_gaps.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_firm_by_firm/scm_effect_distribution.png` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_firm_by_firm/scm_firm_effects_distribution.png` | `5abe766` | 2026-07-22 |
| `outputs/scm_firm_by_firm/scm_firm_level_effects.png` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_firm_by_firm/scm_firm_summary_results.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_firm_by_firm/scm_permutation_distribution.csv` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_firm_by_firm/scm_permutation_distribution.png` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_firm_by_firm/scm_permutation_test_distribution.png` | `5abe766` | 2026-07-22 |
| `outputs/scm_firm_by_firm/scm_statistical_inference.csv` | `7a0aa91` | 2026-06-22 |
| `outputs/scm_firm_level_nn_results.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_mahalanobis_firm_level.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_mahalanobis_results.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_mahalanobis_summary.csv` | `afa618a` | 2026-07-23 |
| `outputs/scm_summary_nn_results.csv` | `afa618a` | 2026-07-23 |

`outputs/retired_originals_20260902/` holds earlier copies of three of these files, retired on 2026-09-02.
Root-level SCM notes such as `SCM_*.md` are untracked working documents, not pipeline artefacts.

---

# 2026-10-03 — REPO CLEANUP: ARCHIVED, REMOVED, UNTRACKED

**Ruling (Tim, 2026-10-03).** `main` should hold only three kinds of file: what `run_all.py` needs, what the essays cite, and the audit trail. **Every file below is still intact at `defense-final` (902a8ea)**, and still in history. No script's logic changed, and `CANONICAL_V3.csv` and `CANONICAL_V4.csv` were not touched. Inventory and classification: `outputs/REPO_INVENTORY.csv`, `outputs/REPO_CLEANUP_REPORT.md`.

| action | files | detail |
|---|---|---|
| **archived** (`git mv` to `archive/<same path>`) | 708 | the 716 Stage 1 ARCHIVE files minus the 19 NVD feeds (697), plus `tests/` and `validation/` (11). 69 of them are LFS objects; their LFS rules were appended to `.gitattributes` under the new paths. Old to new: `archive/ARCHIVE_MAP.csv`. |
| **removed** (`git rm`) | 19 | `Data/JSON Files/nvdcve-2.0-2007..2025.json` (1,818 MB, LFS). These are **public NIST NVD CVE feeds, re-downloadable** from nvd.nist.gov, and no live step reads them (they fed the retired CVSS heterogeneity analyses). Preserved at `defense-final`. |
| **untracked** (`git rm --cached`) | 75 | `Data/Articles/*.pdf`, the literature PDFs. They stay on disk locally, and `Data/Articles/` is now in `.gitignore`. Preserved at `defense-final`. |
| kept in place (Stage 1 ASK) | 76 | the 35 run logs that kept docs cite; the 18 files that `scripts/164`'s `t24` scan reads (`t24` must stay byte-identical); the 18 files named in kept scripts; the 5 tooling configs |

**Gate change (allowlist entries only).** `scripts/210_verify_v3_frozen.py` gains `"archive/"` in `V4_DIRS` and the three Stage 1 report files in `V4_DOCS`. Nothing else in 210 changed. An archive move removes a baseline path, which the re-created manifest records as MISSING, and adds a path under `archive/`, which the new entry admits. The manifest was re-created last.

**Citing documents were not edited** (ruling). Paths cited in documents dated before 2026-10-03 refer to pre-archive locations and resolve through `archive/ARCHIVE_MAP.csv`. The README says so.

**Also in this cleanup.**
- **README revised:** `defense-final` and `repo-clean`, where the audit trail lives, `requirements.txt` as the environment, and the ARCHIVE_MAP note. Two stale claims removed.
- **`.gitignore` (appended):** `Data/Articles/`, `!outputs/**/*.md` and `!docs/**/*.md`.
- **Branches deleted:** 8 branches, all fully merged into `main`, removed locally and on origin. `main`, `rebuild-v4` and every tag are kept.

---

# 2026-10-03 — DASHBOARD REBUILT; t24 REGENERATED

**Ruling (Tim, 2026-10-03):** rebuild `Dashboard/` in place so it shows what is actually in the three essays. It is for local use (defense and committee) and has six pages.

**Old dashboard archived.** The 8 remaining files (`app.py` and pages 0, 1, 3, 5, 6, 8, 9) moved to `archive/Dashboard/` and were appended to `archive/ARCHIVE_MAP.csv`. The pages archived in the 2026-10-03 cleanup were already there. The old app could no longer start anyway, because its `utils.py` had been archived. Its content was the retired framing (natural experiment, SIC-era treatment, pre-rebuild numbers).

**New dashboard.**
- `Dashboard/data.py` holds the loaders.
- `Dashboard/app.py` is the overview and data chain.
- `pages/1`-`3` cover one essay each, `pages/4` is robustness and the defense supplement, and `pages/5` is the limitations and audit trail.
- It computes nothing and types no results: every number is read at run time from a committed output, and the file is named under each chart.
- It reads nothing under `Data/`, so no raw CRSP or Compustat rows. The one per-event return series shown is the committed T-Mobile worked example in `defense_supplement/deck_exhibits.csv`.
- Checks: all six pages run without exception in Streamlit's AppTest, and the server starts and passes its health check.

**t24 changed (a cited Essay 2 table; recorded here by ruling).** `scripts/164`'s A4 scan reads `Dashboard/**/*.py`.
- `t24_a4_deadline_scan.csv` goes from 31 rows to 15. The 16 rows removed all pointed at the old dashboard files; they were its claims that the rule forced public notice within seven days and that it was a natural experiment. No row was added, because the new pages were checked against the scan's patterns.
- `outputs/ESSAY2_QUERY4_PARTS_ACJ.md`, 164's own report, changes to match.
- No estimate, sample or other output moved.
- The freeze manifest was re-created after both changes.

---

# 2026-10-04 — ESSAY 1 CLUSTER LADDER ADDED (SUPPLEMENT)

**Ruling (Tim, 2026-10-04):** add the CV3 jackknife and restricted wild cluster bootstrap rungs for Essay 1 as a supplement. **Essay 1's primary specification and every Essay 1 output are unchanged.** Nothing was retired; this entry records an addition to the pipeline and a rebuilt baseline.

- **New script:** `scripts/255_defsup_e1_cluster_ladder.py` writes `outputs/defense_supplement/e1_cluster_ladder.csv`.
  - Same sample and specification as `scripts/158` (N = 340 events; 106 treated events; 83 parent-CIK clusters, 12 treated).
  - The ladder code is lifted from `scripts/165` by AST, as `scripts/249` does.
  - The script stops unless its HC3 and CV1 values reproduce appendix tables 4 and 8 exactly; they do.
- **Result: no bounded/inconclusive call changes under CV3.** H1, H2 and H4 stay NULL-INCONCLUSIVE and H3 stays BOUNDED NULL.

| | CV3 p (t, 82 df) | WCR p (B = 99,999) | TOST p on the CV3 SE |
|---|---|---|---|
| H1 timing | .2091 | .1813 | .1494 |
| H2 Form 499 | .5622 | .5380 | .1760 |
| H3 prior | .7062 | .5677 | < .001 |
| H4 health | .6965 | .6935 | .3412 |

- **Baseline rebuilt:** `constants_defense_supplement.json` gained 37 `E1_ladder_*` keys (`scripts/253`). The file was removed and re-written by 253; all 140 earlier keys are identical.
- **Pipeline and gate:**
  - `run_all.py` gains the step (67 live steps), and `verify_outputs()` gains one freshness file.
  - `scripts/210` allowlist: `SCRIPT_HI` 254 -> 255. `scripts/217`'s test bounds follow.
  - Manifest re-created last.
- **R replication:** `r_replication/replicate.R` reproduces the new block. 143 of 143 analytic values match to 4 decimals, and all 12 bootstrap p-values are within Monte Carlo error.

---

# 2026-10-05 — ESSAY 3 APPENDIX SUPPLEMENT ADDED (TABLES 12–15)

**Ruling (Tim, 2026-10-05):** Essay 3 Python pass of the essay-revision plan, done with new scripts so that every existing output stays byte-identical. Nothing was retired; this entry records an addition.

- **New script:** `scripts/256_essay3_appendix_supplement.py` writes `outputs/essay3_appendix/ESSAY3_APPENDIX_SUPPLEMENT.md` and four `supp_table12..15_*.csv` files. It estimates nothing; every value is read from a committed output. `scripts/245` and Appendix Tables 1–11 are untouched.
- **Table 12:** randomization inference, both reassignment pools, three windows and the placebo, with the treated-events-per-draw distribution (from `defense_supplement/e3_randomization_inference.csv`).
- **Table 13:** chief-executive departures, counts only (`f5_ceo.csv`; not estimable).
- **Table 14:** director-only departures, descriptive counts (`f6_director.csv`).
- **Table 15:** the four T-Mobile executive departures inside an outcome window, each with its filing date, accession number and Item 5.02 text quoted verbatim, plus the 2019-11-18 succession filing (0001193125-19-294093), marked placebo-window. No classifier context flags are reported; the "health" flag on the Ray and Ewens filings is a known false positive.
- **Note to Table 5:** the recall audit (`essay3_q2/d3_audit_recall_by_stratum.csv`, `scripts/201`) scored `scripts/195` v2 (commit 6f7be7a, blob ec32364), and that is the classifier the v4 chain uses. `scripts/256` checks this on every run and stops if it fails: the 195 blob matches the v4 constants, the 15 classifier functions in `scripts/220` are identical to 195's by AST, and 201 loads 195.
- **Pipeline and gate:** `run_all.py` gains the step (68 live steps) and `verify_outputs()` one freshness file. `scripts/210` allowlist: `SCRIPT_HI` 255 -> 256 (entry only), with `scripts/217`'s test bounds following. Logged in `docs/claude/POST_DEFENSE.md`. Manifest re-created last.

---

# 2026-10-06 to 2026-12-02 — POST-DEFENSE CHANGES (CATCH-UP) AND THE RUN_ALL INVENTORY CLOSED

This ledger had no entry after 2026-10-05. The changes since then are recorded here, with their commits; the commits carry the detail.

**Essay 2 v5 replaces the v3-chain Essay 2 estimates (committee changes, Dr. Zeng).**
- `21cfbbb` (2026-11-07), `16f9611`, `0348961` (2026-11-13): new primary outcome, the SD of market-adjusted abnormal returns (r - vwretd) over [+1,+20] minus [-60,-11] trading days, on the unchanged 333-event sample. Scripts 262-272; outputs in `outputs/essay2_v5/`; constants of record `outputs/essay2_v5/constants_essay2.json`.
- Before -> after, primary registrant coefficient: +0.2119 (CV3 p .386, raw-return DV) -> +0.1367 (CV3 p .481). No CV3 verdict changed. The announcement test is labelled exploratory (`91c1779`).
- The v3-chain tables in `outputs/tables/essay2_v2/` stay committed: `t1_final_sample.csv` is the v5 sample and `t26`/`t28` are the targets the v5 ladder is gated on. Their estimates are the earlier specification and are not cited as current.
- `601359a` .. `9475a07` (2026-11-18): `scripts/274` renders the essay's 19 inline tables, with every note number checked against its source.

**Unrestricted wild bootstrap centring fixed** (`bec3f2d`, 2026-11-22; follow-ups `7bcc88c`, `91c1779`, `4653bea`). `scripts/165:173` centred the unrestricted bootstrap t on beta0, not on the estimate. Only WCU p-values moved; no CV3 verdict changed. Every WCU value quoted before `bec3f2d` is superseded.

**Defense audit** (`ee4399f`, `3cce615`, `3627ddf`, 2026-11-13 to 11-19): `scripts/273`, `275`-`278` and the hand-assembled documents in `outputs/defense_audit/` (each value carries its source). Read-only on results.

**Chair's checks** (`b7c0b13`, 2026-12-02): pre-2023-12-18 M4 robustness (constants `pre20231218_*`; not added to the 45-test program count), the descriptive financial-data flag and [-1,+1] CAR in `v5_event_panel.csv`, and descriptive Table A1 (`scripts/274 --appendix-financial`). The flag reads the same single `information_affected` record per event as the health flag (see the 2026-09-25 row of `docs/claude/POST_DEFENSE.md`).

**run_all.py inventory closed (2026-12-02).**
- Newly staged: `scripts/274` (emitters before 270, sets 1-9 and Table A1 after it), `scripts/240` (`facts`, `check`), `scripts/275`-`278`. Each was run in place first and left every tracked output byte-identical.
- `NOT_STAGED` names every other committed script with the reason it is not run, and `verify_script_inventory()` stops the run at step 0 if a committed script is neither live, nor retired, nor named there: 121 committed = 84 live + 4 retired + 33 not staged.
- `scripts/260` stays unstaged: a re-run is byte-identical except its commit-stamp line, and staging it would rewrite a frozen Essay 1 file on every run.
- The docstring no longer restates results; the stale 7/28 figures it quoted were removed.
- `verify_outputs()` gains the new outputs. Manifest re-created last.

**t24 drift prevented.** Two comment lines added to `scripts/262` on 2026-11-19 matched the `scripts/164` A4 scan, so the next run would have grown `t24_a4_deadline_scan.csv` from 15 to 17 rows. They were reworded; the scan again reproduces the committed 15 rows.

**Dashboard.** The Essay 2 page and the Overview read the v5 outputs. The S1/S2 tab (`t37`) and the SE-specification tab (`t4`) are dropped: v5 has no counterpart, and the ladder covers the second. Defense-era Essay 2 values appear only as labelled superseded rows.

**Still on the earlier Essay 2 specification, by design:** `outputs/defense_supplement/deck_exhibits.csv` exhibit `E2_vol_scaling` (`scripts/252`) and `outputs/defense_supplement/e2_delay_ladder.csv` (`scripts/249`, old control; the v5 delay tests are `scripts/271`). Both are defense-era supplements, shown in the dashboard as superseded.

**Essay 3 inline Results tables committed (2026-12-02).** `scripts/279` (built 2026-11-30) renders the 12 Essay 3 tables for the Results section from committed outputs only. It writes `outputs/essay3_v4/inline/Essay3_Tables_All.docx` and the cell-by-cell check `outputs/essay3_check/inline_tables_check.md` (1,445 cells, 0 FAIL; a re-run is byte-identical). The two read-only draft audits sit in the same folder. No Essay 3 estimate or appendix file changed. The script is staged in `run_all.py` after 257. Guards: the 210 script bound moved 278 -> 279 and `outputs/essay3_check/` joined its allowlist; `scripts/217` rows were updated to match (65/65); 262 allows the new paths and re-pins 210/217.
