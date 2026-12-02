# Essay 3 Results audit: does every number in the Results come from the pipeline?

This is a read-and-report audit. No script was run, no output or config was edited, and nothing is committed.

- **Audited:** `main` at HEAD `4653bea`. `defense-final` is `902a8ea`.
- **Drift between the two for Essay 3 Results sources:**
  - `outputs/essay3_v4/`, `outputs/essay3_q3/`, `outputs/essay3_q4/`, `ESSAY3_APPENDIX_TABLES.md` (script 245), `descriptive_counts.csv` (script 246), `CANONICAL_V4.csv`, `v4_212_identity_review.csv` and the three Query reports: **identical** at both commits.
  - `scripts/227:148`: only the unrestricted-bootstrap branch changed (`beta0` → `b_t` centring, from bec3f2d). Essay 3 uses the restricted branch, and every 227 output is unchanged.
  - **Added after `defense-final`:**
    - `scripts/256` and `scripts/257`;
    - `ESSAY3_APPENDIX_SUPPLEMENT.md` and the appendix of record `ESSAY3_APPENDIX.md`, from cf1feeb and 38af08b;
    - `supp_table12`–`15`;
    - `scripts/258` and `outputs/defense_supplement/e3_placebo_2018_flag.csv`, from 38af08b.

    **The appendix of record therefore exists only at HEAD.** At `defense-final`, the 11-table 245 appendix was the only one.
- **Evidence rules:**
  - Source values are printed verbatim as `file:line`. For CSVs, the line is the physical line, and line 1 is the header.
  - **ARITH** marks arithmetic on emitted values, with the arithmetic shown.
  - Nothing was recomputed from data.
  - Rows of committed data files were printed by filter and not computed on: `e_analysis_sample.csv` and `CANONICAL_V4.csv` for R3 DISH and the R4 mixed-cluster events.
- **Rounding rule:**
  - **MATCH** means the essay value equals the emitted value at the precision emitted. For example, 0.004 is 0.40 pp.
  - **ROUNDING OK** means the source carries more digits, and the unrounded value is given.

Short paths used below:

| Short | Path |
|---|---|
| `K` | `outputs/essay3_v4/constants_essay3_v4.json` |
| `LAD` | `outputs/essay3_v4/f1_ladder.csv` |
| `VS` | `outputs/essay3_v4/f1_cv3_variance_shares.csv` |
| `LEDG` | `outputs/essay3_v4/e_ledger.csv` |
| `T01`–`T11` | `outputs/essay3_q4/table01.csv` … `table11.csv` (script 244; the data behind 245 Tables 1–11) |
| `BCC` | `outputs/essay3_q4/b_control_coefficients.csv` |
| `DC` | `outputs/essay3_appendix/descriptive_counts.csv` (script 246) |
| `TXT` | `outputs/essay3_q4/tmobile_502_text.md` |
| `Q3R`, `Q4R` | `outputs/ESSAY3_QUERY3_REPORT.md`, `outputs/ESSAY3_QUERY4_REPORT.md` |

---

## 1. Verdict table

### R1: Verdict paragraph (P79)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R1.1 | coef 30d 0.40 pp | 0.004 (unrounded 0.003951) | `LAD:2`; `BCC:3` | MATCH |
| R1.2 | coef 90d −4.10 pp | −0.041 (unrounded −0.040982) | `LAD:3`; `BCC:12` | MATCH |
| R1.3 | coef 180d 2.33 pp | 0.0233 (unrounded 0.023253) | `LAD:4`; `BCC:21` | MATCH |
| R1.4 | "None of the seven controls predicts departure at conventional levels" | CV3 p by control, at 30 / 90 / 180 days:<br>prior_breaches_1yr .692 / .6598 / .5374<br>**health_breach .0516** / .7421 / .7064<br>firm_size_log .742 / .9954 / .3418<br>leverage .7111 / .6023 / .9218<br>roa .7179 / .5726 / .932<br>baseline_exec_rate_py_rd .8873 / .3946 / .8844<br>prior12m_mktadj_ret_rd .9841 / .2426 / .3449 | `BCC:4-10, 13-19, 22-28` (also `T07:10-16, 19-25, 28-34`) | **MISMATCH (wording)**: true at 5%, false at 10%. Health at 30 days has p = .0516, t = −1.9666, CI [−0.076426, 0.000264]. R14 says "at the 5% level"; this sentence says "conventional levels". |
| R1.5 | MDE 9.44 / 22.34 / 28.15 | 0.0944 / 0.2234 / 0.2815 | `LAD:2-4` col `mde80_cv3`; `K:14,36,58` | MATCH |
| R1.6 | control rates 4.39 / 14.53 / 24.66 % | 0.0439 / 0.1453 / 0.2466 | `LAD:2-4` col `control_mean` | MATCH |
| R1.7 | "None approaches significance under either governing inference procedure" | CV3 p .9061 / .6053 / .8159; bootstrap p .8889 / .5136 / .7901 | `LAD:2-4` cols `p_cv3`, `p_wcr` | MATCH |

### R2: Attrition (P80, P81; Table 1)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R2.1 | 1,054 records | 1054 | `LEDG:2` | MATCH |
| R2.2 | 758 resolved records | 758 | `LEDG:3` | MATCH |
| R2.3 | 524 firm-day events | 524 | `LEDG:4` | MATCH |
| R2.4 | 491 after rolling-campaign rule | 491 ("Gate 2 adjacency collapse") | `LEDG:5` | MATCH |
| R2.5 | 489 after re-parenting | 489 ("equity re-parenting re-collapse (-2)") | `LEDG:6` | MATCH |
| R2.6 | records per event, mean 1.55 | 1.55 (ARITH check: 758 ÷ 489 = 1.5501) | `DC:2` | MATCH |
| R2.7 | max 31 | 31 | `DC:3` | MATCH |
| R2.8 | Cencora, February 2024 | "Cencora, Inc."; February 2024 (breach date 2024-02-21) | `DC:4-6` | MATCH |
| R2.9 | linking + data remove 84 of 489 | ARITH 489 − 405 = 84 (`LEDG:6`, `LEDG:11`) | `LEDG:6,11` | MATCH |
| R2.10 | PIT linking removes 75 | 489 → 414 (ARITH 75) | `LEDG:6-7` | MATCH |
| R2.11 | 66 no acceptable link | "66 no acceptable CUSIP->permno (treated 1 / control 65)" | `T01:7` col `identity_gate_split`; `Q3R:233` | MATCH |
| R2.12 | 9 rejected by identity gate | "9 identity-gate rejections (treated 6 / control 3)" | `T01:7`; `outputs/rebuild_v4/v4_212_identity_review.csv:2-10` (9 rows) | MATCH |
| R2.13 | 6 T-Mobile events from 2009 to 2012 | 6 rows with CIK 1283699 and breach dates 2009-09-03, 2009-10-05, 2009-10-08, 2011-10-21, 2012-05-08, 2012-08-28, all permno 91937 (METROPCS) | `v4_212_identity_review.csv:3-8`; `Q3R:239` | MATCH |
| R2.14 | 550-day covariate rule removes 2 treated | "loses 2 of 414 … (2 treated, 0 control); T-Mobile 2013-11-01; T-Mobile USA, Inc. 2013-11-26" | `LEDG:8` | MATCH |
| R2.15 | 150-return rule removes 7 control | 412 → 405; treated 109 → 109; control 303 → 296 | `LEDG:10-11` | MATCH |
| R2.16 | censoring removes 0 | 412 → 412, "removes 0" | `LEDG:9` | MATCH |
| R2.17 | 8-K requirement removes 0 | 412 → 412 | `LEDG:10` | MATCH |
| R2.18 | final 405 events | 405 | `LEDG:11`; `K:89` | MATCH |
| R2.19 | 109 treated | 109.0 | `LEDG:11`; `K:90` | MATCH |
| R2.20 | 13 parent CIKs | 13.0 (`treated_parent_ciks`; `treated_corporate_families` is 12.0) | `LEDG:11`; `K:93` | MATCH |
| R2.21 | 296 control | 296.0 | `LEDG:11`; `K:91` | MATCH |
| R2.22 | 119 clusters | 119 | `K:92`; `LAD:2` col `G` | MATCH |
| R2.23 | 7 pre-rule events, all control, 0 treated | pre_rule_treated 0.0, pre_rule_control 7.0 | `LEDG:11` | MATCH |
| R2.24 | before December 8, 2007 | `RULE = pd.Timestamp('2007-12-08')` | `scripts/224:63` (code constant; no output carries the date) | MATCH |
| R2.25 | ARITH chain 489 − 75 − 2 − 7 − 0 − 0 = 405 | 489 − 75 = 414; 414 − 2 = 412; 412 − 0 − 0 = 412; 412 − 7 = 405 | `LEDG:6-11` | MATCH |
| R2.26 | "identity gate is the largest single source of treated-event loss" | Treated count at each step: 118 (`LEDG:6`) → 111 (`:7`) → 109 (`:8`) → 109 (`:9`) → 109 (`:10`) → 109 (`:11`).<br>Losses by step:<br>– CRSP step −7, of which identity gate −6 and no link −1 (`T01:7`)<br>– covariate rule −2<br>– censoring 0<br>– 8-K rule 0<br>– 150-return rule 0<br>Before 489 the ledger has no treated counts (rows 2–5 blank). | as listed | MATCH |

### R3: Treatment (P82; Table 2)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R3.1 | Clause 1: 70 events | Column `treated_events_clause1`: 26, 15, 11, 10, 1, 0, 0, 0, 3, 0, 2, 2, 0. ARITH sum = 70. | `T02:2-14` | MATCH |
| R3.2 | Clause 1 at 8 parent CIKs | Nonzero for T-Mobile, AT&T, Sprint, Verizon, Comcast, GoDaddy, Twilio and Cable One (ARITH: 8) | `T02:2-14` | MATCH |
| R3.3 | Clause 2: 39 events | Column `treated_events_clause2`: 0, 9, 1, 0, 8, 8, 5, 4, 0, 2, 0, 0, 2. ARITH sum = 39. | `T02:2-14` | MATCH |
| R3.4 | Clause 2 at 8 parent CIKs | Nonzero for AT&T, Sprint, Comcast, Charter, CenturyLink, Frontier, DISH and Altice (ARITH: 8) | `T02:2-14` | MATCH |
| R3.5 | AT&T, Sprint, Comcast under both | Both clause columns > 0 for exactly these three | `T02:3,4,6` | MATCH |
| R3.6 | ARITH 70 + 39 = 109; 8 + 8 − 3 = 13 | 109 and 13 (13 data rows in T02) | `T02:2-14`; `K:90,93` | MATCH |
| R3.7 | T-Mobile 26 of 109 (23.9%) | 26; ARITH 26 ÷ 109 = 23.85% | `T02:2` | ROUNDING OK (23.85%) |
| R3.8 | T-Mobile + Sprint 38 (34.9%) | 26 + 12 = 38; ARITH 38 ÷ 109 = 34.86% | `T02:2,4` | ROUNDING OK (34.86%) |
| R3.9 | AT&T 24 | 24 | `T02:3` | MATCH |
| R3.10 | Verizon 10 | 10 | `T02:5` | MATCH |
| R3.11 | Twilio + GoDaddy 5 | 2 + 3 = 5 | `T02:10,12` | MATCH |
| R3.12 | DISH: no event before 2020-07-01 | Only two DISH events exist in all 489: 2023-02-22 and 2023-05-17, CIK 1001082 | `Data/processed/rebuild_v4/CANONICAL_V4.csv:272-273`; `e_analysis_sample.csv:254-255` | MATCH |
| R3.13 | both DISH events treated | `fcc_form499` = 1 on both; T02 DISH treated 2, control_events_same_cik 0 | as above; `T02:11` | MATCH |

### R4: Clusters (P83; Table 2 Panel B)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R4.1 | 13 of 119 clusters contain treated events | G1 13, G 119 | `LAD:2`; `K:3` | MATCH |
| R4.2 | 3 mixed clusters: AT&T, Comcast, Verizon | `control_events_same_cik` is 2 (AT&T), 1 (Verizon) and 3 (Comcast), and 0 elsewhere | `T02:3,5,6` | MATCH |
| R4.3 | controls from Verizon Media, NBC Sports Group, two AT&T artifact entities | The 6 control events in mixed clusters:<br>– 732712 Verizon Media, 2019-03-12 / 2019-10-07 (row 89)<br>– 732717 "ATT-Breach Notification", 2014-08-05 / 2014-10-02 (row 104)<br>– 732717 "ATT-Breach Notification", 2014-10-16 / 2014-12-19 (row 107)<br>– 1166691 NBC Sports Group, 2012-08-24 / 2013-10-14 (row 313)<br>– 1166691 NBC Sports Group, 2013-08-24 / 2013-10-14 (row 314)<br>– 1166691 NBC Sports Group, 2013-10-15 / 2013-10-15 (row 315) | `outputs/essay3_v4/e_analysis_sample.csv:89,104,107,313,314,315` | MATCH. Wording note: the two AT&T controls are two **events** under **one** org string ("ATT-Breach Notification"), not two entities. NBC Sports Group contributes **3** events, which the sentence does not count. |
| R4.4 | 61 single-event clusters | 61 | `DC:7` | MATCH |
| R4.5 | Intuit 78 events | 78 (CIK 896878) | `DC:8-9,11`; `VS:60` `n_events` 78 | MATCH |
| R4.6 | Intuit 19.3% | 19.3 (ARITH 78 ÷ 405 = 19.26%) | `DC:10` | MATCH |
| R4.7 | G* = 24.5 | 24.5 | `LAD:2-4` col `G_star`; `K:21` | MATCH |

### R5: Breach types (P84; Table 3)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R5.1 | external hacking 58.7% treated | HACK 64 of 109, share 0.5872 | `T03:2` | ROUNDING OK (58.72%) |
| R5.2 | external hacking 76.0% control | HACK 225 of 296, share 0.7601 | `T03:2` | ROUNDING OK (76.01%) |
| R5.3 | insider 20.2% treated | INSD 22, 0.2018 | `T03:3` | ROUNDING OK (20.18%) |
| R5.4 | insider 8.4% control | INSD 25, 0.0845. ARITH 25 ÷ 296 = 8.446%. | `T03:3` | ROUNDING OK (8.446%). Rounding the emitted 0.0845 again, half-up, would give 8.5, so cite the count. |
| R5.5 | physical 11.0% treated | PHYS 12, 0.1101 | `T03:4` | ROUNDING OK (11.01%) |
| R5.6 | physical 1.4% control | PHYS 4, 0.0135 (ARITH 4 ÷ 296 = 1.351%) | `T03:4` | ROUNDING OK (1.351%) |
| R5.7 | shares sum to 100% | Treated counts 64 + 22 + 12 + 5 + 3 + 2 + 1 + 0 = 109. Shares .5872 + .2018 + .1101 + .0459 + .0275 + .0183 + .0092 + 0 = 1.0000.<br>Control counts 225 + 25 + 4 + 21 + 2 + 16 + 1 + 2 = 296. Shares .7601 + .0845 + .0135 + .0709 + .0068 + .0541 + .0034 + .0068 = 1.0001 (4-dp rounding). | `T03:2-9` | MATCH. Note: "external hacking" is the HACK-only row. The combined HACK+INSD, HACK+PORT and DISC+HACK rows (treated 4, control 5) are separate categories. |

### R6: Covariates (P85; Table 4)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R6.1 | log assets 11.58 treated | 11.576185 | `T04:8` | ROUNDING OK |
| R6.2 | log assets 9.69 control | 9.694533 | `T04:9` | ROUNDING OK |
| R6.3 | std diff 1.45 | 1.445717 | `T04:8` | ROUNDING OK |
| R6.4 | ARITH exp(11.58 − 9.69) ≈ 6.6 | exp(1.881652) = 6.56 (exp(1.89) = 6.62 on rounded means); `Q4R:268` states "about **6.6 times larger**" | `T04:8-9`; `Q4R:268` | MATCH |
| R6.5 | 97.0% control in treated range | 97.0 | `DC:19`; `Q4R:276` | MATCH |
| R6.6 | 287 of 296 | 287 / 296 | `DC:17-18` | MATCH |
| R6.7 | 85.3% treated in control range | 85.3 | `DC:22`; `Q4R:275` | MATCH |
| R6.8 | 93 of 109 | 93 / 109 | `DC:20-21` | MATCH |
| R6.9 | std diff leverage 0.49 | 0.485386 | `T04:10` | ROUNDING OK |
| R6.10 | std diff ROA −0.56 | −0.55956 | `T04:12` | ROUNDING OK |
| R6.11 | prior-year breaches 1.66 treated | 1.66055 | `T04:4` | ROUNDING OK |
| R6.12 | prior-year breaches 4.16 control | 4.155405 | `T04:5` | ROUNDING OK |
| R6.13 | health 2 of 109 treated | mean 0.018349; ARITH 0.018349 × 109 = 2.00 | `T04:6` | MATCH (ARITH) |
| R6.14 | "Every covariate except the baseline departure rate exceeds 0.1" | Absolute std diff:<br>– prior_breaches 0.460269<br>– health 0.291011<br>– firm_size_log 1.445717<br>– leverage 0.485386<br>– roa 0.55956<br>– **baseline 0.090012**<br>– prior return 0.164154 | `T04:4,6,8,10,12,14,16` | MATCH |

### R7: Anchors (P86; Table 4)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R7.1 | coincide 38.5% treated | 42 of 109, 0.3853 | `T04:2` | ROUNDING OK (38.53%) |
| R7.2 | coincide 29.1% control | 86 of 296, 0.2905; ARITH 86 ÷ 296 = 29.054% | `T04:3` | ROUNDING OK (29.054%) |
| R7.3 | median lag 22 treated | 22.0 | `T04:2` | MATCH |
| R7.4 | median lag 27 control | 27.0 | `T04:3` | MATCH |
| R7.5 | 180-day breach window closes before notification, 11.9% treated | 13 of 109, 0.1193 | `T04:2` | ROUNDING OK (11.93%) |
| R7.6 | same, 14.5% control | 43 of 296, 0.1453 | `T04:3` | ROUNDING OK (14.53%) |

### R8: Validation (P87, P88, P89; Table 5)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R8.1 | 77 scored filings | n 77, excluded_unclear 3.0 | `T05:27` | MATCH |
| R8.2 | exec kappa .787 | 0.7874 | `T05:27` | ROUNDING OK |
| R8.3 | precision .966 [.822, .999] | 0.9655, "[0.822, 0.999]" | `T05:27` | ROUNDING OK |
| R8.4 | recall .800 [.631, .916] | 0.8, "[0.631, 0.916]" | `T05:27` | MATCH |
| R8.5 | treated recall .842 [.604, .966] on 19 | 0.8421, "[0.604, 0.966]", ref_Y 19.0 | `T05:54` | ROUNDING OK |
| R8.6 | control recall .750 [.476, .927] on 16 | 0.75, "[0.476, 0.927]", ref_Y 16.0 | `T05:55` | MATCH |
| R8.7 | precision treated 1.000 | 1.0 | `T05:54` | MATCH |
| R8.8 | precision control .923 | 0.9231 | `T05:55` | ROUNDING OK |
| R8.9 | CEO kappa .530 | 0.5298 | `T05:32` | ROUNDING OK |
| R8.10 | CEO precision .571, recall .571 | 0.5714, 0.5714 | `T05:32` | ROUNDING OK |
| R8.11 | final round 30 filings | n 30 | `T05:40` | MATCH |
| R8.12 | final kappa .870 | 0.8696 | `T05:40` | ROUNDING OK |
| R8.13 | final precision 1.000 [.398, 1.000] | 1.0, "[0.3976, 1.0]" | `T05:40` | ROUNDING OK |
| R8.14 | final recall .800 [.284, .995] | 0.8, "[0.2836, 0.9949]" | `T05:40` | ROUNDING OK |
| R8.15 | final round: no reference CEO departure | CEO rows: ref_positives 0.0; recall_ci95 "n/a (no ref positives)" | `T05:42-43` | MATCH |
| R8.16 | second round recall .600 [.147, .947] | 0.6, "[0.1466, 0.9473]" | `T05:20` | ROUNDING OK |
| R8.17 | director-only kappa .746 – 1.000 across rounds | Round 1:<br>– A all-80 .8582; A excl. T-Mobile .8192<br>– B all-80 .8042; B excl. T-Mobile .8192<br>Round 2: 1.0<br>Audit: .7462 (primary and sensitivity)<br>Final: 1.0 (primary and secondary)<br>Minimum .7462, maximum 1.0. | `T05:4,8,12,16,24,35,36,44,51` | ROUNDING OK |

### R9: Item 5.02 incidence vs departure (P90; Table 6)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R9.1 | ≥1 Item 5.02 at 180d, 75.2% treated | 82 of 109, 0.7523 | `T06:8` | ROUNDING OK (75.23%) |
| R9.2 | 66.6% control | 197 of 296, 0.6655; ARITH 197 ÷ 296 = 66.554% | `T06:9` | ROUNDING OK (66.554%) |
| R9.3 | exec departure 30.3% treated | 33 of 109, 0.3028 | `T06:8` | ROUNDING OK |
| R9.4 | 24.7% control | 73 of 296, 0.2466; ARITH 24.662% | `T06:9` | ROUNDING OK |
| R9.5 | filing, no departure: 49 of 82 treated | `filing_no_exec` 49, `any_502` 82; ARITH 82 − 33 = 49; 49 ÷ 82 = 0.5976 | `T06:8` | MATCH |
| R9.6 | 124 of 197 control | 124, 197; ARITH 197 − 73 = 124; 124 ÷ 197 = 0.6294 | `T06:9` | MATCH |
| R9.7 | 173 of 279 combined (62.0%) | POOLED 173, 279, 0.6201. ARITH 49 + 124 = 173, 82 + 197 = 279, 173 ÷ 279 = 62.007%. | `T06:10` | ROUNDING OK (62.007%) |

### R10: Raw departure rates (P91; Table 6)

| ID | Essay value | Source value (numerator / n, rate) | file:line | Verdict |
|---|---|---|---|---|
| R10.1 | treated 3.7% | 4 / 109, 0.0367 | `T06:2` | ROUNDING OK |
| R10.2 | treated 10.1% | 11 / 109, 0.1009 | `T06:5` | ROUNDING OK |
| R10.3 | treated 30.3% | 33 / 109, 0.3028 | `T06:8` | ROUNDING OK |
| R10.4 | control 4.4% | 13 / 296, 0.0439 | `T06:3` | ROUNDING OK |
| R10.5 | control 14.5% | 43 / 296, 0.1453 | `T06:6` | ROUNDING OK |
| R10.6 | control 24.7% | 73 / 296, 0.2466 | `T06:9` | ROUNDING OK |
| R10.7 | expected numerators 4, 11, 33; 13, 43, 73 | as above. Also `outputs/essay3_v4/f1_se_diagnostics.csv:2-4` cols `treated_events` / `control_events`: 4/13, 11/43, 33/73 | `T06`; `f1_se_diagnostics.csv:2-4` | MATCH |

### R11: CEO-only and director-only counts (P92; Table 6)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R11.1 | CEO treated 0, 3, 8 | 0, 3, 8 | `outputs/essay3_v4/f5_ceo.csv:2-4`; `T06:2,5,8` | MATCH |
| R11.2 | CEO control 1, 8, 24 | 1, 8, 24 | `f5_ceo.csv:2-4`; `T06:3,6,9` | MATCH |
| R11.3 | director-only treated 8, 18, 21 | 8, 18, 21 | `outputs/essay3_v4/f6_director.csv:2-4`; `T06:2,5,8` | MATCH |
| R11.4 | director-only control 4, 20, 56 | 4, 20, 56 | `f6_director.csv:2-4`; `T06:3,6,9` | MATCH |

### R12: Primary estimates (P93; Table 7)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R12.1 | 30d 0.40 pp | 0.004 | `LAD:2` | MATCH |
| R12.2 | 30d CV3 p .906 | 0.9061 | `LAD:2` | ROUNDING OK |
| R12.3 | 30d bootstrap p .889 | 0.8889 | `LAD:2` | ROUNDING OK |
| R12.4 | 90d −4.10 pp | −0.041 | `LAD:3` | MATCH |
| R12.5 | 90d CV3 p .605 | 0.6053 | `LAD:3` | ROUNDING OK |
| R12.6 | 90d bootstrap p .514 | 0.5136 | `LAD:3` | ROUNDING OK |
| R12.7 | 180d 2.33 pp | 0.0233 | `LAD:4` | MATCH |
| R12.8 | 180d CV3 p .816 | 0.8159 | `LAD:4` | ROUNDING OK |
| R12.9 | 180d bootstrap p .790 | 0.7901 | `LAD:4` | ROUNDING OK |
| R12.10 | "CV3 and the bootstrap agree in sign and verdict at every window" | Bootstrap CIs:<br>– 30d [−0.0553, 0.0578]<br>– 90d [−0.1596, 0.0805]<br>– 180d [−0.1576, 0.2011]<br>All straddle 0, as do the CV3 CIs. Every p > .05 under both. The bootstrap has no separate point estimate (it tests the OLS β). | `LAD:2-4` | MATCH |
| R12.11 | "CV1 reaches the same verdicts" | CV1 p .873 / .4128 / .7668; HC3 p .8764 / .3445 / .7034 | `LAD:2-4` cols `p_cv1`, `p_hc3` | MATCH |

### R13: Precision (P94; Table 7)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R13.1 | 180d CV3 CI −17.40 to 22.06 | −0.174, 0.2206 | `LAD:4` | MATCH |
| R13.2 | 180d bootstrap CI −15.76 to 20.11 | −0.1576, 0.2011 | `LAD:4` | MATCH |
| R13.3 | CV3 upper bounds 7.02 / 11.56 / 22.06 | 0.0702 / 0.1156 / 0.2206 | `LAD:2-4` | MATCH |
| R13.4 | all three intervals | CV3:<br>– 30d [−0.0623, 0.0702]<br>– 90d [−0.1976, 0.1156]<br>– 180d [−0.174, 0.2206]<br>Bootstrap:<br>– 30d [−0.0553, 0.0578]<br>– 90d [−0.1596, 0.0805]<br>– 180d [−0.1576, 0.2011] | `LAD:2-4` | (printed) |
| R13.5 | MDE ÷ control rate 2.15 | 2.1503 (emitted); ARITH 0.0944 ÷ 0.0439 = 2.150 | `T07:2` col `mde_over_control` | ROUNDING OK |
| R13.6 | 1.54 | 1.5375; ARITH 0.2234 ÷ 0.1453 = 1.5375 | `T07:3` | ROUNDING OK |
| R13.7 | 1.14 | 1.1415; ARITH 0.2815 ÷ 0.2466 = 1.1415 | `T07:4` | ROUNDING OK |

### R14: Logit check (P95; Table 7)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R14.1 | AME 90d −4.20 pp (SE 4.68) | −0.042, 0.0468 | `outputs/essay3_v4/f1_logit_ame.csv:3`; `T07:6` | MATCH |
| R14.2 | AME 180d 1.97 pp (SE 7.75) | 0.0197, 0.0775 | `f1_logit_ame.csv:4`; `T07:7` | MATCH |
| R14.3 | 30d logit did not converge | `converged` False, iterations 35, "ConvergenceWarning: Maximum Likelihood optimization failed to converge" | `outputs/essay3_q4/c_logit_diagnostics.csv:2`; `T07:5` | MATCH |
| R14.4 | 17 events with a departure among 405 | POOLED 30d exec_departure 17, n 405. ARITH 4 + 13 = 17. | `T06:4` | MATCH |
| R14.5 | "No control predicts at the 5% level under CV3 at any window" | Minimum control CV3 p = .0516 (health, 30d), so nothing is below .05. All 21 values are in R1.4. | `BCC:5` | MATCH |

### R15: Placebo (P96; Table 8)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R15.1 | raw 22.9% treated | 25 of 109, 0.2294 | `T08:3`; `outputs/essay3_v4/f4_placebo.csv:2` col `treated_mean` | ROUNDING OK (22.94%) |
| R15.2 | raw 23.6% control | 70 of 296, 0.2365 | `T08:4`; `f4_placebo.csv:2` | ROUNDING OK (23.65%) |
| R15.3 | conditional −8.62 pp | −0.0862 | `f4_placebo.csv:2`; `K:71` | MATCH |
| R15.4 | CV3 p .312 | 0.3116 | `f4_placebo.csv:2`; `K:77` | ROUNDING OK |
| R15.5 | bootstrap p .231 | 0.2308 | `f4_placebo.csv:2`; `K:83` | ROUNDING OK |
| R15.6 | CV3 CI −25.43 to 8.18 | −0.2543, 0.0818 | `f4_placebo.csv:2`; `K:78-79` | MATCH |

All six placebo numbers come from the **in-plan** file `outputs/essay3_v4/f4_placebo.csv` (script 227) and its counts in `T08`. See §3.

### R16: Sensitivities (P97; Table 9)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R16.1 | 27 sensitivities | 27 data rows | `outputs/essay3_v4/f3_sensitivities.csv:2-28`; `outputs/essay3_v4/i_tests.csv:6-32` | MATCH |
| R16.2 | none significant, adjusted or unadjusted | Minimum CV3 p .1132; minimum bootstrap p .0706; minimum BH p .9864 | `f3_sensitivities.csv:28`; `i_tests.csv:32` | MATCH under CV3 / bootstrap / BH. Note: two bounding rows have **CV1 p < .05**: 90d high/low corner .0467 (`:19`) and 180d high/low corner .0454 (`:28`). Three HC3 p are < .05 (`:19,27,28`), but HC3 is labelled DISQUALIFIED. |
| R16.3 | smallest unadjusted CV3 p .113, recall-corrected corner, 180d | 0.1132, "recall-corrected, treated recall at CI high / control at CI low (r_T=0.966, r_C=0.476)", row_type "BOUNDING EXERCISE" | `f3_sensitivities.csv:28` | ROUNDING OK |
| R16.4 | smallest BH-adjusted p .986 | 0.9864 for all 27 | `i_tests.csv:6-32` col `p_bh` | ROUNDING OK |
| R16.5 | 31 tests in plan | `"n_tests": 31`; i_tests rows 2–32: 3 primary + 1 placebo + 27 sensitivities | `K:94`; `i_tests.csv:2-32` | MATCH |
| R16.6 | no adjusted p below .31 | Minimum p_bh = 0.3116 (placebo, `:5`); primary 0.9061 (`:2-4`) | `i_tests.csv:2-5` | MATCH |
| R16.7 | CEO family empty | `estimated` False at 30/90/180, "fewer than 10 CEO departures in at least one group; counts only"; i_tests has no CEO family | `f5_ceo.csv:2-4`; `i_tests.csv` | MATCH |

R16 rows (all from `outputs/essay3_v4/f3_sensitivities.csv`; p_bh from `i_tests.csv` at the line shown). β is in pp.

| f3 line | Window | Specification | β | CV3 p | BH p (i_tests line) |
|---|---|---|---|---|---|
| 2 | 30 | year FE (reported year) | 0.78 | .796 | .9864 (6) |
| 3 | 30 | two-digit SIC FE | 3.95 | .2485 | .9864 (7) |
| 4 | 30 | breach_date anchor | −2.08 | .5997 | .9864 (8) |
| 5 | 30 | excluding pre-announced | 1.71 | .572 | .9864 (9) |
| 6 | 30 | excluding F2 baseline control | 0.38 | .9054 | .9864 (10) |
| 7 | 30 | restatement-dated outcome | 3.42 | .562 | .9864 (11) |
| 8 | 30 | recall-corrected, point (0.842/0.750) | 0.07 | .9864 | .9864 (12) |
| 9 | 30 | recall-corrected, T low / C high (0.604/0.927) | 2.22 | .6126 | .9864 (13) |
| 10 | 30 | recall-corrected, T high / C low (0.966/0.476) | −2.48 | .685 | .9864 (14) |
| 11 | 90 | year FE | −1.65 | .815 | .9864 (15) |
| 12 | 90 | two-digit SIC FE | 4.17 | .5974 | .9864 (16) |
| 13 | 90 | breach_date anchor | −7.17 | .2934 | .9864 (17) |
| 14 | 90 | excluding pre-announced | −0.46 | .945 | .9864 (18) |
| 15 | 90 | excluding F2 baseline control | −3.70 | .6446 | .9864 (19) |
| 16 | 90 | restatement-dated outcome | −1.07 | .9119 | .9864 (20) |
| 17 | 90 | recall-corrected, point | −6.82 | .5107 | .9864 (21) |
| 18 | 90 | recall-corrected, T low / C high | 0.96 | .9208 | .9864 (22) |
| 19 | 90 | recall-corrected, T high / C low | −18.54 | .2346 | .9864 (23) |
| 20 | 180 | year FE | 5.57 | .5187 | .9864 (24) |
| 21 | 180 | two-digit SIC FE | 11.09 | .4263 | .9864 (25) |
| 22 | 180 | breach_date anchor | −5.06 | .6333 | .9864 (26) |
| 23 | 180 | excluding pre-announced | 5.64 | .5757 | .9864 (27) |
| 24 | 180 | excluding F2 baseline control | 2.26 | .8173 | .9864 (28) |
| 25 | 180 | restatement-dated outcome | 0.30 | .984 | .9864 (29) |
| 26 | 180 | recall-corrected, point | −1.03 | .9347 | .9864 (30) |
| 27 | 180 | recall-corrected, T low / C high | 18.83 | .1883 | .9864 (31) |
| 28 | 180 | recall-corrected, T high / C low | −25.27 | .1132 | .9864 (32) |

β above is the emitted coefficient × 100, a unit change only. The SIC-FE rows carry `se_hc3` = inf and `p_hc3` = 1.0 (singular HC3; not used).

### R17: SIC composition (P98; Table 9)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R17.1 | SIC 48: 104 treated, 40 control | 48,144,104,40 | `outputs/essay3_v4/f3_sic2_cells.csv:21` | MATCH |
| R17.2 | SIC 73: 5 treated, 141 control | 73,146,5,141 | `f3_sic2_cells.csv:34` | MATCH |
| R17.3 | other 34 cells hold no treated event | 36 cells (lines 2–37), treated = 0 in all but lines 21 and 34. ARITH 36 − 2 = 34. | `f3_sic2_cells.csv:2-37` | MATCH. Note: the 34 include the `unclassified` cell (5 control events, `:37`); that leaves 33 coded two-digit SIC industries. |
| R17.4 | 93 of 109 within control size range (`Q4R:275`); v4 sample? | `Q4R:275` "93 of 109 treated events (85.3%) fall inside the control range", ranges [7.7421, 13.2206] / [6.4420, 12.8096]. `DC:20` gives 93 with source `outputs/essay3_v4/e_analysis_sample.csv` (the v4 N = 405 sample). | `Q4R:275`; `DC:13-22` | MATCH (v4 sample confirmed) |

### R18: Leave-one-out (P99; Table 10)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R18.1 | 3 of 119 reversals at 30d | sign_flips 3, of_G 119 | `outputs/essay3_v4/f3_loco.csv:2` | MATCH |
| R18.2 | the three at 30d | Sprint Nextel 101830 (coef_without −0.0025), Sirius XM Radio 908937 (−0.0013), T-Mobile USA 1283699 (−0.0164) | `VS:29,61,87` (sign_flip 1) | (printed) |
| R18.3 | 1 of 119 at 90d | 1 | `f3_loco.csv:3` | MATCH |
| R18.4 | 1 of 119 at 180d | 1 | `f3_loco.csv:4` | MATCH |
| R18.5 | the 180d reversal | T-Mobile USA 1283699 (−0.0349) | `VS:325` | (printed) |
| R18.6 | without T-Mobile −1.64 / −6.87 / −3.49 | −0.0164 / −0.0687 / −0.0349 | `f3_loco.csv:2-4` col `without_TMobile` | MATCH |
| R18.7 | without Sprint, 30d sign reverses | −0.0025 (full 0.004); 90d −0.0424 and 180d 0.0166 do not reverse | `f3_loco.csv:2-4` col `without_Sprint` | MATCH |
| R18.8 | single 90d reversal = FIS | Fidelity National Information Services 1136893, coef_without 0.0204, sign_flip 1 | `VS:201` | MATCH |
| R18.9 | FIS 59.2% of 90d variance | 0.5917 | `VS:201` | ROUNDING OK |
| R18.10 | T-Mobile 36.9% at 30d | 0.3692 | `VS:87` | ROUNDING OK |
| R18.11 | T-Mobile 33.9% at 180d | 0.3388 | `VS:325` | ROUNDING OK |
| R18.12 | Corebridge 18.3% of 30d, from one event | 0.1832, n_events 1 | `VS:118` | ROUNDING OK |

### R19: CCM restriction (P100)

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R19.1 | 58 removed, all control | "All 58 dropped events are CONTROL; 0 treated." ARITH 405 − 347 = 58; treated_mean 0.3028 is unchanged | `T10:35` col `panel_note` | MATCH |
| R19.2 | 347 events in 83 clusters | n 347, G 83.0 | `outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2,4,6` | MATCH |
| R19.3 | coefs 1.77 / −3.45 / 2.08 | 0.0177 / −0.0345 / 0.0208 | `239_v3_overlap_sensitivity.csv:2,4,6` | MATCH |
| R19.4 | CV3 p .585 / .731 / .852 | 0.585 / 0.7313 / 0.8521 | same | MATCH / ROUNDING OK / ROUNDING OK |

### R20: T-Mobile case (P101, P102, P103; Table 11)

Source for the case rows is `T11` (26 rows, lines 2–27). Columns: `exec_30`, `exec_90`, `exec_180`, `placebo_exec` and `days_to_first`.

| ID | Essay value | Source value | file:line | Verdict |
|---|---|---|---|---|
| R20.1 | 3 of 26 at 30d | `exec_30` = 1 at lines 21, 22, 24 (ARITH 3) | `T11:2-27` | MATCH |
| R20.2 | 5 of 26 at 90d | `exec_90` = 1 at lines 18, 20, 21, 22, 24 (ARITH 5) | `T11:2-27` | MATCH |
| R20.3 | 13 of 26 at 180d | `exec_180` = 1 at lines 3, 4, 5, 17–22, 24, 25, 26, 27 (ARITH 13) | `T11:2-27` | MATCH |
| R20.4 | 8 in placebo window | `placebo_exec` = 1 at lines 9, 10, 11, 12, 23, 25, 26, 27 (ARITH 8) | `T11:2-27` | MATCH. Line 9 (2018-08-20) is the filing that `e3_placebo_2018_flag.csv` re-codes outside the plan; the in-plan count 8 includes it. |
| R20.5 | King, filed 2016-02-19, 3 events | Gary A. King, 0001193125-16-470124, 2016-02-19 at lines 3, 4, 5 | `T11:3-5`; `TXT:13` | MATCH |
| R20.6 | Miller, filed 2021-09-16, 6 events | David A. Miller, 0001193125-21-275230, 2021-09-16 at lines 17–22 | `T11:17-22`; `TXT:39` | MATCH |
| R20.7 | Ray, filed 2023-02-13, 1 event | Neville Ray, 0001193125-23-035719, 2023-02-13 at line 24 | `T11:24`; `TXT:62` | MATCH |
| R20.8 | Ewens, filed 2023-09-08, 3 events | Peter Ewens, 0001193125-23-231377, 2023-09-08 at lines 25–27 | `T11:25-27`; `TXT:98` | MATCH |
| R20.9 | ARITH 3 + 6 + 1 + 3 = 13 | 13 = R20.3 | — | MATCH |
| R20.10 | titles as filed | King: "Executive Vice President and Chief Information Officer" (line-wrapped after "Information", `TXT:24-25`).<br>Miller: "Executive Vice President, General Counsel and Secretary of T-Mobile US, Inc." (`TXT:49`).<br>Ray: "the Company’s President, Technology" (`TXT:71`).<br>Ewens: "the Company’s Executive Vice President, Corporate Strategy & Development" (`TXT:107`). | `TXT` | (printed) |
| R20.11 | 13 of 33 treated 180d departures | 13 (above); 33 treated at 180d | `T06:8` | MATCH |
| R20.12 | King 141 days after the 2015 notification | 141.0 at lines 3 and 4 (notification 2015-10-01); **107.0** at line 5 (notification 2015-11-04) | `T11:3-5` col `days_to_first` | MATCH for the 2015-10-01 notification. Note: there are two 2015 notification dates, so "the 2015 notification" is ambiguous. |
| R20.13 | Miller 31 days after the August 2021 notification | 31.0 at lines 18 and 20 (notification 2021-08-16); **28.0** at line 21 (2021-08-19); **21.0** at line 22 (2021-08-26) | `T11:18-22` | MATCH for 2021-08-16. Note: there are three August 2021 notifications. |
| R20.14 | Ray 25 days after the January 2023 notification | 25.0 (notification 2023-01-19) | `T11:24` | MATCH |
| R20.15 | Ewens 133 days after the April 2023 notification | 133.0 at lines 25–27 (all 2023-04-28) | `T11:25-27` | MATCH |
| R20.16 | King quote 1 | `TXT:25`: "agreed that Mr. King will terminate his employment with the Company effective on March 18, 2016" | `TXT:25` | MATCH |
| R20.17 | King quote 2 | `TXT:25-26`: "one year of base salary in exchange for a release and covenant of future⏎cooperation" | `TXT:25-26` | MATCH. In the stored text, a line break replaces the space before "cooperation". |
| R20.18 | Miller quote | `TXT:49`: "notified the Company that he will retire from the Company effective April 1, 2022" | `TXT:49` | MATCH |
| R20.19 | Ray quote | `TXT:71`: "…Mr. Ray’s retirement date will be on or about October 1, 2023." | `TXT:71` | MATCH |
| R20.20 | Ewens quote | `TXT:107`: "…upon his retirement on February 1, 2024." | `TXT:107` | MATCH |
| R20.21 | Legere/Carter filing 0001193125-19-294093 | "**Accession:** 0001193125-19-294093" | `TXT:139`; `T11:10` col `placebo_accessions` | MATCH |
| R20.22 | dated 2019-11-18 | "**Filing date:** 2019-11-18" | `TXT:138` | MATCH |
| R20.23 | breach 2019-11-26, notification 2020-03-02 | 2019-11-26, 2020-03-02 | `T11:10` | MATCH |
| R20.24 | ARITH 8 days, 105 days | 2019-11-18 → 2019-11-26 = 8. 2019-11-18 → 2020-03-02 = 12 + 31 + 31 + 29 + 2 = 105 (2020 is a leap year). Also emitted: "8 days before that breach date and 105 days before notification" | `TXT:136` | MATCH |
| R20.25 | Legere end date April 30, 2020 | `TXT:149`: "John Legere, the current CEO, will cease to serve as CEO of T-Mobile effective as of April 30, 2020, upon the conclusion of his current employment agreement with T-Mobile." | `TXT:149` | MATCH |
| R20.26 | Carter term through July 1, 2020 | `TXT:191`: "The Carter Amendment amends Mr. Carter’s employment agreement to (i) extend the term of Mr. Carter’s employment thereunder through July 1, 2020 (the “Expiration Date”)" | `TXT:191` | MATCH |

### R21 and R22: see §4

---

## 2. Verdict count, and every MISMATCH and NO SOURCE

**Count:** see §5 for the totals, including the R21/R22 findings.

### Numeric verdicts, R1–R20

- **MISMATCH:** 1.
- **NO SOURCE:** 0.
- **(printed):** 4, rows that only print source values: R13.4, R18.2, R18.5 and R20.10.

### The MISMATCH

**R1.4 (P79): "None of the seven controls predicts departure at conventional levels."**
- Source: `outputs/essay3_q4/b_control_coefficients.csv:5`, `30,health_breach,False,-0.038081,0.019363,-1.9666,0.0516,-0.076426,0.000264,…`.
- The health indicator at 30 days has CV3 p = .0516. Its CV3 CI upper bound is 0.000264, which just reaches zero.
- The sentence is true at the 5% level and false at 10%. P95 (R14.5) states the same fact correctly: "at the 5% level".
- Either name the level in P79, or say that one control (health, 30 days) is significant at 10%.

### Flags that are not verdict changes (wording or ambiguity; the numbers match)

- **R4.3:** "two AT&T artifact entities" are two events under one org string, "ATT-Breach Notification". NBC Sports Group contributes 3 control events.
- **R5.7:** "External hacking" is the HACK-only category. The mixed HACK+INSD, HACK+PORT and DISC+HACK rows hold 4 treated and 5 control events.
- **R5.4:** The essay's 8.4% follows from 25/296 = 8.446%. Rounding the emitted 0.0845 again would give 8.5.
- **R16.2:** "None significant, adjusted or unadjusted" holds under CV3, bootstrap and BH. Two bounding rows have CV1 p < .05: .0467 and .0454.
- **R17.3:** The "34 other industry cells" include the `unclassified` bucket.
- **R20.12, R20.13:** King has two 2015 notification dates (141 and 107 days). Miller has three August 2021 notification dates (31, 28 and 21 days). The essay figures match the earliest one in each case.

---

## 3. R15 placebo: which file

**Every placebo number in P96 comes from the in-plan output.** That output is `outputs/essay3_v4/f4_placebo.csv:2`, written by script 227 and mirrored in `constants_essay3_v4.json:68-88`. The treated and control numerators (25, 70) come from `outputs/essay3_q4/table08.csv:3-4`. None of the essay's placebo numbers comes from the defense supplement.

The supplement file `outputs/defense_supplement/e3_placebo_2018_flag.csv` was written by script 258 and added in 38af08b, after `defense-final`. Every row of it is labelled "outside the analysis plan; not in the test ledger; committed placebo estimate unchanged". It holds two estimates:

- **Line 2, "committed specification, re-run".**
  - Same as f4: β −0.0862, CV3 p 0.3116, CI [−0.2543, 0.0818], and 25/109 vs 70/296.
  - Bootstrap p is **0.2343**, not f4's 0.2308, because it uses a different seed (258).
  - The essay's **.231** matches **f4 (0.2308)**, not the supplement.
- **Line 3, "2018-08-20 placebo flag set to 0".**
  - β −0.0975, CV3 p 0.2263, bootstrap p 0.1566, 24/109 treated.
  - **The essay uses none of these.**

Window check: the plan's (t0 − 180, t0] is the f4 construction. Code: `scripts/220:691` `pl = ex[(ex['first_date'] > t0 - timedelta(days=180)) & (ex['first_date'] <= t0)]`, per METHODS_AUDIT M20.

---

## 4. R21 table map and R22 hardcoded cells

### R21: draft Tables 1–11 against the appendix of record (13 tables)

The draft's numbering is the **old script-245 numbering** (`ESSAY3_APPENDIX_TABLES.md`, the appendix at `defense-final`). Script 257 renumbered the tables in citation order, inserting randomization inference as Table 8. The mapping is from `outputs/essay3_appendix/TABLE_NUMBER_CROSSWALK.csv:2-16` and the `scripts/257:6-15` docstring.

| Draft table (content) | Appendix-of-record table | Same number? |
|---|---|---|
| 1 attrition | 1 Sample Construction (Panel A ledger, Panel B grades) | yes |
| 2 treated CIKs and clusters (+ "Panel B") | 2 Treated Parent CIKs and Cluster Structure (Panel B exists) | yes |
| 3 breach types | 3 Breach Type by Treatment Group | yes |
| 4 covariates and anchors | 4 Covariate Balance, Common Support, and Date Anchors | yes |
| 5 validation | 5 Classifier Validation | yes |
| 6 outcome rates | 6 Item 5.02 Filings and Disclosed Departures | yes |
| 7 inference ladder | 7 Primary Estimates | yes |
| **8 placebo** | **9** Pre-Disclosure Placebo | **NO: off by one** |
| **9 sensitivities and SIC** | **10** Sensitivity Analyses | **NO: off by one** |
| **10 leave-one-out and concentration** | **11** Cluster Concentration | **NO: off by one** |
| **11 T-Mobile** | **12** T-Mobile Events and Executive Departures | **NO: off by one** |

Findings:
- **Four draft citations point at the wrong appendix-of-record table:** 8 → 9, 9 → 10, 10 → 11, 11 → 12. Every draft "Table 8" now lands on randomization inference.
- **Appendix-of-record tables the draft never cites:**
  - **Table 8**, Randomization Inference (256 T12, from `outputs/defense_supplement/e3_randomization_inference.csv`).
  - **Table 13**, T-Mobile filings quoted (256 T15). P102's quotations are its natural citation.
- **Draft citations with no matching table:** none. Every draft table has a counterpart; only the numbers differ.
- **Text with no table citation:** P100 (CCM restriction) cites no table. Its numbers are in appendix-of-record **Table 11 Panel C**.
- 256 T13 (CEO counts) and T14 (director-only counts) are not in the appendix of record. The draft cites Table 6 for those counts, which is correct.

### R22: hardcoded cells in the appendix of record

Chain: `scripts/257` parses the committed `ESSAY3_APPENDIX_TABLES.md` (245) and `ESSAY3_APPENDIX_SUPPLEMENT.md` (256). It changes labels, notes and format, and asserts that every other cell equals the 245/256 cell (`257:439`). 245 reads `outputs/essay3_q4/table01–11.csv` (script 244) and other committed outputs. 256 reads `e3_randomization_inference.csv`, `g6_case_table.csv` and `tmobile_502_text.md`.

- Every script and input is committed.
- 244, 245, 246 and all their inputs are byte-identical at `defense-final` and HEAD.
- 256 and 257 were added after `defense-final`.

Traced by a delegated read-only pass. I spot-checked the table-cell items at `scripts/245:344-346, 372-373, 658, 736-746` and `scripts/244:351`; they are verbatim as quoted.

**Hardcoded table cells.** Each is a finding under "a table that cannot be regenerated is not evidence".

| # | AoR table | Cell(s) | Literal (file:line) | Checked against data? | Agrees with source? |
|---|---|---|---|---|---|
| H1 | 2 Panel B | denominator in "26 of 109 (23.9%)" and "38 of 109 (34.9%)" | `245:344-346` `"%s of %s (%s%%)" % (tm, 109, pct(tm / 109))` | Only a non-fatal check that the treated total = 109 (`245:327`) | yes |
| H2 | 3 | both "100.0" cells in the Total row | `245:372-373` `"100.0"` | no (not computed) | yes (shares sum to 1.0000 / 1.0001) |
| H3 | 7 Panel B | "did not converge" / "ConvergenceWarning" text | `245:557-558` | Typed in; `warnings_verbatim` is not read | yes (`c_logit_diagnostics.csv:2`) |
| H4 | 10 Panel B | treated "0" in the "34 cells, no treated events" row | `245:658` `"0"` | no (`rest["treated"].sum()` is never tested) | yes (`f3_sic2_cells.csv`) |
| H5 | 12 Panel B | all six rows: name, title, filing date, accession, window (30 cells) | `245:736-746` `TITLES = [...]` | Titles: non-fatal check against `tmobile_502_text.md` (`245:767-774`). Counts and accession pairs: fatal checks at `257:260, 283`. Filing dates: **no check** | yes (titles and dates agree with `TXT:13,39,62,98,138`, R20) |
| H6 | 13 | placebo row: accession, "John Legere (chief executive); J. Braxton Carter", "PLACEBO (before notification)", "—" ×2 | `256:206-212` | Only the date is asserted (fatal) against the text file | yes |
| H7 | 12 Panel A | "Treatment clause" column: one CIK-level value via `CLAUSE.get(1283699, "")`, repeated on 26 rows | `245:730` | Derived from table02, but keyed on a literal CIK and not per event | yes (all 26 are clause 1, `T02:2`) |

**Numbers typed into notes and front matter.** These are not cells but are printed in the appendix. About 40 are typed in, and most are never asserted:
- Table 1: "December 8, 2007"; "75 events".
- Table 2: "Eight … eight … three … 13 CIKs"; "(12)"; "July 1, 2020" / "Both DISH events postdate".
- Tables 3, 4 and 6: "(109 treated, 296 control)".
- Table 6: "at least 10 events".
- Table 7: N = 405, G = 119, 118 df, B = 99,999 / 9,999, "35 iterations", "no separation and no dropped observation", "31-test ledger".
- Table 9: N = 405, G = 119, 180-day window.
- Table 10: "31 tests (3 primary, 1 placebo, 27 sensitivities)", "0 tests", "10-event gate".
- Table 11: "All 58 … across **37** parent CIKs; no treated event". 37 has no check anywhere.
- Table 12: 26, 13, "four distinct departures", 2019-11-18, "eight days", "105 days".
- Front matter: "N = 405 (109 / 296; G = 119, G1 = 13, 12 treated parent entities)" (`245:1090-1091`).

Exceptions:
- The 257-appended note sentences for Table 6 and Table 12 are derived from data and pinned by fatal checks (`257:213, 236-237, 278-289`).
- The Table 8 and Table 13 note counts are asserted (fatal) in 256.

**Build-check strength.** The checks in 244 and 245 are **logged only**: `244_tables.log`, `APPENDIX_BUILD_AUDIT.md` 36/36 PASS, `text_figures_check.csv`. Neither script exits on a failed check; the only `sys.exit` calls are for missing inputs (`244:53`, `245:56`). 256 uses `assert`, which is skipped under `python -O`. 257 stops with `sys.exit(1)`. So a regeneration from changed data would **not** stop at 244/245 if a hardcoded literal went stale.

**Outside the appendix.** `outputs/essay3_q4/table11.csv`'s `health_flag` column is the constant "OMITTED BY INSTRUCTION (known false positive: benefit-continuation language)" on all 26 rows (`244:351`). It is not misaligned and carries no flag data. 245 never reads it, so it does not reach the appendix. Similarly, `table10.csv`'s `panel_note` is typed at `244:308-309` and is not displayed.

---

## 5. Totals

**R1–R20: 197 rows.**

| Verdict | Rows |
|---|---|
| MATCH | 131 |
| ROUNDING OK | 61 |
| MISMATCH | 1 (R1.4) |
| NO SOURCE | 0 |
| (printed only) | 4 |

**R21:** 4 citation mismatches (draft Tables 8–11). 2 appendix-of-record tables are never cited (8 and 13). 0 draft citations lack a table.

**R22:** 7 groups of hardcoded table cells (H1–H7), about 40 cells in all, about 30 of them in Table 12 Panel B. About 40 typed note and front-matter numbers. Every hardcoded value agrees with its committed source today, but none is regenerated from it.

### Every MISMATCH and NO SOURCE

1. **R1.4 (P79), MISMATCH (wording).** The essay says "None of the seven controls predicts departure at conventional levels." The source is `b_control_coefficients.csv:5`: health_breach at 30 days, CV3 p = 0.0516, CI [−0.076426, 0.000264]. This is significant at 10%.
2. **R21, citation MISMATCH ×4.** Draft Tables 8, 9, 10 and 11 are appendix-of-record Tables 9, 10, 11 and 12.
3. **R22, no regenerable source for these cells:** H1–H7 above.

**NO SOURCE: none.** Every Results number has a committed output, or is ARITH on emitted values.
