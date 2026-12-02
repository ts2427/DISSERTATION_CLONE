# Essay 3 inline tables: cell check

Every data cell of `outputs/essay3_v4/inline/Essay3_Tables_All.docx`, re-read from its source with the csv module (independently of the pandas read that built the table), re-formatted and compared with the displayed text. Composite cells such as "26 of 109 (23.9%)" are checked part by part. Numbers in notes are listed with table "note". ARITH marks a total, share, count or date difference computed from the listed source values. MATCH: the displayed value equals the source value. ROUNDING OK: the displayed value is the source value rounded to the displayed precision. Built by `scripts/279_essay3_inline_tables.py`; the build stops on any FAIL.

| # | Table | Panel | Row | Column | Displayed | Source value | Source (file:line [column]) | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Attrition from records to the analysis sample | Privacy Rights Clearinghouse notification records | N | 1,054 | 1054 | outputs/essay3_v4/e_ledger.csv:2 [N] | MATCH |
| 2 | 1 | Attrition from records to the analysis sample | Records resolved to a parent CIK | N | 758 | 758 | outputs/essay3_v4/e_ledger.csv:3 [N] | MATCH |
| 3 | 1 | Attrition from records to the analysis sample | Firm-day events | N | 524 | 524 | outputs/essay3_v4/e_ledger.csv:4 [N] | MATCH |
| 4 | 1 | Attrition from records to the analysis sample | After merging rolling campaigns | N | 491 | 491 | outputs/essay3_v4/e_ledger.csv:5 [N] | MATCH |
| 5 | 1 | Attrition from records to the analysis sample | Breach events after equity re-parenting | N | 489 | 489 | outputs/essay3_v4/e_ledger.csv:6 [N] | MATCH |
| 6 | 1 | Attrition from records to the analysis sample | Breach events after equity re-parenting | Treated events | 118 | 118.0 | outputs/essay3_v4/e_ledger.csv:6 [treated] | MATCH |
| 7 | 1 | Attrition from records to the analysis sample | Breach events after equity re-parenting | Control events | 371 | 371.0 | outputs/essay3_v4/e_ledger.csv:6 [control] | MATCH |
| 8 | 1 | Attrition from records to the analysis sample | Breach events after equity re-parenting | Treated parent CIKs | 14 | 14.0 | outputs/essay3_v4/e_ledger.csv:6 [treated_parent_ciks] | MATCH |
| 9 | 1 | Attrition from records to the analysis sample | Breach events after equity re-parenting | Pre-rule treated | 0 | 0.0 | outputs/essay3_v4/e_ledger.csv:6 [pre_rule_treated] | MATCH |
| 10 | 1 | Attrition from records to the analysis sample | Breach events after equity re-parenting | Pre-rule control | 7 | 7.0 | outputs/essay3_v4/e_ledger.csv:6 [pre_rule_control] | MATCH |
| 11 | 1 | Attrition from records to the analysis sample | Point-in-time security link to CRSP | N | 414 | 414 | outputs/essay3_v4/e_ledger.csv:7 [N] | MATCH |
| 12 | 1 | Attrition from records to the analysis sample | Point-in-time security link to CRSP | Treated events | 111 | 111.0 | outputs/essay3_v4/e_ledger.csv:7 [treated] | MATCH |
| 13 | 1 | Attrition from records to the analysis sample | Point-in-time security link to CRSP | Control events | 303 | 303.0 | outputs/essay3_v4/e_ledger.csv:7 [control] | MATCH |
| 14 | 1 | Attrition from records to the analysis sample | Point-in-time security link to CRSP | Treated parent CIKs | 13 | 13.0 | outputs/essay3_v4/e_ledger.csv:7 [treated_parent_ciks] | MATCH |
| 15 | 1 | Attrition from records to the analysis sample | Point-in-time security link to CRSP | Pre-rule treated | 0 | 0.0 | outputs/essay3_v4/e_ledger.csv:7 [pre_rule_treated] | MATCH |
| 16 | 1 | Attrition from records to the analysis sample | Point-in-time security link to CRSP | Pre-rule control | 7 | 7.0 | outputs/essay3_v4/e_ledger.csv:7 [pre_rule_control] | MATCH |
| 17 | 1 | Attrition from records to the analysis sample |     Rejected by the identity check | N | 9 | 9 | outputs/essay3_q3/attrition.csv:12 [N] | MATCH |
| 18 | 1 | Attrition from records to the analysis sample |     Rejected by the identity check | Treated events | 6 | 6.0 | outputs/essay3_q3/attrition.csv:12 [treated] | MATCH |
| 19 | 1 | Attrition from records to the analysis sample |     Rejected by the identity check | Control events | 3 | 3.0 | outputs/essay3_q3/attrition.csv:12 [control] | MATCH |
| 20 | 1 | Attrition from records to the analysis sample |     No acceptable security link | N | 66 | 66 | outputs/essay3_q3/attrition.csv:13 [N] | MATCH |
| 21 | 1 | Attrition from records to the analysis sample |     No acceptable security link | Treated events | 1 | 1.0 | outputs/essay3_q3/attrition.csv:13 [treated] | MATCH |
| 22 | 1 | Attrition from records to the analysis sample |     No acceptable security link | Control events | 65 | 65.0 | outputs/essay3_q3/attrition.csv:13 [control] | MATCH |
| 23 | 1 | Attrition from records to the analysis sample | Compustat fiscal year within the covariate window | N | 412 | 412 | outputs/essay3_v4/e_ledger.csv:8 [N] | MATCH |
| 24 | 1 | Attrition from records to the analysis sample | Compustat fiscal year within the covariate window | Treated events | 109 | 109.0 | outputs/essay3_v4/e_ledger.csv:8 [treated] | MATCH |
| 25 | 1 | Attrition from records to the analysis sample | Compustat fiscal year within the covariate window | Control events | 303 | 303.0 | outputs/essay3_v4/e_ledger.csv:8 [control] | MATCH |
| 26 | 1 | Attrition from records to the analysis sample | Compustat fiscal year within the covariate window | Treated parent CIKs | 13 | 13.0 | outputs/essay3_v4/e_ledger.csv:8 [treated_parent_ciks] | MATCH |
| 27 | 1 | Attrition from records to the analysis sample | Compustat fiscal year within the covariate window | Pre-rule treated | 0 | 0.0 | outputs/essay3_v4/e_ledger.csv:8 [pre_rule_treated] | MATCH |
| 28 | 1 | Attrition from records to the analysis sample | Compustat fiscal year within the covariate window | Pre-rule control | 7 | 7.0 | outputs/essay3_v4/e_ledger.csv:8 [pre_rule_control] | MATCH |
| 29 | 1 | Attrition from records to the analysis sample | Outcome window fully observed | N | 412 | 412 | outputs/essay3_v4/e_ledger.csv:9 [N] | MATCH |
| 30 | 1 | Attrition from records to the analysis sample | Outcome window fully observed | Treated events | 109 | 109.0 | outputs/essay3_v4/e_ledger.csv:9 [treated] | MATCH |
| 31 | 1 | Attrition from records to the analysis sample | Outcome window fully observed | Control events | 303 | 303.0 | outputs/essay3_v4/e_ledger.csv:9 [control] | MATCH |
| 32 | 1 | Attrition from records to the analysis sample | Outcome window fully observed | Treated parent CIKs | 13 | 13.0 | outputs/essay3_v4/e_ledger.csv:9 [treated_parent_ciks] | MATCH |
| 33 | 1 | Attrition from records to the analysis sample | Outcome window fully observed | Pre-rule treated | 0 | 0.0 | outputs/essay3_v4/e_ledger.csv:9 [pre_rule_treated] | MATCH |
| 34 | 1 | Attrition from records to the analysis sample | Outcome window fully observed | Pre-rule control | 7 | 7.0 | outputs/essay3_v4/e_ledger.csv:9 [pre_rule_control] | MATCH |
| 35 | 1 | Attrition from records to the analysis sample | Form 8-K activity requirement | N | 412 | 412 | outputs/essay3_v4/e_ledger.csv:10 [N] | MATCH |
| 36 | 1 | Attrition from records to the analysis sample | Form 8-K activity requirement | Treated events | 109 | 109.0 | outputs/essay3_v4/e_ledger.csv:10 [treated] | MATCH |
| 37 | 1 | Attrition from records to the analysis sample | Form 8-K activity requirement | Control events | 303 | 303.0 | outputs/essay3_v4/e_ledger.csv:10 [control] | MATCH |
| 38 | 1 | Attrition from records to the analysis sample | Form 8-K activity requirement | Treated parent CIKs | 13 | 13.0 | outputs/essay3_v4/e_ledger.csv:10 [treated_parent_ciks] | MATCH |
| 39 | 1 | Attrition from records to the analysis sample | Form 8-K activity requirement | Pre-rule treated | 0 | 0.0 | outputs/essay3_v4/e_ledger.csv:10 [pre_rule_treated] | MATCH |
| 40 | 1 | Attrition from records to the analysis sample | Form 8-K activity requirement | Pre-rule control | 7 | 7.0 | outputs/essay3_v4/e_ledger.csv:10 [pre_rule_control] | MATCH |
| 41 | 1 | Attrition from records to the analysis sample | Prior-year daily returns (analysis sample) | N | 405 | 405 | outputs/essay3_v4/e_ledger.csv:11 [N] | MATCH |
| 42 | 1 | Attrition from records to the analysis sample | Prior-year daily returns (analysis sample) | Treated events | 109 | 109.0 | outputs/essay3_v4/e_ledger.csv:11 [treated] | MATCH |
| 43 | 1 | Attrition from records to the analysis sample | Prior-year daily returns (analysis sample) | Control events | 296 | 296.0 | outputs/essay3_v4/e_ledger.csv:11 [control] | MATCH |
| 44 | 1 | Attrition from records to the analysis sample | Prior-year daily returns (analysis sample) | Treated parent CIKs | 13 | 13.0 | outputs/essay3_v4/e_ledger.csv:11 [treated_parent_ciks] | MATCH |
| 45 | 1 | Attrition from records to the analysis sample | Prior-year daily returns (analysis sample) | Pre-rule treated | 0 | 0.0 | outputs/essay3_v4/e_ledger.csv:11 [pre_rule_treated] | MATCH |
| 46 | 1 | Attrition from records to the analysis sample | Prior-year daily returns (analysis sample) | Pre-rule control | 7 | 7.0 | outputs/essay3_v4/e_ledger.csv:11 [pre_rule_control] | MATCH |
| 47 | 1 | Resolution grades of the notification records | Verified | Records | 473 | 473 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == VERIFIED] | MATCH |
| 48 | 1 | Resolution grades of the notification records | No matching registrant | Records | 281 | 281 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == EXCLUDED-UNRESOLVED] | MATCH |
| 49 | 1 | Resolution grades of the notification records | Verified at the review stage | Records | 264 | 264 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == VERIFIED-GATE1] | MATCH |
| 50 | 1 | Resolution grades of the notification records | Verified by reasoning | Records | 19 | 19 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == VERIFIED-REASONING] | MATCH |
| 51 | 1 | Resolution grades of the notification records | Private company | Records | 5 | 5 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == EXCLUDED-PRIVATE] | MATCH |
| 52 | 1 | Resolution grades of the notification records | Private during the breach window | Records | 4 | 4 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == EXCLUDED-PRIVATE-WINDOW] | MATCH |
| 53 | 1 | Resolution grades of the notification records | Adjudicated | Records | 2 | 2 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == ADJUDICATED] | MATCH |
| 54 | 1 | Resolution grades of the notification records | No U.S. listing | Records | 2 | 2 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == EXCLUDED-NO-US-LISTING] | MATCH |
| 55 | 1 | Resolution grades of the notification records | Unresolved ambiguity | Records | 2 | 2 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == AMBIGUOUS] | MATCH |
| 56 | 1 | Resolution grades of the notification records | Not yet public | Records | 2 | 2 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == EXCLUDED-PRE-IPO] | MATCH |
| 57 | 1 | Resolution grades of the notification records | Total | Records | 1,054 | 1054 | Data/processed/rebuild/stage2_signed.csv [count of final_grade == VERIFIED]; Data/processed/rebuild/stage2_signed.csv [count of final_grade == EXCLUDED-UNRESOLVED]; Data/processed/rebuild/stage2_signed.csv [count of final_grade == VERIFIED-GATE1]; +7 more (ARITH: sum of the grade counts) | MATCH |
| 58 | 1 | note | note |  | 1.55 | 1.55 | outputs/essay3_appendix/descriptive_counts.csv:2 [value] | MATCH |
| 59 | 1 | note | note |  | 31 | 31 | outputs/essay3_appendix/descriptive_counts.csv:3 [value] | MATCH |
| 60 | 1 | note | note |  | Cencora, Inc. | Cencora, Inc. | outputs/essay3_appendix/descriptive_counts.csv:4 [value] | MATCH |
| 61 | 1 | note | note |  | February 2024 | February 2024 | outputs/essay3_appendix/descriptive_counts.csv:5 [value] | MATCH |
| 62 | 1 | note | note |  | 75 | 75 | outputs/essay3_v4/e_ledger.csv:6 [N]; outputs/essay3_v4/e_ledger.csv:7 [N] (ARITH: canonical events minus CRSP-linked events) | MATCH |
| 63 | 1 | note | note |  | 550 | 550 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:28 | MATCH |
| 64 | 1 | note | note |  | 730 | 730 | outputs/essay3_v4/e_ledger.csv:10 [step] | MATCH |
| 65 | 1 | note | note |  | 180 | 180 | outputs/essay3_v4/e_ledger.csv:10 [step] | MATCH |
| 66 | 1 | note | note |  | 150 | 150 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:19 | MATCH |
| 67 | 1 | note | note |  | December 8, 2007 | 2007-12-08 | scripts/224_essay3_v4_sample_e.py:63 | MATCH |
| 68 | 1 | note | note |  | 1,054 | 1054 | outputs/essay3_v4/e_ledger.csv:2 [N] | MATCH |
| 69 | 2 | Treated parent CIKs by treatment clause | 1283699 | CIK | 1283699 | 1283699 | outputs/essay3_q4/table02.csv:2 [final_cik] | MATCH |
| 70 | 2 | Treated parent CIKs by treatment clause | 1283699 | Name | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 71 | 2 | Treated parent CIKs by treatment clause | 1283699 | Clause 1 events | 26 | 26 | outputs/essay3_q4/table02.csv:2 [treated_events_clause1] | MATCH |
| 72 | 2 | Treated parent CIKs by treatment clause | 1283699 | Clause 2 events | 0 | 0 | outputs/essay3_q4/table02.csv:2 [treated_events_clause2] | MATCH |
| 73 | 2 | Treated parent CIKs by treatment clause | 1283699 | Treated events | 26 | 26 | outputs/essay3_q4/table02.csv:2 [treated_events] | MATCH |
| 74 | 2 | Treated parent CIKs by treatment clause | 1283699 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:2 [control_events_same_cik] | MATCH |
| 75 | 2 | Treated parent CIKs by treatment clause | 732717 | CIK | 732717 | 732717 | outputs/essay3_q4/table02.csv:3 [final_cik] | MATCH |
| 76 | 2 | Treated parent CIKs by treatment clause | 732717 | Name | AT&T | AT&T | outputs/essay3_q4/table02.csv:3 [org_name] | MATCH |
| 77 | 2 | Treated parent CIKs by treatment clause | 732717 | Clause 1 events | 15 | 15 | outputs/essay3_q4/table02.csv:3 [treated_events_clause1] | MATCH |
| 78 | 2 | Treated parent CIKs by treatment clause | 732717 | Clause 2 events | 9 | 9 | outputs/essay3_q4/table02.csv:3 [treated_events_clause2] | MATCH |
| 79 | 2 | Treated parent CIKs by treatment clause | 732717 | Treated events | 24 | 24 | outputs/essay3_q4/table02.csv:3 [treated_events] | MATCH |
| 80 | 2 | Treated parent CIKs by treatment clause | 732717 | Control events on the same CIK | 2 | 2 | outputs/essay3_q4/table02.csv:3 [control_events_same_cik] | MATCH |
| 81 | 2 | Treated parent CIKs by treatment clause | 101830 | CIK | 101830 | 101830 | outputs/essay3_q4/table02.csv:4 [final_cik] | MATCH |
| 82 | 2 | Treated parent CIKs by treatment clause | 101830 | Name | Sprint Corporation | Sprint Corporation | outputs/essay3_q4/table02.csv:4 [org_name] | MATCH |
| 83 | 2 | Treated parent CIKs by treatment clause | 101830 | Clause 1 events | 11 | 11 | outputs/essay3_q4/table02.csv:4 [treated_events_clause1] | MATCH |
| 84 | 2 | Treated parent CIKs by treatment clause | 101830 | Clause 2 events | 1 | 1 | outputs/essay3_q4/table02.csv:4 [treated_events_clause2] | MATCH |
| 85 | 2 | Treated parent CIKs by treatment clause | 101830 | Treated events | 12 | 12 | outputs/essay3_q4/table02.csv:4 [treated_events] | MATCH |
| 86 | 2 | Treated parent CIKs by treatment clause | 101830 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:4 [control_events_same_cik] | MATCH |
| 87 | 2 | Treated parent CIKs by treatment clause | 732712 | CIK | 732712 | 732712 | outputs/essay3_q4/table02.csv:5 [final_cik] | MATCH |
| 88 | 2 | Treated parent CIKs by treatment clause | 732712 | Name | Verizon | Verizon | outputs/essay3_q4/table02.csv:5 [org_name] | MATCH |
| 89 | 2 | Treated parent CIKs by treatment clause | 732712 | Clause 1 events | 10 | 10 | outputs/essay3_q4/table02.csv:5 [treated_events_clause1] | MATCH |
| 90 | 2 | Treated parent CIKs by treatment clause | 732712 | Clause 2 events | 0 | 0 | outputs/essay3_q4/table02.csv:5 [treated_events_clause2] | MATCH |
| 91 | 2 | Treated parent CIKs by treatment clause | 732712 | Treated events | 10 | 10 | outputs/essay3_q4/table02.csv:5 [treated_events] | MATCH |
| 92 | 2 | Treated parent CIKs by treatment clause | 732712 | Control events on the same CIK | 1 | 1 | outputs/essay3_q4/table02.csv:5 [control_events_same_cik] | MATCH |
| 93 | 2 | Treated parent CIKs by treatment clause | 1166691 | CIK | 1166691 | 1166691 | outputs/essay3_q4/table02.csv:6 [final_cik] | MATCH |
| 94 | 2 | Treated parent CIKs by treatment clause | 1166691 | Name | Comcast Cable Communications LLC | Comcast Cable Communications LLC | outputs/essay3_q4/table02.csv:6 [org_name] | MATCH |
| 95 | 2 | Treated parent CIKs by treatment clause | 1166691 | Clause 1 events | 1 | 1 | outputs/essay3_q4/table02.csv:6 [treated_events_clause1] | MATCH |
| 96 | 2 | Treated parent CIKs by treatment clause | 1166691 | Clause 2 events | 8 | 8 | outputs/essay3_q4/table02.csv:6 [treated_events_clause2] | MATCH |
| 97 | 2 | Treated parent CIKs by treatment clause | 1166691 | Treated events | 9 | 9 | outputs/essay3_q4/table02.csv:6 [treated_events] | MATCH |
| 98 | 2 | Treated parent CIKs by treatment clause | 1166691 | Control events on the same CIK | 3 | 3 | outputs/essay3_q4/table02.csv:6 [control_events_same_cik] | MATCH |
| 99 | 2 | Treated parent CIKs by treatment clause | 1091667 | CIK | 1091667 | 1091667 | outputs/essay3_q4/table02.csv:7 [final_cik] | MATCH |
| 100 | 2 | Treated parent CIKs by treatment clause | 1091667 | Name | Charter Communications, Inc. | Charter Communications, Inc. | outputs/essay3_q4/table02.csv:7 [org_name] | MATCH |
| 101 | 2 | Treated parent CIKs by treatment clause | 1091667 | Clause 1 events | 0 | 0 | outputs/essay3_q4/table02.csv:7 [treated_events_clause1] | MATCH |
| 102 | 2 | Treated parent CIKs by treatment clause | 1091667 | Clause 2 events | 8 | 8 | outputs/essay3_q4/table02.csv:7 [treated_events_clause2] | MATCH |
| 103 | 2 | Treated parent CIKs by treatment clause | 1091667 | Treated events | 8 | 8 | outputs/essay3_q4/table02.csv:7 [treated_events] | MATCH |
| 104 | 2 | Treated parent CIKs by treatment clause | 1091667 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:7 [control_events_same_cik] | MATCH |
| 105 | 2 | Treated parent CIKs by treatment clause | 18926 | CIK | 18926 | 18926 | outputs/essay3_q4/table02.csv:8 [final_cik] | MATCH |
| 106 | 2 | Treated parent CIKs by treatment clause | 18926 | Name | CenturyLink | CenturyLink | outputs/essay3_q4/table02.csv:8 [org_name] | MATCH |
| 107 | 2 | Treated parent CIKs by treatment clause | 18926 | Clause 1 events | 0 | 0 | outputs/essay3_q4/table02.csv:8 [treated_events_clause1] | MATCH |
| 108 | 2 | Treated parent CIKs by treatment clause | 18926 | Clause 2 events | 5 | 5 | outputs/essay3_q4/table02.csv:8 [treated_events_clause2] | MATCH |
| 109 | 2 | Treated parent CIKs by treatment clause | 18926 | Treated events | 5 | 5 | outputs/essay3_q4/table02.csv:8 [treated_events] | MATCH |
| 110 | 2 | Treated parent CIKs by treatment clause | 18926 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:8 [control_events_same_cik] | MATCH |
| 111 | 2 | Treated parent CIKs by treatment clause | 20520 | CIK | 20520 | 20520 | outputs/essay3_q4/table02.csv:9 [final_cik] | MATCH |
| 112 | 2 | Treated parent CIKs by treatment clause | 20520 | Name | Frontier Communications Parent, Inc. | Frontier Communications Parent, Inc. | outputs/essay3_q4/table02.csv:9 [org_name] | MATCH |
| 113 | 2 | Treated parent CIKs by treatment clause | 20520 | Clause 1 events | 0 | 0 | outputs/essay3_q4/table02.csv:9 [treated_events_clause1] | MATCH |
| 114 | 2 | Treated parent CIKs by treatment clause | 20520 | Clause 2 events | 4 | 4 | outputs/essay3_q4/table02.csv:9 [treated_events_clause2] | MATCH |
| 115 | 2 | Treated parent CIKs by treatment clause | 20520 | Treated events | 4 | 4 | outputs/essay3_q4/table02.csv:9 [treated_events] | MATCH |
| 116 | 2 | Treated parent CIKs by treatment clause | 20520 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:9 [control_events_same_cik] | MATCH |
| 117 | 2 | Treated parent CIKs by treatment clause | 1609711 | CIK | 1609711 | 1609711 | outputs/essay3_q4/table02.csv:10 [final_cik] | MATCH |
| 118 | 2 | Treated parent CIKs by treatment clause | 1609711 | Name | GoDaddy.com, LLC | GoDaddy.com, LLC | outputs/essay3_q4/table02.csv:10 [org_name] | MATCH |
| 119 | 2 | Treated parent CIKs by treatment clause | 1609711 | Clause 1 events | 3 | 3 | outputs/essay3_q4/table02.csv:10 [treated_events_clause1] | MATCH |
| 120 | 2 | Treated parent CIKs by treatment clause | 1609711 | Clause 2 events | 0 | 0 | outputs/essay3_q4/table02.csv:10 [treated_events_clause2] | MATCH |
| 121 | 2 | Treated parent CIKs by treatment clause | 1609711 | Treated events | 3 | 3 | outputs/essay3_q4/table02.csv:10 [treated_events] | MATCH |
| 122 | 2 | Treated parent CIKs by treatment clause | 1609711 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:10 [control_events_same_cik] | MATCH |
| 123 | 2 | Treated parent CIKs by treatment clause | 1001082 | CIK | 1001082 | 1001082 | outputs/essay3_q4/table02.csv:11 [final_cik] | MATCH |
| 124 | 2 | Treated parent CIKs by treatment clause | 1001082 | Name | DISH Network, LLC | DISH Network, LLC | outputs/essay3_q4/table02.csv:11 [org_name] | MATCH |
| 125 | 2 | Treated parent CIKs by treatment clause | 1001082 | Clause 1 events | 0 | 0 | outputs/essay3_q4/table02.csv:11 [treated_events_clause1] | MATCH |
| 126 | 2 | Treated parent CIKs by treatment clause | 1001082 | Clause 2 events | 2 | 2 | outputs/essay3_q4/table02.csv:11 [treated_events_clause2] | MATCH |
| 127 | 2 | Treated parent CIKs by treatment clause | 1001082 | Treated events | 2 | 2 | outputs/essay3_q4/table02.csv:11 [treated_events] | MATCH |
| 128 | 2 | Treated parent CIKs by treatment clause | 1001082 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:11 [control_events_same_cik] | MATCH |
| 129 | 2 | Treated parent CIKs by treatment clause | 1447669 | CIK | 1447669 | 1447669 | outputs/essay3_q4/table02.csv:12 [final_cik] | MATCH |
| 130 | 2 | Treated parent CIKs by treatment clause | 1447669 | Name | Twilio | Twilio | outputs/essay3_q4/table02.csv:12 [org_name] | MATCH |
| 131 | 2 | Treated parent CIKs by treatment clause | 1447669 | Clause 1 events | 2 | 2 | outputs/essay3_q4/table02.csv:12 [treated_events_clause1] | MATCH |
| 132 | 2 | Treated parent CIKs by treatment clause | 1447669 | Clause 2 events | 0 | 0 | outputs/essay3_q4/table02.csv:12 [treated_events_clause2] | MATCH |
| 133 | 2 | Treated parent CIKs by treatment clause | 1447669 | Treated events | 2 | 2 | outputs/essay3_q4/table02.csv:12 [treated_events] | MATCH |
| 134 | 2 | Treated parent CIKs by treatment clause | 1447669 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:12 [control_events_same_cik] | MATCH |
| 135 | 2 | Treated parent CIKs by treatment clause | 1632127 | CIK | 1632127 | 1632127 | outputs/essay3_q4/table02.csv:13 [final_cik] | MATCH |
| 136 | 2 | Treated parent CIKs by treatment clause | 1632127 | Name | Cable One, Inc. | Cable One, Inc. | outputs/essay3_q4/table02.csv:13 [org_name] | MATCH |
| 137 | 2 | Treated parent CIKs by treatment clause | 1632127 | Clause 1 events | 2 | 2 | outputs/essay3_q4/table02.csv:13 [treated_events_clause1] | MATCH |
| 138 | 2 | Treated parent CIKs by treatment clause | 1632127 | Clause 2 events | 0 | 0 | outputs/essay3_q4/table02.csv:13 [treated_events_clause2] | MATCH |
| 139 | 2 | Treated parent CIKs by treatment clause | 1632127 | Treated events | 2 | 2 | outputs/essay3_q4/table02.csv:13 [treated_events] | MATCH |
| 140 | 2 | Treated parent CIKs by treatment clause | 1632127 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:13 [control_events_same_cik] | MATCH |
| 141 | 2 | Treated parent CIKs by treatment clause | 1702780 | CIK | 1702780 | 1702780 | outputs/essay3_q4/table02.csv:14 [final_cik] | MATCH |
| 142 | 2 | Treated parent CIKs by treatment clause | 1702780 | Name | Altice USA | Altice USA | outputs/essay3_q4/table02.csv:14 [org_name] | MATCH |
| 143 | 2 | Treated parent CIKs by treatment clause | 1702780 | Clause 1 events | 0 | 0 | outputs/essay3_q4/table02.csv:14 [treated_events_clause1] | MATCH |
| 144 | 2 | Treated parent CIKs by treatment clause | 1702780 | Clause 2 events | 2 | 2 | outputs/essay3_q4/table02.csv:14 [treated_events_clause2] | MATCH |
| 145 | 2 | Treated parent CIKs by treatment clause | 1702780 | Treated events | 2 | 2 | outputs/essay3_q4/table02.csv:14 [treated_events] | MATCH |
| 146 | 2 | Treated parent CIKs by treatment clause | 1702780 | Control events on the same CIK | 0 | 0 | outputs/essay3_q4/table02.csv:14 [control_events_same_cik] | MATCH |
| 147 | 2 | Treated parent CIKs by treatment clause | Total | Clause 1 events | 70 | 70 | outputs/essay3_q4/table02.csv:2 [treated_events_clause1]; outputs/essay3_q4/table02.csv:3 [treated_events_clause1]; outputs/essay3_q4/table02.csv:4 [treated_events_clause1]; +10 more (ARITH: sum of clause 1) | MATCH |
| 148 | 2 | Treated parent CIKs by treatment clause | Total | Clause 2 events | 39 | 39 | outputs/essay3_q4/table02.csv:2 [treated_events_clause2]; outputs/essay3_q4/table02.csv:3 [treated_events_clause2]; outputs/essay3_q4/table02.csv:4 [treated_events_clause2]; +10 more (ARITH: sum of clause 2) | MATCH |
| 149 | 2 | Treated parent CIKs by treatment clause | Total | Treated events | 109 | 109 | outputs/essay3_q4/table02.csv:2 [treated_events]; outputs/essay3_q4/table02.csv:3 [treated_events]; outputs/essay3_q4/table02.csv:4 [treated_events]; +10 more (ARITH: sum of treated) | MATCH |
| 150 | 2 | Treated parent CIKs by treatment clause | Total | Control events on the same CIK | 6 | 6 | outputs/essay3_q4/table02.csv:2 [control_events_same_cik]; outputs/essay3_q4/table02.csv:3 [control_events_same_cik]; outputs/essay3_q4/table02.csv:4 [control_events_same_cik]; +10 more (ARITH: sum of control on treated CIKs) | MATCH |
| 151 | 2 | Cluster structure | T-Mobile USA, Inc. share of treated events | Value | 26 | 26 | outputs/essay3_q4/table02.csv:2 [treated_events] | MATCH |
| 152 | 2 | Cluster structure | T-Mobile USA, Inc. and Sprint Corporation share of | Value | 109 | 109 | outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] | MATCH |
| 153 | 2 | Cluster structure | T-Mobile USA, Inc. share of treated events | Value | 23.9 | 0.238532 | outputs/essay3_q4/table02.csv:2 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: T-Mobile treated events / treated) | ROUNDING OK |
| 154 | 2 | Cluster structure | T-Mobile USA, Inc. and Sprint Corporation share of | Value | 38 | 38 | outputs/essay3_q4/table02.csv:2 [treated_events]; outputs/essay3_q4/table02.csv:4 [treated_events] (ARITH: T-Mobile + Sprint treated events) | MATCH |
| 155 | 2 | Cluster structure | T-Mobile USA, Inc. and Sprint Corporation share of | Value | 34.9 | 0.348624 | outputs/essay3_q4/table02.csv:2 [treated_events]; outputs/essay3_q4/table02.csv:4 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: (T-Mobile + Sprint) / treated) | ROUNDING OK |
| 156 | 2 | Cluster structure | Clusters with both treated and control events | Value | AT&T | AT&T | outputs/essay3_q4/table02.csv:3 [org_name] | MATCH |
| 157 | 2 | Cluster structure | Clusters with both treated and control events | Value | Verizon | Verizon | outputs/essay3_q4/table02.csv:5 [org_name] | MATCH |
| 158 | 2 | Cluster structure | Clusters with both treated and control events | Value | Comcast Cable Communications LLC | Comcast Cable Communications LLC | outputs/essay3_q4/table02.csv:6 [org_name] | MATCH |
| 159 | 2 | Cluster structure | Parent CIKs (G) | Value | 119 | 119 | outputs/essay3_v4/f1_ladder.csv:2 [G] | MATCH |
| 160 | 2 | Cluster structure | Clusters with a treated event (G1) | Value | 13 | 13 | outputs/essay3_v4/f1_ladder.csv:2 [G1] | MATCH |
| 161 | 2 | Cluster structure | Effective number of clusters (G*) | Value | 24.5 | 24.5 | outputs/essay3_v4/f1_ladder.csv:2 [G_star] | MATCH |
| 162 | 2 | Cluster structure | Coefficient of variation of cluster size | Value | 2.328 | 2.328 | outputs/essay3_v4/f1_ladder.csv:2 [cluster_size_cv] | MATCH |
| 163 | 2 | Cluster structure | Single-event clusters | Value | 61 | 61 | outputs/essay3_appendix/descriptive_counts.csv:7 [value] | MATCH |
| 164 | 2 | Cluster structure | Largest cluster | Value | Intuit, Inc. | Intuit, Inc. | outputs/essay3_appendix/descriptive_counts.csv:8 [value] | MATCH |
| 165 | 2 | Cluster structure | Largest cluster, events (share of all events) | Value | 78 | 78 | outputs/essay3_appendix/descriptive_counts.csv:9 [value] | MATCH |
| 166 | 2 | Cluster structure | Largest cluster, events (share of all events) | Value | 19.3 | 19.3 | outputs/essay3_appendix/descriptive_counts.csv:10 [value] | MATCH |
| 167 | 2 | Cluster structure | T-Mobile USA, Inc. share of treated events | Cluster statistic | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 168 | 2 | Cluster structure | T-Mobile USA, Inc. and Sprint Corporation share of | Cluster statistic | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 169 | 2 | Cluster structure | T-Mobile USA, Inc. and Sprint Corporation share of | Cluster statistic | Sprint Corporation | Sprint Corporation | outputs/essay3_q4/table02.csv:4 [org_name] | MATCH |
| 170 | 2 | note | note |  | AT&T | AT&T | outputs/essay3_q4/table02.csv:3 [org_name] | MATCH |
| 171 | 2 | note | note |  | Sprint Corporation | Sprint Corporation | outputs/essay3_q4/table02.csv:4 [org_name] | MATCH |
| 172 | 2 | note | note |  | Comcast Cable Communications LLC | Comcast Cable Communications LLC | outputs/essay3_q4/table02.csv:6 [org_name] | MATCH |
| 173 | 2 | note | note |  | 8 | 8 | outputs/essay3_q4/table02.csv:2 [final_cik]; outputs/essay3_q4/table02.csv:3 [final_cik]; outputs/essay3_q4/table02.csv:4 [final_cik]; +5 more (ARITH: CIKs with clause 1 events) | MATCH |
| 174 | 2 | note | note |  | 8 | 8 | outputs/essay3_q4/table02.csv:3 [final_cik]; outputs/essay3_q4/table02.csv:4 [final_cik]; outputs/essay3_q4/table02.csv:6 [final_cik]; +5 more (ARITH: CIKs with clause 2 events) | MATCH |
| 175 | 2 | note | note |  | 3 | 3 | outputs/essay3_q4/table02.csv:3 [final_cik]; outputs/essay3_q4/table02.csv:4 [final_cik]; outputs/essay3_q4/table02.csv:6 [final_cik] (ARITH: CIKs with both) | MATCH |
| 176 | 2 | note | note |  | DISH Network, LLC | DISH Network, LLC | outputs/essay3_q4/table02.csv:11 [org_name] | MATCH |
| 177 | 2 | note | note |  | July 1, 2020 | 2020-07-01 | Data/processed/rebuild_v4/CANONICAL_V4.csv:590 [treatment_evidence] | MATCH |
| 178 | 2 | note | note |  | 2 | 2 | outputs/essay3_q4/table02.csv:11 [treated_events] | MATCH |
| 179 | 2 | note | note |  | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 180 | 2 | note | note |  | Sprint Corporation | Sprint Corporation | outputs/essay3_q4/table02.csv:4 [org_name] | MATCH |
| 181 | 2 | note | note |  | 12 | 12.0 | outputs/essay3_v4/e_ledger.csv:11 [treated_corporate_families] | MATCH |
| 182 | 3 | (single panel) | HACK | Treated n | 64 | 64 | outputs/essay3_q4/table03.csv:2 [treated_events] | MATCH |
| 183 | 3 | (single panel) | HACK | Control n | 225 | 225 | outputs/essay3_q4/table03.csv:2 [control_events] | MATCH |
| 184 | 3 | (single panel) | HACK | Breach type | HACK | HACK | outputs/essay3_q4/table03.csv:2 [breach_type] | MATCH |
| 185 | 3 | (single panel) | HACK | Treated % | 58.7 | 0.587156 | outputs/essay3_q4/table03.csv:2 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | ROUNDING OK |
| 186 | 3 | (single panel) | HACK | Control % | 76.0 | 0.760135 | outputs/essay3_q4/table03.csv:2 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 187 | 3 | (single panel) | INSD | Treated n | 22 | 22 | outputs/essay3_q4/table03.csv:3 [treated_events] | MATCH |
| 188 | 3 | (single panel) | INSD | Control n | 25 | 25 | outputs/essay3_q4/table03.csv:3 [control_events] | MATCH |
| 189 | 3 | (single panel) | INSD | Breach type | INSD | INSD | outputs/essay3_q4/table03.csv:3 [breach_type] | MATCH |
| 190 | 3 | (single panel) | INSD | Treated % | 20.2 | 0.201835 | outputs/essay3_q4/table03.csv:3 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | ROUNDING OK |
| 191 | 3 | (single panel) | INSD | Control % | 8.4 | 0.0844595 | outputs/essay3_q4/table03.csv:3 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 192 | 3 | (single panel) | PHYS | Treated n | 12 | 12 | outputs/essay3_q4/table03.csv:4 [treated_events] | MATCH |
| 193 | 3 | (single panel) | PHYS | Control n | 4 | 4 | outputs/essay3_q4/table03.csv:4 [control_events] | MATCH |
| 194 | 3 | (single panel) | PHYS | Breach type | PHYS | PHYS | outputs/essay3_q4/table03.csv:4 [breach_type] | MATCH |
| 195 | 3 | (single panel) | PHYS | Treated % | 11.0 | 0.110092 | outputs/essay3_q4/table03.csv:4 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | ROUNDING OK |
| 196 | 3 | (single panel) | PHYS | Control % | 1.4 | 0.0135135 | outputs/essay3_q4/table03.csv:4 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 197 | 3 | (single panel) | PORT | Treated n | 5 | 5 | outputs/essay3_q4/table03.csv:5 [treated_events] | MATCH |
| 198 | 3 | (single panel) | PORT | Control n | 21 | 21 | outputs/essay3_q4/table03.csv:5 [control_events] | MATCH |
| 199 | 3 | (single panel) | PORT | Breach type | PORT | PORT | outputs/essay3_q4/table03.csv:5 [breach_type] | MATCH |
| 200 | 3 | (single panel) | PORT | Treated % | 4.6 | 0.0458716 | outputs/essay3_q4/table03.csv:5 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | ROUNDING OK |
| 201 | 3 | (single panel) | PORT | Control % | 7.1 | 0.0709459 | outputs/essay3_q4/table03.csv:5 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 202 | 3 | (single panel) | HACK+INSD | Treated n | 3 | 3 | outputs/essay3_q4/table03.csv:6 [treated_events] | MATCH |
| 203 | 3 | (single panel) | HACK+INSD | Control n | 2 | 2 | outputs/essay3_q4/table03.csv:6 [control_events] | MATCH |
| 204 | 3 | (single panel) | HACK+INSD | Breach type | HACK+INSD | HACK+INSD | outputs/essay3_q4/table03.csv:6 [breach_type] | MATCH |
| 205 | 3 | (single panel) | HACK+INSD | Treated % | 2.8 | 0.0275229 | outputs/essay3_q4/table03.csv:6 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | ROUNDING OK |
| 206 | 3 | (single panel) | HACK+INSD | Control % | 0.7 | 0.00675676 | outputs/essay3_q4/table03.csv:6 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 207 | 3 | (single panel) | DISC | Treated n | 2 | 2 | outputs/essay3_q4/table03.csv:7 [treated_events] | MATCH |
| 208 | 3 | (single panel) | DISC | Control n | 16 | 16 | outputs/essay3_q4/table03.csv:7 [control_events] | MATCH |
| 209 | 3 | (single panel) | DISC | Breach type | DISC | DISC | outputs/essay3_q4/table03.csv:7 [breach_type] | MATCH |
| 210 | 3 | (single panel) | DISC | Treated % | 1.8 | 0.0183486 | outputs/essay3_q4/table03.csv:7 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | ROUNDING OK |
| 211 | 3 | (single panel) | DISC | Control % | 5.4 | 0.0540541 | outputs/essay3_q4/table03.csv:7 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 212 | 3 | (single panel) | HACK+PORT | Treated n | 1 | 1 | outputs/essay3_q4/table03.csv:8 [treated_events] | MATCH |
| 213 | 3 | (single panel) | HACK+PORT | Control n | 1 | 1 | outputs/essay3_q4/table03.csv:8 [control_events] | MATCH |
| 214 | 3 | (single panel) | HACK+PORT | Breach type | HACK+PORT | HACK+PORT | outputs/essay3_q4/table03.csv:8 [breach_type] | MATCH |
| 215 | 3 | (single panel) | HACK+PORT | Treated % | 0.9 | 0.00917431 | outputs/essay3_q4/table03.csv:8 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | ROUNDING OK |
| 216 | 3 | (single panel) | HACK+PORT | Control % | 0.3 | 0.00337838 | outputs/essay3_q4/table03.csv:8 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 217 | 3 | (single panel) | DISC+HACK | Treated n | 0 | 0 | outputs/essay3_q4/table03.csv:9 [treated_events] | MATCH |
| 218 | 3 | (single panel) | DISC+HACK | Control n | 2 | 2 | outputs/essay3_q4/table03.csv:9 [control_events] | MATCH |
| 219 | 3 | (single panel) | DISC+HACK | Breach type | DISC+HACK | DISC+HACK | outputs/essay3_q4/table03.csv:9 [breach_type] | MATCH |
| 220 | 3 | (single panel) | DISC+HACK | Treated % | 0.0 | 0 | outputs/essay3_q4/table03.csv:9 [treated_events]; outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] (ARITH: treated events of this type / treated events) | MATCH |
| 221 | 3 | (single panel) | DISC+HACK | Control % | 0.7 | 0.00675676 | outputs/essay3_q4/table03.csv:9 [control_events]; outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] (ARITH: control events of this type / control events) | ROUNDING OK |
| 222 | 3 | (single panel) | Total | Treated n | 109 | 109 | outputs/essay3_q4/table03.csv:2 [treated_events]; outputs/essay3_q4/table03.csv:3 [treated_events]; outputs/essay3_q4/table03.csv:4 [treated_events]; +5 more (ARITH: sum of treated counts) | MATCH |
| 223 | 3 | (single panel) | Total | Control n | 296 | 296 | outputs/essay3_q4/table03.csv:2 [control_events]; outputs/essay3_q4/table03.csv:3 [control_events]; outputs/essay3_q4/table03.csv:4 [control_events]; +5 more (ARITH: sum of control counts) | MATCH |
| 224 | 3 | (single panel) | Total | Treated % | 100.0 | 1 | outputs/essay3_q4/table03.csv:2 [treated_events]; outputs/essay3_q4/table03.csv:3 [treated_events]; outputs/essay3_q4/table03.csv:4 [treated_events]; +5 more (ARITH: treated counts / treated total) | MATCH |
| 225 | 3 | (single panel) | Total | Control % | 100.0 | 1 | outputs/essay3_q4/table03.csv:2 [control_events]; outputs/essay3_q4/table03.csv:3 [control_events]; outputs/essay3_q4/table03.csv:4 [control_events]; +5 more (ARITH: control counts / control total) | MATCH |
| 226 | 3 | note | note |  | 405 | 405 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"] | MATCH |
| 227 | 3 | note | note |  | 109 | 109 | outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] | MATCH |
| 228 | 3 | note | note |  | 296 | 296 | outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] | MATCH |
| 229 | 4 | Covariates | Prior breaches in the past year | Treated M (SD) | 1.66 | 1.66055 | outputs/essay3_q4/table04.csv:4 [mean] | ROUNDING OK |
| 230 | 4 | Covariates | Prior breaches in the past year | Treated M (SD) | 2.10 | 2.09594 | outputs/essay3_q4/table04.csv:4 [sd] | ROUNDING OK |
| 231 | 4 | Covariates | Prior breaches in the past year | Control M (SD) | 4.16 | 4.155405 | outputs/essay3_q4/table04.csv:5 [mean] | ROUNDING OK |
| 232 | 4 | Covariates | Prior breaches in the past year | Control M (SD) | 7.37 | 7.373533 | outputs/essay3_q4/table04.csv:5 [sd] | ROUNDING OK |
| 233 | 4 | Covariates | Prior breaches in the past year | Standardized difference | −0.46 | -0.460269 | outputs/essay3_q4/table04.csv:4 [std_diff] | ROUNDING OK |
| 234 | 4 | Covariates | Health information breached | Treated M (SD) | 0.018 | 0.018349 | outputs/essay3_q4/table04.csv:6 [mean] | ROUNDING OK |
| 235 | 4 | Covariates | Health information breached | Treated M (SD) | 0.135 | 0.134829 | outputs/essay3_q4/table04.csv:6 [sd] | ROUNDING OK |
| 236 | 4 | Covariates | Health information breached | Control M (SD) | 0.081 | 0.081081 | outputs/essay3_q4/table04.csv:7 [mean] | ROUNDING OK |
| 237 | 4 | Covariates | Health information breached | Control M (SD) | 0.273 | 0.273422 | outputs/essay3_q4/table04.csv:7 [sd] | ROUNDING OK |
| 238 | 4 | Covariates | Health information breached | Standardized difference | −0.29 | -0.291011 | outputs/essay3_q4/table04.csv:6 [std_diff] | ROUNDING OK |
| 239 | 4 | Covariates | Firm size (log total assets) | Treated M (SD) | 11.58 | 11.576185 | outputs/essay3_q4/table04.csv:8 [mean] | ROUNDING OK |
| 240 | 4 | Covariates | Firm size (log total assets) | Treated M (SD) | 1.21 | 1.212418 | outputs/essay3_q4/table04.csv:8 [sd] | ROUNDING OK |
| 241 | 4 | Covariates | Firm size (log total assets) | Control M (SD) | 9.69 | 9.694533 | outputs/essay3_q4/table04.csv:9 [mean] | ROUNDING OK |
| 242 | 4 | Covariates | Firm size (log total assets) | Control M (SD) | 1.38 | 1.384931 | outputs/essay3_q4/table04.csv:9 [sd] | ROUNDING OK |
| 243 | 4 | Covariates | Firm size (log total assets) | Standardized difference | 1.45 | 1.445717 | outputs/essay3_q4/table04.csv:8 [std_diff] | ROUNDING OK |
| 244 | 4 | Covariates | Leverage (total liabilities / total assets) | Treated M (SD) | 0.725 | 0.72515 | outputs/essay3_q4/table04.csv:10 [mean] | ROUNDING OK |
| 245 | 4 | Covariates | Leverage (total liabilities / total assets) | Treated M (SD) | 0.163 | 0.162974 | outputs/essay3_q4/table04.csv:10 [sd] | ROUNDING OK |
| 246 | 4 | Covariates | Leverage (total liabilities / total assets) | Control M (SD) | 0.628 | 0.627834 | outputs/essay3_q4/table04.csv:11 [mean] | ROUNDING OK |
| 247 | 4 | Covariates | Leverage (total liabilities / total assets) | Control M (SD) | 0.232 | 0.232017 | outputs/essay3_q4/table04.csv:11 [sd] | ROUNDING OK |
| 248 | 4 | Covariates | Leverage (total liabilities / total assets) | Standardized difference | 0.49 | 0.485386 | outputs/essay3_q4/table04.csv:10 [std_diff] | ROUNDING OK |
| 249 | 4 | Covariates | Return on assets (net income / total assets) | Treated M (SD) | 0.022 | 0.022199 | outputs/essay3_q4/table04.csv:12 [mean] | ROUNDING OK |
| 250 | 4 | Covariates | Return on assets (net income / total assets) | Treated M (SD) | 0.047 | 0.047124 | outputs/essay3_q4/table04.csv:12 [sd] | ROUNDING OK |
| 251 | 4 | Covariates | Return on assets (net income / total assets) | Control M (SD) | 0.072 | 0.071674 | outputs/essay3_q4/table04.csv:13 [mean] | ROUNDING OK |
| 252 | 4 | Covariates | Return on assets (net income / total assets) | Control M (SD) | 0.116 | 0.115823 | outputs/essay3_q4/table04.csv:13 [sd] | ROUNDING OK |
| 253 | 4 | Covariates | Return on assets (net income / total assets) | Standardized difference | −0.56 | -0.55956 | outputs/essay3_q4/table04.csv:12 [std_diff] | ROUNDING OK |
| 254 | 4 | Covariates | Baseline executive departures per year | Treated M (SD) | 1.02 | 1.022842 | outputs/essay3_q4/table04.csv:14 [mean] | ROUNDING OK |
| 255 | 4 | Covariates | Baseline executive departures per year | Treated M (SD) | 0.89 | 0.891882 | outputs/essay3_q4/table04.csv:14 [sd] | ROUNDING OK |
| 256 | 4 | Covariates | Baseline executive departures per year | Control M (SD) | 0.93 | 0.934914 | outputs/essay3_q4/table04.csv:15 [mean] | ROUNDING OK |
| 257 | 4 | Covariates | Baseline executive departures per year | Control M (SD) | 1.06 | 1.055008 | outputs/essay3_q4/table04.csv:15 [sd] | ROUNDING OK |
| 258 | 4 | Covariates | Baseline executive departures per year | Standardized difference | 0.09 | 0.090012 | outputs/essay3_q4/table04.csv:14 [std_diff] | ROUNDING OK |
| 259 | 4 | Covariates | Prior-year market-adjusted return | Treated M (SD) | −0.022 | -0.022217 | outputs/essay3_q4/table04.csv:16 [mean] | ROUNDING OK |
| 260 | 4 | Covariates | Prior-year market-adjusted return | Treated M (SD) | 0.315 | 0.315161 | outputs/essay3_q4/table04.csv:16 [sd] | ROUNDING OK |
| 261 | 4 | Covariates | Prior-year market-adjusted return | Control M (SD) | 0.025 | 0.02464 | outputs/essay3_q4/table04.csv:17 [mean] | ROUNDING OK |
| 262 | 4 | Covariates | Prior-year market-adjusted return | Control M (SD) | 0.252 | 0.252252 | outputs/essay3_q4/table04.csv:17 [sd] | ROUNDING OK |
| 263 | 4 | Covariates | Prior-year market-adjusted return | Standardized difference | −0.16 | -0.164154 | outputs/essay3_q4/table04.csv:16 [std_diff] | ROUNDING OK |
| 264 | 4 | Common support in firm size | Range of log total assets, treated | Value | 7.74 | 7.7421 | outputs/essay3_q4/table04.csv:8 [min] | ROUNDING OK |
| 265 | 4 | Common support in firm size | Range of log total assets, treated | Value | 13.22 | 13.2206 | outputs/essay3_q4/table04.csv:8 [max] | ROUNDING OK |
| 266 | 4 | Common support in firm size | Range of log total assets, control | Value | 6.44 | 6.442 | outputs/essay3_q4/table04.csv:9 [min] | ROUNDING OK |
| 267 | 4 | Common support in firm size | Range of log total assets, control | Value | 12.81 | 12.8096 | outputs/essay3_q4/table04.csv:9 [max] | ROUNDING OK |
| 268 | 4 | Common support in firm size | Control events inside the treated range | Value | 287 | 287 | outputs/essay3_appendix/descriptive_counts.csv:17 [value] | MATCH |
| 269 | 4 | Common support in firm size | Control events inside the treated range | Value | 296 | 296 | outputs/essay3_appendix/descriptive_counts.csv:18 [value] | MATCH |
| 270 | 4 | Common support in firm size | Control events inside the treated range | Value | 97.0 | 97.0 | outputs/essay3_appendix/descriptive_counts.csv:19 [value] | MATCH |
| 271 | 4 | Common support in firm size | Treated events inside the control range | Value | 93 | 93 | outputs/essay3_appendix/descriptive_counts.csv:20 [value] | MATCH |
| 272 | 4 | Common support in firm size | Treated events inside the control range | Value | 109 | 109 | outputs/essay3_appendix/descriptive_counts.csv:21 [value] | MATCH |
| 273 | 4 | Common support in firm size | Treated events inside the control range | Value | 85.3 | 85.3 | outputs/essay3_appendix/descriptive_counts.csv:22 [value] | MATCH |
| 274 | 4 | Breach and notification dates | Breach date equals notification date | Treated | 38.5 | 0.385321 | outputs/essay3_q4/table04.csv:2 [same_day]; outputs/essay3_q4/table04.csv:2 [n] (ARITH: same_day / group events) | ROUNDING OK |
| 275 | 4 | Breach and notification dates | Breach date equals notification date | Treated | 42 | 42.0 | outputs/essay3_q4/table04.csv:2 [same_day] | MATCH |
| 276 | 4 | Breach and notification dates | Breach date equals notification date | Control | 29.1 | 0.290541 | outputs/essay3_q4/table04.csv:3 [same_day]; outputs/essay3_q4/table04.csv:3 [n] (ARITH: same_day / group events) | ROUNDING OK |
| 277 | 4 | Breach and notification dates | Breach date equals notification date | Control | 86 | 86.0 | outputs/essay3_q4/table04.csv:3 [same_day] | MATCH |
| 278 | 4 | Breach and notification dates | Days from breach to notification, median | Treated | 22 | 22.0 | outputs/essay3_q4/table04.csv:2 [lag_median] | MATCH |
| 279 | 4 | Breach and notification dates | Days from breach to notification, median | Control | 27 | 27.0 | outputs/essay3_q4/table04.csv:3 [lag_median] | MATCH |
| 280 | 4 | Breach and notification dates | Days from breach to notification, interquartile ra | Treated | 0 | 0.0 | outputs/essay3_q4/table04.csv:2 [lag_q25] | MATCH |
| 281 | 4 | Breach and notification dates | Days from breach to notification, interquartile ra | Treated | 94 | 94.0 | outputs/essay3_q4/table04.csv:2 [lag_q75] | MATCH |
| 282 | 4 | Breach and notification dates | Days from breach to notification, interquartile ra | Control | 0 | 0.0 | outputs/essay3_q4/table04.csv:3 [lag_q25] | MATCH |
| 283 | 4 | Breach and notification dates | Days from breach to notification, interquartile ra | Control | 102.5 | 102.5 | outputs/essay3_q4/table04.csv:3 [lag_q75] | MATCH |
| 284 | 4 | Breach and notification dates | Breach-anchored 180-day window closes before notif | Statistic | 180 | 180 | outputs/essay3_v4/f1_ladder.csv:4 [window] | MATCH |
| 285 | 4 | Breach and notification dates | Breach-anchored 180-day window closes before notif | Treated | 11.9 | 0.119266 | outputs/essay3_q4/table04.csv:2 [bd180_before_rd]; outputs/essay3_q4/table04.csv:2 [n] (ARITH: bd180_before_rd / group events) | ROUNDING OK |
| 286 | 4 | Breach and notification dates | Breach-anchored 180-day window closes before notif | Treated | 13 | 13.0 | outputs/essay3_q4/table04.csv:2 [bd180_before_rd] | MATCH |
| 287 | 4 | Breach and notification dates | Breach-anchored 180-day window closes before notif | Control | 14.5 | 0.14527 | outputs/essay3_q4/table04.csv:3 [bd180_before_rd]; outputs/essay3_q4/table04.csv:3 [n] (ARITH: bd180_before_rd / group events) | ROUNDING OK |
| 288 | 4 | Breach and notification dates | Breach-anchored 180-day window closes before notif | Control | 43 | 43.0 | outputs/essay3_q4/table04.csv:3 [bd180_before_rd] | MATCH |
| 289 | 4 | note | note |  | 405 | 405 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"] | MATCH |
| 290 | 4 | note | note |  | 109 | 109 | outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] | MATCH |
| 291 | 4 | note | note |  | 296 | 296 | outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] | MATCH |
| 292 | 5 | Agreement with the reference codes, by round | First round | κ | .803 | 0.8034 | outputs/essay3_q4/table05.csv:2 [kappa] | ROUNDING OK |
| 293 | 5 | Agreement with the reference codes, by round | First round | Filings scored | 80 | 80 | outputs/essay3_q4/table05.csv:2 [n] | MATCH |
| 294 | 5 | Agreement with the reference codes, by round | First round | Precision [95% CI] | .958 | 0.9583 | outputs/essay3_q4/table05.csv:2 [precision] | ROUNDING OK |
| 295 | 5 | Agreement with the reference codes, by round | First round | Recall [95% CI] | .793 | 0.7931 | outputs/essay3_q4/table05.csv:2 [recall] | ROUNDING OK |
| 296 | 5 | Agreement with the reference codes, by round | First round | κ | .707 | 0.7073 | outputs/essay3_q4/table05.csv:3 [kappa] | ROUNDING OK |
| 297 | 5 | Agreement with the reference codes, by round | First round | Filings scored | 80 | 80 | outputs/essay3_q4/table05.csv:3 [n] | MATCH |
| 298 | 5 | Agreement with the reference codes, by round | First round | Precision [95% CI] | .800 | 0.8 | outputs/essay3_q4/table05.csv:3 [precision] | MATCH |
| 299 | 5 | Agreement with the reference codes, by round | First round | Recall [95% CI] | .667 | 0.6667 | outputs/essay3_q4/table05.csv:3 [recall] | ROUNDING OK |
| 300 | 5 | Agreement with the reference codes, by round | First round | κ | .858 | 0.8582 | outputs/essay3_q4/table05.csv:4 [kappa] | ROUNDING OK |
| 301 | 5 | Agreement with the reference codes, by round | First round | Filings scored | 80 | 80 | outputs/essay3_q4/table05.csv:4 [n] | MATCH |
| 302 | 5 | Agreement with the reference codes, by round | First round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:4 [precision] | MATCH |
| 303 | 5 | Agreement with the reference codes, by round | First round | Recall [95% CI] | .786 | 0.7857 | outputs/essay3_q4/table05.csv:4 [recall] | ROUNDING OK |
| 304 | 5 | Agreement with the reference codes, by round | Second round | κ | .713 | 0.7129 | outputs/essay3_q4/table05.csv:20 [kappa] | ROUNDING OK |
| 305 | 5 | Agreement with the reference codes, by round | Second round | Filings scored | 29 | 29 | outputs/essay3_q4/table05.csv:20 [n] | MATCH |
| 306 | 5 | Agreement with the reference codes, by round | Second round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:20 [precision] | MATCH |
| 307 | 5 | Agreement with the reference codes, by round | Second round | Precision [95% CI] | .292 | 0.2924 | outputs/essay3_q4/table05.csv:20 [precision_ci95] | ROUNDING OK |
| 308 | 5 | Agreement with the reference codes, by round | Second round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:20 [precision_ci95] | MATCH |
| 309 | 5 | Agreement with the reference codes, by round | Second round | Recall [95% CI] | .600 | 0.6 | outputs/essay3_q4/table05.csv:20 [recall] | MATCH |
| 310 | 5 | Agreement with the reference codes, by round | Second round | Recall [95% CI] | .147 | 0.1466 | outputs/essay3_q4/table05.csv:20 [recall_ci95] | ROUNDING OK |
| 311 | 5 | Agreement with the reference codes, by round | Second round | Recall [95% CI] | .947 | 0.9473 | outputs/essay3_q4/table05.csv:20 [recall_ci95] | ROUNDING OK |
| 312 | 5 | Agreement with the reference codes, by round | Second round | Filings scored | 30 | 30 | outputs/essay3_q4/table05.csv:22 [n] | MATCH |
| 313 | 5 | Agreement with the reference codes, by round | Second round | κ | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:24 [kappa] | MATCH |
| 314 | 5 | Agreement with the reference codes, by round | Second round | Filings scored | 30 | 30 | outputs/essay3_q4/table05.csv:24 [n] | MATCH |
| 315 | 5 | Agreement with the reference codes, by round | Second round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:24 [precision] | MATCH |
| 316 | 5 | Agreement with the reference codes, by round | Second round | Precision [95% CI] | .664 | 0.6637 | outputs/essay3_q4/table05.csv:24 [precision_ci95] | ROUNDING OK |
| 317 | 5 | Agreement with the reference codes, by round | Second round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:24 [precision_ci95] | MATCH |
| 318 | 5 | Agreement with the reference codes, by round | Second round | Recall [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:24 [recall] | MATCH |
| 319 | 5 | Agreement with the reference codes, by round | Second round | Recall [95% CI] | .664 | 0.6637 | outputs/essay3_q4/table05.csv:24 [recall_ci95] | ROUNDING OK |
| 320 | 5 | Agreement with the reference codes, by round | Second round | Recall [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:24 [recall_ci95] | MATCH |
| 321 | 5 | Agreement with the reference codes, by round | Stratified audit | κ | .787 | 0.7874 | outputs/essay3_q4/table05.csv:27 [kappa] | ROUNDING OK |
| 322 | 5 | Agreement with the reference codes, by round | Stratified audit | Filings scored | 77 | 77 | outputs/essay3_q4/table05.csv:27 [n] | MATCH |
| 323 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .966 | 0.9655 | outputs/essay3_q4/table05.csv:27 [precision] | ROUNDING OK (tie) |
| 324 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .822 | 0.822 | outputs/essay3_q4/table05.csv:27 [precision_ci95] | MATCH |
| 325 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .999 | 0.999 | outputs/essay3_q4/table05.csv:27 [precision_ci95] | MATCH |
| 326 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .800 | 0.8 | outputs/essay3_q4/table05.csv:27 [recall] | MATCH |
| 327 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .631 | 0.631 | outputs/essay3_q4/table05.csv:27 [recall_ci95] | MATCH |
| 328 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .916 | 0.916 | outputs/essay3_q4/table05.csv:27 [recall_ci95] | MATCH |
| 329 | 5 | Agreement with the reference codes, by round | Stratified audit | κ | .530 | 0.5298 | outputs/essay3_q4/table05.csv:32 [kappa] | ROUNDING OK |
| 330 | 5 | Agreement with the reference codes, by round | Stratified audit | Filings scored | 79 | 79 | outputs/essay3_q4/table05.csv:32 [n] | MATCH |
| 331 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .571 | 0.5714 | outputs/essay3_q4/table05.csv:32 [precision] | ROUNDING OK |
| 332 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .184 | 0.184 | outputs/essay3_q4/table05.csv:32 [precision_ci95] | MATCH |
| 333 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .901 | 0.901 | outputs/essay3_q4/table05.csv:32 [precision_ci95] | MATCH |
| 334 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .571 | 0.5714 | outputs/essay3_q4/table05.csv:32 [recall] | ROUNDING OK |
| 335 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .184 | 0.184 | outputs/essay3_q4/table05.csv:32 [recall_ci95] | MATCH |
| 336 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .901 | 0.901 | outputs/essay3_q4/table05.csv:32 [recall_ci95] | MATCH |
| 337 | 5 | Agreement with the reference codes, by round | Stratified audit | κ | .746 | 0.7462 | outputs/essay3_q4/table05.csv:35 [kappa] | ROUNDING OK |
| 338 | 5 | Agreement with the reference codes, by round | Stratified audit | Filings scored | 80 | 80 | outputs/essay3_q4/table05.csv:35 [n] | MATCH |
| 339 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .818 | 0.8182 | outputs/essay3_q4/table05.csv:35 [precision] | ROUNDING OK |
| 340 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .482 | 0.482 | outputs/essay3_q4/table05.csv:35 [precision_ci95] | MATCH |
| 341 | 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .977 | 0.977 | outputs/essay3_q4/table05.csv:35 [precision_ci95] | MATCH |
| 342 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .750 | 0.75 | outputs/essay3_q4/table05.csv:35 [recall] | MATCH |
| 343 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .428 | 0.428 | outputs/essay3_q4/table05.csv:35 [recall_ci95] | MATCH |
| 344 | 5 | Agreement with the reference codes, by round | Stratified audit | Recall [95% CI] | .945 | 0.945 | outputs/essay3_q4/table05.csv:35 [recall_ci95] | MATCH |
| 345 | 5 | Agreement with the reference codes, by round | Final round | κ | .870 | 0.8696 | outputs/essay3_q4/table05.csv:40 [kappa] | ROUNDING OK |
| 346 | 5 | Agreement with the reference codes, by round | Final round | Filings scored | 30 | 30 | outputs/essay3_q4/table05.csv:40 [n] | MATCH |
| 347 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:40 [precision] | MATCH |
| 348 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | .398 | 0.3976 | outputs/essay3_q4/table05.csv:40 [precision_ci95] | ROUNDING OK |
| 349 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:40 [precision_ci95] | MATCH |
| 350 | 5 | Agreement with the reference codes, by round | Final round | Recall [95% CI] | .800 | 0.8 | outputs/essay3_q4/table05.csv:40 [recall] | MATCH |
| 351 | 5 | Agreement with the reference codes, by round | Final round | Recall [95% CI] | .284 | 0.2836 | outputs/essay3_q4/table05.csv:40 [recall_ci95] | ROUNDING OK |
| 352 | 5 | Agreement with the reference codes, by round | Final round | Recall [95% CI] | .995 | 0.9949 | outputs/essay3_q4/table05.csv:40 [recall_ci95] | ROUNDING OK |
| 353 | 5 | Agreement with the reference codes, by round | Final round | κ | .000 | 0.0 | outputs/essay3_q4/table05.csv:42 [kappa] | MATCH |
| 354 | 5 | Agreement with the reference codes, by round | Final round | Filings scored | 30 | 30 | outputs/essay3_q4/table05.csv:42 [n] | MATCH |
| 355 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | .000 | 0.0 | outputs/essay3_q4/table05.csv:42 [precision] | MATCH |
| 356 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | .000 | 0.0 | outputs/essay3_q4/table05.csv:42 [precision_ci95] | MATCH |
| 357 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | .975 | 0.975 | outputs/essay3_q4/table05.csv:42 [precision_ci95] | MATCH |
| 358 | 5 | Agreement with the reference codes, by round | Final round | κ | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:44 [kappa] | MATCH |
| 359 | 5 | Agreement with the reference codes, by round | Final round | Filings scored | 30 | 30 | outputs/essay3_q4/table05.csv:44 [n] | MATCH |
| 360 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:44 [precision] | MATCH |
| 361 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | .158 | 0.1581 | outputs/essay3_q4/table05.csv:44 [precision_ci95] | ROUNDING OK |
| 362 | 5 | Agreement with the reference codes, by round | Final round | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:44 [precision_ci95] | MATCH |
| 363 | 5 | Agreement with the reference codes, by round | Final round | Recall [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:44 [recall] | MATCH |
| 364 | 5 | Agreement with the reference codes, by round | Final round | Recall [95% CI] | .158 | 0.1581 | outputs/essay3_q4/table05.csv:44 [recall_ci95] | ROUNDING OK |
| 365 | 5 | Agreement with the reference codes, by round | Final round | Recall [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:44 [recall_ci95] | MATCH |
| 366 | 5 | Stratified audit of executive departures, by treatment group | Treated | Reference departures | 19 | 19.0 | outputs/essay3_q4/table05.csv:54 [ref_Y] | MATCH |
| 367 | 5 | Stratified audit of executive departures, by treatment group | Treated | TP | 16 | 16.0 | outputs/essay3_q4/table05.csv:54 [tp] | MATCH |
| 368 | 5 | Stratified audit of executive departures, by treatment group | Treated | FP | 0 | 0.0 | outputs/essay3_q4/table05.csv:54 [fp] | MATCH |
| 369 | 5 | Stratified audit of executive departures, by treatment group | Treated | FN | 3 | 3.0 | outputs/essay3_q4/table05.csv:54 [fn] | MATCH |
| 370 | 5 | Stratified audit of executive departures, by treatment group | Treated | Precision [95% CI] | 1.000 | 1.0 | outputs/essay3_q4/table05.csv:54 [precision] | MATCH |
| 371 | 5 | Stratified audit of executive departures, by treatment group | Treated | Precision [95% CI] | .794 | 0.794 | outputs/essay3_q4/table05.csv:54 [precision_ci95] | MATCH |
| 372 | 5 | Stratified audit of executive departures, by treatment group | Treated | Precision [95% CI] | 1.000 | 1.000 | outputs/essay3_q4/table05.csv:54 [precision_ci95] | MATCH |
| 373 | 5 | Stratified audit of executive departures, by treatment group | Treated | Recall [95% CI] | .842 | 0.8421 | outputs/essay3_q4/table05.csv:54 [recall] | ROUNDING OK |
| 374 | 5 | Stratified audit of executive departures, by treatment group | Treated | Recall [95% CI] | .604 | 0.604 | outputs/essay3_q4/table05.csv:54 [recall_ci95] | MATCH |
| 375 | 5 | Stratified audit of executive departures, by treatment group | Treated | Recall [95% CI] | .966 | 0.966 | outputs/essay3_q4/table05.csv:54 [recall_ci95] | MATCH |
| 376 | 5 | Stratified audit of executive departures, by treatment group | Control | Reference departures | 16 | 16.0 | outputs/essay3_q4/table05.csv:55 [ref_Y] | MATCH |
| 377 | 5 | Stratified audit of executive departures, by treatment group | Control | TP | 12 | 12.0 | outputs/essay3_q4/table05.csv:55 [tp] | MATCH |
| 378 | 5 | Stratified audit of executive departures, by treatment group | Control | FP | 1 | 1.0 | outputs/essay3_q4/table05.csv:55 [fp] | MATCH |
| 379 | 5 | Stratified audit of executive departures, by treatment group | Control | FN | 4 | 4.0 | outputs/essay3_q4/table05.csv:55 [fn] | MATCH |
| 380 | 5 | Stratified audit of executive departures, by treatment group | Control | Precision [95% CI] | .923 | 0.9231 | outputs/essay3_q4/table05.csv:55 [precision] | ROUNDING OK |
| 381 | 5 | Stratified audit of executive departures, by treatment group | Control | Precision [95% CI] | .640 | 0.640 | outputs/essay3_q4/table05.csv:55 [precision_ci95] | MATCH |
| 382 | 5 | Stratified audit of executive departures, by treatment group | Control | Precision [95% CI] | .998 | 0.998 | outputs/essay3_q4/table05.csv:55 [precision_ci95] | MATCH |
| 383 | 5 | Stratified audit of executive departures, by treatment group | Control | Recall [95% CI] | .750 | 0.75 | outputs/essay3_q4/table05.csv:55 [recall] | MATCH |
| 384 | 5 | Stratified audit of executive departures, by treatment group | Control | Recall [95% CI] | .476 | 0.476 | outputs/essay3_q4/table05.csv:55 [recall_ci95] | MATCH |
| 385 | 5 | Stratified audit of executive departures, by treatment group | Control | Recall [95% CI] | .927 | 0.927 | outputs/essay3_q4/table05.csv:55 [recall_ci95] | MATCH |
| 386 | 5 | note | note |  | 50 | 50 | outputs/essay3_q4/table05.csv:2 [round] | MATCH |
| 387 | 5 | note | note |  | 30 | 30 | outputs/essay3_q4/table05.csv:2 [round] | MATCH |
| 388 | 5 | note | note |  | 40 | 40 | outputs/essay3_q4/table05.csv:27 [round] | MATCH |
| 389 | 5 | note | note |  | 40 | 40 | outputs/essay3_q4/table05.csv:27 [round] | MATCH |
| 390 | 5 | note | note |  | 3 | 3.0 | outputs/essay3_q4/table05.csv:27 [excluded_unclear] | MATCH |
| 391 | 6 | Item 5.02 filings that report no executive departure | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/table06.csv:2 [window] | MATCH |
| 392 | 6 | Events with each kind of filing, by window and group | 30 | N | 109 | 109 | outputs/essay3_q4/table06.csv:2 [n] | MATCH |
| 393 | 6 | Events with each kind of filing, by window and group | 30 | Any Item 5.02 filing | 26 | 26 | outputs/essay3_q4/table06.csv:2 [any_502] | MATCH |
| 394 | 6 | Events with each kind of filing, by window and group | 30 | Any Item 5.02 filing | 23.9 | 0.238532 | outputs/essay3_q4/table06.csv:2 [any_502]; outputs/essay3_q4/table06.csv:2 [n] (ARITH: any_502 / group events) | ROUNDING OK |
| 395 | 6 | Events with each kind of filing, by window and group | 30 | Executive departure | 4 | 4 | outputs/essay3_q4/table06.csv:2 [exec_departure] | MATCH |
| 396 | 6 | Events with each kind of filing, by window and group | 30 | Executive departure | 3.7 | 0.0366972 | outputs/essay3_q4/table06.csv:2 [exec_departure]; outputs/essay3_q4/table06.csv:2 [n] (ARITH: exec_departure / group events) | ROUNDING OK |
| 397 | 6 | Events with each kind of filing, by window and group | 30 | Chief executive departure | 0 | 0 | outputs/essay3_q4/table06.csv:2 [ceo_departure] | MATCH |
| 398 | 6 | Events with each kind of filing, by window and group | 30 | Chief executive departure | 0.0 | 0 | outputs/essay3_q4/table06.csv:2 [ceo_departure]; outputs/essay3_q4/table06.csv:2 [n] (ARITH: ceo_departure / group events) | MATCH |
| 399 | 6 | Events with each kind of filing, by window and group | 30 | Director-only departure | 8 | 8 | outputs/essay3_q4/table06.csv:2 [director_only] | MATCH |
| 400 | 6 | Events with each kind of filing, by window and group | 30 | Director-only departure | 7.3 | 0.0733945 | outputs/essay3_q4/table06.csv:2 [director_only]; outputs/essay3_q4/table06.csv:2 [n] (ARITH: director_only / group events) | ROUNDING OK |
| 401 | 6 | Item 5.02 filings that report no executive departure | 30 | Filing, no executive departure | 22 | 22 | outputs/essay3_q4/table06.csv:2 [filing_no_exec] | MATCH |
| 402 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 20.2 | 0.201835 | outputs/essay3_q4/table06.csv:2 [filing_no_exec]; outputs/essay3_q4/table06.csv:2 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 403 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 22 | 22 | outputs/essay3_q4/table06.csv:2 [filing_no_exec] | MATCH |
| 404 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 109 | 109 | outputs/essay3_q4/table06.csv:2 [n] | MATCH |
| 405 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 84.6 | 0.846154 | outputs/essay3_q4/table06.csv:2 [filing_no_exec]; outputs/essay3_q4/table06.csv:2 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 406 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 22 | 22 | outputs/essay3_q4/table06.csv:2 [filing_no_exec] | MATCH |
| 407 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 26 | 26 | outputs/essay3_q4/table06.csv:2 [any_502] | MATCH |
| 408 | 6 | Item 5.02 filings that report no executive departure | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/table06.csv:3 [window] | MATCH |
| 409 | 6 | Events with each kind of filing, by window and group | 30 | N | 296 | 296 | outputs/essay3_q4/table06.csv:3 [n] | MATCH |
| 410 | 6 | Events with each kind of filing, by window and group | 30 | Any Item 5.02 filing | 40 | 40 | outputs/essay3_q4/table06.csv:3 [any_502] | MATCH |
| 411 | 6 | Events with each kind of filing, by window and group | 30 | Any Item 5.02 filing | 13.5 | 0.135135 | outputs/essay3_q4/table06.csv:3 [any_502]; outputs/essay3_q4/table06.csv:3 [n] (ARITH: any_502 / group events) | ROUNDING OK |
| 412 | 6 | Events with each kind of filing, by window and group | 30 | Executive departure | 13 | 13 | outputs/essay3_q4/table06.csv:3 [exec_departure] | MATCH |
| 413 | 6 | Events with each kind of filing, by window and group | 30 | Executive departure | 4.4 | 0.0439189 | outputs/essay3_q4/table06.csv:3 [exec_departure]; outputs/essay3_q4/table06.csv:3 [n] (ARITH: exec_departure / group events) | ROUNDING OK |
| 414 | 6 | Events with each kind of filing, by window and group | 30 | Chief executive departure | 1 | 1 | outputs/essay3_q4/table06.csv:3 [ceo_departure] | MATCH |
| 415 | 6 | Events with each kind of filing, by window and group | 30 | Chief executive departure | 0.3 | 0.00337838 | outputs/essay3_q4/table06.csv:3 [ceo_departure]; outputs/essay3_q4/table06.csv:3 [n] (ARITH: ceo_departure / group events) | ROUNDING OK |
| 416 | 6 | Events with each kind of filing, by window and group | 30 | Director-only departure | 4 | 4 | outputs/essay3_q4/table06.csv:3 [director_only] | MATCH |
| 417 | 6 | Events with each kind of filing, by window and group | 30 | Director-only departure | 1.4 | 0.0135135 | outputs/essay3_q4/table06.csv:3 [director_only]; outputs/essay3_q4/table06.csv:3 [n] (ARITH: director_only / group events) | ROUNDING OK |
| 418 | 6 | Item 5.02 filings that report no executive departure | 30 | Filing, no executive departure | 27 | 27 | outputs/essay3_q4/table06.csv:3 [filing_no_exec] | MATCH |
| 419 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 9.1 | 0.0912162 | outputs/essay3_q4/table06.csv:3 [filing_no_exec]; outputs/essay3_q4/table06.csv:3 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 420 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 27 | 27 | outputs/essay3_q4/table06.csv:3 [filing_no_exec] | MATCH |
| 421 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 296 | 296 | outputs/essay3_q4/table06.csv:3 [n] | MATCH |
| 422 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 67.5 | 0.675 | outputs/essay3_q4/table06.csv:3 [filing_no_exec]; outputs/essay3_q4/table06.csv:3 [any_502] (ARITH: filing, no executive departure / events with a filing) | MATCH |
| 423 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 27 | 27 | outputs/essay3_q4/table06.csv:3 [filing_no_exec] | MATCH |
| 424 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 40 | 40 | outputs/essay3_q4/table06.csv:3 [any_502] | MATCH |
| 425 | 6 | Item 5.02 filings that report no executive departure | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/table06.csv:4 [window] | MATCH |
| 426 | 6 | Item 5.02 filings that report no executive departure | 30 | Filing, no executive departure | 49 | 49 | outputs/essay3_q4/table06.csv:4 [filing_no_exec] | MATCH |
| 427 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 12.1 | 0.120988 | outputs/essay3_q4/table06.csv:4 [filing_no_exec]; outputs/essay3_q4/table06.csv:4 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 428 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 49 | 49 | outputs/essay3_q4/table06.csv:4 [filing_no_exec] | MATCH |
| 429 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of all events | 405 | 405 | outputs/essay3_q4/table06.csv:4 [n] | MATCH |
| 430 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 74.2 | 0.742424 | outputs/essay3_q4/table06.csv:4 [filing_no_exec]; outputs/essay3_q4/table06.csv:4 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 431 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 49 | 49 | outputs/essay3_q4/table06.csv:4 [filing_no_exec] | MATCH |
| 432 | 6 | Item 5.02 filings that report no executive departure | 30 | Share of events with a filing | 66 | 66 | outputs/essay3_q4/table06.csv:4 [any_502] | MATCH |
| 433 | 6 | Item 5.02 filings that report no executive departure | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/table06.csv:5 [window] | MATCH |
| 434 | 6 | Events with each kind of filing, by window and group | 90 | N | 109 | 109 | outputs/essay3_q4/table06.csv:5 [n] | MATCH |
| 435 | 6 | Events with each kind of filing, by window and group | 90 | Any Item 5.02 filing | 56 | 56 | outputs/essay3_q4/table06.csv:5 [any_502] | MATCH |
| 436 | 6 | Events with each kind of filing, by window and group | 90 | Any Item 5.02 filing | 51.4 | 0.513761 | outputs/essay3_q4/table06.csv:5 [any_502]; outputs/essay3_q4/table06.csv:5 [n] (ARITH: any_502 / group events) | ROUNDING OK |
| 437 | 6 | Events with each kind of filing, by window and group | 90 | Executive departure | 11 | 11 | outputs/essay3_q4/table06.csv:5 [exec_departure] | MATCH |
| 438 | 6 | Events with each kind of filing, by window and group | 90 | Executive departure | 10.1 | 0.100917 | outputs/essay3_q4/table06.csv:5 [exec_departure]; outputs/essay3_q4/table06.csv:5 [n] (ARITH: exec_departure / group events) | ROUNDING OK |
| 439 | 6 | Events with each kind of filing, by window and group | 90 | Chief executive departure | 3 | 3 | outputs/essay3_q4/table06.csv:5 [ceo_departure] | MATCH |
| 440 | 6 | Events with each kind of filing, by window and group | 90 | Chief executive departure | 2.8 | 0.0275229 | outputs/essay3_q4/table06.csv:5 [ceo_departure]; outputs/essay3_q4/table06.csv:5 [n] (ARITH: ceo_departure / group events) | ROUNDING OK |
| 441 | 6 | Events with each kind of filing, by window and group | 90 | Director-only departure | 18 | 18 | outputs/essay3_q4/table06.csv:5 [director_only] | MATCH |
| 442 | 6 | Events with each kind of filing, by window and group | 90 | Director-only departure | 16.5 | 0.165138 | outputs/essay3_q4/table06.csv:5 [director_only]; outputs/essay3_q4/table06.csv:5 [n] (ARITH: director_only / group events) | ROUNDING OK |
| 443 | 6 | Item 5.02 filings that report no executive departure | 90 | Filing, no executive departure | 45 | 45 | outputs/essay3_q4/table06.csv:5 [filing_no_exec] | MATCH |
| 444 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 41.3 | 0.412844 | outputs/essay3_q4/table06.csv:5 [filing_no_exec]; outputs/essay3_q4/table06.csv:5 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 445 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 45 | 45 | outputs/essay3_q4/table06.csv:5 [filing_no_exec] | MATCH |
| 446 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 109 | 109 | outputs/essay3_q4/table06.csv:5 [n] | MATCH |
| 447 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 80.4 | 0.803571 | outputs/essay3_q4/table06.csv:5 [filing_no_exec]; outputs/essay3_q4/table06.csv:5 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 448 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 45 | 45 | outputs/essay3_q4/table06.csv:5 [filing_no_exec] | MATCH |
| 449 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 56 | 56 | outputs/essay3_q4/table06.csv:5 [any_502] | MATCH |
| 450 | 6 | Item 5.02 filings that report no executive departure | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/table06.csv:6 [window] | MATCH |
| 451 | 6 | Events with each kind of filing, by window and group | 90 | N | 296 | 296 | outputs/essay3_q4/table06.csv:6 [n] | MATCH |
| 452 | 6 | Events with each kind of filing, by window and group | 90 | Any Item 5.02 filing | 123 | 123 | outputs/essay3_q4/table06.csv:6 [any_502] | MATCH |
| 453 | 6 | Events with each kind of filing, by window and group | 90 | Any Item 5.02 filing | 41.6 | 0.415541 | outputs/essay3_q4/table06.csv:6 [any_502]; outputs/essay3_q4/table06.csv:6 [n] (ARITH: any_502 / group events) | ROUNDING OK |
| 454 | 6 | Events with each kind of filing, by window and group | 90 | Executive departure | 43 | 43 | outputs/essay3_q4/table06.csv:6 [exec_departure] | MATCH |
| 455 | 6 | Events with each kind of filing, by window and group | 90 | Executive departure | 14.5 | 0.14527 | outputs/essay3_q4/table06.csv:6 [exec_departure]; outputs/essay3_q4/table06.csv:6 [n] (ARITH: exec_departure / group events) | ROUNDING OK |
| 456 | 6 | Events with each kind of filing, by window and group | 90 | Chief executive departure | 8 | 8 | outputs/essay3_q4/table06.csv:6 [ceo_departure] | MATCH |
| 457 | 6 | Events with each kind of filing, by window and group | 90 | Chief executive departure | 2.7 | 0.027027 | outputs/essay3_q4/table06.csv:6 [ceo_departure]; outputs/essay3_q4/table06.csv:6 [n] (ARITH: ceo_departure / group events) | ROUNDING OK |
| 458 | 6 | Events with each kind of filing, by window and group | 90 | Director-only departure | 20 | 20 | outputs/essay3_q4/table06.csv:6 [director_only] | MATCH |
| 459 | 6 | Events with each kind of filing, by window and group | 90 | Director-only departure | 6.8 | 0.0675676 | outputs/essay3_q4/table06.csv:6 [director_only]; outputs/essay3_q4/table06.csv:6 [n] (ARITH: director_only / group events) | ROUNDING OK |
| 460 | 6 | Item 5.02 filings that report no executive departure | 90 | Filing, no executive departure | 80 | 80 | outputs/essay3_q4/table06.csv:6 [filing_no_exec] | MATCH |
| 461 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 27.0 | 0.27027 | outputs/essay3_q4/table06.csv:6 [filing_no_exec]; outputs/essay3_q4/table06.csv:6 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 462 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 80 | 80 | outputs/essay3_q4/table06.csv:6 [filing_no_exec] | MATCH |
| 463 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 296 | 296 | outputs/essay3_q4/table06.csv:6 [n] | MATCH |
| 464 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 65.0 | 0.650407 | outputs/essay3_q4/table06.csv:6 [filing_no_exec]; outputs/essay3_q4/table06.csv:6 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 465 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 80 | 80 | outputs/essay3_q4/table06.csv:6 [filing_no_exec] | MATCH |
| 466 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 123 | 123 | outputs/essay3_q4/table06.csv:6 [any_502] | MATCH |
| 467 | 6 | Item 5.02 filings that report no executive departure | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/table06.csv:7 [window] | MATCH |
| 468 | 6 | Item 5.02 filings that report no executive departure | 90 | Filing, no executive departure | 125 | 125 | outputs/essay3_q4/table06.csv:7 [filing_no_exec] | MATCH |
| 469 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 30.9 | 0.308642 | outputs/essay3_q4/table06.csv:7 [filing_no_exec]; outputs/essay3_q4/table06.csv:7 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 470 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 125 | 125 | outputs/essay3_q4/table06.csv:7 [filing_no_exec] | MATCH |
| 471 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of all events | 405 | 405 | outputs/essay3_q4/table06.csv:7 [n] | MATCH |
| 472 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 69.8 | 0.698324 | outputs/essay3_q4/table06.csv:7 [filing_no_exec]; outputs/essay3_q4/table06.csv:7 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 473 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 125 | 125 | outputs/essay3_q4/table06.csv:7 [filing_no_exec] | MATCH |
| 474 | 6 | Item 5.02 filings that report no executive departure | 90 | Share of events with a filing | 179 | 179 | outputs/essay3_q4/table06.csv:7 [any_502] | MATCH |
| 475 | 6 | Item 5.02 filings that report no executive departure | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/table06.csv:8 [window] | MATCH |
| 476 | 6 | Events with each kind of filing, by window and group | 180 | N | 109 | 109 | outputs/essay3_q4/table06.csv:8 [n] | MATCH |
| 477 | 6 | Events with each kind of filing, by window and group | 180 | Any Item 5.02 filing | 82 | 82 | outputs/essay3_q4/table06.csv:8 [any_502] | MATCH |
| 478 | 6 | Events with each kind of filing, by window and group | 180 | Any Item 5.02 filing | 75.2 | 0.752294 | outputs/essay3_q4/table06.csv:8 [any_502]; outputs/essay3_q4/table06.csv:8 [n] (ARITH: any_502 / group events) | ROUNDING OK |
| 479 | 6 | Events with each kind of filing, by window and group | 180 | Executive departure | 33 | 33 | outputs/essay3_q4/table06.csv:8 [exec_departure] | MATCH |
| 480 | 6 | Events with each kind of filing, by window and group | 180 | Executive departure | 30.3 | 0.302752 | outputs/essay3_q4/table06.csv:8 [exec_departure]; outputs/essay3_q4/table06.csv:8 [n] (ARITH: exec_departure / group events) | ROUNDING OK |
| 481 | 6 | Events with each kind of filing, by window and group | 180 | Chief executive departure | 8 | 8 | outputs/essay3_q4/table06.csv:8 [ceo_departure] | MATCH |
| 482 | 6 | Events with each kind of filing, by window and group | 180 | Chief executive departure | 7.3 | 0.0733945 | outputs/essay3_q4/table06.csv:8 [ceo_departure]; outputs/essay3_q4/table06.csv:8 [n] (ARITH: ceo_departure / group events) | ROUNDING OK |
| 483 | 6 | Events with each kind of filing, by window and group | 180 | Director-only departure | 21 | 21 | outputs/essay3_q4/table06.csv:8 [director_only] | MATCH |
| 484 | 6 | Events with each kind of filing, by window and group | 180 | Director-only departure | 19.3 | 0.192661 | outputs/essay3_q4/table06.csv:8 [director_only]; outputs/essay3_q4/table06.csv:8 [n] (ARITH: director_only / group events) | ROUNDING OK |
| 485 | 6 | Item 5.02 filings that report no executive departure | 180 | Filing, no executive departure | 49 | 49 | outputs/essay3_q4/table06.csv:8 [filing_no_exec] | MATCH |
| 486 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 45.0 | 0.449541 | outputs/essay3_q4/table06.csv:8 [filing_no_exec]; outputs/essay3_q4/table06.csv:8 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 487 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 49 | 49 | outputs/essay3_q4/table06.csv:8 [filing_no_exec] | MATCH |
| 488 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 109 | 109 | outputs/essay3_q4/table06.csv:8 [n] | MATCH |
| 489 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 59.8 | 0.597561 | outputs/essay3_q4/table06.csv:8 [filing_no_exec]; outputs/essay3_q4/table06.csv:8 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 490 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 49 | 49 | outputs/essay3_q4/table06.csv:8 [filing_no_exec] | MATCH |
| 491 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 82 | 82 | outputs/essay3_q4/table06.csv:8 [any_502] | MATCH |
| 492 | 6 | Item 5.02 filings that report no executive departure | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/table06.csv:9 [window] | MATCH |
| 493 | 6 | Events with each kind of filing, by window and group | 180 | N | 296 | 296 | outputs/essay3_q4/table06.csv:9 [n] | MATCH |
| 494 | 6 | Events with each kind of filing, by window and group | 180 | Any Item 5.02 filing | 197 | 197 | outputs/essay3_q4/table06.csv:9 [any_502] | MATCH |
| 495 | 6 | Events with each kind of filing, by window and group | 180 | Any Item 5.02 filing | 66.6 | 0.665541 | outputs/essay3_q4/table06.csv:9 [any_502]; outputs/essay3_q4/table06.csv:9 [n] (ARITH: any_502 / group events) | ROUNDING OK |
| 496 | 6 | Events with each kind of filing, by window and group | 180 | Executive departure | 73 | 73 | outputs/essay3_q4/table06.csv:9 [exec_departure] | MATCH |
| 497 | 6 | Events with each kind of filing, by window and group | 180 | Executive departure | 24.7 | 0.246622 | outputs/essay3_q4/table06.csv:9 [exec_departure]; outputs/essay3_q4/table06.csv:9 [n] (ARITH: exec_departure / group events) | ROUNDING OK |
| 498 | 6 | Events with each kind of filing, by window and group | 180 | Chief executive departure | 24 | 24 | outputs/essay3_q4/table06.csv:9 [ceo_departure] | MATCH |
| 499 | 6 | Events with each kind of filing, by window and group | 180 | Chief executive departure | 8.1 | 0.0810811 | outputs/essay3_q4/table06.csv:9 [ceo_departure]; outputs/essay3_q4/table06.csv:9 [n] (ARITH: ceo_departure / group events) | ROUNDING OK |
| 500 | 6 | Events with each kind of filing, by window and group | 180 | Director-only departure | 56 | 56 | outputs/essay3_q4/table06.csv:9 [director_only] | MATCH |
| 501 | 6 | Events with each kind of filing, by window and group | 180 | Director-only departure | 18.9 | 0.189189 | outputs/essay3_q4/table06.csv:9 [director_only]; outputs/essay3_q4/table06.csv:9 [n] (ARITH: director_only / group events) | ROUNDING OK |
| 502 | 6 | Item 5.02 filings that report no executive departure | 180 | Filing, no executive departure | 124 | 124 | outputs/essay3_q4/table06.csv:9 [filing_no_exec] | MATCH |
| 503 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 41.9 | 0.418919 | outputs/essay3_q4/table06.csv:9 [filing_no_exec]; outputs/essay3_q4/table06.csv:9 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 504 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 124 | 124 | outputs/essay3_q4/table06.csv:9 [filing_no_exec] | MATCH |
| 505 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 296 | 296 | outputs/essay3_q4/table06.csv:9 [n] | MATCH |
| 506 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 62.9 | 0.629442 | outputs/essay3_q4/table06.csv:9 [filing_no_exec]; outputs/essay3_q4/table06.csv:9 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 507 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 124 | 124 | outputs/essay3_q4/table06.csv:9 [filing_no_exec] | MATCH |
| 508 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 197 | 197 | outputs/essay3_q4/table06.csv:9 [any_502] | MATCH |
| 509 | 6 | Item 5.02 filings that report no executive departure | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/table06.csv:10 [window] | MATCH |
| 510 | 6 | Item 5.02 filings that report no executive departure | 180 | Filing, no executive departure | 173 | 173 | outputs/essay3_q4/table06.csv:10 [filing_no_exec] | MATCH |
| 511 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 42.7 | 0.42716 | outputs/essay3_q4/table06.csv:10 [filing_no_exec]; outputs/essay3_q4/table06.csv:10 [n] (ARITH: filing, no executive departure / group events) | ROUNDING OK |
| 512 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 173 | 173 | outputs/essay3_q4/table06.csv:10 [filing_no_exec] | MATCH |
| 513 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of all events | 405 | 405 | outputs/essay3_q4/table06.csv:10 [n] | MATCH |
| 514 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 62.0 | 0.620072 | outputs/essay3_q4/table06.csv:10 [filing_no_exec]; outputs/essay3_q4/table06.csv:10 [any_502] (ARITH: filing, no executive departure / events with a filing) | ROUNDING OK |
| 515 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 173 | 173 | outputs/essay3_q4/table06.csv:10 [filing_no_exec] | MATCH |
| 516 | 6 | Item 5.02 filings that report no executive departure | 180 | Share of events with a filing | 279 | 279 | outputs/essay3_q4/table06.csv:10 [any_502] | MATCH |
| 517 | 6 | note | note |  | 405 | 405 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"] | MATCH |
| 518 | 6 | note | note |  | 109 | 109 | outputs/essay3_v4/constants_essay3_v4.json:90 ["treated"] | MATCH |
| 519 | 6 | note | note |  | 296 | 296 | outputs/essay3_v4/constants_essay3_v4.json:91 ["control"] | MATCH |
| 520 | 6 | note | note |  | 10 | 10 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:91 | MATCH |
| 521 | 7 | Treatment coefficient by estimator | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_ladder.csv:2 [window] | MATCH |
| 522 | 7 | Treatment coefficient by estimator | 30 | β (pp) | 0.40 | 0.004 | outputs/essay3_v4/f1_ladder.csv:2 [coef] | MATCH |
| 523 | 7 | Treatment coefficient by estimator | 30 | SE (pp) | 2.54 | 0.0254 | outputs/essay3_v4/f1_ladder.csv:2 [se_hc3] | MATCH |
| 524 | 7 | Treatment coefficient by estimator | 30 | p | .876 | 0.8764 | outputs/essay3_v4/f1_ladder.csv:2 [p_hc3] | ROUNDING OK |
| 525 | 7 | Treatment coefficient by estimator |  | β (pp) | 0.40 | 0.004 | outputs/essay3_v4/f1_ladder.csv:2 [coef] | MATCH |
| 526 | 7 | Treatment coefficient by estimator |  | SE (pp) | 2.47 | 0.0247 | outputs/essay3_v4/f1_ladder.csv:2 [se_cv1] | MATCH |
| 527 | 7 | Treatment coefficient by estimator |  | p | .873 | 0.873 | outputs/essay3_v4/f1_ladder.csv:2 [p_cv1] | MATCH |
| 528 | 7 | Treatment coefficient by estimator |  | β (pp) | 0.40 | 0.004 | outputs/essay3_v4/f1_ladder.csv:2 [coef] | MATCH |
| 529 | 7 | Treatment coefficient by estimator |  | SE (pp) | 3.34 | 0.0334 | outputs/essay3_v4/f1_ladder.csv:2 [se_cv3] | MATCH |
| 530 | 7 | Treatment coefficient by estimator |  | p | .906 | 0.9061 | outputs/essay3_v4/f1_ladder.csv:2 [p_cv3] | ROUNDING OK |
| 531 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | −6.23 | -0.0623 | outputs/essay3_v4/f1_ladder.csv:2 [ci_cv3_lo] | MATCH |
| 532 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | 7.02 | 0.0702 | outputs/essay3_v4/f1_ladder.csv:2 [ci_cv3_hi] | MATCH |
| 533 | 7 | Treatment coefficient by estimator |  | β (pp) | 0.40 | 0.004 | outputs/essay3_v4/f1_ladder.csv:2 [coef] | MATCH |
| 534 | 7 | Treatment coefficient by estimator |  | p | .889 | 0.8889 | outputs/essay3_v4/f1_ladder.csv:2 [p_wcr] | ROUNDING OK |
| 535 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | −5.53 | -0.0553 | outputs/essay3_v4/f1_ladder.csv:2 [ci_wcr_lo] | MATCH |
| 536 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | 5.78 | 0.0578 | outputs/essay3_v4/f1_ladder.csv:2 [ci_wcr_hi] | MATCH |
| 537 | 7 | Treatment coefficient by estimator |  | β (pp) | 4.39 | 0.0439 | outputs/essay3_v4/f1_ladder.csv:2 [control_mean] | MATCH |
| 538 | 7 | Treatment coefficient by estimator |  | β (pp) | 9.44 | 0.0944 | outputs/essay3_v4/f1_ladder.csv:2 [mde80_cv3] | MATCH |
| 539 | 7 | Treatment coefficient by estimator |  | β (pp) | 2.15 | 2.1503 | outputs/essay3_q4/table07.csv:2 [mde_over_control] | ROUNDING OK |
| 540 | 7 | Treatment coefficient by estimator | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_ladder.csv:3 [window] | MATCH |
| 541 | 7 | Treatment coefficient by estimator | 90 | β (pp) | −4.10 | -0.041 | outputs/essay3_v4/f1_ladder.csv:3 [coef] | MATCH |
| 542 | 7 | Treatment coefficient by estimator | 90 | SE (pp) | 4.33 | 0.0433 | outputs/essay3_v4/f1_ladder.csv:3 [se_hc3] | MATCH |
| 543 | 7 | Treatment coefficient by estimator | 90 | p | .345 | 0.3445 | outputs/essay3_v4/f1_ladder.csv:3 [p_hc3] | ROUNDING OK (tie) |
| 544 | 7 | Treatment coefficient by estimator |  | β (pp) | −4.10 | -0.041 | outputs/essay3_v4/f1_ladder.csv:3 [coef] | MATCH |
| 545 | 7 | Treatment coefficient by estimator |  | SE (pp) | 4.99 | 0.0499 | outputs/essay3_v4/f1_ladder.csv:3 [se_cv1] | MATCH |
| 546 | 7 | Treatment coefficient by estimator |  | p | .413 | 0.4128 | outputs/essay3_v4/f1_ladder.csv:3 [p_cv1] | ROUNDING OK |
| 547 | 7 | Treatment coefficient by estimator |  | β (pp) | −4.10 | -0.041 | outputs/essay3_v4/f1_ladder.csv:3 [coef] | MATCH |
| 548 | 7 | Treatment coefficient by estimator |  | SE (pp) | 7.91 | 0.0791 | outputs/essay3_v4/f1_ladder.csv:3 [se_cv3] | MATCH |
| 549 | 7 | Treatment coefficient by estimator |  | p | .605 | 0.6053 | outputs/essay3_v4/f1_ladder.csv:3 [p_cv3] | ROUNDING OK |
| 550 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | −19.76 | -0.1976 | outputs/essay3_v4/f1_ladder.csv:3 [ci_cv3_lo] | MATCH |
| 551 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | 11.56 | 0.1156 | outputs/essay3_v4/f1_ladder.csv:3 [ci_cv3_hi] | MATCH |
| 552 | 7 | Treatment coefficient by estimator |  | β (pp) | −4.10 | -0.041 | outputs/essay3_v4/f1_ladder.csv:3 [coef] | MATCH |
| 553 | 7 | Treatment coefficient by estimator |  | p | .514 | 0.5136 | outputs/essay3_v4/f1_ladder.csv:3 [p_wcr] | ROUNDING OK |
| 554 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | −15.96 | -0.1596 | outputs/essay3_v4/f1_ladder.csv:3 [ci_wcr_lo] | MATCH |
| 555 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | 8.05 | 0.0805 | outputs/essay3_v4/f1_ladder.csv:3 [ci_wcr_hi] | MATCH |
| 556 | 7 | Treatment coefficient by estimator |  | β (pp) | 14.53 | 0.1453 | outputs/essay3_v4/f1_ladder.csv:3 [control_mean] | MATCH |
| 557 | 7 | Treatment coefficient by estimator |  | β (pp) | 22.34 | 0.2234 | outputs/essay3_v4/f1_ladder.csv:3 [mde80_cv3] | MATCH |
| 558 | 7 | Treatment coefficient by estimator |  | β (pp) | 1.54 | 1.5375 | outputs/essay3_q4/table07.csv:3 [mde_over_control] | ROUNDING OK |
| 559 | 7 | Treatment coefficient by estimator | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_ladder.csv:4 [window] | MATCH |
| 560 | 7 | Treatment coefficient by estimator | 180 | β (pp) | 2.33 | 0.0233 | outputs/essay3_v4/f1_ladder.csv:4 [coef] | MATCH |
| 561 | 7 | Treatment coefficient by estimator | 180 | SE (pp) | 6.10 | 0.061 | outputs/essay3_v4/f1_ladder.csv:4 [se_hc3] | MATCH |
| 562 | 7 | Treatment coefficient by estimator | 180 | p | .703 | 0.7034 | outputs/essay3_v4/f1_ladder.csv:4 [p_hc3] | ROUNDING OK |
| 563 | 7 | Treatment coefficient by estimator |  | β (pp) | 2.33 | 0.0233 | outputs/essay3_v4/f1_ladder.csv:4 [coef] | MATCH |
| 564 | 7 | Treatment coefficient by estimator |  | SE (pp) | 7.82 | 0.0782 | outputs/essay3_v4/f1_ladder.csv:4 [se_cv1] | MATCH |
| 565 | 7 | Treatment coefficient by estimator |  | p | .767 | 0.7668 | outputs/essay3_v4/f1_ladder.csv:4 [p_cv1] | ROUNDING OK |
| 566 | 7 | Treatment coefficient by estimator |  | β (pp) | 2.33 | 0.0233 | outputs/essay3_v4/f1_ladder.csv:4 [coef] | MATCH |
| 567 | 7 | Treatment coefficient by estimator |  | SE (pp) | 9.96 | 0.0996 | outputs/essay3_v4/f1_ladder.csv:4 [se_cv3] | MATCH |
| 568 | 7 | Treatment coefficient by estimator |  | p | .816 | 0.8159 | outputs/essay3_v4/f1_ladder.csv:4 [p_cv3] | ROUNDING OK |
| 569 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | −17.40 | -0.174 | outputs/essay3_v4/f1_ladder.csv:4 [ci_cv3_lo] | MATCH |
| 570 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | 22.06 | 0.2206 | outputs/essay3_v4/f1_ladder.csv:4 [ci_cv3_hi] | MATCH |
| 571 | 7 | Treatment coefficient by estimator |  | β (pp) | 2.33 | 0.0233 | outputs/essay3_v4/f1_ladder.csv:4 [coef] | MATCH |
| 572 | 7 | Treatment coefficient by estimator |  | p | .790 | 0.7901 | outputs/essay3_v4/f1_ladder.csv:4 [p_wcr] | ROUNDING OK |
| 573 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | −15.76 | -0.1576 | outputs/essay3_v4/f1_ladder.csv:4 [ci_wcr_lo] | MATCH |
| 574 | 7 | Treatment coefficient by estimator |  | 95% CI (pp) | 20.11 | 0.2011 | outputs/essay3_v4/f1_ladder.csv:4 [ci_wcr_hi] | MATCH |
| 575 | 7 | Treatment coefficient by estimator |  | β (pp) | 24.66 | 0.2466 | outputs/essay3_v4/f1_ladder.csv:4 [control_mean] | MATCH |
| 576 | 7 | Treatment coefficient by estimator |  | β (pp) | 28.15 | 0.2815 | outputs/essay3_v4/f1_ladder.csv:4 [mde80_cv3] | MATCH |
| 577 | 7 | Treatment coefficient by estimator |  | β (pp) | 1.14 | 1.1415 | outputs/essay3_q4/table07.csv:4 [mde_over_control] | ROUNDING OK |
| 578 | 7 | Logit average marginal effects | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/c_logit_diagnostics.csv:2 [window] | MATCH |
| 579 | 7 | Logit average marginal effects | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/c_logit_diagnostics.csv:5 [window] | MATCH |
| 580 | 7 | Logit average marginal effects | 90 | AME (pp) | −4.20 | -0.042 | outputs/essay3_v4/f1_logit_ame.csv:3 [ame] | MATCH |
| 581 | 7 | Logit average marginal effects | 90 | SE (pp) | 4.68 | 0.0468 | outputs/essay3_v4/f1_logit_ame.csv:3 [se_cluster] | MATCH |
| 582 | 7 | Logit average marginal effects | 90 | p | .369 | 0.3691 | outputs/essay3_v4/f1_logit_ame.csv:3 [p] | ROUNDING OK |
| 583 | 7 | Logit average marginal effects | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/c_logit_diagnostics.csv:8 [window] | MATCH |
| 584 | 7 | Logit average marginal effects | 180 | AME (pp) | 1.97 | 0.0197 | outputs/essay3_v4/f1_logit_ame.csv:4 [ame] | MATCH |
| 585 | 7 | Logit average marginal effects | 180 | SE (pp) | 7.75 | 0.0775 | outputs/essay3_v4/f1_logit_ame.csv:4 [se_cluster] | MATCH |
| 586 | 7 | Logit average marginal effects | 180 | p | .799 | 0.7993 | outputs/essay3_v4/f1_logit_ame.csv:4 [p] | ROUNDING OK |
| 587 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:2 [window] | MATCH |
| 588 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | 5.85 | 0.05847 | outputs/essay3_q4/b_control_coefficients.csv:2 [coef] | ROUNDING OK |
| 589 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 12.42 | 0.12415 | outputs/essay3_q4/b_control_coefficients.csv:2 [se_cv3] | ROUNDING OK (tie) |
| 590 | 7 | All terms of the linear probability model, CV3 | 30 | p | .639 | 0.6385 | outputs/essay3_q4/b_control_coefficients.csv:2 [p_cv3] | ROUNDING OK (tie) |
| 591 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:3 [window] | MATCH |
| 592 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | 0.40 | 0.003951 | outputs/essay3_q4/b_control_coefficients.csv:3 [coef] | ROUNDING OK |
| 593 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 3.34 | 0.033433 | outputs/essay3_q4/b_control_coefficients.csv:3 [se_cv3] | ROUNDING OK |
| 594 | 7 | All terms of the linear probability model, CV3 | 30 | p | .906 | 0.9061 | outputs/essay3_q4/b_control_coefficients.csv:3 [p_cv3] | ROUNDING OK |
| 595 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:4 [window] | MATCH |
| 596 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | 0.22 | 0.002215 | outputs/essay3_q4/b_control_coefficients.csv:4 [coef] | ROUNDING OK |
| 597 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 0.56 | 0.005577 | outputs/essay3_q4/b_control_coefficients.csv:4 [se_cv3] | ROUNDING OK |
| 598 | 7 | All terms of the linear probability model, CV3 | 30 | p | .692 | 0.692 | outputs/essay3_q4/b_control_coefficients.csv:4 [p_cv3] | MATCH |
| 599 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:5 [window] | MATCH |
| 600 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | −3.81 | -0.038081 | outputs/essay3_q4/b_control_coefficients.csv:5 [coef] | ROUNDING OK |
| 601 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 1.94 | 0.019363 | outputs/essay3_q4/b_control_coefficients.csv:5 [se_cv3] | ROUNDING OK |
| 602 | 7 | All terms of the linear probability model, CV3 | 30 | p | .052 | 0.0516 | outputs/essay3_q4/b_control_coefficients.csv:5 [p_cv3] | ROUNDING OK |
| 603 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:6 [window] | MATCH |
| 604 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | −0.37 | -0.0037 | outputs/essay3_q4/b_control_coefficients.csv:6 [coef] | MATCH |
| 605 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 1.12 | 0.011215 | outputs/essay3_q4/b_control_coefficients.csv:6 [se_cv3] | ROUNDING OK |
| 606 | 7 | All terms of the linear probability model, CV3 | 30 | p | .742 | 0.742 | outputs/essay3_q4/b_control_coefficients.csv:6 [p_cv3] | MATCH |
| 607 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:7 [window] | MATCH |
| 608 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | 1.99 | 0.019918 | outputs/essay3_q4/b_control_coefficients.csv:7 [coef] | ROUNDING OK |
| 609 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 5.36 | 0.053642 | outputs/essay3_q4/b_control_coefficients.csv:7 [se_cv3] | ROUNDING OK |
| 610 | 7 | All terms of the linear probability model, CV3 | 30 | p | .711 | 0.7111 | outputs/essay3_q4/b_control_coefficients.csv:7 [p_cv3] | ROUNDING OK |
| 611 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:8 [window] | MATCH |
| 612 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | 5.90 | 0.058981 | outputs/essay3_q4/b_control_coefficients.csv:8 [coef] | ROUNDING OK |
| 613 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 16.29 | 0.162893 | outputs/essay3_q4/b_control_coefficients.csv:8 [se_cv3] | ROUNDING OK |
| 614 | 7 | All terms of the linear probability model, CV3 | 30 | p | .718 | 0.7179 | outputs/essay3_q4/b_control_coefficients.csv:8 [p_cv3] | ROUNDING OK |
| 615 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:9 [window] | MATCH |
| 616 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | −0.16 | -0.001605 | outputs/essay3_q4/b_control_coefficients.csv:9 [coef] | ROUNDING OK |
| 617 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 1.13 | 0.0113 | outputs/essay3_q4/b_control_coefficients.csv:9 [se_cv3] | MATCH |
| 618 | 7 | All terms of the linear probability model, CV3 | 30 | p | .887 | 0.8873 | outputs/essay3_q4/b_control_coefficients.csv:9 [p_cv3] | ROUNDING OK |
| 619 | 7 | All terms of the linear probability model, CV3 | 30 | Window (days) | 30 | 30 | outputs/essay3_q4/b_control_coefficients.csv:10 [window] | MATCH |
| 620 | 7 | All terms of the linear probability model, CV3 | 30 | β (pp) | −0.10 | -0.001028 | outputs/essay3_q4/b_control_coefficients.csv:10 [coef] | ROUNDING OK |
| 621 | 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 5.16 | 0.05156 | outputs/essay3_q4/b_control_coefficients.csv:10 [se_cv3] | ROUNDING OK |
| 622 | 7 | All terms of the linear probability model, CV3 | 30 | p | .984 | 0.9841 | outputs/essay3_q4/b_control_coefficients.csv:10 [p_cv3] | ROUNDING OK |
| 623 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:11 [window] | MATCH |
| 624 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | 3.77 | 0.037724 | outputs/essay3_q4/b_control_coefficients.csv:11 [coef] | ROUNDING OK |
| 625 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 21.11 | 0.211078 | outputs/essay3_q4/b_control_coefficients.csv:11 [se_cv3] | ROUNDING OK |
| 626 | 7 | All terms of the linear probability model, CV3 | 90 | p | .859 | 0.8585 | outputs/essay3_q4/b_control_coefficients.csv:11 [p_cv3] | ROUNDING OK (tie) |
| 627 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:12 [window] | MATCH |
| 628 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | −4.10 | -0.040982 | outputs/essay3_q4/b_control_coefficients.csv:12 [coef] | ROUNDING OK |
| 629 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 7.91 | 0.079095 | outputs/essay3_q4/b_control_coefficients.csv:12 [se_cv3] | ROUNDING OK |
| 630 | 7 | All terms of the linear probability model, CV3 | 90 | p | .605 | 0.6053 | outputs/essay3_q4/b_control_coefficients.csv:12 [p_cv3] | ROUNDING OK |
| 631 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:13 [window] | MATCH |
| 632 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | 0.25 | 0.002519 | outputs/essay3_q4/b_control_coefficients.csv:13 [coef] | ROUNDING OK |
| 633 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 0.57 | 0.005707 | outputs/essay3_q4/b_control_coefficients.csv:13 [se_cv3] | ROUNDING OK |
| 634 | 7 | All terms of the linear probability model, CV3 | 90 | p | .660 | 0.6598 | outputs/essay3_q4/b_control_coefficients.csv:13 [p_cv3] | ROUNDING OK |
| 635 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:14 [window] | MATCH |
| 636 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | −2.44 | -0.02444 | outputs/essay3_q4/b_control_coefficients.csv:14 [coef] | ROUNDING OK |
| 637 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 7.41 | 0.074107 | outputs/essay3_q4/b_control_coefficients.csv:14 [se_cv3] | ROUNDING OK |
| 638 | 7 | All terms of the linear probability model, CV3 | 90 | p | .742 | 0.7421 | outputs/essay3_q4/b_control_coefficients.csv:14 [p_cv3] | ROUNDING OK |
| 639 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:15 [window] | MATCH |
| 640 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | 0.01 | 0.000121 | outputs/essay3_q4/b_control_coefficients.csv:15 [coef] | ROUNDING OK |
| 641 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 2.09 | 0.020877 | outputs/essay3_q4/b_control_coefficients.csv:15 [se_cv3] | ROUNDING OK |
| 642 | 7 | All terms of the linear probability model, CV3 | 90 | p | .995 | 0.9954 | outputs/essay3_q4/b_control_coefficients.csv:15 [p_cv3] | ROUNDING OK |
| 643 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:16 [window] | MATCH |
| 644 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | 7.46 | 0.074635 | outputs/essay3_q4/b_control_coefficients.csv:16 [coef] | ROUNDING OK |
| 645 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 14.28 | 0.142839 | outputs/essay3_q4/b_control_coefficients.csv:16 [se_cv3] | ROUNDING OK |
| 646 | 7 | All terms of the linear probability model, CV3 | 90 | p | .602 | 0.6023 | outputs/essay3_q4/b_control_coefficients.csv:16 [p_cv3] | ROUNDING OK |
| 647 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:17 [window] | MATCH |
| 648 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | 28.83 | 0.288334 | outputs/essay3_q4/b_control_coefficients.csv:17 [coef] | ROUNDING OK |
| 649 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 50.96 | 0.509647 | outputs/essay3_q4/b_control_coefficients.csv:17 [se_cv3] | ROUNDING OK |
| 650 | 7 | All terms of the linear probability model, CV3 | 90 | p | .573 | 0.5726 | outputs/essay3_q4/b_control_coefficients.csv:17 [p_cv3] | ROUNDING OK |
| 651 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:18 [window] | MATCH |
| 652 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | 3.53 | 0.035324 | outputs/essay3_q4/b_control_coefficients.csv:18 [coef] | ROUNDING OK |
| 653 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 4.13 | 0.041345 | outputs/essay3_q4/b_control_coefficients.csv:18 [se_cv3] | ROUNDING OK |
| 654 | 7 | All terms of the linear probability model, CV3 | 90 | p | .395 | 0.3946 | outputs/essay3_q4/b_control_coefficients.csv:18 [p_cv3] | ROUNDING OK |
| 655 | 7 | All terms of the linear probability model, CV3 | 90 | Window (days) | 90 | 90 | outputs/essay3_q4/b_control_coefficients.csv:19 [window] | MATCH |
| 656 | 7 | All terms of the linear probability model, CV3 | 90 | β (pp) | −10.78 | -0.10776 | outputs/essay3_q4/b_control_coefficients.csv:19 [coef] | ROUNDING OK |
| 657 | 7 | All terms of the linear probability model, CV3 | 90 | CV3 SE (pp) | 9.18 | 0.091759 | outputs/essay3_q4/b_control_coefficients.csv:19 [se_cv3] | ROUNDING OK |
| 658 | 7 | All terms of the linear probability model, CV3 | 90 | p | .243 | 0.2426 | outputs/essay3_q4/b_control_coefficients.csv:19 [p_cv3] | ROUNDING OK |
| 659 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:20 [window] | MATCH |
| 660 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | −0.93 | -0.009342 | outputs/essay3_q4/b_control_coefficients.csv:20 [coef] | ROUNDING OK |
| 661 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 29.54 | 0.295446 | outputs/essay3_q4/b_control_coefficients.csv:20 [se_cv3] | ROUNDING OK |
| 662 | 7 | All terms of the linear probability model, CV3 | 180 | p | .975 | 0.9748 | outputs/essay3_q4/b_control_coefficients.csv:20 [p_cv3] | ROUNDING OK |
| 663 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:21 [window] | MATCH |
| 664 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | 2.33 | 0.023253 | outputs/essay3_q4/b_control_coefficients.csv:21 [coef] | ROUNDING OK |
| 665 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 9.96 | 0.099634 | outputs/essay3_q4/b_control_coefficients.csv:21 [se_cv3] | ROUNDING OK |
| 666 | 7 | All terms of the linear probability model, CV3 | 180 | p | .816 | 0.8159 | outputs/essay3_q4/b_control_coefficients.csv:21 [p_cv3] | ROUNDING OK |
| 667 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:22 [window] | MATCH |
| 668 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | 0.72 | 0.0072 | outputs/essay3_q4/b_control_coefficients.csv:22 [coef] | MATCH |
| 669 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 1.16 | 0.01164 | outputs/essay3_q4/b_control_coefficients.csv:22 [se_cv3] | ROUNDING OK |
| 670 | 7 | All terms of the linear probability model, CV3 | 180 | p | .537 | 0.5374 | outputs/essay3_q4/b_control_coefficients.csv:22 [p_cv3] | ROUNDING OK |
| 671 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:23 [window] | MATCH |
| 672 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | −3.72 | -0.037235 | outputs/essay3_q4/b_control_coefficients.csv:23 [coef] | ROUNDING OK |
| 673 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 9.86 | 0.098612 | outputs/essay3_q4/b_control_coefficients.csv:23 [se_cv3] | ROUNDING OK |
| 674 | 7 | All terms of the linear probability model, CV3 | 180 | p | .706 | 0.7064 | outputs/essay3_q4/b_control_coefficients.csv:23 [p_cv3] | ROUNDING OK |
| 675 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:24 [window] | MATCH |
| 676 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | 2.55 | 0.025452 | outputs/essay3_q4/b_control_coefficients.csv:24 [coef] | ROUNDING OK |
| 677 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 2.67 | 0.026664 | outputs/essay3_q4/b_control_coefficients.csv:24 [se_cv3] | ROUNDING OK |
| 678 | 7 | All terms of the linear probability model, CV3 | 180 | p | .342 | 0.3418 | outputs/essay3_q4/b_control_coefficients.csv:24 [p_cv3] | ROUNDING OK |
| 679 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:25 [window] | MATCH |
| 680 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | −1.92 | -0.019215 | outputs/essay3_q4/b_control_coefficients.csv:25 [coef] | ROUNDING OK |
| 681 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 19.54 | 0.195396 | outputs/essay3_q4/b_control_coefficients.csv:25 [se_cv3] | ROUNDING OK |
| 682 | 7 | All terms of the linear probability model, CV3 | 180 | p | .922 | 0.9218 | outputs/essay3_q4/b_control_coefficients.csv:25 [p_cv3] | ROUNDING OK |
| 683 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:26 [window] | MATCH |
| 684 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | 3.51 | 0.035124 | outputs/essay3_q4/b_control_coefficients.csv:26 [coef] | ROUNDING OK |
| 685 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 41.05 | 0.410465 | outputs/essay3_q4/b_control_coefficients.csv:26 [se_cv3] | ROUNDING OK |
| 686 | 7 | All terms of the linear probability model, CV3 | 180 | p | .932 | 0.932 | outputs/essay3_q4/b_control_coefficients.csv:26 [p_cv3] | MATCH |
| 687 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:27 [window] | MATCH |
| 688 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | −0.60 | -0.006027 | outputs/essay3_q4/b_control_coefficients.csv:27 [coef] | ROUNDING OK |
| 689 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 4.14 | 0.041362 | outputs/essay3_q4/b_control_coefficients.csv:27 [se_cv3] | ROUNDING OK |
| 690 | 7 | All terms of the linear probability model, CV3 | 180 | p | .884 | 0.8844 | outputs/essay3_q4/b_control_coefficients.csv:27 [p_cv3] | ROUNDING OK |
| 691 | 7 | All terms of the linear probability model, CV3 | 180 | Window (days) | 180 | 180 | outputs/essay3_q4/b_control_coefficients.csv:28 [window] | MATCH |
| 692 | 7 | All terms of the linear probability model, CV3 | 180 | β (pp) | −10.14 | -0.101377 | outputs/essay3_q4/b_control_coefficients.csv:28 [coef] | ROUNDING OK |
| 693 | 7 | All terms of the linear probability model, CV3 | 180 | CV3 SE (pp) | 10.69 | 0.106907 | outputs/essay3_q4/b_control_coefficients.csv:28 [se_cv3] | ROUNDING OK |
| 694 | 7 | All terms of the linear probability model, CV3 | 180 | p | .345 | 0.3449 | outputs/essay3_q4/b_control_coefficients.csv:28 [p_cv3] | ROUNDING OK |
| 695 | 7 | note | note |  | 405 | 405 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"] | MATCH |
| 696 | 7 | note | note |  | 119 | 119 | outputs/essay3_v4/constants_essay3_v4.json:92 ["parent_ciks"] | MATCH |
| 697 | 7 | note | note |  | 118 | 118 | outputs/essay3_q4/b_control_coefficients.csv:2 [df] | MATCH |
| 698 | 7 | note | note |  | 99,999 | 99999 | outputs/essay3_v4/f1_ladder.csv:2 [B_wcr] | MATCH |
| 699 | 7 | note | note |  | 9,999 | 9,999 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:47 | ROUNDING OK |
| 700 | 7 | note | note |  | 5 | .975 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:55 | ROUNDING OK |
| 701 | 7 | note | note |  | 80 | .80 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:55 | ROUNDING OK |
| 702 | 7 | note | note |  | 30 | 30 | outputs/essay3_q4/c_logit_diagnostics.csv:2 [window] | MATCH |
| 703 | 7 | note | note |  | 35 | 35 | outputs/essay3_q4/c_logit_diagnostics.csv:2 [iterations] | MATCH |
| 704 | 7 | note | note |  | 90 | 90 | outputs/essay3_q4/c_logit_diagnostics.csv:5 [window] | MATCH |
| 705 | 7 | note | note |  | 180 | 180 | outputs/essay3_q4/c_logit_diagnostics.csv:8 [window] | MATCH |
| 706 | 7 | note | note |  | 6 | 6 | outputs/essay3_q4/c_logit_diagnostics.csv:5 [iterations] | MATCH |
| 707 | 7 | note | note |  | 5 | 5 | outputs/essay3_q4/c_logit_diagnostics.csv:8 [iterations] | MATCH |
| 708 | 7 | note | note |  | 31 | 31 | outputs/essay3_v4/constants_essay3_v4.json:94 ["n_tests"] | MATCH |
| 709 | 8 | Placebo coefficient by estimator | HC3 | β (pp) | −8.62 | -0.0862 | outputs/essay3_v4/f4_placebo.csv:2 [coef] | MATCH |
| 710 | 8 | Placebo coefficient by estimator | HC3 | SE (pp) | 5.60 | 0.056 | outputs/essay3_v4/f4_placebo.csv:2 [se_hc3] | MATCH |
| 711 | 8 | Placebo coefficient by estimator | HC3 | p | .124 | 0.1244 | outputs/essay3_v4/f4_placebo.csv:2 [p_hc3] | ROUNDING OK |
| 712 | 8 | Placebo coefficient by estimator | CV1 | β (pp) | −8.62 | -0.0862 | outputs/essay3_v4/f4_placebo.csv:2 [coef] | MATCH |
| 713 | 8 | Placebo coefficient by estimator | CV1 | SE (pp) | 6.49 | 0.0649 | outputs/essay3_v4/f4_placebo.csv:2 [se_cv1] | MATCH |
| 714 | 8 | Placebo coefficient by estimator | CV1 | p | .187 | 0.1867 | outputs/essay3_v4/f4_placebo.csv:2 [p_cv1] | ROUNDING OK |
| 715 | 8 | Placebo coefficient by estimator | CV3 | β (pp) | −8.62 | -0.0862 | outputs/essay3_v4/f4_placebo.csv:2 [coef] | MATCH |
| 716 | 8 | Placebo coefficient by estimator | CV3 | SE (pp) | 8.49 | 0.0849 | outputs/essay3_v4/f4_placebo.csv:2 [se_cv3] | MATCH |
| 717 | 8 | Placebo coefficient by estimator | CV3 | p | .312 | 0.3116 | outputs/essay3_v4/f4_placebo.csv:2 [p_cv3] | ROUNDING OK |
| 718 | 8 | Placebo coefficient by estimator | CV3 | 95% CI (pp) | −25.43 | -0.2543 | outputs/essay3_v4/f4_placebo.csv:2 [ci_cv3_lo] | MATCH |
| 719 | 8 | Placebo coefficient by estimator | CV3 | 95% CI (pp) | 8.18 | 0.0818 | outputs/essay3_v4/f4_placebo.csv:2 [ci_cv3_hi] | MATCH |
| 720 | 8 | Placebo coefficient by estimator | Wild cluster restricted bootstrap | β (pp) | −8.62 | -0.0862 | outputs/essay3_v4/f4_placebo.csv:2 [coef] | MATCH |
| 721 | 8 | Placebo coefficient by estimator | Wild cluster restricted bootstrap | p | .231 | 0.2308 | outputs/essay3_v4/f4_placebo.csv:2 [p_wcr] | ROUNDING OK |
| 722 | 8 | Placebo coefficient by estimator | Wild cluster restricted bootstrap | 95% CI (pp) | −23.24 | -0.2324 | outputs/essay3_v4/f4_placebo.csv:2 [ci_wcr_lo] | MATCH |
| 723 | 8 | Placebo coefficient by estimator | Wild cluster restricted bootstrap | 95% CI (pp) | 5.92 | 0.0592 | outputs/essay3_v4/f4_placebo.csv:2 [ci_wcr_hi] | MATCH |
| 724 | 8 | Departures in the placebo window | Treated | Rate (%) | 22.9 | 0.229358 | outputs/essay3_q4/table08.csv:3 [events_with_departure]; outputs/essay3_q4/table08.csv:3 [n] (ARITH: events with a placebo-window departure / group events) | ROUNDING OK |
| 725 | 8 | Departures in the placebo window | Treated | Events with a departure | 25 | 25.0 | outputs/essay3_q4/table08.csv:3 [events_with_departure] | MATCH |
| 726 | 8 | Departures in the placebo window | Treated | N | 109 | 109 | outputs/essay3_q4/table08.csv:3 [n] | MATCH |
| 727 | 8 | Departures in the placebo window | Control | Rate (%) | 23.6 | 0.236486 | outputs/essay3_q4/table08.csv:4 [events_with_departure]; outputs/essay3_q4/table08.csv:4 [n] (ARITH: events with a placebo-window departure / group events) | ROUNDING OK |
| 728 | 8 | Departures in the placebo window | Control | Events with a departure | 70 | 70.0 | outputs/essay3_q4/table08.csv:4 [events_with_departure] | MATCH |
| 729 | 8 | Departures in the placebo window | Control | N | 296 | 296 | outputs/essay3_q4/table08.csv:4 [n] | MATCH |
| 730 | 8 | note | note |  | 405 | 405 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"] | MATCH |
| 731 | 8 | note | note |  | 119 | 119 | outputs/essay3_v4/constants_essay3_v4.json:92 ["parent_ciks"] | MATCH |
| 732 | 8 | note | note |  | 180 | 180 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:88 | MATCH |
| 733 | 9 | All sensitivity specifications | Notification-year fixed effects | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:2 [window] | MATCH |
| 734 | 9 | All sensitivity specifications | Notification-year fixed effects | β (pp) | 0.78 | 0.0078 | outputs/essay3_v4/f3_sensitivities.csv:2 [coef] | MATCH |
| 735 | 9 | All sensitivity specifications | Notification-year fixed effects | CV3 SE (pp) | 3.02 | 0.0302 | outputs/essay3_v4/f3_sensitivities.csv:2 [se_cv3] | MATCH |
| 736 | 9 | All sensitivity specifications | Notification-year fixed effects | CV3 p | .796 | 0.796 | outputs/essay3_v4/f3_sensitivities.csv:2 [p_cv3] | MATCH |
| 737 | 9 | All sensitivity specifications | Notification-year fixed effects | Bootstrap p | .744 | 0.744 | outputs/essay3_v4/f3_sensitivities.csv:2 [p_wcr] | MATCH |
| 738 | 9 | All sensitivity specifications | Notification-year fixed effects | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:6 [p_bh] | ROUNDING OK |
| 739 | 9 | All sensitivity specifications | Notification-year fixed effects | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:11 [window] | MATCH |
| 740 | 9 | All sensitivity specifications | Notification-year fixed effects | β (pp) | −1.65 | -0.0165 | outputs/essay3_v4/f3_sensitivities.csv:11 [coef] | MATCH |
| 741 | 9 | All sensitivity specifications | Notification-year fixed effects | CV3 SE (pp) | 7.05 | 0.0705 | outputs/essay3_v4/f3_sensitivities.csv:11 [se_cv3] | MATCH |
| 742 | 9 | All sensitivity specifications | Notification-year fixed effects | CV3 p | .815 | 0.815 | outputs/essay3_v4/f3_sensitivities.csv:11 [p_cv3] | MATCH |
| 743 | 9 | All sensitivity specifications | Notification-year fixed effects | Bootstrap p | .750 | 0.7504 | outputs/essay3_v4/f3_sensitivities.csv:11 [p_wcr] | ROUNDING OK |
| 744 | 9 | All sensitivity specifications | Notification-year fixed effects | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:15 [p_bh] | ROUNDING OK |
| 745 | 9 | All sensitivity specifications | Notification-year fixed effects | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:20 [window] | MATCH |
| 746 | 9 | All sensitivity specifications | Notification-year fixed effects | β (pp) | 5.57 | 0.0557 | outputs/essay3_v4/f3_sensitivities.csv:20 [coef] | MATCH |
| 747 | 9 | All sensitivity specifications | Notification-year fixed effects | CV3 SE (pp) | 8.61 | 0.0861 | outputs/essay3_v4/f3_sensitivities.csv:20 [se_cv3] | MATCH |
| 748 | 9 | All sensitivity specifications | Notification-year fixed effects | CV3 p | .519 | 0.5187 | outputs/essay3_v4/f3_sensitivities.csv:20 [p_cv3] | ROUNDING OK |
| 749 | 9 | All sensitivity specifications | Notification-year fixed effects | Bootstrap p | .461 | 0.4605 | outputs/essay3_v4/f3_sensitivities.csv:20 [p_wcr] | ROUNDING OK (tie) |
| 750 | 9 | All sensitivity specifications | Notification-year fixed effects | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:24 [p_bh] | ROUNDING OK |
| 751 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:3 [window] | MATCH |
| 752 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | β (pp) | 3.95 | 0.0395 | outputs/essay3_v4/f3_sensitivities.csv:3 [coef] | MATCH |
| 753 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | CV3 SE (pp) | 3.41 | 0.0341 | outputs/essay3_v4/f3_sensitivities.csv:3 [se_cv3] | MATCH |
| 754 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | CV3 p | .249 | 0.2485 | outputs/essay3_v4/f3_sensitivities.csv:3 [p_cv3] | ROUNDING OK (tie) |
| 755 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | Bootstrap p | .155 | 0.1551 | outputs/essay3_v4/f3_sensitivities.csv:3 [p_wcr] | ROUNDING OK |
| 756 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:7 [p_bh] | ROUNDING OK |
| 757 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:12 [window] | MATCH |
| 758 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | β (pp) | 4.17 | 0.0417 | outputs/essay3_v4/f3_sensitivities.csv:12 [coef] | MATCH |
| 759 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | CV3 SE (pp) | 7.88 | 0.0788 | outputs/essay3_v4/f3_sensitivities.csv:12 [se_cv3] | MATCH |
| 760 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | CV3 p | .597 | 0.5974 | outputs/essay3_v4/f3_sensitivities.csv:12 [p_cv3] | ROUNDING OK |
| 761 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | Bootstrap p | .484 | 0.4839 | outputs/essay3_v4/f3_sensitivities.csv:12 [p_wcr] | ROUNDING OK |
| 762 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:16 [p_bh] | ROUNDING OK |
| 763 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:21 [window] | MATCH |
| 764 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | β (pp) | 11.09 | 0.1109 | outputs/essay3_v4/f3_sensitivities.csv:21 [coef] | MATCH |
| 765 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | CV3 SE (pp) | 13.89 | 0.1389 | outputs/essay3_v4/f3_sensitivities.csv:21 [se_cv3] | MATCH |
| 766 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | CV3 p | .426 | 0.4263 | outputs/essay3_v4/f3_sensitivities.csv:21 [p_cv3] | ROUNDING OK |
| 767 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | Bootstrap p | .395 | 0.3952 | outputs/essay3_v4/f3_sensitivities.csv:21 [p_wcr] | ROUNDING OK |
| 768 | 9 | All sensitivity specifications | Two-digit SIC fixed effects | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:25 [p_bh] | ROUNDING OK |
| 769 | 9 | All sensitivity specifications | Windows anchored at the breach date | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:4 [window] | MATCH |
| 770 | 9 | All sensitivity specifications | Windows anchored at the breach date | β (pp) | −2.08 | -0.0208 | outputs/essay3_v4/f3_sensitivities.csv:4 [coef] | MATCH |
| 771 | 9 | All sensitivity specifications | Windows anchored at the breach date | CV3 SE (pp) | 3.95 | 0.0395 | outputs/essay3_v4/f3_sensitivities.csv:4 [se_cv3] | MATCH |
| 772 | 9 | All sensitivity specifications | Windows anchored at the breach date | CV3 p | .600 | 0.5997 | outputs/essay3_v4/f3_sensitivities.csv:4 [p_cv3] | ROUNDING OK |
| 773 | 9 | All sensitivity specifications | Windows anchored at the breach date | Bootstrap p | .554 | 0.554 | outputs/essay3_v4/f3_sensitivities.csv:4 [p_wcr] | MATCH |
| 774 | 9 | All sensitivity specifications | Windows anchored at the breach date | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:8 [p_bh] | ROUNDING OK |
| 775 | 9 | All sensitivity specifications | Windows anchored at the breach date | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:13 [window] | MATCH |
| 776 | 9 | All sensitivity specifications | Windows anchored at the breach date | β (pp) | −7.17 | -0.0717 | outputs/essay3_v4/f3_sensitivities.csv:13 [coef] | MATCH |
| 777 | 9 | All sensitivity specifications | Windows anchored at the breach date | CV3 SE (pp) | 6.79 | 0.0679 | outputs/essay3_v4/f3_sensitivities.csv:13 [se_cv3] | MATCH |
| 778 | 9 | All sensitivity specifications | Windows anchored at the breach date | CV3 p | .293 | 0.2934 | outputs/essay3_v4/f3_sensitivities.csv:13 [p_cv3] | ROUNDING OK |
| 779 | 9 | All sensitivity specifications | Windows anchored at the breach date | Bootstrap p | .222 | 0.2216 | outputs/essay3_v4/f3_sensitivities.csv:13 [p_wcr] | ROUNDING OK |
| 780 | 9 | All sensitivity specifications | Windows anchored at the breach date | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:17 [p_bh] | ROUNDING OK |
| 781 | 9 | All sensitivity specifications | Windows anchored at the breach date | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:22 [window] | MATCH |
| 782 | 9 | All sensitivity specifications | Windows anchored at the breach date | β (pp) | −5.06 | -0.0506 | outputs/essay3_v4/f3_sensitivities.csv:22 [coef] | MATCH |
| 783 | 9 | All sensitivity specifications | Windows anchored at the breach date | CV3 SE (pp) | 10.58 | 0.1058 | outputs/essay3_v4/f3_sensitivities.csv:22 [se_cv3] | MATCH |
| 784 | 9 | All sensitivity specifications | Windows anchored at the breach date | CV3 p | .633 | 0.6333 | outputs/essay3_v4/f3_sensitivities.csv:22 [p_cv3] | ROUNDING OK |
| 785 | 9 | All sensitivity specifications | Windows anchored at the breach date | Bootstrap p | .592 | 0.5924 | outputs/essay3_v4/f3_sensitivities.csv:22 [p_wcr] | ROUNDING OK |
| 786 | 9 | All sensitivity specifications | Windows anchored at the breach date | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:26 [p_bh] | ROUNDING OK |
| 787 | 9 | All sensitivity specifications | Excluding pre-announced departures | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:5 [window] | MATCH |
| 788 | 9 | All sensitivity specifications | Excluding pre-announced departures | β (pp) | 1.71 | 0.0171 | outputs/essay3_v4/f3_sensitivities.csv:5 [coef] | MATCH |
| 789 | 9 | All sensitivity specifications | Excluding pre-announced departures | CV3 SE (pp) | 3.03 | 0.0303 | outputs/essay3_v4/f3_sensitivities.csv:5 [se_cv3] | MATCH |
| 790 | 9 | All sensitivity specifications | Excluding pre-announced departures | CV3 p | .572 | 0.572 | outputs/essay3_v4/f3_sensitivities.csv:5 [p_cv3] | MATCH |
| 791 | 9 | All sensitivity specifications | Excluding pre-announced departures | Bootstrap p | .527 | 0.5269 | outputs/essay3_v4/f3_sensitivities.csv:5 [p_wcr] | ROUNDING OK |
| 792 | 9 | All sensitivity specifications | Excluding pre-announced departures | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:9 [p_bh] | ROUNDING OK |
| 793 | 9 | All sensitivity specifications | Excluding pre-announced departures | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:14 [window] | MATCH |
| 794 | 9 | All sensitivity specifications | Excluding pre-announced departures | β (pp) | −0.46 | -0.0046 | outputs/essay3_v4/f3_sensitivities.csv:14 [coef] | MATCH |
| 795 | 9 | All sensitivity specifications | Excluding pre-announced departures | CV3 SE (pp) | 6.67 | 0.0667 | outputs/essay3_v4/f3_sensitivities.csv:14 [se_cv3] | MATCH |
| 796 | 9 | All sensitivity specifications | Excluding pre-announced departures | CV3 p | .945 | 0.945 | outputs/essay3_v4/f3_sensitivities.csv:14 [p_cv3] | MATCH |
| 797 | 9 | All sensitivity specifications | Excluding pre-announced departures | Bootstrap p | .929 | 0.929 | outputs/essay3_v4/f3_sensitivities.csv:14 [p_wcr] | MATCH |
| 798 | 9 | All sensitivity specifications | Excluding pre-announced departures | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:18 [p_bh] | ROUNDING OK |
| 799 | 9 | All sensitivity specifications | Excluding pre-announced departures | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:23 [window] | MATCH |
| 800 | 9 | All sensitivity specifications | Excluding pre-announced departures | β (pp) | 5.64 | 0.0564 | outputs/essay3_v4/f3_sensitivities.csv:23 [coef] | MATCH |
| 801 | 9 | All sensitivity specifications | Excluding pre-announced departures | CV3 SE (pp) | 10.04 | 0.1004 | outputs/essay3_v4/f3_sensitivities.csv:23 [se_cv3] | MATCH |
| 802 | 9 | All sensitivity specifications | Excluding pre-announced departures | CV3 p | .576 | 0.5757 | outputs/essay3_v4/f3_sensitivities.csv:23 [p_cv3] | ROUNDING OK |
| 803 | 9 | All sensitivity specifications | Excluding pre-announced departures | Bootstrap p | .545 | 0.5446 | outputs/essay3_v4/f3_sensitivities.csv:23 [p_wcr] | ROUNDING OK |
| 804 | 9 | All sensitivity specifications | Excluding pre-announced departures | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:27 [p_bh] | ROUNDING OK |
| 805 | 9 | All sensitivity specifications | Without the baseline-rate control | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:6 [window] | MATCH |
| 806 | 9 | All sensitivity specifications | Without the baseline-rate control | β (pp) | 0.38 | 0.0038 | outputs/essay3_v4/f3_sensitivities.csv:6 [coef] | MATCH |
| 807 | 9 | All sensitivity specifications | Without the baseline-rate control | CV3 SE (pp) | 3.17 | 0.0317 | outputs/essay3_v4/f3_sensitivities.csv:6 [se_cv3] | MATCH |
| 808 | 9 | All sensitivity specifications | Without the baseline-rate control | CV3 p | .905 | 0.9054 | outputs/essay3_v4/f3_sensitivities.csv:6 [p_cv3] | ROUNDING OK |
| 809 | 9 | All sensitivity specifications | Without the baseline-rate control | Bootstrap p | .893 | 0.8933 | outputs/essay3_v4/f3_sensitivities.csv:6 [p_wcr] | ROUNDING OK |
| 810 | 9 | All sensitivity specifications | Without the baseline-rate control | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:10 [p_bh] | ROUNDING OK |
| 811 | 9 | All sensitivity specifications | Without the baseline-rate control | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:15 [window] | MATCH |
| 812 | 9 | All sensitivity specifications | Without the baseline-rate control | β (pp) | −3.70 | -0.037 | outputs/essay3_v4/f3_sensitivities.csv:15 [coef] | MATCH |
| 813 | 9 | All sensitivity specifications | Without the baseline-rate control | CV3 SE (pp) | 8.00 | 0.08 | outputs/essay3_v4/f3_sensitivities.csv:15 [se_cv3] | MATCH |
| 814 | 9 | All sensitivity specifications | Without the baseline-rate control | CV3 p | .645 | 0.6446 | outputs/essay3_v4/f3_sensitivities.csv:15 [p_cv3] | ROUNDING OK |
| 815 | 9 | All sensitivity specifications | Without the baseline-rate control | Bootstrap p | .605 | 0.6052 | outputs/essay3_v4/f3_sensitivities.csv:15 [p_wcr] | ROUNDING OK |
| 816 | 9 | All sensitivity specifications | Without the baseline-rate control | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:19 [p_bh] | ROUNDING OK |
| 817 | 9 | All sensitivity specifications | Without the baseline-rate control | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:24 [window] | MATCH |
| 818 | 9 | All sensitivity specifications | Without the baseline-rate control | β (pp) | 2.26 | 0.0226 | outputs/essay3_v4/f3_sensitivities.csv:24 [coef] | MATCH |
| 819 | 9 | All sensitivity specifications | Without the baseline-rate control | CV3 SE (pp) | 9.75 | 0.0975 | outputs/essay3_v4/f3_sensitivities.csv:24 [se_cv3] | MATCH |
| 820 | 9 | All sensitivity specifications | Without the baseline-rate control | CV3 p | .817 | 0.8173 | outputs/essay3_v4/f3_sensitivities.csv:24 [p_cv3] | ROUNDING OK |
| 821 | 9 | All sensitivity specifications | Without the baseline-rate control | Bootstrap p | .802 | 0.8015 | outputs/essay3_v4/f3_sensitivities.csv:24 [p_wcr] | ROUNDING OK (tie) |
| 822 | 9 | All sensitivity specifications | Without the baseline-rate control | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:28 [p_bh] | ROUNDING OK |
| 823 | 9 | All sensitivity specifications | Departures dated by the restating filing | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:7 [window] | MATCH |
| 824 | 9 | All sensitivity specifications | Departures dated by the restating filing | β (pp) | 3.42 | 0.0342 | outputs/essay3_v4/f3_sensitivities.csv:7 [coef] | MATCH |
| 825 | 9 | All sensitivity specifications | Departures dated by the restating filing | CV3 SE (pp) | 5.89 | 0.0589 | outputs/essay3_v4/f3_sensitivities.csv:7 [se_cv3] | MATCH |
| 826 | 9 | All sensitivity specifications | Departures dated by the restating filing | CV3 p | .562 | 0.562 | outputs/essay3_v4/f3_sensitivities.csv:7 [p_cv3] | MATCH |
| 827 | 9 | All sensitivity specifications | Departures dated by the restating filing | Bootstrap p | .667 | 0.6665 | outputs/essay3_v4/f3_sensitivities.csv:7 [p_wcr] | ROUNDING OK (tie) |
| 828 | 9 | All sensitivity specifications | Departures dated by the restating filing | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:11 [p_bh] | ROUNDING OK |
| 829 | 9 | All sensitivity specifications | Departures dated by the restating filing | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:16 [window] | MATCH |
| 830 | 9 | All sensitivity specifications | Departures dated by the restating filing | β (pp) | −1.07 | -0.0107 | outputs/essay3_v4/f3_sensitivities.csv:16 [coef] | MATCH |
| 831 | 9 | All sensitivity specifications | Departures dated by the restating filing | CV3 SE (pp) | 9.66 | 0.0966 | outputs/essay3_v4/f3_sensitivities.csv:16 [se_cv3] | MATCH |
| 832 | 9 | All sensitivity specifications | Departures dated by the restating filing | CV3 p | .912 | 0.9119 | outputs/essay3_v4/f3_sensitivities.csv:16 [p_cv3] | ROUNDING OK |
| 833 | 9 | All sensitivity specifications | Departures dated by the restating filing | Bootstrap p | .894 | 0.8938 | outputs/essay3_v4/f3_sensitivities.csv:16 [p_wcr] | ROUNDING OK |
| 834 | 9 | All sensitivity specifications | Departures dated by the restating filing | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:20 [p_bh] | ROUNDING OK |
| 835 | 9 | All sensitivity specifications | Departures dated by the restating filing | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:25 [window] | MATCH |
| 836 | 9 | All sensitivity specifications | Departures dated by the restating filing | β (pp) | 0.30 | 0.003 | outputs/essay3_v4/f3_sensitivities.csv:25 [coef] | MATCH |
| 837 | 9 | All sensitivity specifications | Departures dated by the restating filing | CV3 SE (pp) | 14.80 | 0.148 | outputs/essay3_v4/f3_sensitivities.csv:25 [se_cv3] | MATCH |
| 838 | 9 | All sensitivity specifications | Departures dated by the restating filing | CV3 p | .984 | 0.984 | outputs/essay3_v4/f3_sensitivities.csv:25 [p_cv3] | MATCH |
| 839 | 9 | All sensitivity specifications | Departures dated by the restating filing | Bootstrap p | .984 | 0.9837 | outputs/essay3_v4/f3_sensitivities.csv:25 [p_wcr] | ROUNDING OK |
| 840 | 9 | All sensitivity specifications | Departures dated by the restating filing | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:29 [p_bh] | ROUNDING OK |
| 841 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Specification | .842 | 0.842 | outputs/essay3_v4/f3_sensitivities.csv:8 [sensitivity] | MATCH |
| 842 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Specification | .750 | 0.750 | outputs/essay3_v4/f3_sensitivities.csv:8 [sensitivity] | MATCH |
| 843 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:8 [window] | MATCH |
| 844 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | β (pp) | 0.07 | 0.0007 | outputs/essay3_v4/f3_sensitivities.csv:8 [coef] | MATCH |
| 845 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | CV3 SE (pp) | 4.30 | 0.043 | outputs/essay3_v4/f3_sensitivities.csv:8 [se_cv3] | MATCH |
| 846 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | CV3 p | .986 | 0.9864 | outputs/essay3_v4/f3_sensitivities.csv:8 [p_cv3] | ROUNDING OK |
| 847 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Bootstrap p | .984 | 0.9837 | outputs/essay3_v4/f3_sensitivities.csv:8 [p_wcr] | ROUNDING OK |
| 848 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:12 [p_bh] | ROUNDING OK |
| 849 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Specification | .842 | 0.842 | outputs/essay3_v4/f3_sensitivities.csv:17 [sensitivity] | MATCH |
| 850 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Specification | .750 | 0.750 | outputs/essay3_v4/f3_sensitivities.csv:17 [sensitivity] | MATCH |
| 851 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:17 [window] | MATCH |
| 852 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | β (pp) | −6.82 | -0.0682 | outputs/essay3_v4/f3_sensitivities.csv:17 [coef] | MATCH |
| 853 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | CV3 SE (pp) | 10.34 | 0.1034 | outputs/essay3_v4/f3_sensitivities.csv:17 [se_cv3] | MATCH |
| 854 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | CV3 p | .511 | 0.5107 | outputs/essay3_v4/f3_sensitivities.csv:17 [p_cv3] | ROUNDING OK |
| 855 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Bootstrap p | .404 | 0.4043 | outputs/essay3_v4/f3_sensitivities.csv:17 [p_wcr] | ROUNDING OK |
| 856 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:21 [p_bh] | ROUNDING OK |
| 857 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Specification | .842 | 0.842 | outputs/essay3_v4/f3_sensitivities.csv:26 [sensitivity] | MATCH |
| 858 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Specification | .750 | 0.750 | outputs/essay3_v4/f3_sensitivities.csv:26 [sensitivity] | MATCH |
| 859 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:26 [window] | MATCH |
| 860 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | β (pp) | −1.03 | -0.0103 | outputs/essay3_v4/f3_sensitivities.csv:26 [coef] | MATCH |
| 861 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | CV3 SE (pp) | 12.49 | 0.1249 | outputs/essay3_v4/f3_sensitivities.csv:26 [se_cv3] | MATCH |
| 862 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | CV3 p | .935 | 0.9347 | outputs/essay3_v4/f3_sensitivities.csv:26 [p_cv3] | ROUNDING OK |
| 863 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | Bootstrap p | .927 | 0.9267 | outputs/essay3_v4/f3_sensitivities.csv:26 [p_wcr] | ROUNDING OK |
| 864 | 9 | All sensitivity specifications | Recall-corrected (treated .842, control .750) | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:30 [p_bh] | ROUNDING OK |
| 865 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Specification | .604 | 0.604 | outputs/essay3_v4/f3_sensitivities.csv:9 [sensitivity] | MATCH |
| 866 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Specification | .927 | 0.927 | outputs/essay3_v4/f3_sensitivities.csv:9 [sensitivity] | MATCH |
| 867 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:9 [window] | MATCH |
| 868 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | β (pp) | 2.22 | 0.0222 | outputs/essay3_v4/f3_sensitivities.csv:9 [coef] | MATCH |
| 869 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | CV3 SE (pp) | 4.37 | 0.0437 | outputs/essay3_v4/f3_sensitivities.csv:9 [se_cv3] | MATCH |
| 870 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | CV3 p | .613 | 0.6126 | outputs/essay3_v4/f3_sensitivities.csv:9 [p_cv3] | ROUNDING OK |
| 871 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Bootstrap p | .574 | 0.5737 | outputs/essay3_v4/f3_sensitivities.csv:9 [p_wcr] | ROUNDING OK |
| 872 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:13 [p_bh] | ROUNDING OK |
| 873 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Specification | .604 | 0.604 | outputs/essay3_v4/f3_sensitivities.csv:18 [sensitivity] | MATCH |
| 874 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Specification | .927 | 0.927 | outputs/essay3_v4/f3_sensitivities.csv:18 [sensitivity] | MATCH |
| 875 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:18 [window] | MATCH |
| 876 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | β (pp) | 0.96 | 0.0096 | outputs/essay3_v4/f3_sensitivities.csv:18 [coef] | MATCH |
| 877 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | CV3 SE (pp) | 9.61 | 0.0961 | outputs/essay3_v4/f3_sensitivities.csv:18 [se_cv3] | MATCH |
| 878 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | CV3 p | .921 | 0.9208 | outputs/essay3_v4/f3_sensitivities.csv:18 [p_cv3] | ROUNDING OK |
| 879 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Bootstrap p | .902 | 0.9019 | outputs/essay3_v4/f3_sensitivities.csv:18 [p_wcr] | ROUNDING OK |
| 880 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:22 [p_bh] | ROUNDING OK |
| 881 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Specification | .604 | 0.604 | outputs/essay3_v4/f3_sensitivities.csv:27 [sensitivity] | MATCH |
| 882 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Specification | .927 | 0.927 | outputs/essay3_v4/f3_sensitivities.csv:27 [sensitivity] | MATCH |
| 883 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:27 [window] | MATCH |
| 884 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | β (pp) | 18.83 | 0.1883 | outputs/essay3_v4/f3_sensitivities.csv:27 [coef] | MATCH |
| 885 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | CV3 SE (pp) | 14.23 | 0.1423 | outputs/essay3_v4/f3_sensitivities.csv:27 [se_cv3] | MATCH |
| 886 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | CV3 p | .188 | 0.1883 | outputs/essay3_v4/f3_sensitivities.csv:27 [p_cv3] | ROUNDING OK |
| 887 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | Bootstrap p | .168 | 0.1676 | outputs/essay3_v4/f3_sensitivities.csv:27 [p_wcr] | ROUNDING OK |
| 888 | 9 | All sensitivity specifications | Recall-corrected bound (treated .604, control .927 | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:31 [p_bh] | ROUNDING OK |
| 889 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Specification | .966 | 0.966 | outputs/essay3_v4/f3_sensitivities.csv:10 [sensitivity] | MATCH |
| 890 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Specification | .476 | 0.476 | outputs/essay3_v4/f3_sensitivities.csv:10 [sensitivity] | MATCH |
| 891 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Window (days) | 30 | 30 | outputs/essay3_v4/f3_sensitivities.csv:10 [window] | MATCH |
| 892 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | β (pp) | −2.48 | -0.0248 | outputs/essay3_v4/f3_sensitivities.csv:10 [coef] | MATCH |
| 893 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | CV3 SE (pp) | 6.11 | 0.0611 | outputs/essay3_v4/f3_sensitivities.csv:10 [se_cv3] | MATCH |
| 894 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | CV3 p | .685 | 0.685 | outputs/essay3_v4/f3_sensitivities.csv:10 [p_cv3] | MATCH |
| 895 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Bootstrap p | .633 | 0.6331 | outputs/essay3_v4/f3_sensitivities.csv:10 [p_wcr] | ROUNDING OK |
| 896 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:14 [p_bh] | ROUNDING OK |
| 897 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Specification | .966 | 0.966 | outputs/essay3_v4/f3_sensitivities.csv:19 [sensitivity] | MATCH |
| 898 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Specification | .476 | 0.476 | outputs/essay3_v4/f3_sensitivities.csv:19 [sensitivity] | MATCH |
| 899 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Window (days) | 90 | 90 | outputs/essay3_v4/f3_sensitivities.csv:19 [window] | MATCH |
| 900 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | β (pp) | −18.54 | -0.1854 | outputs/essay3_v4/f3_sensitivities.csv:19 [coef] | MATCH |
| 901 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | CV3 SE (pp) | 15.52 | 0.1552 | outputs/essay3_v4/f3_sensitivities.csv:19 [se_cv3] | MATCH |
| 902 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | CV3 p | .235 | 0.2346 | outputs/essay3_v4/f3_sensitivities.csv:19 [p_cv3] | ROUNDING OK |
| 903 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Bootstrap p | .125 | 0.1249 | outputs/essay3_v4/f3_sensitivities.csv:19 [p_wcr] | ROUNDING OK |
| 904 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:23 [p_bh] | ROUNDING OK |
| 905 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Specification | .966 | 0.966 | outputs/essay3_v4/f3_sensitivities.csv:28 [sensitivity] | MATCH |
| 906 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Specification | .476 | 0.476 | outputs/essay3_v4/f3_sensitivities.csv:28 [sensitivity] | MATCH |
| 907 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Window (days) | 180 | 180 | outputs/essay3_v4/f3_sensitivities.csv:28 [window] | MATCH |
| 908 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | β (pp) | −25.27 | -0.2527 | outputs/essay3_v4/f3_sensitivities.csv:28 [coef] | MATCH |
| 909 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | CV3 SE (pp) | 15.84 | 0.1584 | outputs/essay3_v4/f3_sensitivities.csv:28 [se_cv3] | MATCH |
| 910 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | CV3 p | .113 | 0.1132 | outputs/essay3_v4/f3_sensitivities.csv:28 [p_cv3] | ROUNDING OK |
| 911 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | Bootstrap p | .071 | 0.0706 | outputs/essay3_v4/f3_sensitivities.csv:28 [p_wcr] | ROUNDING OK |
| 912 | 9 | All sensitivity specifications | Recall-corrected bound (treated .966, control .476 | BH-adjusted p | .986 | 0.9864 | outputs/essay3_v4/i_tests.csv:32 [p_bh] | ROUNDING OK |
| 913 | 9 | Two-digit SIC composition of the sample | SIC 48 | SIC cell | 48 | 48 | outputs/essay3_v4/f3_sic2_cells.csv:21 [sic2] | MATCH |
| 914 | 9 | Two-digit SIC composition of the sample | SIC 48 | Events | 144 | 144 | outputs/essay3_v4/f3_sic2_cells.csv:21 [events] | MATCH |
| 915 | 9 | Two-digit SIC composition of the sample | SIC 48 | Treated | 104 | 104 | outputs/essay3_v4/f3_sic2_cells.csv:21 [treated] | MATCH |
| 916 | 9 | Two-digit SIC composition of the sample | SIC 48 | Control | 40 | 40 | outputs/essay3_v4/f3_sic2_cells.csv:21 [control] | MATCH |
| 917 | 9 | Two-digit SIC composition of the sample | SIC 73 | SIC cell | 73 | 73 | outputs/essay3_v4/f3_sic2_cells.csv:34 [sic2] | MATCH |
| 918 | 9 | Two-digit SIC composition of the sample | SIC 73 | Events | 146 | 146 | outputs/essay3_v4/f3_sic2_cells.csv:34 [events] | MATCH |
| 919 | 9 | Two-digit SIC composition of the sample | SIC 73 | Treated | 5 | 5 | outputs/essay3_v4/f3_sic2_cells.csv:34 [treated] | MATCH |
| 920 | 9 | Two-digit SIC composition of the sample | SIC 73 | Control | 141 | 141 | outputs/essay3_v4/f3_sic2_cells.csv:34 [control] | MATCH |
| 921 | 9 | Two-digit SIC composition of the sample | Other cells (34) | SIC cell | 34 | 34 | outputs/essay3_v4/f3_sic2_cells.csv:2 [sic2]; outputs/essay3_v4/f3_sic2_cells.csv:3 [sic2]; outputs/essay3_v4/f3_sic2_cells.csv:4 [sic2]; +31 more (ARITH: number of cells without a treated event) | MATCH |
| 922 | 9 | Two-digit SIC composition of the sample | Other cells (34) | Events | 115 | 115 | outputs/essay3_v4/f3_sic2_cells.csv:2 [events]; outputs/essay3_v4/f3_sic2_cells.csv:3 [events]; outputs/essay3_v4/f3_sic2_cells.csv:4 [events]; +31 more (ARITH: sum of events, cells without a treated event) | MATCH |
| 923 | 9 | Two-digit SIC composition of the sample | Other cells (34) | Treated | 0 | 0 | outputs/essay3_v4/f3_sic2_cells.csv:2 [treated]; outputs/essay3_v4/f3_sic2_cells.csv:3 [treated]; outputs/essay3_v4/f3_sic2_cells.csv:4 [treated]; +31 more (ARITH: sum of treated, cells without a treated event) | MATCH |
| 924 | 9 | Two-digit SIC composition of the sample | Other cells (34) | Control | 115 | 115 | outputs/essay3_v4/f3_sic2_cells.csv:2 [control]; outputs/essay3_v4/f3_sic2_cells.csv:3 [control]; outputs/essay3_v4/f3_sic2_cells.csv:4 [control]; +31 more (ARITH: sum of control, cells without a treated event) | MATCH |
| 925 | 9 | Two-digit SIC composition of the sample | Total | Events | 405 | 405 | outputs/essay3_v4/f3_sic2_cells.csv:2 [events]; outputs/essay3_v4/f3_sic2_cells.csv:3 [events]; outputs/essay3_v4/f3_sic2_cells.csv:4 [events]; +33 more (ARITH: sum of events) | MATCH |
| 926 | 9 | Two-digit SIC composition of the sample | Total | Treated | 109 | 109 | outputs/essay3_v4/f3_sic2_cells.csv:2 [treated]; outputs/essay3_v4/f3_sic2_cells.csv:3 [treated]; outputs/essay3_v4/f3_sic2_cells.csv:4 [treated]; +33 more (ARITH: sum of treated) | MATCH |
| 927 | 9 | Two-digit SIC composition of the sample | Total | Control | 296 | 296 | outputs/essay3_v4/f3_sic2_cells.csv:2 [control]; outputs/essay3_v4/f3_sic2_cells.csv:3 [control]; outputs/essay3_v4/f3_sic2_cells.csv:4 [control]; +33 more (ARITH: sum of control) | MATCH |
| 928 | 9 | note | note |  | 405 | 405 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"] | MATCH |
| 929 | 9 | note | note |  | 27 | 27 | outputs/essay3_v4/i_tests.csv [count of family == sensitivities] | MATCH |
| 930 | 9 | note | note |  | 31 | 31 | outputs/essay3_v4/constants_essay3_v4.json:94 ["n_tests"] | MATCH |
| 931 | 9 | note | note |  | 3 | 3 | outputs/essay3_v4/i_tests.csv [count of family == primary H6] | MATCH |
| 932 | 9 | note | note |  | 1 | 1 | outputs/essay3_v4/i_tests.csv [count of family == placebo] | MATCH |
| 933 | 9 | note | note |  | 27 | 27 | outputs/essay3_v4/i_tests.csv [count of family == sensitivities] | MATCH |
| 934 | 9 | note | note |  | 10 | 10 | outputs/essay3_v4/ANALYSIS_PLAN_V4.md:91 | MATCH |
| 935 | 9 | note | note |  | 48 | 48 | outputs/essay3_v4/f3_sic2_cells.csv:21 [sic2] | MATCH |
| 936 | 9 | note | note |  | 73 | 73 | outputs/essay3_v4/f3_sic2_cells.csv:34 [sic2] | MATCH |
| 937 | 10 | Leave-one-cluster-out | 30 | Reversing clusters (β without, pp) | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 938 | 10 | Leave-one-cluster-out | 30 | Reversing clusters (β without, pp) | −1.64 | -0.0164 | outputs/essay3_v4/f1_cv3_variance_shares.csv:87 [coef_without] | MATCH |
| 939 | 10 | Leave-one-cluster-out | 30 | Reversing clusters (β without, pp) | Sprint Corporation | Sprint Corporation | outputs/essay3_q4/table02.csv:4 [org_name] | MATCH |
| 940 | 10 | Leave-one-cluster-out | 30 | Reversing clusters (β without, pp) | −0.25 | -0.0025 | outputs/essay3_v4/f1_cv3_variance_shares.csv:29 [coef_without] | MATCH |
| 941 | 10 | Leave-one-cluster-out | 30 | Reversing clusters (β without, pp) | Sirius XM Radio Inc. | Sirius XM Radio Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [name] | MATCH |
| 942 | 10 | Leave-one-cluster-out | 30 | Reversing clusters (β without, pp) | −0.13 | -0.0013 | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [coef_without] | MATCH |
| 943 | 10 | Leave-one-cluster-out | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f3_loco.csv:2 [window] | MATCH |
| 944 | 10 | Leave-one-cluster-out | 30 | Full-sample β (pp) | 0.40 | 0.004 | outputs/essay3_v4/f3_loco.csv:2 [full_coef] | MATCH |
| 945 | 10 | Leave-one-cluster-out | 30 | Range across deletions (pp) | −1.64 | -0.0164 | outputs/essay3_v4/f3_loco.csv:2 [loco_min] | MATCH |
| 946 | 10 | Leave-one-cluster-out | 30 | Range across deletions (pp) | 2.00 | 0.02 | outputs/essay3_v4/f3_loco.csv:2 [loco_max] | MATCH |
| 947 | 10 | Leave-one-cluster-out | 30 | Sign reversals | 3 | 3 | outputs/essay3_v4/f3_loco.csv:2 [sign_flips] | MATCH |
| 948 | 10 | Leave-one-cluster-out | 30 | T-Mobile deleted (pp) | −1.64 | -0.0164 | outputs/essay3_v4/f3_loco.csv:2 [without_TMobile] | MATCH |
| 949 | 10 | Leave-one-cluster-out | 30 | Sprint deleted (pp) | −0.25 | -0.0025 | outputs/essay3_v4/f3_loco.csv:2 [without_Sprint] | MATCH |
| 950 | 10 | Leave-one-cluster-out | 90 | Reversing clusters (β without, pp) | Fidelity National Information Services, Inc. | Fidelity National Information Services, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [name] | MATCH |
| 951 | 10 | Leave-one-cluster-out | 90 | Reversing clusters (β without, pp) | 2.04 | 0.0204 | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [coef_without] | MATCH |
| 952 | 10 | Leave-one-cluster-out | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f3_loco.csv:3 [window] | MATCH |
| 953 | 10 | Leave-one-cluster-out | 90 | Full-sample β (pp) | −4.10 | -0.041 | outputs/essay3_v4/f3_loco.csv:3 [full_coef] | MATCH |
| 954 | 10 | Leave-one-cluster-out | 90 | Range across deletions (pp) | −6.87 | -0.0687 | outputs/essay3_v4/f3_loco.csv:3 [loco_min] | MATCH |
| 955 | 10 | Leave-one-cluster-out | 90 | Range across deletions (pp) | 2.04 | 0.0204 | outputs/essay3_v4/f3_loco.csv:3 [loco_max] | MATCH |
| 956 | 10 | Leave-one-cluster-out | 90 | Sign reversals | 1 | 1 | outputs/essay3_v4/f3_loco.csv:3 [sign_flips] | MATCH |
| 957 | 10 | Leave-one-cluster-out | 90 | T-Mobile deleted (pp) | −6.87 | -0.0687 | outputs/essay3_v4/f3_loco.csv:3 [without_TMobile] | MATCH |
| 958 | 10 | Leave-one-cluster-out | 90 | Sprint deleted (pp) | −4.24 | -0.0424 | outputs/essay3_v4/f3_loco.csv:3 [without_Sprint] | MATCH |
| 959 | 10 | Leave-one-cluster-out | 180 | Reversing clusters (β without, pp) | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 960 | 10 | Leave-one-cluster-out | 180 | Reversing clusters (β without, pp) | −3.49 | -0.0349 | outputs/essay3_v4/f1_cv3_variance_shares.csv:325 [coef_without] | MATCH |
| 961 | 10 | Leave-one-cluster-out | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f3_loco.csv:4 [window] | MATCH |
| 962 | 10 | Leave-one-cluster-out | 180 | Full-sample β (pp) | 2.33 | 0.0233 | outputs/essay3_v4/f3_loco.csv:4 [full_coef] | MATCH |
| 963 | 10 | Leave-one-cluster-out | 180 | Range across deletions (pp) | −3.49 | -0.0349 | outputs/essay3_v4/f3_loco.csv:4 [loco_min] | MATCH |
| 964 | 10 | Leave-one-cluster-out | 180 | Range across deletions (pp) | 6.23 | 0.0623 | outputs/essay3_v4/f3_loco.csv:4 [loco_max] | MATCH |
| 965 | 10 | Leave-one-cluster-out | 180 | Sign reversals | 1 | 1 | outputs/essay3_v4/f3_loco.csv:4 [sign_flips] | MATCH |
| 966 | 10 | Leave-one-cluster-out | 180 | T-Mobile deleted (pp) | −3.49 | -0.0349 | outputs/essay3_v4/f3_loco.csv:4 [without_TMobile] | MATCH |
| 967 | 10 | Leave-one-cluster-out | 180 | Sprint deleted (pp) | 1.66 | 0.0166 | outputs/essay3_v4/f3_loco.csv:4 [without_Sprint] | MATCH |
| 968 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:87 [window] | MATCH |
| 969 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 970 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:87 [treated_cluster] | MATCH |
| 971 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 26 | 26 | outputs/essay3_v4/f1_cv3_variance_shares.csv:87 [n_events] | MATCH |
| 972 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 36.9 | 0.3692 | outputs/essay3_v4/f1_cv3_variance_shares.csv:87 [share] | ROUNDING OK |
| 973 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | −1.64 | -0.0164 | outputs/essay3_v4/f1_cv3_variance_shares.csv:87 [coef_without] | MATCH |
| 974 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:82 [window] | MATCH |
| 975 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Fidelity National Information Services, Inc. | Fidelity National Information Services, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:82 [name] | MATCH |
| 976 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:82 [treated_cluster] | MATCH |
| 977 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 12 | 12 | outputs/essay3_v4/f1_cv3_variance_shares.csv:82 [n_events] | MATCH |
| 978 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 22.7 | 0.2266 | outputs/essay3_v4/f1_cv3_variance_shares.csv:82 [share] | ROUNDING OK |
| 979 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | 2.00 | 0.02 | outputs/essay3_v4/f1_cv3_variance_shares.csv:82 [coef_without] | MATCH |
| 980 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:118 [window] | MATCH |
| 981 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Corebridge Financial, Inc. | Corebridge Financial, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:118 [name] | MATCH |
| 982 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:118 [treated_cluster] | MATCH |
| 983 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 1 | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:118 [n_events] | MATCH |
| 984 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 18.3 | 0.1832 | outputs/essay3_v4/f1_cv3_variance_shares.csv:118 [share] | ROUNDING OK |
| 985 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | 1.83 | 0.0183 | outputs/essay3_v4/f1_cv3_variance_shares.csv:118 [coef_without] | MATCH |
| 986 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:43 [window] | MATCH |
| 987 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | AT&T | AT&T | outputs/essay3_q4/table02.csv:3 [org_name] | MATCH |
| 988 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:43 [treated_cluster] | MATCH |
| 989 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 26 | 26 | outputs/essay3_v4/f1_cv3_variance_shares.csv:43 [n_events] | MATCH |
| 990 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 4.2 | 0.0424 | outputs/essay3_v4/f1_cv3_variance_shares.csv:43 [share] | ROUNDING OK |
| 991 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | 1.09 | 0.0109 | outputs/essay3_v4/f1_cv3_variance_shares.csv:43 [coef_without] | MATCH |
| 992 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:29 [window] | MATCH |
| 993 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Sprint Corporation | Sprint Corporation | outputs/essay3_q4/table02.csv:4 [org_name] | MATCH |
| 994 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:29 [treated_cluster] | MATCH |
| 995 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 12 | 12 | outputs/essay3_v4/f1_cv3_variance_shares.csv:29 [n_events] | MATCH |
| 996 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 3.7 | 0.0374 | outputs/essay3_v4/f1_cv3_variance_shares.csv:29 [share] | ROUNDING OK |
| 997 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | −0.25 | -0.0025 | outputs/essay3_v4/f1_cv3_variance_shares.csv:29 [coef_without] | MATCH |
| 998 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [window] | MATCH |
| 999 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Sirius XM Radio Inc. | Sirius XM Radio Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [name] | MATCH |
| 1000 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [treated_cluster] | MATCH |
| 1001 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 15 | 15 | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [n_events] | MATCH |
| 1002 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 2.4 | 0.0243 | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [share] | ROUNDING OK |
| 1003 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | −0.13 | -0.0013 | outputs/essay3_v4/f1_cv3_variance_shares.csv:61 [coef_without] | MATCH |
| 1004 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:34 [window] | MATCH |
| 1005 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Apple Inc. | Apple Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:34 [name] | MATCH |
| 1006 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:34 [treated_cluster] | MATCH |
| 1007 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 7 | 7 | outputs/essay3_v4/f1_cv3_variance_shares.csv:34 [n_events] | MATCH |
| 1008 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 2.3 | 0.0226 | outputs/essay3_v4/f1_cv3_variance_shares.csv:34 [share] | ROUNDING OK |
| 1009 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | 0.90 | 0.009 | outputs/essay3_v4/f1_cv3_variance_shares.csv:34 [coef_without] | MATCH |
| 1010 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:75 [window] | MATCH |
| 1011 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Charter Communications, Inc. | Charter Communications, Inc. | outputs/essay3_q4/table02.csv:7 [org_name] | MATCH |
| 1012 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:75 [treated_cluster] | MATCH |
| 1013 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 8 | 8 | outputs/essay3_v4/f1_cv3_variance_shares.csv:75 [n_events] | MATCH |
| 1014 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 1.4 | 0.0142 | outputs/essay3_v4/f1_cv3_variance_shares.csv:75 [share] | ROUNDING OK |
| 1015 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | 0.80 | 0.008 | outputs/essay3_v4/f1_cv3_variance_shares.csv:75 [coef_without] | MATCH |
| 1016 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:77 [window] | MATCH |
| 1017 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Salesforce.com | Salesforce.com | outputs/essay3_v4/f1_cv3_variance_shares.csv:77 [name] | MATCH |
| 1018 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:77 [treated_cluster] | MATCH |
| 1019 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 1 | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:77 [n_events] | MATCH |
| 1020 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 1.1 | 0.0113 | outputs/essay3_v4/f1_cv3_variance_shares.csv:77 [share] | ROUNDING OK |
| 1021 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | 0.04 | 0.0004 | outputs/essay3_v4/f1_cv3_variance_shares.csv:77 [coef_without] | MATCH |
| 1022 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/f1_cv3_variance_shares.csv:83 [window] | MATCH |
| 1023 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Cluster | Seagate US LLC | Seagate US LLC | outputs/essay3_v4/f1_cv3_variance_shares.csv:83 [name] | MATCH |
| 1024 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:83 [treated_cluster] | MATCH |
| 1025 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Events | 3 | 3 | outputs/essay3_v4/f1_cv3_variance_shares.csv:83 [n_events] | MATCH |
| 1026 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | Share of variance (%) | 1.0 | 0.0098 | outputs/essay3_v4/f1_cv3_variance_shares.csv:83 [share] | ROUNDING OK |
| 1027 | 10 | Clusters with the largest share of CV3 jackknife variance | 30 | β without (pp) | 0.73 | 0.0073 | outputs/essay3_v4/f1_cv3_variance_shares.csv:83 [coef_without] | MATCH |
| 1028 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [window] | MATCH |
| 1029 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | Fidelity National Information Services, Inc. | Fidelity National Information Services, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [name] | MATCH |
| 1030 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [treated_cluster] | MATCH |
| 1031 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 12 | 12 | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [n_events] | MATCH |
| 1032 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 59.2 | 0.5917 | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [share] | ROUNDING OK |
| 1033 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | 2.04 | 0.0204 | outputs/essay3_v4/f1_cv3_variance_shares.csv:201 [coef_without] | MATCH |
| 1034 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:206 [window] | MATCH |
| 1035 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 1036 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:206 [treated_cluster] | MATCH |
| 1037 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 26 | 26 | outputs/essay3_v4/f1_cv3_variance_shares.csv:206 [n_events] | MATCH |
| 1038 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 12.4 | 0.1235 | outputs/essay3_v4/f1_cv3_variance_shares.csv:206 [share] | ROUNDING OK (tie) |
| 1039 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −6.87 | -0.0687 | outputs/essay3_v4/f1_cv3_variance_shares.csv:206 [coef_without] | MATCH |
| 1040 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:162 [window] | MATCH |
| 1041 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | AT&T | AT&T | outputs/essay3_q4/table02.csv:3 [org_name] | MATCH |
| 1042 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:162 [treated_cluster] | MATCH |
| 1043 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 26 | 26 | outputs/essay3_v4/f1_cv3_variance_shares.csv:162 [n_events] | MATCH |
| 1044 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 5.9 | 0.059 | outputs/essay3_v4/f1_cv3_variance_shares.csv:162 [share] | MATCH |
| 1045 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −2.15 | -0.0215 | outputs/essay3_v4/f1_cv3_variance_shares.csv:162 [coef_without] | MATCH |
| 1046 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:180 [window] | MATCH |
| 1047 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | Sirius XM Radio Inc. | Sirius XM Radio Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:180 [name] | MATCH |
| 1048 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:180 [treated_cluster] | MATCH |
| 1049 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 15 | 15 | outputs/essay3_v4/f1_cv3_variance_shares.csv:180 [n_events] | MATCH |
| 1050 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 4.1 | 0.0411 | outputs/essay3_v4/f1_cv3_variance_shares.csv:180 [share] | ROUNDING OK |
| 1051 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −5.68 | -0.0568 | outputs/essay3_v4/f1_cv3_variance_shares.csv:180 [coef_without] | MATCH |
| 1052 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:237 [window] | MATCH |
| 1053 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | Corebridge Financial, Inc. | Corebridge Financial, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:237 [name] | MATCH |
| 1054 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:237 [treated_cluster] | MATCH |
| 1055 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 1 | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:237 [n_events] | MATCH |
| 1056 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 2.4 | 0.0239 | outputs/essay3_v4/f1_cv3_variance_shares.csv:237 [share] | ROUNDING OK |
| 1057 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −2.85 | -0.0285 | outputs/essay3_v4/f1_cv3_variance_shares.csv:237 [coef_without] | MATCH |
| 1058 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:126 [window] | MATCH |
| 1059 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | Frontier Communications Parent, Inc. | Frontier Communications Parent, Inc. | outputs/essay3_q4/table02.csv:9 [org_name] | MATCH |
| 1060 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:126 [treated_cluster] | MATCH |
| 1061 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 4 | 4 | outputs/essay3_v4/f1_cv3_variance_shares.csv:126 [n_events] | MATCH |
| 1062 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 1.9 | 0.0191 | outputs/essay3_v4/f1_cv3_variance_shares.csv:126 [share] | ROUNDING OK |
| 1063 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −5.17 | -0.0517 | outputs/essay3_v4/f1_cv3_variance_shares.csv:126 [coef_without] | MATCH |
| 1064 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:185 [window] | MATCH |
| 1065 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | DISH Network, LLC | DISH Network, LLC | outputs/essay3_q4/table02.csv:11 [org_name] | MATCH |
| 1066 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:185 [treated_cluster] | MATCH |
| 1067 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 2 | 2 | outputs/essay3_v4/f1_cv3_variance_shares.csv:185 [n_events] | MATCH |
| 1068 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 1.7 | 0.0171 | outputs/essay3_v4/f1_cv3_variance_shares.csv:185 [share] | ROUNDING OK |
| 1069 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −5.11 | -0.0511 | outputs/essay3_v4/f1_cv3_variance_shares.csv:185 [coef_without] | MATCH |
| 1070 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:188 [window] | MATCH |
| 1071 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | Yum! Brands, Inc. | Yum! Brands, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:188 [name] | MATCH |
| 1072 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:188 [treated_cluster] | MATCH |
| 1073 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 1 | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:188 [n_events] | MATCH |
| 1074 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 1.3 | 0.0127 | outputs/essay3_v4/f1_cv3_variance_shares.csv:188 [share] | ROUNDING OK |
| 1075 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −3.18 | -0.0318 | outputs/essay3_v4/f1_cv3_variance_shares.csv:188 [coef_without] | MATCH |
| 1076 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:166 [window] | MATCH |
| 1077 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | Microsoft Corporation | Microsoft Corporation | outputs/essay3_v4/f1_cv3_variance_shares.csv:166 [name] | MATCH |
| 1078 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:166 [treated_cluster] | MATCH |
| 1079 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 5 | 5 | outputs/essay3_v4/f1_cv3_variance_shares.csv:166 [n_events] | MATCH |
| 1080 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 0.9 | 0.0093 | outputs/essay3_v4/f1_cv3_variance_shares.csv:166 [share] | ROUNDING OK |
| 1081 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −4.84 | -0.0484 | outputs/essay3_v4/f1_cv3_variance_shares.csv:166 [coef_without] | MATCH |
| 1082 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/f1_cv3_variance_shares.csv:226 [window] | MATCH |
| 1083 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Cluster | GoDaddy.com, LLC | GoDaddy.com, LLC | outputs/essay3_q4/table02.csv:10 [org_name] | MATCH |
| 1084 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:226 [treated_cluster] | MATCH |
| 1085 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Events | 3 | 3 | outputs/essay3_v4/f1_cv3_variance_shares.csv:226 [n_events] | MATCH |
| 1086 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 0.9 | 0.0091 | outputs/essay3_v4/f1_cv3_variance_shares.csv:226 [share] | ROUNDING OK |
| 1087 | 10 | Clusters with the largest share of CV3 jackknife variance | 90 | β without (pp) | −3.32 | -0.0332 | outputs/essay3_v4/f1_cv3_variance_shares.csv:226 [coef_without] | MATCH |
| 1088 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:325 [window] | MATCH |
| 1089 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 1090 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:325 [treated_cluster] | MATCH |
| 1091 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 26 | 26 | outputs/essay3_v4/f1_cv3_variance_shares.csv:325 [n_events] | MATCH |
| 1092 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 33.9 | 0.3388 | outputs/essay3_v4/f1_cv3_variance_shares.csv:325 [share] | ROUNDING OK |
| 1093 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | −3.49 | -0.0349 | outputs/essay3_v4/f1_cv3_variance_shares.csv:325 [coef_without] | MATCH |
| 1094 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:323 [window] | MATCH |
| 1095 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | Comcast Cable Communications LLC | Comcast Cable Communications LLC | outputs/essay3_q4/table02.csv:6 [org_name] | MATCH |
| 1096 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:323 [treated_cluster] | MATCH |
| 1097 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 12 | 12 | outputs/essay3_v4/f1_cv3_variance_shares.csv:323 [n_events] | MATCH |
| 1098 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 15.2 | 0.1515 | outputs/essay3_v4/f1_cv3_variance_shares.csv:323 [share] | ROUNDING OK (tie) |
| 1099 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 6.23 | 0.0623 | outputs/essay3_v4/f1_cv3_variance_shares.csv:323 [coef_without] | MATCH |
| 1100 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:320 [window] | MATCH |
| 1101 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | Fidelity National Information Services, Inc. | Fidelity National Information Services, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:320 [name] | MATCH |
| 1102 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:320 [treated_cluster] | MATCH |
| 1103 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 12 | 12 | outputs/essay3_v4/f1_cv3_variance_shares.csv:320 [n_events] | MATCH |
| 1104 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 9.8 | 0.0983 | outputs/essay3_v4/f1_cv3_variance_shares.csv:320 [share] | ROUNDING OK |
| 1105 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 5.47 | 0.0547 | outputs/essay3_v4/f1_cv3_variance_shares.csv:320 [coef_without] | MATCH |
| 1106 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:281 [window] | MATCH |
| 1107 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | AT&T | AT&T | outputs/essay3_q4/table02.csv:3 [org_name] | MATCH |
| 1108 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:281 [treated_cluster] | MATCH |
| 1109 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 26 | 26 | outputs/essay3_v4/f1_cv3_variance_shares.csv:281 [n_events] | MATCH |
| 1110 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 9.5 | 0.0945 | outputs/essay3_v4/f1_cv3_variance_shares.csv:281 [share] | ROUNDING OK (tie) |
| 1111 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 5.41 | 0.0541 | outputs/essay3_v4/f1_cv3_variance_shares.csv:281 [coef_without] | MATCH |
| 1112 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:304 [window] | MATCH |
| 1113 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | DISH Network, LLC | DISH Network, LLC | outputs/essay3_q4/table02.csv:11 [org_name] | MATCH |
| 1114 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:304 [treated_cluster] | MATCH |
| 1115 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 2 | 2 | outputs/essay3_v4/f1_cv3_variance_shares.csv:304 [n_events] | MATCH |
| 1116 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 4.4 | 0.0435 | outputs/essay3_v4/f1_cv3_variance_shares.csv:304 [share] | ROUNDING OK (tie) |
| 1117 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 0.25 | 0.0025 | outputs/essay3_v4/f1_cv3_variance_shares.csv:304 [coef_without] | MATCH |
| 1118 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:299 [window] | MATCH |
| 1119 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | Sirius XM Radio Inc. | Sirius XM Radio Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:299 [name] | MATCH |
| 1120 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:299 [treated_cluster] | MATCH |
| 1121 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 15 | 15 | outputs/essay3_v4/f1_cv3_variance_shares.csv:299 [n_events] | MATCH |
| 1122 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 4.0 | 0.0398 | outputs/essay3_v4/f1_cv3_variance_shares.csv:299 [share] | ROUNDING OK |
| 1123 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 0.34 | 0.0034 | outputs/essay3_v4/f1_cv3_variance_shares.csv:299 [coef_without] | MATCH |
| 1124 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:314 [window] | MATCH |
| 1125 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | Time Warner Inc. | Time Warner Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:314 [name] | MATCH |
| 1126 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:314 [treated_cluster] | MATCH |
| 1127 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 8 | 8 | outputs/essay3_v4/f1_cv3_variance_shares.csv:314 [n_events] | MATCH |
| 1128 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 2.7 | 0.0273 | outputs/essay3_v4/f1_cv3_variance_shares.csv:314 [share] | ROUNDING OK |
| 1129 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 0.68 | 0.0068 | outputs/essay3_v4/f1_cv3_variance_shares.csv:314 [coef_without] | MATCH |
| 1130 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:313 [window] | MATCH |
| 1131 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | Charter Communications, Inc. | Charter Communications, Inc. | outputs/essay3_q4/table02.csv:7 [org_name] | MATCH |
| 1132 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:313 [treated_cluster] | MATCH |
| 1133 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 8 | 8 | outputs/essay3_v4/f1_cv3_variance_shares.csv:313 [n_events] | MATCH |
| 1134 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 2.3 | 0.0233 | outputs/essay3_v4/f1_cv3_variance_shares.csv:313 [share] | ROUNDING OK |
| 1135 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 3.86 | 0.0386 | outputs/essay3_v4/f1_cv3_variance_shares.csv:313 [coef_without] | MATCH |
| 1136 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:280 [window] | MATCH |
| 1137 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | Verizon | Verizon | outputs/essay3_q4/table02.csv:5 [org_name] | MATCH |
| 1138 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Treated | 1 | outputs/essay3_v4/f1_cv3_variance_shares.csv:280 [treated_cluster] | MATCH |
| 1139 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 11 | 11 | outputs/essay3_v4/f1_cv3_variance_shares.csv:280 [n_events] | MATCH |
| 1140 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 2.3 | 0.0231 | outputs/essay3_v4/f1_cv3_variance_shares.csv:280 [share] | ROUNDING OK |
| 1141 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 0.81 | 0.0081 | outputs/essay3_v4/f1_cv3_variance_shares.csv:280 [coef_without] | MATCH |
| 1142 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/f1_cv3_variance_shares.csv:341 [window] | MATCH |
| 1143 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Cluster | Uber Technologies, Inc. | Uber Technologies, Inc. | outputs/essay3_v4/f1_cv3_variance_shares.csv:341 [name] | MATCH |
| 1144 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Group | Control | 0 | outputs/essay3_v4/f1_cv3_variance_shares.csv:341 [treated_cluster] | MATCH |
| 1145 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Events | 3 | 3 | outputs/essay3_v4/f1_cv3_variance_shares.csv:341 [n_events] | MATCH |
| 1146 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 1.7 | 0.0167 | outputs/essay3_v4/f1_cv3_variance_shares.csv:341 [share] | ROUNDING OK |
| 1147 | 10 | Clusters with the largest share of CV3 jackknife variance | 180 | β without (pp) | 3.63 | 0.0363 | outputs/essay3_v4/f1_cv3_variance_shares.csv:341 [coef_without] | MATCH |
| 1148 | 10 | Restriction to events also linked by the CCM link | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [window] | MATCH |
| 1149 | 10 | Restriction to events also linked by the CCM link | 30 | N | 347 | 347 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [n] | MATCH |
| 1150 | 10 | Restriction to events also linked by the CCM link | 30 | G | 83 | 83.0 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [G] | MATCH |
| 1151 | 10 | Restriction to events also linked by the CCM link | 30 | β (pp) | 1.77 | 0.0177 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [coef] | MATCH |
| 1152 | 10 | Restriction to events also linked by the CCM link | 30 | CV3 p | .585 | 0.585 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [p_cv3] | MATCH |
| 1153 | 10 | Restriction to events also linked by the CCM link | 30 | Bootstrap p | .466 | 0.4656 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [p_wcr] | ROUNDING OK |
| 1154 | 10 | Restriction to events also linked by the CCM link | 30 | Window (days) | 30 | 30 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:3 [window] | MATCH |
| 1155 | 10 | Restriction to events also linked by the CCM link | 30 | N | 405 | 405 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:3 [n] | MATCH |
| 1156 | 10 | Restriction to events also linked by the CCM link | 30 | G | 119 | 119 | outputs/essay3_v4/constants_essay3_v4.json:92 ["parent_ciks"] | MATCH |
| 1157 | 10 | Restriction to events also linked by the CCM link | 30 | β (pp) | 0.40 | 0.004 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:3 [coef] | MATCH |
| 1158 | 10 | Restriction to events also linked by the CCM link | 30 | CV3 p | .906 | 0.9061 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:3 [p_cv3] | ROUNDING OK |
| 1159 | 10 | Restriction to events also linked by the CCM link | 30 | Bootstrap p | .889 | 0.8889 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:3 [p_wcr] | ROUNDING OK |
| 1160 | 10 | Restriction to events also linked by the CCM link | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:4 [window] | MATCH |
| 1161 | 10 | Restriction to events also linked by the CCM link | 90 | N | 347 | 347 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:4 [n] | MATCH |
| 1162 | 10 | Restriction to events also linked by the CCM link | 90 | G | 83 | 83.0 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:4 [G] | MATCH |
| 1163 | 10 | Restriction to events also linked by the CCM link | 90 | β (pp) | −3.45 | -0.0345 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:4 [coef] | MATCH |
| 1164 | 10 | Restriction to events also linked by the CCM link | 90 | CV3 p | .731 | 0.7313 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:4 [p_cv3] | ROUNDING OK |
| 1165 | 10 | Restriction to events also linked by the CCM link | 90 | Bootstrap p | .621 | 0.6213 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:4 [p_wcr] | ROUNDING OK |
| 1166 | 10 | Restriction to events also linked by the CCM link | 90 | Window (days) | 90 | 90 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:5 [window] | MATCH |
| 1167 | 10 | Restriction to events also linked by the CCM link | 90 | N | 405 | 405 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:5 [n] | MATCH |
| 1168 | 10 | Restriction to events also linked by the CCM link | 90 | G | 119 | 119 | outputs/essay3_v4/constants_essay3_v4.json:92 ["parent_ciks"] | MATCH |
| 1169 | 10 | Restriction to events also linked by the CCM link | 90 | β (pp) | −4.10 | -0.041 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:5 [coef] | MATCH |
| 1170 | 10 | Restriction to events also linked by the CCM link | 90 | CV3 p | .605 | 0.6053 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:5 [p_cv3] | ROUNDING OK |
| 1171 | 10 | Restriction to events also linked by the CCM link | 90 | Bootstrap p | .514 | 0.5136 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:5 [p_wcr] | ROUNDING OK |
| 1172 | 10 | Restriction to events also linked by the CCM link | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:6 [window] | MATCH |
| 1173 | 10 | Restriction to events also linked by the CCM link | 180 | N | 347 | 347 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:6 [n] | MATCH |
| 1174 | 10 | Restriction to events also linked by the CCM link | 180 | G | 83 | 83.0 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:6 [G] | MATCH |
| 1175 | 10 | Restriction to events also linked by the CCM link | 180 | β (pp) | 2.08 | 0.0208 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:6 [coef] | MATCH |
| 1176 | 10 | Restriction to events also linked by the CCM link | 180 | CV3 p | .852 | 0.8521 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:6 [p_cv3] | ROUNDING OK |
| 1177 | 10 | Restriction to events also linked by the CCM link | 180 | Bootstrap p | .818 | 0.8181 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:6 [p_wcr] | ROUNDING OK |
| 1178 | 10 | Restriction to events also linked by the CCM link | 180 | Window (days) | 180 | 180 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:7 [window] | MATCH |
| 1179 | 10 | Restriction to events also linked by the CCM link | 180 | N | 405 | 405 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:7 [n] | MATCH |
| 1180 | 10 | Restriction to events also linked by the CCM link | 180 | G | 119 | 119 | outputs/essay3_v4/constants_essay3_v4.json:92 ["parent_ciks"] | MATCH |
| 1181 | 10 | Restriction to events also linked by the CCM link | 180 | β (pp) | 2.33 | 0.0233 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:7 [coef] | MATCH |
| 1182 | 10 | Restriction to events also linked by the CCM link | 180 | CV3 p | .816 | 0.8159 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:7 [p_cv3] | ROUNDING OK |
| 1183 | 10 | Restriction to events also linked by the CCM link | 180 | Bootstrap p | .790 | 0.7901 | outputs/essay3_v4/239_v3_overlap_sensitivity.csv:7 [p_wcr] | ROUNDING OK |
| 1184 | 10 | note | note |  | 405 | 405 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"] | MATCH |
| 1185 | 10 | note | note |  | 119 | 119 | outputs/essay3_v4/constants_essay3_v4.json:92 ["parent_ciks"] | MATCH |
| 1186 | 10 | note | note |  | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 1187 | 10 | note | note |  | Sprint Corporation | Sprint Corporation | outputs/essay3_q4/table02.csv:4 [org_name] | MATCH |
| 1188 | 10 | note | note |  | 58 | 58 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"]; outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [n] (ARITH: full N minus restricted N) | MATCH |
| 1189 | 10 | note | note |  | 58 | 58 | outputs/essay3_v4/constants_essay3_v4.json:89 ["N"]; outputs/essay3_v4/239_v3_overlap_sensitivity.csv:2 [n] (ARITH: full N minus restricted N) | MATCH |
| 1190 | 11 | The T-Mobile events in the analysis sample | 2014-01-02 | Breach date | 2014-01-02 | 2014-01-02 | outputs/essay3_q4/table11.csv:2 [breach_date] | MATCH |
| 1191 | 11 | The T-Mobile events in the analysis sample | 2014-01-02 | Notification date | 2014-01-02 | 2014-01-02 | outputs/essay3_q4/table11.csv:2 [reported_date] | MATCH |
| 1192 | 11 | The T-Mobile events in the analysis sample | 2014-01-02 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:2 [placebo_exec] | MATCH |
| 1193 | 11 | The T-Mobile events in the analysis sample | 2014-01-02 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:2 [exec_30] | MATCH |
| 1194 | 11 | The T-Mobile events in the analysis sample | 2014-01-02 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:2 [exec_90] | MATCH |
| 1195 | 11 | The T-Mobile events in the analysis sample | 2014-01-02 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:2 [exec_180] | MATCH |
| 1196 | 11 | The T-Mobile events in the analysis sample | 2015-09-14 | Breach date | 2015-09-14 | 2015-09-14 | outputs/essay3_q4/table11.csv:3 [breach_date] | MATCH |
| 1197 | 11 | The T-Mobile events in the analysis sample | 2015-09-14 | Notification date | 2015-10-01 | 2015-10-01 | outputs/essay3_q4/table11.csv:3 [reported_date] | MATCH |
| 1198 | 11 | The T-Mobile events in the analysis sample | 2015-09-14 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:3 [placebo_exec] | MATCH |
| 1199 | 11 | The T-Mobile events in the analysis sample | 2015-09-14 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:3 [exec_30] | MATCH |
| 1200 | 11 | The T-Mobile events in the analysis sample | 2015-09-14 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:3 [exec_90] | MATCH |
| 1201 | 11 | The T-Mobile events in the analysis sample | 2015-09-14 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:3 [exec_180] | MATCH |
| 1202 | 11 | The T-Mobile events in the analysis sample | 2015-09-14 | Days to first departure | 141 | 141.0 | outputs/essay3_q4/table11.csv:3 [days_to_first] | MATCH |
| 1203 | 11 | The T-Mobile events in the analysis sample | 2015-10-01 | Breach date | 2015-10-01 | 2015-10-01 | outputs/essay3_q4/table11.csv:4 [breach_date] | MATCH |
| 1204 | 11 | The T-Mobile events in the analysis sample | 2015-10-01 | Notification date | 2015-10-01 | 2015-10-01 | outputs/essay3_q4/table11.csv:4 [reported_date] | MATCH |
| 1205 | 11 | The T-Mobile events in the analysis sample | 2015-10-01 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:4 [placebo_exec] | MATCH |
| 1206 | 11 | The T-Mobile events in the analysis sample | 2015-10-01 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:4 [exec_30] | MATCH |
| 1207 | 11 | The T-Mobile events in the analysis sample | 2015-10-01 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:4 [exec_90] | MATCH |
| 1208 | 11 | The T-Mobile events in the analysis sample | 2015-10-01 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:4 [exec_180] | MATCH |
| 1209 | 11 | The T-Mobile events in the analysis sample | 2015-10-01 | Days to first departure | 141 | 141.0 | outputs/essay3_q4/table11.csv:4 [days_to_first] | MATCH |
| 1210 | 11 | The T-Mobile events in the analysis sample | 2015-11-04 | Breach date | 2015-11-04 | 2015-11-04 | outputs/essay3_q4/table11.csv:5 [breach_date] | MATCH |
| 1211 | 11 | The T-Mobile events in the analysis sample | 2015-11-04 | Notification date | 2015-11-04 | 2015-11-04 | outputs/essay3_q4/table11.csv:5 [reported_date] | MATCH |
| 1212 | 11 | The T-Mobile events in the analysis sample | 2015-11-04 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:5 [placebo_exec] | MATCH |
| 1213 | 11 | The T-Mobile events in the analysis sample | 2015-11-04 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:5 [exec_30] | MATCH |
| 1214 | 11 | The T-Mobile events in the analysis sample | 2015-11-04 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:5 [exec_90] | MATCH |
| 1215 | 11 | The T-Mobile events in the analysis sample | 2015-11-04 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:5 [exec_180] | MATCH |
| 1216 | 11 | The T-Mobile events in the analysis sample | 2015-11-04 | Days to first departure | 107 | 107.0 | outputs/essay3_q4/table11.csv:5 [days_to_first] | MATCH |
| 1217 | 11 | The T-Mobile events in the analysis sample | 2017-04-01 | Breach date | 2017-04-01 | 2017-04-01 | outputs/essay3_q4/table11.csv:6 [breach_date] | MATCH |
| 1218 | 11 | The T-Mobile events in the analysis sample | 2017-04-01 | Notification date | 2017-06-09 | 2017-06-09 | outputs/essay3_q4/table11.csv:6 [reported_date] | MATCH |
| 1219 | 11 | The T-Mobile events in the analysis sample | 2017-04-01 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:6 [placebo_exec] | MATCH |
| 1220 | 11 | The T-Mobile events in the analysis sample | 2017-04-01 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:6 [exec_30] | MATCH |
| 1221 | 11 | The T-Mobile events in the analysis sample | 2017-04-01 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:6 [exec_90] | MATCH |
| 1222 | 11 | The T-Mobile events in the analysis sample | 2017-04-01 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:6 [exec_180] | MATCH |
| 1223 | 11 | The T-Mobile events in the analysis sample | 2017-08-24 | Breach date | 2017-08-24 | 2017-08-24 | outputs/essay3_q4/table11.csv:7 [breach_date] | MATCH |
| 1224 | 11 | The T-Mobile events in the analysis sample | 2017-08-24 | Notification date | 2017-09-14 | 2017-09-14 | outputs/essay3_q4/table11.csv:7 [reported_date] | MATCH |
| 1225 | 11 | The T-Mobile events in the analysis sample | 2017-08-24 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:7 [placebo_exec] | MATCH |
| 1226 | 11 | The T-Mobile events in the analysis sample | 2017-08-24 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:7 [exec_30] | MATCH |
| 1227 | 11 | The T-Mobile events in the analysis sample | 2017-08-24 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:7 [exec_90] | MATCH |
| 1228 | 11 | The T-Mobile events in the analysis sample | 2017-08-24 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:7 [exec_180] | MATCH |
| 1229 | 11 | The T-Mobile events in the analysis sample | 2017-09-16 | Breach date | 2017-09-16 | 2017-09-16 | outputs/essay3_q4/table11.csv:8 [breach_date] | MATCH |
| 1230 | 11 | The T-Mobile events in the analysis sample | 2017-09-16 | Notification date | 2017-10-02 | 2017-10-02 | outputs/essay3_q4/table11.csv:8 [reported_date] | MATCH |
| 1231 | 11 | The T-Mobile events in the analysis sample | 2017-09-16 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:8 [placebo_exec] | MATCH |
| 1232 | 11 | The T-Mobile events in the analysis sample | 2017-09-16 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:8 [exec_30] | MATCH |
| 1233 | 11 | The T-Mobile events in the analysis sample | 2017-09-16 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:8 [exec_90] | MATCH |
| 1234 | 11 | The T-Mobile events in the analysis sample | 2017-09-16 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:8 [exec_180] | MATCH |
| 1235 | 11 | The T-Mobile events in the analysis sample | 2018-08-20 | Breach date | 2018-08-20 | 2018-08-20 | outputs/essay3_q4/table11.csv:9 [breach_date] | MATCH |
| 1236 | 11 | The T-Mobile events in the analysis sample | 2018-08-20 | Notification date | 2018-08-23 | 2018-08-23 | outputs/essay3_q4/table11.csv:9 [reported_date] | MATCH |
| 1237 | 11 | The T-Mobile events in the analysis sample | 2018-08-20 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:9 [placebo_exec] | MATCH |
| 1238 | 11 | The T-Mobile events in the analysis sample | 2018-08-20 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:9 [exec_30] | MATCH |
| 1239 | 11 | The T-Mobile events in the analysis sample | 2018-08-20 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:9 [exec_90] | MATCH |
| 1240 | 11 | The T-Mobile events in the analysis sample | 2018-08-20 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:9 [exec_180] | MATCH |
| 1241 | 11 | The T-Mobile events in the analysis sample | 2019-11-26 | Breach date | 2019-11-26 | 2019-11-26 | outputs/essay3_q4/table11.csv:10 [breach_date] | MATCH |
| 1242 | 11 | The T-Mobile events in the analysis sample | 2019-11-26 | Notification date | 2020-03-02 | 2020-03-02 | outputs/essay3_q4/table11.csv:10 [reported_date] | MATCH |
| 1243 | 11 | The T-Mobile events in the analysis sample | 2019-11-26 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:10 [placebo_exec] | MATCH |
| 1244 | 11 | The T-Mobile events in the analysis sample | 2019-11-26 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:10 [exec_30] | MATCH |
| 1245 | 11 | The T-Mobile events in the analysis sample | 2019-11-26 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:10 [exec_90] | MATCH |
| 1246 | 11 | The T-Mobile events in the analysis sample | 2019-11-26 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:10 [exec_180] | MATCH |
| 1247 | 11 | The T-Mobile events in the analysis sample | 2020-04-02 | Breach date | 2020-04-02 | 2020-04-02 | outputs/essay3_q4/table11.csv:11 [breach_date] | MATCH |
| 1248 | 11 | The T-Mobile events in the analysis sample | 2020-04-02 | Notification date | 2020-04-02 | 2020-04-02 | outputs/essay3_q4/table11.csv:11 [reported_date] | MATCH |
| 1249 | 11 | The T-Mobile events in the analysis sample | 2020-04-02 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:11 [placebo_exec] | MATCH |
| 1250 | 11 | The T-Mobile events in the analysis sample | 2020-04-02 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:11 [exec_30] | MATCH |
| 1251 | 11 | The T-Mobile events in the analysis sample | 2020-04-02 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:11 [exec_90] | MATCH |
| 1252 | 11 | The T-Mobile events in the analysis sample | 2020-04-02 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:11 [exec_180] | MATCH |
| 1253 | 11 | The T-Mobile events in the analysis sample | 2020-04-15 | Breach date | 2020-04-15 | 2020-04-15 | outputs/essay3_q4/table11.csv:12 [breach_date] | MATCH |
| 1254 | 11 | The T-Mobile events in the analysis sample | 2020-04-15 | Notification date | 2020-04-15 | 2020-04-15 | outputs/essay3_q4/table11.csv:12 [reported_date] | MATCH |
| 1255 | 11 | The T-Mobile events in the analysis sample | 2020-04-15 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:12 [placebo_exec] | MATCH |
| 1256 | 11 | The T-Mobile events in the analysis sample | 2020-04-15 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:12 [exec_30] | MATCH |
| 1257 | 11 | The T-Mobile events in the analysis sample | 2020-04-15 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:12 [exec_90] | MATCH |
| 1258 | 11 | The T-Mobile events in the analysis sample | 2020-04-15 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:12 [exec_180] | MATCH |
| 1259 | 11 | The T-Mobile events in the analysis sample | 2020-08-27 | Breach date | 2020-08-27 | 2020-08-27 | outputs/essay3_q4/table11.csv:13 [breach_date] | MATCH |
| 1260 | 11 | The T-Mobile events in the analysis sample | 2020-08-27 | Notification date | 2020-12-08 | 2020-12-08 | outputs/essay3_q4/table11.csv:13 [reported_date] | MATCH |
| 1261 | 11 | The T-Mobile events in the analysis sample | 2020-08-27 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:13 [placebo_exec] | MATCH |
| 1262 | 11 | The T-Mobile events in the analysis sample | 2020-08-27 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:13 [exec_30] | MATCH |
| 1263 | 11 | The T-Mobile events in the analysis sample | 2020-08-27 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:13 [exec_90] | MATCH |
| 1264 | 11 | The T-Mobile events in the analysis sample | 2020-08-27 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:13 [exec_180] | MATCH |
| 1265 | 11 | The T-Mobile events in the analysis sample | 2020-08-31 | Breach date | 2020-08-31 | 2020-08-31 | outputs/essay3_q4/table11.csv:14 [breach_date] | MATCH |
| 1266 | 11 | The T-Mobile events in the analysis sample | 2020-08-31 | Notification date | 2020-10-09 | 2020-10-09 | outputs/essay3_q4/table11.csv:14 [reported_date] | MATCH |
| 1267 | 11 | The T-Mobile events in the analysis sample | 2020-08-31 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:14 [placebo_exec] | MATCH |
| 1268 | 11 | The T-Mobile events in the analysis sample | 2020-08-31 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:14 [exec_30] | MATCH |
| 1269 | 11 | The T-Mobile events in the analysis sample | 2020-08-31 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:14 [exec_90] | MATCH |
| 1270 | 11 | The T-Mobile events in the analysis sample | 2020-08-31 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:14 [exec_180] | MATCH |
| 1271 | 11 | The T-Mobile events in the analysis sample | 2021-01-18 | Breach date | 2021-01-18 | 2021-01-18 | outputs/essay3_q4/table11.csv:15 [breach_date] | MATCH |
| 1272 | 11 | The T-Mobile events in the analysis sample | 2021-01-18 | Notification date | 2021-02-09 | 2021-02-09 | outputs/essay3_q4/table11.csv:15 [reported_date] | MATCH |
| 1273 | 11 | The T-Mobile events in the analysis sample | 2021-01-18 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:15 [placebo_exec] | MATCH |
| 1274 | 11 | The T-Mobile events in the analysis sample | 2021-01-18 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:15 [exec_30] | MATCH |
| 1275 | 11 | The T-Mobile events in the analysis sample | 2021-01-18 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:15 [exec_90] | MATCH |
| 1276 | 11 | The T-Mobile events in the analysis sample | 2021-01-18 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:15 [exec_180] | MATCH |
| 1277 | 11 | The T-Mobile events in the analysis sample | 2021-02-12 | Breach date | 2021-02-12 | 2021-02-12 | outputs/essay3_q4/table11.csv:16 [breach_date] | MATCH |
| 1278 | 11 | The T-Mobile events in the analysis sample | 2021-02-12 | Notification date | 2021-03-16 | 2021-03-16 | outputs/essay3_q4/table11.csv:16 [reported_date] | MATCH |
| 1279 | 11 | The T-Mobile events in the analysis sample | 2021-02-12 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:16 [placebo_exec] | MATCH |
| 1280 | 11 | The T-Mobile events in the analysis sample | 2021-02-12 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:16 [exec_30] | MATCH |
| 1281 | 11 | The T-Mobile events in the analysis sample | 2021-02-12 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:16 [exec_90] | MATCH |
| 1282 | 11 | The T-Mobile events in the analysis sample | 2021-02-12 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:16 [exec_180] | MATCH |
| 1283 | 11 | The T-Mobile events in the analysis sample | 2021-02-20 | Breach date | 2021-02-20 | 2021-02-20 | outputs/essay3_q4/table11.csv:17 [breach_date] | MATCH |
| 1284 | 11 | The T-Mobile events in the analysis sample | 2021-02-20 | Notification date | 2021-03-31 | 2021-03-31 | outputs/essay3_q4/table11.csv:17 [reported_date] | MATCH |
| 1285 | 11 | The T-Mobile events in the analysis sample | 2021-02-20 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:17 [placebo_exec] | MATCH |
| 1286 | 11 | The T-Mobile events in the analysis sample | 2021-02-20 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:17 [exec_30] | MATCH |
| 1287 | 11 | The T-Mobile events in the analysis sample | 2021-02-20 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:17 [exec_90] | MATCH |
| 1288 | 11 | The T-Mobile events in the analysis sample | 2021-02-20 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:17 [exec_180] | MATCH |
| 1289 | 11 | The T-Mobile events in the analysis sample | 2021-02-20 | Days to first departure | 169 | 169.0 | outputs/essay3_q4/table11.csv:17 [days_to_first] | MATCH |
| 1290 | 11 | The T-Mobile events in the analysis sample | 2021-03-01 | Breach date | 2021-03-01 | 2021-03-01 | outputs/essay3_q4/table11.csv:18 [breach_date] | MATCH |
| 1291 | 11 | The T-Mobile events in the analysis sample | 2021-03-01 | Notification date | 2021-08-16 | 2021-08-16 | outputs/essay3_q4/table11.csv:18 [reported_date] | MATCH |
| 1292 | 11 | The T-Mobile events in the analysis sample | 2021-03-01 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:18 [placebo_exec] | MATCH |
| 1293 | 11 | The T-Mobile events in the analysis sample | 2021-03-01 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:18 [exec_30] | MATCH |
| 1294 | 11 | The T-Mobile events in the analysis sample | 2021-03-01 | Within 90 days | Y | 1 | outputs/essay3_q4/table11.csv:18 [exec_90] | MATCH |
| 1295 | 11 | The T-Mobile events in the analysis sample | 2021-03-01 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:18 [exec_180] | MATCH |
| 1296 | 11 | The T-Mobile events in the analysis sample | 2021-03-01 | Days to first departure | 31 | 31.0 | outputs/essay3_q4/table11.csv:18 [days_to_first] | MATCH |
| 1297 | 11 | The T-Mobile events in the analysis sample | 2021-03-31 | Breach date | 2021-03-31 | 2021-03-31 | outputs/essay3_q4/table11.csv:19 [breach_date] | MATCH |
| 1298 | 11 | The T-Mobile events in the analysis sample | 2021-03-31 | Notification date | 2021-03-31 | 2021-03-31 | outputs/essay3_q4/table11.csv:19 [reported_date] | MATCH |
| 1299 | 11 | The T-Mobile events in the analysis sample | 2021-03-31 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:19 [placebo_exec] | MATCH |
| 1300 | 11 | The T-Mobile events in the analysis sample | 2021-03-31 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:19 [exec_30] | MATCH |
| 1301 | 11 | The T-Mobile events in the analysis sample | 2021-03-31 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:19 [exec_90] | MATCH |
| 1302 | 11 | The T-Mobile events in the analysis sample | 2021-03-31 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:19 [exec_180] | MATCH |
| 1303 | 11 | The T-Mobile events in the analysis sample | 2021-03-31 | Days to first departure | 169 | 169.0 | outputs/essay3_q4/table11.csv:19 [days_to_first] | MATCH |
| 1304 | 11 | The T-Mobile events in the analysis sample | 2021-08-13 | Breach date | 2021-08-13 | 2021-08-13 | outputs/essay3_q4/table11.csv:20 [breach_date] | MATCH |
| 1305 | 11 | The T-Mobile events in the analysis sample | 2021-08-13 | Notification date | 2021-08-16 | 2021-08-16 | outputs/essay3_q4/table11.csv:20 [reported_date] | MATCH |
| 1306 | 11 | The T-Mobile events in the analysis sample | 2021-08-13 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:20 [placebo_exec] | MATCH |
| 1307 | 11 | The T-Mobile events in the analysis sample | 2021-08-13 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:20 [exec_30] | MATCH |
| 1308 | 11 | The T-Mobile events in the analysis sample | 2021-08-13 | Within 90 days | Y | 1 | outputs/essay3_q4/table11.csv:20 [exec_90] | MATCH |
| 1309 | 11 | The T-Mobile events in the analysis sample | 2021-08-13 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:20 [exec_180] | MATCH |
| 1310 | 11 | The T-Mobile events in the analysis sample | 2021-08-13 | Days to first departure | 31 | 31.0 | outputs/essay3_q4/table11.csv:20 [days_to_first] | MATCH |
| 1311 | 11 | The T-Mobile events in the analysis sample | 2021-08-17 | Breach date | 2021-08-17 | 2021-08-17 | outputs/essay3_q4/table11.csv:21 [breach_date] | MATCH |
| 1312 | 11 | The T-Mobile events in the analysis sample | 2021-08-17 | Notification date | 2021-08-19 | 2021-08-19 | outputs/essay3_q4/table11.csv:21 [reported_date] | MATCH |
| 1313 | 11 | The T-Mobile events in the analysis sample | 2021-08-17 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:21 [placebo_exec] | MATCH |
| 1314 | 11 | The T-Mobile events in the analysis sample | 2021-08-17 | Within 30 days | Y | 1 | outputs/essay3_q4/table11.csv:21 [exec_30] | MATCH |
| 1315 | 11 | The T-Mobile events in the analysis sample | 2021-08-17 | Within 90 days | Y | 1 | outputs/essay3_q4/table11.csv:21 [exec_90] | MATCH |
| 1316 | 11 | The T-Mobile events in the analysis sample | 2021-08-17 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:21 [exec_180] | MATCH |
| 1317 | 11 | The T-Mobile events in the analysis sample | 2021-08-17 | Days to first departure | 28 | 28.0 | outputs/essay3_q4/table11.csv:21 [days_to_first] | MATCH |
| 1318 | 11 | The T-Mobile events in the analysis sample | 2021-08-26 | Breach date | 2021-08-26 | 2021-08-26 | outputs/essay3_q4/table11.csv:22 [breach_date] | MATCH |
| 1319 | 11 | The T-Mobile events in the analysis sample | 2021-08-26 | Notification date | 2021-08-26 | 2021-08-26 | outputs/essay3_q4/table11.csv:22 [reported_date] | MATCH |
| 1320 | 11 | The T-Mobile events in the analysis sample | 2021-08-26 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:22 [placebo_exec] | MATCH |
| 1321 | 11 | The T-Mobile events in the analysis sample | 2021-08-26 | Within 30 days | Y | 1 | outputs/essay3_q4/table11.csv:22 [exec_30] | MATCH |
| 1322 | 11 | The T-Mobile events in the analysis sample | 2021-08-26 | Within 90 days | Y | 1 | outputs/essay3_q4/table11.csv:22 [exec_90] | MATCH |
| 1323 | 11 | The T-Mobile events in the analysis sample | 2021-08-26 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:22 [exec_180] | MATCH |
| 1324 | 11 | The T-Mobile events in the analysis sample | 2021-08-26 | Days to first departure | 21 | 21.0 | outputs/essay3_q4/table11.csv:22 [days_to_first] | MATCH |
| 1325 | 11 | The T-Mobile events in the analysis sample | 2022-03-08 | Breach date | 2022-03-08 | 2022-03-08 | outputs/essay3_q4/table11.csv:23 [breach_date] | MATCH |
| 1326 | 11 | The T-Mobile events in the analysis sample | 2022-03-08 | Notification date | 2022-03-08 | 2022-03-08 | outputs/essay3_q4/table11.csv:23 [reported_date] | MATCH |
| 1327 | 11 | The T-Mobile events in the analysis sample | 2022-03-08 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:23 [placebo_exec] | MATCH |
| 1328 | 11 | The T-Mobile events in the analysis sample | 2022-03-08 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:23 [exec_30] | MATCH |
| 1329 | 11 | The T-Mobile events in the analysis sample | 2022-03-08 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:23 [exec_90] | MATCH |
| 1330 | 11 | The T-Mobile events in the analysis sample | 2022-03-08 | Within 180 days | N | 0 | outputs/essay3_q4/table11.csv:23 [exec_180] | MATCH |
| 1331 | 11 | The T-Mobile events in the analysis sample | 2022-11-25 | Breach date | 2022-11-25 | 2022-11-25 | outputs/essay3_q4/table11.csv:24 [breach_date] | MATCH |
| 1332 | 11 | The T-Mobile events in the analysis sample | 2022-11-25 | Notification date | 2023-01-19 | 2023-01-19 | outputs/essay3_q4/table11.csv:24 [reported_date] | MATCH |
| 1333 | 11 | The T-Mobile events in the analysis sample | 2022-11-25 | Placebo window | N | 0 | outputs/essay3_q4/table11.csv:24 [placebo_exec] | MATCH |
| 1334 | 11 | The T-Mobile events in the analysis sample | 2022-11-25 | Within 30 days | Y | 1 | outputs/essay3_q4/table11.csv:24 [exec_30] | MATCH |
| 1335 | 11 | The T-Mobile events in the analysis sample | 2022-11-25 | Within 90 days | Y | 1 | outputs/essay3_q4/table11.csv:24 [exec_90] | MATCH |
| 1336 | 11 | The T-Mobile events in the analysis sample | 2022-11-25 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:24 [exec_180] | MATCH |
| 1337 | 11 | The T-Mobile events in the analysis sample | 2022-11-25 | Days to first departure | 25 | 25.0 | outputs/essay3_q4/table11.csv:24 [days_to_first] | MATCH |
| 1338 | 11 | The T-Mobile events in the analysis sample | 2023-02-01 | Breach date | 2023-02-01 | 2023-02-01 | outputs/essay3_q4/table11.csv:25 [breach_date] | MATCH |
| 1339 | 11 | The T-Mobile events in the analysis sample | 2023-02-01 | Notification date | 2023-04-28 | 2023-04-28 | outputs/essay3_q4/table11.csv:25 [reported_date] | MATCH |
| 1340 | 11 | The T-Mobile events in the analysis sample | 2023-02-01 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:25 [placebo_exec] | MATCH |
| 1341 | 11 | The T-Mobile events in the analysis sample | 2023-02-01 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:25 [exec_30] | MATCH |
| 1342 | 11 | The T-Mobile events in the analysis sample | 2023-02-01 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:25 [exec_90] | MATCH |
| 1343 | 11 | The T-Mobile events in the analysis sample | 2023-02-01 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:25 [exec_180] | MATCH |
| 1344 | 11 | The T-Mobile events in the analysis sample | 2023-02-01 | Days to first departure | 133 | 133.0 | outputs/essay3_q4/table11.csv:25 [days_to_first] | MATCH |
| 1345 | 11 | The T-Mobile events in the analysis sample | 2023-02-24 | Breach date | 2023-02-24 | 2023-02-24 | outputs/essay3_q4/table11.csv:26 [breach_date] | MATCH |
| 1346 | 11 | The T-Mobile events in the analysis sample | 2023-02-24 | Notification date | 2023-04-28 | 2023-04-28 | outputs/essay3_q4/table11.csv:26 [reported_date] | MATCH |
| 1347 | 11 | The T-Mobile events in the analysis sample | 2023-02-24 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:26 [placebo_exec] | MATCH |
| 1348 | 11 | The T-Mobile events in the analysis sample | 2023-02-24 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:26 [exec_30] | MATCH |
| 1349 | 11 | The T-Mobile events in the analysis sample | 2023-02-24 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:26 [exec_90] | MATCH |
| 1350 | 11 | The T-Mobile events in the analysis sample | 2023-02-24 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:26 [exec_180] | MATCH |
| 1351 | 11 | The T-Mobile events in the analysis sample | 2023-02-24 | Days to first departure | 133 | 133.0 | outputs/essay3_q4/table11.csv:26 [days_to_first] | MATCH |
| 1352 | 11 | The T-Mobile events in the analysis sample | 2023-04-28 | Breach date | 2023-04-28 | 2023-04-28 | outputs/essay3_q4/table11.csv:27 [breach_date] | MATCH |
| 1353 | 11 | The T-Mobile events in the analysis sample | 2023-04-28 | Notification date | 2023-04-28 | 2023-04-28 | outputs/essay3_q4/table11.csv:27 [reported_date] | MATCH |
| 1354 | 11 | The T-Mobile events in the analysis sample | 2023-04-28 | Placebo window | Y | 1 | outputs/essay3_q4/table11.csv:27 [placebo_exec] | MATCH |
| 1355 | 11 | The T-Mobile events in the analysis sample | 2023-04-28 | Within 30 days | N | 0 | outputs/essay3_q4/table11.csv:27 [exec_30] | MATCH |
| 1356 | 11 | The T-Mobile events in the analysis sample | 2023-04-28 | Within 90 days | N | 0 | outputs/essay3_q4/table11.csv:27 [exec_90] | MATCH |
| 1357 | 11 | The T-Mobile events in the analysis sample | 2023-04-28 | Within 180 days | Y | 1 | outputs/essay3_q4/table11.csv:27 [exec_180] | MATCH |
| 1358 | 11 | The T-Mobile events in the analysis sample | 2023-04-28 | Days to first departure | 133 | 133.0 | outputs/essay3_q4/table11.csv:27 [days_to_first] | MATCH |
| 1359 | 11 | The departures and the placebo-window filing | Gary A. King | Name | Gary A. King | Gary A. King | outputs/essay3_q4/tmobile_502_text.md:24 | MATCH |
| 1360 | 11 | The departures and the placebo-window filing | Gary A. King | Title as written in the filing | Executive Vice President and Chief Information Officer | Executive Vice President and Chief Information Officer | outputs/essay3_q4/tmobile_502_text.md:24 | MATCH |
| 1361 | 11 | The departures and the placebo-window filing | Gary A. King | Filing date | 2016-02-19 | 2016-02-19 | outputs/essay3_q4/tmobile_502_text.md:13 | MATCH |
| 1362 | 11 | The departures and the placebo-window filing | Gary A. King | Outcome events | 3 | 3 | outputs/essay3_q4/table11.csv:3 [outcome_accessions]; outputs/essay3_q4/table11.csv:4 [outcome_accessions]; outputs/essay3_q4/table11.csv:5 [outcome_accessions] (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1363 | 11 | The departures and the placebo-window filing | Gary A. King | Placebo events | 0 | 0 | outputs/essay3_q4/table11.csv:2 [placebo_accessions]; outputs/essay3_q4/table11.csv:3 [placebo_accessions]; outputs/essay3_q4/table11.csv:4 [placebo_accessions]; +23 more (ARITH: T-Mobile events with this filing in the placebo window (none of the rows scanned)) | MATCH |
| 1364 | 11 | The departures and the placebo-window filing | David A. Miller | Name | David A. Miller | David A. Miller | outputs/essay3_q4/tmobile_502_text.md:49 | MATCH |
| 1365 | 11 | The departures and the placebo-window filing | David A. Miller | Title as written in the filing | Executive Vice President, General Counsel and Secretary | Executive Vice President, General Counsel and Secretary | outputs/essay3_q4/tmobile_502_text.md:49 | MATCH |
| 1366 | 11 | The departures and the placebo-window filing | David A. Miller | Filing date | 2021-09-16 | 2021-09-16 | outputs/essay3_q4/tmobile_502_text.md:39 | MATCH |
| 1367 | 11 | The departures and the placebo-window filing | David A. Miller | Outcome events | 6 | 6 | outputs/essay3_q4/table11.csv:17 [outcome_accessions]; outputs/essay3_q4/table11.csv:18 [outcome_accessions]; outputs/essay3_q4/table11.csv:19 [outcome_accessions]; +3 more (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1368 | 11 | The departures and the placebo-window filing | David A. Miller | Placebo events | 1 | 1 | outputs/essay3_q4/table11.csv:23 [placebo_accessions] (ARITH: T-Mobile events with this filing in the placebo window) | MATCH |
| 1369 | 11 | The departures and the placebo-window filing | Neville Ray | Name | Neville Ray | Neville Ray | outputs/essay3_q4/tmobile_502_text.md:71 | MATCH |
| 1370 | 11 | The departures and the placebo-window filing | Neville Ray | Title as written in the filing | President, Technology | President, Technology | outputs/essay3_q4/tmobile_502_text.md:71 | MATCH |
| 1371 | 11 | The departures and the placebo-window filing | Neville Ray | Filing date | 2023-02-13 | 2023-02-13 | outputs/essay3_q4/tmobile_502_text.md:62 | MATCH |
| 1372 | 11 | The departures and the placebo-window filing | Neville Ray | Outcome events | 1 | 1 | outputs/essay3_q4/table11.csv:24 [outcome_accessions] (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1373 | 11 | The departures and the placebo-window filing | Neville Ray | Placebo events | 3 | 3 | outputs/essay3_q4/table11.csv:25 [placebo_accessions]; outputs/essay3_q4/table11.csv:26 [placebo_accessions]; outputs/essay3_q4/table11.csv:27 [placebo_accessions] (ARITH: T-Mobile events with this filing in the placebo window) | MATCH |
| 1374 | 11 | The departures and the placebo-window filing | Peter Ewens | Name | Peter Ewens | Peter Ewens | outputs/essay3_q4/tmobile_502_text.md:107 | MATCH |
| 1375 | 11 | The departures and the placebo-window filing | Peter Ewens | Title as written in the filing | Executive Vice President, Corporate Strategy & Development | Executive Vice President, Corporate Strategy & Development | outputs/essay3_q4/tmobile_502_text.md:107 | MATCH |
| 1376 | 11 | The departures and the placebo-window filing | Peter Ewens | Filing date | 2023-09-08 | 2023-09-08 | outputs/essay3_q4/tmobile_502_text.md:98 | MATCH |
| 1377 | 11 | The departures and the placebo-window filing | Peter Ewens | Outcome events | 3 | 3 | outputs/essay3_q4/table11.csv:25 [outcome_accessions]; outputs/essay3_q4/table11.csv:26 [outcome_accessions]; outputs/essay3_q4/table11.csv:27 [outcome_accessions] (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1378 | 11 | The departures and the placebo-window filing | Peter Ewens | Placebo events | 0 | 0 | outputs/essay3_q4/table11.csv:2 [placebo_accessions]; outputs/essay3_q4/table11.csv:3 [placebo_accessions]; outputs/essay3_q4/table11.csv:4 [placebo_accessions]; +23 more (ARITH: T-Mobile events with this filing in the placebo window (none of the rows scanned)) | MATCH |
| 1379 | 11 | The departures and the placebo-window filing | John Legere | Name | John Legere | John Legere | outputs/essay3_q4/tmobile_502_text.md:149 | MATCH |
| 1380 | 11 | The departures and the placebo-window filing | John Legere | Title as written in the filing | CEO | CEO | outputs/essay3_q4/tmobile_502_text.md:149 | MATCH |
| 1381 | 11 | The departures and the placebo-window filing | John Legere | Filing date | 2019-11-18 | 2019-11-18 | outputs/essay3_q4/tmobile_502_text.md:138 | MATCH |
| 1382 | 11 | The departures and the placebo-window filing | John Legere | Outcome events | 0 | 0 | outputs/essay3_q4/table11.csv:2 [outcome_accessions]; outputs/essay3_q4/table11.csv:3 [outcome_accessions]; outputs/essay3_q4/table11.csv:4 [outcome_accessions]; +23 more (ARITH: T-Mobile events with this filing in the outcome window (none of the rows scanned)) | MATCH |
| 1383 | 11 | The departures and the placebo-window filing | John Legere | Placebo events | 3 | 3 | outputs/essay3_q4/table11.csv:10 [placebo_accessions]; outputs/essay3_q4/table11.csv:11 [placebo_accessions]; outputs/essay3_q4/table11.csv:12 [placebo_accessions] (ARITH: T-Mobile events with this filing in the placebo window) | MATCH |
| 1384 | 11 | The departures and the placebo-window filing | J. Braxton Carter | Name | J. Braxton Carter | J. Braxton Carter | outputs/essay3_q4/tmobile_502_text.md:150 | MATCH |
| 1385 | 11 | The departures and the placebo-window filing | J. Braxton Carter | Title as written in the filing | Executive Vice President and Chief Financial Officer | Executive Vice President and Chief Financial Officer | outputs/essay3_q4/tmobile_502_text.md:150 | MATCH |
| 1386 | 11 | The departures and the placebo-window filing | J. Braxton Carter | Filing date | 2019-11-18 | 2019-11-18 | outputs/essay3_q4/tmobile_502_text.md:138 | MATCH |
| 1387 | 11 | The departures and the placebo-window filing | J. Braxton Carter | Outcome events | 0 | 0 | outputs/essay3_q4/table11.csv:2 [outcome_accessions]; outputs/essay3_q4/table11.csv:3 [outcome_accessions]; outputs/essay3_q4/table11.csv:4 [outcome_accessions]; +23 more (ARITH: T-Mobile events with this filing in the outcome window (none of the rows scanned)) | MATCH |
| 1388 | 11 | The departures and the placebo-window filing | J. Braxton Carter | Placebo events | 3 | 3 | outputs/essay3_q4/table11.csv:10 [placebo_accessions]; outputs/essay3_q4/table11.csv:11 [placebo_accessions]; outputs/essay3_q4/table11.csv:12 [placebo_accessions] (ARITH: T-Mobile events with this filing in the placebo window) | MATCH |
| 1389 | 11 | note | note |  | John Legere | John Legere | outputs/essay3_q4/tmobile_502_text.md:149 | MATCH |
| 1390 | 11 | note | note |  | J. Braxton Carter | J. Braxton Carter | outputs/essay3_q4/tmobile_502_text.md:150 | MATCH |
| 1391 | 11 | note | note |  | 26 | 26 | outputs/essay3_q4/table11.csv:2 [breach_date]; outputs/essay3_q4/table11.csv:3 [breach_date]; outputs/essay3_q4/table11.csv:4 [breach_date]; +23 more (ARITH: number of T-Mobile events) | MATCH |
| 1392 | 11 | note | note |  | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |
| 1393 | 11 | note | note |  | 13 | 13 | outputs/essay3_q4/table11.csv:2 [exec_180]; outputs/essay3_q4/table11.csv:3 [exec_180]; outputs/essay3_q4/table11.csv:4 [exec_180]; +23 more (ARITH: T-Mobile events with a 180-day departure) | MATCH |
| 1394 | 11 | note | note |  | 180 | 180 | outputs/essay3_v4/f1_ladder.csv:4 [window] | MATCH |
| 1395 | 11 | note | note |  | 4 | 4 | outputs/essay3_q4/tmobile_502_text.md:11; outputs/essay3_q4/tmobile_502_text.md:37; outputs/essay3_q4/tmobile_502_text.md:60; +1 more (ARITH: distinct outcome-window departures) | MATCH |
| 1396 | 11 | note | note |  | November 18, 2019 | 2019-11-18 | outputs/essay3_q4/tmobile_502_text.md:138 | MATCH |
| 1397 | 11 | note | note |  | November 26, 2019 | 2019-11-26 | outputs/essay3_q4/table11.csv:10 [breach_date] | MATCH |
| 1398 | 11 | note | note |  | March 2, 2020 | 2020-03-02 | outputs/essay3_q4/table11.csv:10 [reported_date] | MATCH |
| 1399 | 11 | note | note |  | 8 | 8 | outputs/essay3_q4/table11.csv:10 [breach_date]; outputs/essay3_q4/tmobile_502_text.md:138 (ARITH: breach date minus filing date (days)) | MATCH |
| 1400 | 11 | note | note |  | 105 | 105 | outputs/essay3_q4/table11.csv:10 [reported_date]; outputs/essay3_q4/tmobile_502_text.md:138 (ARITH: notification date minus filing date (days)) | MATCH |
| 1401 | 11 | note | note |  | August 20, 2018 | 2018-08-20 | outputs/essay3_q4/table11.csv:9 [breach_date] | MATCH |
| 1402 | 11 | note | note |  | 8 | 8 | outputs/essay3_q4/table11.csv:2 [placebo_exec]; outputs/essay3_q4/table11.csv:3 [placebo_exec]; outputs/essay3_q4/table11.csv:4 [placebo_exec]; +23 more (ARITH: T-Mobile events with a placebo-window departure) | MATCH |
| 1403 | 11 | note | note |  | 4 | 4 | outputs/essay3_q4/table11.csv:9 [placebo_accessions]; outputs/essay3_q4/table11.csv:10 [placebo_accessions]; outputs/essay3_q4/table11.csv:11 [placebo_accessions]; +1 more (ARITH: placebo-flagged events with a placebo filing not in Panel B) | MATCH |
| 1404 | 11 | note | note |  | 1 | 1 | outputs/essay3_q4/table11.csv:9 [placebo_accessions] (ARITH: placebo-flagged events resting only on filings not in Panel B) | MATCH |
| 1405 | 12 | (single panel) | Gary A. King | Executive | Gary A. King | Gary A. King | outputs/essay3_q4/tmobile_502_text.md:24 | MATCH |
| 1406 | 12 | (single panel) | Gary A. King | Filing date | 2016-02-19 | 2016-02-19 | outputs/essay3_q4/tmobile_502_text.md:13 | MATCH |
| 1407 | 12 | (single panel) | Gary A. King | Accession | 0001193125-16-470124 | 0001193125-16-470124 | outputs/essay3_q4/tmobile_502_text.md:11 | MATCH |
| 1408 | 12 | (single panel) | Gary A. King | Days from notification | 107 | 107 | outputs/essay3_q4/table11.csv:3 [days_to_first]; outputs/essay3_q4/table11.csv:4 [days_to_first]; outputs/essay3_q4/table11.csv:5 [days_to_first] (ARITH: smallest days from notification to the filing) | MATCH |
| 1409 | 12 | (single panel) | Gary A. King | Days from notification | 141 | 141 | outputs/essay3_q4/table11.csv:3 [days_to_first]; outputs/essay3_q4/table11.csv:4 [days_to_first]; outputs/essay3_q4/table11.csv:5 [days_to_first] (ARITH: largest days from notification to the filing) | MATCH |
| 1410 | 12 | (single panel) | Gary A. King | Events | 3 | 3 | outputs/essay3_q4/table11.csv:3 [outcome_accessions]; outputs/essay3_q4/table11.csv:4 [outcome_accessions]; outputs/essay3_q4/table11.csv:5 [outcome_accessions] (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1411 | 12 | (single panel) | Gary A. King | quoted text | “On February 16, 2016, T-Mobile US, Inc. (the “Company”) ... | On February 16, 2016, T-Mobile US, Inc. (the “Company”) a... | outputs/essay3_q4/tmobile_502_text.md:24-26 | MATCH |
| 1412 | 12 | (single panel) | David A. Miller | Executive | David A. Miller | David A. Miller | outputs/essay3_q4/tmobile_502_text.md:49 | MATCH |
| 1413 | 12 | (single panel) | David A. Miller | Filing date | 2021-09-16 | 2021-09-16 | outputs/essay3_q4/tmobile_502_text.md:39 | MATCH |
| 1414 | 12 | (single panel) | David A. Miller | Accession | 0001193125-21-275230 | 0001193125-21-275230 | outputs/essay3_q4/tmobile_502_text.md:37 | MATCH |
| 1415 | 12 | (single panel) | David A. Miller | Days from notification | 21 | 21 | outputs/essay3_q4/table11.csv:17 [days_to_first]; outputs/essay3_q4/table11.csv:18 [days_to_first]; outputs/essay3_q4/table11.csv:19 [days_to_first]; +3 more (ARITH: smallest days from notification to the filing) | MATCH |
| 1416 | 12 | (single panel) | David A. Miller | Days from notification | 169 | 169 | outputs/essay3_q4/table11.csv:17 [days_to_first]; outputs/essay3_q4/table11.csv:18 [days_to_first]; outputs/essay3_q4/table11.csv:19 [days_to_first]; +3 more (ARITH: largest days from notification to the filing) | MATCH |
| 1417 | 12 | (single panel) | David A. Miller | Events | 6 | 6 | outputs/essay3_q4/table11.csv:17 [outcome_accessions]; outputs/essay3_q4/table11.csv:18 [outcome_accessions]; outputs/essay3_q4/table11.csv:19 [outcome_accessions]; +3 more (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1418 | 12 | (single panel) | David A. Miller | quoted text | “On September 10, 2021, David A. Miller, Executive Vice P... | On September 10, 2021, David A. Miller, Executive Vice Pr... | outputs/essay3_q4/tmobile_502_text.md:49 | MATCH |
| 1419 | 12 | (single panel) | Neville Ray | Executive | Neville Ray | Neville Ray | outputs/essay3_q4/tmobile_502_text.md:71 | MATCH |
| 1420 | 12 | (single panel) | Neville Ray | Filing date | 2023-02-13 | 2023-02-13 | outputs/essay3_q4/tmobile_502_text.md:62 | MATCH |
| 1421 | 12 | (single panel) | Neville Ray | Accession | 0001193125-23-035719 | 0001193125-23-035719 | outputs/essay3_q4/tmobile_502_text.md:60 | MATCH |
| 1422 | 12 | (single panel) | Neville Ray | Days from notification | 25 | 25 | outputs/essay3_q4/table11.csv:24 [days_to_first] (ARITH: smallest days from notification to the filing) | MATCH |
| 1423 | 12 | (single panel) | Neville Ray | Events | 1 | 1 | outputs/essay3_q4/table11.csv:24 [outcome_accessions] (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1424 | 12 | (single panel) | Neville Ray | quoted text | “On February 13, 2023, T-Mobile US, Inc. (the “Company”) ... | On February 13, 2023, T-Mobile US, Inc. (the “Company”) e... | outputs/essay3_q4/tmobile_502_text.md:71 | MATCH |
| 1425 | 12 | (single panel) | Peter Ewens | Executive | Peter Ewens | Peter Ewens | outputs/essay3_q4/tmobile_502_text.md:107 | MATCH |
| 1426 | 12 | (single panel) | Peter Ewens | Filing date | 2023-09-08 | 2023-09-08 | outputs/essay3_q4/tmobile_502_text.md:98 | MATCH |
| 1427 | 12 | (single panel) | Peter Ewens | Accession | 0001193125-23-231377 | 0001193125-23-231377 | outputs/essay3_q4/tmobile_502_text.md:96 | MATCH |
| 1428 | 12 | (single panel) | Peter Ewens | Days from notification | 133 | 133 | outputs/essay3_q4/table11.csv:25 [days_to_first]; outputs/essay3_q4/table11.csv:26 [days_to_first]; outputs/essay3_q4/table11.csv:27 [days_to_first] (ARITH: smallest days from notification to the filing) | MATCH |
| 1429 | 12 | (single panel) | Peter Ewens | Events | 3 | 3 | outputs/essay3_q4/table11.csv:25 [outcome_accessions]; outputs/essay3_q4/table11.csv:26 [outcome_accessions]; outputs/essay3_q4/table11.csv:27 [outcome_accessions] (ARITH: T-Mobile events with this filing in the outcome window) | MATCH |
| 1430 | 12 | (single panel) | Peter Ewens | quoted text | “On September 6, 2023, T-Mobile US, Inc. (the “Company”) ... | On September 6, 2023, T-Mobile US, Inc. (the “Company”) e... | outputs/essay3_q4/tmobile_502_text.md:107 | MATCH |
| 1431 | 12 | (single panel) | John Legere | Executive | John Legere | John Legere | outputs/essay3_q4/tmobile_502_text.md:149 | MATCH |
| 1432 | 12 | (single panel) | John Legere | Filing date | 2019-11-18 | 2019-11-18 | outputs/essay3_q4/tmobile_502_text.md:138 | MATCH |
| 1433 | 12 | (single panel) | John Legere | Accession | 0001193125-19-294093 | 0001193125-19-294093 | outputs/essay3_q4/tmobile_502_text.md:132 | MATCH |
| 1434 | 12 | (single panel) | John Legere | Days from notification | −149 | -149 | outputs/essay3_q4/table11.csv:10 [reported_date]; outputs/essay3_q4/table11.csv:11 [reported_date]; outputs/essay3_q4/table11.csv:12 [reported_date]; +1 more (ARITH: filing date minus notification date, smallest) | MATCH |
| 1435 | 12 | (single panel) | John Legere | Days from notification | −105 | -105 | outputs/essay3_q4/table11.csv:10 [reported_date]; outputs/essay3_q4/table11.csv:11 [reported_date]; outputs/essay3_q4/table11.csv:12 [reported_date]; +1 more (ARITH: filing date minus notification date, largest) | MATCH |
| 1436 | 12 | (single panel) | John Legere | Events | 3 | 3 | outputs/essay3_q4/table11.csv:10 [placebo_accessions]; outputs/essay3_q4/table11.csv:11 [placebo_accessions]; outputs/essay3_q4/table11.csv:12 [placebo_accessions] (ARITH: T-Mobile events with this filing in the placebo window) | MATCH |
| 1437 | 12 | (single panel) | John Legere | quoted text | “On November 18, 2019, the Board of Directors (the “Board... | On November 18, 2019, the Board of Directors (the “Board”... | outputs/essay3_q4/tmobile_502_text.md:149 | MATCH |
| 1438 | 12 | (single panel) | J. Braxton Carter | Executive | J. Braxton Carter | J. Braxton Carter | outputs/essay3_q4/tmobile_502_text.md:150 | MATCH |
| 1439 | 12 | (single panel) | J. Braxton Carter | Filing date | 2019-11-18 | 2019-11-18 | outputs/essay3_q4/tmobile_502_text.md:138 | MATCH |
| 1440 | 12 | (single panel) | J. Braxton Carter | Accession | 0001193125-19-294093 | 0001193125-19-294093 | outputs/essay3_q4/tmobile_502_text.md:132 | MATCH |
| 1441 | 12 | (single panel) | J. Braxton Carter | Days from notification | −149 | -149 | outputs/essay3_q4/table11.csv:10 [reported_date]; outputs/essay3_q4/table11.csv:11 [reported_date]; outputs/essay3_q4/table11.csv:12 [reported_date]; +1 more (ARITH: filing date minus notification date, smallest) | MATCH |
| 1442 | 12 | (single panel) | J. Braxton Carter | Days from notification | −105 | -105 | outputs/essay3_q4/table11.csv:10 [reported_date]; outputs/essay3_q4/table11.csv:11 [reported_date]; outputs/essay3_q4/table11.csv:12 [reported_date]; +1 more (ARITH: filing date minus notification date, largest) | MATCH |
| 1443 | 12 | (single panel) | J. Braxton Carter | Events | 3 | 3 | outputs/essay3_q4/table11.csv:10 [placebo_accessions]; outputs/essay3_q4/table11.csv:11 [placebo_accessions]; outputs/essay3_q4/table11.csv:12 [placebo_accessions] (ARITH: T-Mobile events with this filing in the placebo window) | MATCH |
| 1444 | 12 | (single panel) | J. Braxton Carter | quoted text | “The Carter Amendment amends Mr. Carter’s employment agre... | The Carter Amendment amends Mr. Carter’s employment agree... | outputs/essay3_q4/tmobile_502_text.md:191 | MATCH |
| 1445 | 12 | note | note |  | T-Mobile USA, Inc. | T-Mobile USA, Inc. | outputs/essay3_q4/table02.csv:2 [org_name] | MATCH |

## Totals

- Cells checked: 1445 (1358 table cells, 87 note numbers)
- MATCH: 1106
- ROUNDING OK: 339 (of which 13 ties, listed below)
- FAIL: 0
- of which ARITH: 125

## Rounding ties

A tie is a stored value with exactly one decimal more than the display, ending in 5 (for example a p of 0.3445 shown to three decimals). The display rounds the stored value half up; the digits the file did not store could put the true value on either side, so these cells can differ by one in the last digit from a display that rounded differently.

| Table | Panel | Row | Column | Displayed | Stored value | Source |
|---|---|---|---|---|---|---|
| 5 | Agreement with the reference codes, by round | Stratified audit | Precision [95% CI] | .966 | 0.9655 | outputs/essay3_q4/table05.csv:27 [precision] |
| 7 | Treatment coefficient by estimator | 90 | p | .345 | 0.3445 | outputs/essay3_v4/f1_ladder.csv:3 [p_hc3] |
| 7 | All terms of the linear probability model, CV3 | 30 | CV3 SE (pp) | 12.42 | 0.12415 | outputs/essay3_q4/b_control_coefficients.csv:2 [se_cv3] |
| 7 | All terms of the linear probability model, CV3 | 30 | p | .639 | 0.6385 | outputs/essay3_q4/b_control_coefficients.csv:2 [p_cv3] |
| 7 | All terms of the linear probability model, CV3 | 90 | p | .859 | 0.8585 | outputs/essay3_q4/b_control_coefficients.csv:11 [p_cv3] |
| 9 | All sensitivity specifications | Notification-year fixed effects | Bootstrap p | .461 | 0.4605 | outputs/essay3_v4/f3_sensitivities.csv:20 [p_wcr] |
| 9 | All sensitivity specifications | Two-digit SIC fixed effects | CV3 p | .249 | 0.2485 | outputs/essay3_v4/f3_sensitivities.csv:3 [p_cv3] |
| 9 | All sensitivity specifications | Without the baseline-rate control | Bootstrap p | .802 | 0.8015 | outputs/essay3_v4/f3_sensitivities.csv:24 [p_wcr] |
| 9 | All sensitivity specifications | Departures dated by the restating filing | Bootstrap p | .667 | 0.6665 | outputs/essay3_v4/f3_sensitivities.csv:7 [p_wcr] |
| 10 | Clusters with the largest share of CV3 jackknife variance | 90 | Share of variance (%) | 12.4 | 0.1235 | outputs/essay3_v4/f1_cv3_variance_shares.csv:206 [share] |
| 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 15.2 | 0.1515 | outputs/essay3_v4/f1_cv3_variance_shares.csv:323 [share] |
| 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 9.5 | 0.0945 | outputs/essay3_v4/f1_cv3_variance_shares.csv:281 [share] |
| 10 | Clusters with the largest share of CV3 jackknife variance | 180 | Share of variance (%) | 4.4 | 0.0435 | outputs/essay3_v4/f1_cv3_variance_shares.csv:304 [share] |
