# Essay 3 Methods audit: does the code do what the Methods section says?

Read-and-report audit. No script, output or config was edited. Nothing is committed.

- **Audited:** `main` at HEAD `4653bea` (2026-11-27). `defense-final` is `902a8ea`.
- **Drift between the two, for Essay 3:**
  - `scripts/217`: tests only.
  - `scripts/227:148`: the unused unrestricted-bootstrap branch, outputs byte-identical (POST_DEFENSE change log, 2026-11-22).
  - `outputs/defense_supplement/e3_placebo_2018_flag.csv`: added in `38af08b`; outside the analysis plan.
  - Every other Essay 3 v4 script and output is identical at both. The verdicts hold for either.
- **Chain audited:**
  - The v3 rebuild scripts 150–156, which build the 489 events.
  - The Essay 3 v4 chain in `run_all.py` order: 212 (twice), 214, 215, 219, 234, 233, 230, 235, 237, 220, 238, 232, 224, 227, 229, 228, 239.
  - The validation scripts 162 (archived), 187, 189, 194, 196, 197, 200, 201 and 237/238.
  - The frozen classifier `scripts/195`, which 220 copies.
- **Evidence labels.**
  - Code is quoted verbatim as `file:line`.
  - Output values are quoted from committed files.
  - Values that no output contains were computed read-only and are marked **NEW**; the code for each is in the appendix.

Verdicts: **MATCH**, **MISMATCH**, **NOT IN CODE**, **CANNOT VERIFY**.

---

## Verdict table

| ID | Essay claim (short) | Code evidence (file:line) | Output evidence | Verdict | Note |
|---|---|---|---|---|---|
| M1 | Effective date 2007-12-08; no treated event breached before it | `224:63` `RULE = pd.Timestamp('2007-12-08')`; `224:366` `pre = d[pd.to_datetime(d['breach_date']) < RULE]` | `e_ledger.csv`, analysis-sample row: `pre_rule_treated` 0, `pre_rule_control` 7 | MATCH | The cutoff is used only for counting; it is not a sample filter. 7 control events with breach_date < 2007-12-08 stay in the N = 405 sample. |
| M2 | Windows 30/90/180 fixed in code | `220:605` `for w in (30, 90, 180):`; `224:174` same; `227:183` `for w in (30, 90, 180):` | `f1_ladder.csv` rows window 30, 90, 180 | MATCH | |
| M3 | PRC Chronology v2.1, retrieved 2025-10-15, reported dates 2007-01-10 to 2025-09-26; inherited CIK is annotation only; no inherited industry code used | `150:77` `u = pd.read_excel('Data/processed/master_breach_dataset.xlsx')`; `150:191` `legacy = u.loc[u['org_name'] == org, 'cik']...`; `150:232` `u2 = u2.rename(columns={'cik': 'legacy_cik'})`; `224:314-320` SIC from `Data/wrds_v4/comp_company.csv` | **NEW:** 1,054 rows; `reported_date` min 2007-01-10, max 2025-09-26. `CANONICAL_V4.csv` has no `sic`/`naics` column. | CANNOT VERIFY (version, retrieval date); MATCH (dates, inherited columns) | "v2.1" and "2025-10-15" appear in no tracked .md/.py/.txt file. The earliest commit of the universe file `Data/DataBreaches.xlsx` is `07abde7`, 2025-11-01. Inherited-column reads: the legacy `cik` is read only at `150:191,213` (comparison column and suspect report). No v4-chain script reads the inherited `sic` or `naics`. |
| M4 | Restricted to PRC organization type BSO | No filter line in the chain. `150:78` asserts `len(u) == 1054`. The only BSO filter in the repo is `130:155` `is_bso = df['organization_type'] == 'BSO'`, in a script that does not feed the chain. | **NEW:** `organization_type` = BSO for 1,054 of 1,054 | CANNOT VERIFY | The universe file is already BSO-only; the filter that produced it predates the repo. `scripts/130` also admits "carrier strays" from other types, but its output is not read by 150–156. |
| M5 | Grades: verified, verified by reasoning, adjudicated, plus review gate; exclusion grades listed | `152:57` `keep_grades = ['VERIFIED', 'VERIFIED-GATE1', 'VERIFIED-REASONING', 'ADJUDICATED']`; `150:14-22` grade docstring; `151` grade literals | **NEW** `stage2_signed.csv` `final_grade`: VERIFIED 473, VERIFIED-GATE1 264, VERIFIED-REASONING 19, ADJUDICATED 2 (= 758 kept); EXCLUDED-UNRESOLVED 281, EXCLUDED-PRIVATE 5, EXCLUDED-PRIVATE-WINDOW 4, EXCLUDED-NO-US-LISTING 2, EXCLUDED-PRE-IPO 2, AMBIGUOUS 2 | MATCH | The review gate is `VERIFIED-GATE1`. "No EDGAR registrant" is the code's `EXCLUDED-UNRESOLVED` ("no match in any layer"). "Unresolved ambiguity" is `AMBIGUOUS`, which drops because it is not in `keep_grades`. The code also defines `EXCLUDED-UNLISTED-WINDOW`, which no record carries. |
| M6 | Firm-days; ≤3-day same-type rolling campaigns merge; affected counts don't split; conflicting types stay separate; equity re-parenting can merge further | `152:100` `ev = r.groupby(['final_cik', 'breach_date']).apply(collapse...)`; `152:116` `...(g.loc[j + 1, 'bdt'] - g.loc[j, 'bdt']).days <= 3:`; `152:124-132` same type → `'COLLAPSE (proposed)'`, else `'FLAG - SITTING'`; `152:128-129` "Record-count differences are NOT a distinctness signal"; `153:48-49` `todo = adj[(adj['PROPOSED'] == 'COLLAPSE (proposed)') \| (adj['chain'].isin(['CH-06', 'CH-09', 'CH-10']))]`; `154:196-203` re-collapse after equity re-parenting | `GATE2_ADJACENCY_SHEET.csv`: 28 proposed collapses, 4 FLAG chains (CH-06 Verizon HACK+INSD, CH-09 and CH-10 Intuit HACK+INSD, CH-27 T-Mobile HACK+PHYS). Ledger: 524 → 491 (Gate 2) → 489 ("equity re-parenting re-collapse (-2)") | **MISMATCH** | Type-conflict chains are not kept separate by rule. They go to a signed sitting, which **collapsed 3 of the 4** (CH-06, CH-09, CH-10) and kept only CH-27. Also: the ≤3-day test is on consecutive gaps, so a chain can span 4 days (**NEW:** CH-03 Gray Television and CH-25 FIS, 4 days). The 214 re-parenting does no re-collapse (**NEW:** `CANONICAL_V4` has 0 duplicate firm-days). |
| M7 | PIT link CIK → gvkey → domestic common issue → CRSP valid on breach date; identity gate; Exhibit 21 / successor evidence; share-class filter; outcome filer separate | `212:7-11` route; `212:306` `usc = sec[(sec["tpci"].astype(str) == "0") & (sec["excntry"] == "USA")]`; `212:351` `dated = nam[(nam["namedt"] <= b) & (b <= nam["nameenddt"])]`; `212:40-43` header links accepted "ONLY if the CRSP comnam on the row valid at breach_date matches the PRC org string OR the resolved EDGAR name"; `212:118` `SHRCD_OK = {10, 11, 12, 18, 72}`; `214:499` `ver = v[v["verdict"] == "VERIFIED"]`; `214:319-325` `VERIFY_LOGS` and `BASIS_BY_TYPE` | Evidence is recorded in `outputs/rebuild_v4/213_verification_log.csv` (accession, form, matching_line, document_url): VERIFIED a_subsidiary 16, b_successor_cik 5, gate_exclusion 2, ncusip_name_mismatch 2. `stage3b_213_verification_log.csv`: b_successor_cik VERIFIED 4. Outcome filer ≠ equity link: `e1_cik_resolution.csv` **7 events**, all in the analysis sample (**NEW**) | MATCH | (a) Share code 12 (non-US-incorporated ordinary common, e.g. Aon, Seagate) is also admitted, per `212:104-112`; the docstring at `212:11` still says `{10,11}`. (b) The gate is a shared-token test, not name equality: ≥1 shared token of ≥4 characters (`212:48-49`). (c) Exact-ncusip links are not gated (`212:39`). (d) The v3 equity-parent maps at `154:185-195` (Comcast Cable, NBCUniversal and HBO to their parents) rest on Gate 1 verdict classes, not Exhibit 21. |
| M8 | (a) FY before breach, ≤550 days; (b) window closes before outcome filer's last filing; (c) ≥1 8-K in [t0−730, t0+180]; (d) ≥150 returns | (a) `219:137` `prior = g[(g["datadate"] < bdt) & (g["datadate"] >= bdt - timedelta(days=STALE_DAYS))]`, `219:83` `STALE_DAYS = 550`; (b) `232:115` `cen = (pd.notna(end) and pd.notna(last) and end > last)`, `224:349`; (c) `224:258-259` `f['form'].str.startswith('8-K') & (f['fdt'] >= r['rdt'] - timedelta(days=730)) & (f['fdt'] <= r['rdt'] + timedelta(days=180))`; (d) `224:287` `if len(w) < 150:` | `e_ledger.csv`: (a) 414 → 412, removes 2, both treated (T-Mobile 2013-11-01, 2013-11-26); (b) removes 0 (min slack 26 days, NextGen 2023-03-29); (c) removes 0; (d) 412 → 405, removes 7, all control (`224_sample.log:54`: Warner Music ×2, Block and Company ×3, Uber 2019-10-28, Zscaler 2018-10-10) | MATCH | (a) also requires `at > 0` (`219:142`). (b) "last filing" is the outcome CIK's last filing of any form (`232:19-21`). Ledger row order differs from code order: the censoring row is printed above the 8-K row (`224:405-406`), but censoring is applied to the 8-K-passing set (`224:349`). Both remove 0, so no count changes. |
| M9 | No breach-type restriction | `breach_type` appears only at `152:80,86,122` and `153:64-65,84` (aggregation and chain proposals) | `stage2` breach types kept: HACK 867, INSD 77, DISC 46, PORT 39, PHYS 22, STAT 2, CARD 1 (**NEW**, universe) | MATCH | |
| M10 | Notification date = earliest reported date among the event's records (exception 2, scripts/214); breach anchor sensitivity only | `152:91` `'reported_date': g['reported_date'].min(),`; `214:352` `"""reported_date := min(reported_date) across every source record of the chain."""`; `214:381-384` `lo = rd.min()` … `ev.at[i, "reported_date"] = str(lo)`; `227:261` `('breach_date anchor', d0, f'exec_departure_{w}_bd', ...)` | POST_DEFENSE change log 2026-09-24: 12 analysis events moved (3 treated, 9 control) | MATCH | |
| M11 | Form 499 snapshot, file date 2026-07-31, committed, not live | `154:49` `snap = Path('Data/edgar/form499_registry.xml')`; `154:51` `mtime = datetime.datetime.fromtimestamp(snap.stat().st_mtime)`; `154:54-55` log "file date {mtime:%Y-%m-%d} ... live endpoint NOT queried" | `STAGE4_TREATMENT_REPORT.md:7` "file date 2026-07-31 \| 20669 filer records". The file header says `Updated="2026-07-21" RecordCount="20669"`. Git blob `d9608d1a0c896b84b287ff185fd6d62aec5280f9`; sha256 `684eebe8…dc2e78`; committed `77b362d` 2026-08-04 | **MISMATCH** | Committed, not live: MATCH. The date does not: 2026-07-31 is the file's **filesystem modification time** read at `154:51`, not a date in the snapshot. The snapshot states `Updated="2026-07-21"`. The mtime is also not stable across checkouts. |
| M12 | Normalization: uppercase, punctuation → spaces, remove Inc., Corp., LLC, Co., Ltd., The; no fuzzy matching; coverage start ≤ breach ≤ end; clause two = candidate evidence only | `154:35-41`, verbatim below this table; `154:92` `if sd and sd != '1997-01-01' and pd.Timestamp(sd) > bdt: return False`; `154:96-99` `if not ed: return True` … `return pd.Timestamp(ed) >= bdt`; `154:155-159` `if field == 'holding_company': # Clause (b) is ADJUDICATED, never mechanized ... holding_candidate = ...; continue` | Fuzzy grep (`fuzz\|difflib\|SequenceMatcher\|levenshtein\|jaro\|rapidfuzz\|similarity\|get_close_matches`) over 150–156, 212, 214 and 234: no library or function hits, only comments saying no fuzzy matching | **MISMATCH** (word list); rest MATCH | The word list has **8 extra tokens**: INCORPORATED, CORPORATION, LLP, LP, COMPANY, LIMITED, NA, NOT FOR PROFIT. Coverage has two unstated details: a start of 1997-01-01 is treated as no start (`154:92`), and an unparseable start or end counts as covering (`154:94-95,100-101`). |
| M13 | Rules name org, evidence, decision; fixed order, first applicable wins; every rule predates estimation; withheld cases | `154:104-108` comment; `154:109-141` `ADJ = [(pattern, treat, rationale[, gate])...]`; `154:169-178` `for adj in ADJ: ... if any(re.search(pat, v, re.IGNORECASE) for v in variants): treated, why = t, rationale; break  # first applicable adjudication wins` | Rule commits (**NEW**, `git log -S`): 22 of 23 rules first appear in `77b362d` 2026-08-04 15:26; the `('DISH Network', 1, …, ('on_or_after', '2020-07-01'))` rule in `b11e884` 2026-09-08 12:51. First Essay 3 estimation output on the current outcome: `3b5be1e` 2026-09-11 15:38 (v3-era Query 2); v4 `99ceb43` 2026-09-19 11:03 | MATCH | All rules predate both estimations of the departure outcome. Caveat: the 8/4 rules share a commit with `scripts/158`'s Essay 3 H6 logits on the retired `executive_change` outcome (since removed, `158:125-134`). The DISH rule was adjudicated during the Essay 2 work, after Essay 1 and 2 estimates existed. Withheld (forced 0) by category, **NEW** counts in `CANONICAL_V4`: see the withheld-cases list below this table. |
| M14 | Every treated parent except Twilio and GoDaddy operates a wireline, wireless or cable-telephony network; Twilio's record has no service category | Registry field `Principal_Communications_Type` (not read by 154) | **NEW**, matched record per parent: see the per-parent list below this table | MATCH | Twilio's record has no category, and GoDaddy's is "Other Toll". Caveat: for three network operators the **specific record** that triggered treatment carries a non-network category (AT&T IXC, Cable One Interconnected VoIP, Comcast via NBCUniversal PSP); the operator's other records are network types. The claim rests on the parent, not on the matched record. |
| M15 | DISH treated only from 2020-07-01 | `154:129` `(r'DISH Network', 1, 'Clause (b) date-conditional (9/4): ...', ('on_or_after', '2020-07-01')),`; `154:130` `(r'DISH Network', 0, ...pre-divestiture events only...)`; `154:174-175` `if r['bdt'] < pd.Timestamp(gate): continue` | **NEW:** DISH events: CIK 1001082, 2023-02-22 treated, in sample; 2023-05-17 treated, in sample. No pre-2020-07-01 DISH event exists. | MATCH | The untreated branch never fires on this sample. |
| M16 | Retrieval span [min(b,n) − 730, max(b,n) + 180]; completeness check, missing by window | `230:136` `lo = min(bdt, rdt_eff) - timedelta(days=PRE_DAYS)`; `230:137` `hi = max(bdt, rdt_eff) + timedelta(days=POST_DAYS)`; `230:68-69` `PRE_DAYS = 730`, `POST_DAYS = 180` | `235_completeness.md`: 1,514 distinct accessions expected, 1,514 on disk; "NONE - every expected Item 5.02 filing is on disk"; fetch failures 0; one genuine zero (Tyler Technologies, index lists 0 in window) | MATCH | Completeness is computed over the fetch window, not per outcome window. With 0 missing overall, every 30/90/180 window has 0 missing. The index compared is the EDGAR submissions JSON. |
| M17 | Executive-title list; dual title → executive governs; director-only coding; pre-announced flag | `220:250-261` `TITLES` (verbatim below this table); `220:265` `EXEC_CLASSES = {'CEO', 'CFO', 'COO', 'PAO', 'president', 'other_exec'}`; `220:361-364` cluster resolves to the highest-priority class, and director gives way to any executive class; `220:529` `director_departure=int(any(p['role_class'] == 'director' and (p['person'] not in exec_names ...` ; `220:656-661` director event not director-only if the same person has an exec departure within 540 days; `220:546-551` `pre_announced` | | MATCH | Every essay item is present. The code also covers "principal financial/operating officer" and plain "executive officer". `\bofficer\b` covers "any officer title". "Non-executive chair" is classed as director (`220:261`). `pre_announced` returns 'Y' if any reference date < t0, 'unclear' if a "previously" phrase is present, else 'N'. The no-pre-announced sensitivity keeps only 'N' (`220:687-688`), so 'unclear' is excluded with 'Y'. |
| M18 | Classifier does not read sub-item labels; not revised after any later result | `220:136` `LABEL = re.compile(...)`; `220:411` `labels = sorted(set(LABEL.findall(sec)))`; `220:521` `labels=','.join(labels),` (written to output only; no other use, grep `labels` at `220:29,411,521,582,734`) | `git log` `scripts/195`: `d39bc6d` 2026-09-11 13:58 (v1 freeze), `6f7be7a` 14:34 (v2), nothing after; blob `ec3236471df71279531e0593304eb7b478b210b9` at `6f7be7a` = HEAD. `scripts/220`: `7527d46` 2026-09-19 10:15 (copy), `6147414` 10:42 (outcome_cik join adaptation); `git diff 6f7be7a:195 HEAD:220` shows only paths, loader and `final_cik`→`outcome_cik` | MATCH | Labels are recorded, not read. v2 itself is a revision made after round-1 results (`220:4-5`, "Revised after round-1 validation"). After the v2 freeze, nothing was revised. |
| M19 | One departure per person per outcome filer, dated to earliest filing; 8-K/A and restatements not counted again; restating-filing sensitivity | `220:624-646` (verbatim below this table); `220:607` `rec[f'rs_exec_departure_{w}_{anc}'] = int(x['exec_departure'].sum() > 0)`; `227:264` `('restatement-dated outcome (rs)', d0, f'rs_exec_departure_{w}_rd', ...)` | `c2_departure_events.csv` | MATCH | Two rules the essay does not state: a mention more than **540 days** after the person's previous mention starts a new departure, and mentions with no person name are never merged. |
| M20 | Outcome window (t0, t0+w], excludes day 0; placebo (t0−180, t0], includes day 0 | `220:682` `inw = lambda d: d[(d['first_date'] > t0) & (d['first_date'] <= t0 + timedelta(days=w))]`; `220:691` `pl = ex[(ex['first_date'] > t0 - timedelta(days=180)) & (ex['first_date'] <= t0)]` | | MATCH | |
| M21 | CEO = CEO or principal executive officer; CEO test only if each group ≥10; director-only in no test | `220:251` `('CEO', r'chief\s+executive\s+officer\|\bc\.?e\.?o\b\|principal\s+executive\s+officer'),`; `220:685` `rec[f'ceo_departure_{w}_{anc}'] = int((xe['is_ceo'] == 1).any())`; `227:312` `if t >= 10 and c >= 10:`; `227:318-319` director counts only | `f5_ceo.csv`: treated 0/3/8, control 1/8/24 at 30/90/180; `estimated=False` at all three; `i_tests.csv` has no CEO-only rows | MATCH | |
| M22 | Four rounds; seeds; frames; classifier vs reference commit order; kappa and Clopper–Pearson; 77 not 80 | Round 1: `archive/scripts/162:67` `rng = random.Random(42)` (50 calibration from 5.02 hits at 180d); `187:167-168` `pool = sorted(a for a in ok_acc if a in spec_acc and a not in cal_acc and a not in tmo_acc)`, `val = sorted(random.Random(20260911).sample(pool, 30))`. Round 2: `196:40` `draw = sorted(random.Random(20260912).sample(pool, 30))` (pool excludes R1 80, dev 40, T-Mobile 35, `196:38-39`). Audit: `200:57` `for g, seed in [(1, 20260913), (0, 20260914)]:`. Final: `237:45` `SEED = 20260919`, pool = v4 documents not in tree `v3-frozen` (`237:16-18`). Frame for all: `187:93` `if form.startswith('8-K') and '5.02' in items:`. Kappa: `201:87` `cohen_kappa_score`; CP: `201:74` `proportion_confint(k, n, method='beta')` (also `194`, `197`, `198`, `238:100,112`) | Commit order: see the round list below this table. 77: `201_audit.log:6` `'exec_departure' unclear rows (primary): 3 ['17', '24', '55']` | MATCH | **The three unscored filings are sheets 17, 24 and 55.** The reference code is 'unclear' because the rules do not cover the case, and primary scoring excludes 'unclear' (`201:8`). Details in the round list below this table. |
| M23 | Recall correction divides each group's indicator by that group's recall, at the point estimates and two opposite-corner cases; uncapped | `227:265-267` three scenarios: `(rec['treated'][0], rec['control'][0])`, `(rec['treated'][1], rec['control'][2])`, `(rec['treated'][2], rec['control'][1])`; `227:269` `dc['y_corr'] = dc[y] / np.where(dc[TREAT] == 1, rt, rc_)` | Recall used: treated 0.8421 [0.604, 0.966], control 0.7500 [0.476, 0.927] (`d3_audit_recall_by_stratum.csv`) | MATCH | Uncapped: no clip or min, so y_corr reaches 1/0.476 = 2.10. The recall comes from the **v3-era** audit (`227:239`, `outputs/essay3_q2/`), a declared adaptation in `ANALYSIS_PLAN_V4.md`. |
| M24 | Prior breaches = parent entity's other events in the 365 days before breach, from the deduplicated extract | `156:104-105` `int(((ev['final_cik'] == r['final_cik']) & (ev['bdt'] < r['bdt']) & (ev['bdt'] >= r['bdt'] - timedelta(days=365))).sum())`; `214:114-117` (Sprint-only recompute) | **NEW:** recomputed on `CANONICAL_V4` final_cik, 1 of 405 analysis events differs: Aon Corporation PLC, 2020-12-29 (control), stored 0, v4 parent 315293 gives 1 | **MISMATCH** (1 event) | The count is taken at the v3 CIK. The v4 re-parenting (`214:apply_stage3`) moves 27 events' `final_cik` but recomputes `prior_breaches_1yr` only for Sprint (`214:26-29`). For one control event, "parent entity" is the pre-re-parenting CIK. |
| M25 | Health indicator reads any record (exception 3) | `214:420` `HEALTH_RE = re.compile(r"medical\|health", re.I)`; `214:431-432` `s2["_ia"] = s2["information_affected"].astype(str)`, `s2["_h"] = s2["_ia"].str.contains(HEALTH_RE, na=False)`; `214:458-460` raise 0 → 1 if any record matches | POST_DEFENSE change log 2026-09-25: 5 of 405 analysis events raised | MATCH | Field: `information_affected`. The v3 base (`156:144-146`) also ORs `organization_type == 'MED'`, which never fires on a BSO-only universe. |
| M26 | ln(at), lt/at, ni/at, joined on verified gvkey, not ticker | `219:143` `out["firm_size_log"] = round(np.log(r["at"]), 4)`; `219:145` `out["leverage"] = round(r["lt"] / r["at"], 4)`; `219:147` `out["roa"] = round(r["ni"] / r["at"], 4)`; `219:287` `rec[c] = g_arm.get(c, np.nan)`; `236:96-99` loader takes the unsuffixed (gvkey-arm) columns | `219_covariates_v4.csv` header: `firm_size_log, firm_size_log_tic, firm_size_log_v3, ...` | MATCH | The ticker arm (`_tic`) is written for comparison only. |
| M27 | Baseline rate = exec departures per year in [t0−730, t0−181] | `220:693` `bl = ex[(ex['first_date'] >= t0 - timedelta(days=730)) & (ex['first_date'] <= t0 - timedelta(days=181))]`; `220:695` `rec[f'baseline_exec_rate_py_{anc}'] = round(len(bl) / (550 / 365), 4)` | `f2_baseline.csv` | MATCH | Scaling: count ÷ (550/365). |
| M28 | Prior return = BHR over trading days [t0−365, t0−1] minus BHR of CRSP VW index | `224:286` `w = s[(s.index >= t0 - timedelta(days=365)) & (s.index <= t0 - timedelta(days=1))].dropna()`; `224:276` `mk = pd.read_csv('Data/wrds_v4/crsp_dsi.csv', usecols=['date', 'vwretd'])`; `224:289-290` `m = mk.reindex(w.index).fillna(0.0)`, `return float(np.prod(1 + w.values) - np.prod(1 + m.values)), len(w)` | | MATCH | Index variable `vwretd`. The bounds are **calendar** days; the returns are the trading days inside them. A missing index day is filled with 0 (`224:289`). |
| M29 | Notification anchor: outcome, baseline, prior return. Breach anchor: prior breaches, covariate FY, pre-rule | Outcome and baseline `220:680` `for anc, t0 in [('rd', e['rdt']), ...]` with `227:184` `_rd`; prior return `224:293-295` with `227:83` `'prior12m_mktadj_ret_rd'`; prior breaches `156:104` `ev['bdt']`; covariate FY `219:137` `g["datadate"] < bdt`; pre-rule `224:366` `breach_date < RULE` | | MATCH | Form 499 coverage is also tested on the breach date (`154:154`). |
| M30 | Exact formula; exactly seven controls | `227:80` `BASE = ['prior_breaches_1yr', 'health_breach', 'firm_size_log', 'leverage', 'roa']`; `227:83` `CTRL = {'rd': BASE + ['baseline_exec_rate_py_rd', 'prior12m_mktadj_ret_rd'], ...}`; `227:184` `r = ladder(d0, f'exec_departure_{w}_rd', [TREAT] + CTRL['rd'])`; `227:94` `Xdf = sm.add_constant(...)` | `ANALYSIS_PLAN_V4.md` formula is identical | MATCH | Per window w: `exec_departure_{w}_rd ~ 1 + fcc_form499 + prior_breaches_1yr + health_breach + firm_size_log + leverage + roa + baseline_exec_rate_py_rd + prior12m_mktadj_ret_rd`. Seven controls, nothing else. |
| M31 | LPM by OLS per window; logit AME as check | `227:102-103` `XtX_inv = np.linalg.pinv(X.T @ X)`, `beta = XtX_inv @ (X.T @ Y)`; `227:198-200` `sm.Logit(...).fit(disp=0, cov_type='cluster', cov_kwds={'groups': dd['final_cik']})`, `lg.get_margeff(at='overall', dummy=True)` | `f1_logit_ame.csv` | MATCH | POST_DEFENSE (2026-09-25) records that the 30-day logit did not converge; `disp=0` hid the warning. It was not refit. |
| M32 | Cluster on parent CIK; G* (Carter et al. 2017) on treatment partial leverage | `227:98` `G_ids, G_inv = np.unique(d['final_cik'].to_numpy(), return_inverse=True)`; `227:165-169` `xt_res = X[:, ti] - X[:, others] @ ...`, `plev = np.array([np.sum(xt_res[G_inv == g] ** 2) ...])`, `Gamma = np.sum((plev - plev.mean()) ** 2) / (G * plev.mean() ** 2)`, `res['G_star'] = round(G / (1 + Gamma), 1)` | `f1_ladder.csv` G = 119, G1 = 13 | MATCH | |
| M33 | HC3, CV1, CV3 with t(G−1); WCR Rademacher, null imposed; B = 99,999 primary and placebo, 9,999 elsewhere; inversion CI with 9,999 for primary and placebo | `227:118` `cov_type='HC3'`; `227:111` CV1; `227:117` CV3 jackknife; `227:123` `stats.t.cdf(abs(b_t / se_cv3), G - 1)`; `227:133-136` restricted fit with `beta0`; `227:140` `V = rng.choice([-1.0, 1.0], size=(G, BB))`; `227:88` `def ladder(d, ycol, xcols, B=99_999, B_ci=9_999, full=True, fe=None)`; `227:184,214` primary and placebo use defaults; `227:272` sensitivities `B=9_999, full=False`; `227:313` CEO `B=9_999`; `227:158` CI uses `wcb_p(mid, B_ci)` | `f1_ladder.csv`/`f4_placebo.csv` `B_wcr` 99999; `f3_sensitivities.csv` 9999 | MATCH | The bootstrap t is studentised with the CV1 SE (`227:149`). The inversion CI bisects 24 times within ±8 CV1 SEs (`227:155-164`). |
| M34 | MDE = CV3 SE × (t.975 + t.80) at G−1 | `227:125` `mde80_cv3=round((stats.t.ppf(.975, G - 1) + stats.t.ppf(.80, G - 1)) * se_cv3, 4),` | | MATCH | |
| M35 | Placebo = primary spec with (t0−180, t0] outcome | `227:214` `r4 = ladder(d0, 'placebo_exec_departure_rd', [TREAT] + CTRL['rd'])` | `f4_placebo.csv` | MATCH | |
| M36 | Nine sensitivities × 3 = 27; SIC from Compustat header, missing in own cell; families 3/1/27/0–3 = 31–34; BH on CV3 p within family | `227:259-270` (six rows + three recall rows); `224:314-320` SIC with `'unclassified' if pd.isna(v)`; `227:327-331` families; `227:334-335` `for fam, g in IT.groupby('family'): IT.loc[g.index, 'p_bh'] = np.round(multipletests(g['p'], method='fdr_bh')[1], 4)` | `i_tests.csv`: sensitivities 27, primary H6 3, placebo 1 (CEO 0); `constants_essay3_v4.json` `n_tests` 31; `224_sample.log:34` "407 of 412 classified, 5 in the 'unclassified' cell" | MATCH | Year FE is the **reported (notification) year** (`227:259`). The SIC header row is looked up by `final_cik` through Compustat's `cik` field (`224:315-319`), not by gvkey. |
| M37 | LOCO: sign reversals, T-Mobile and Sprint named, CV3 variance shares; CCM-recovered-controls restriction exists | `227:293-300` `flips = int((np.sign(lo['coef_without']) != np.sign(b)).sum())`, `without_TMobile`, `without_Sprint`; `scripts/229` writes `f1_cv3_variance_shares.csv`; `239:8-10` "control group restricted to events that were ALSO linked in v3" | `f3_loco.csv`; `f1_cv3_variance_shares.csv`; `239_v3_overlap_sensitivity.csv` (n 347, G 83, G1 13); appendix calls it "CCM-based overlap restriction" (`ESSAY3_APPENDIX.md:409-420`) | MATCH | |
| M38 | T-Mobile case: every filing read, incl. CEO-succession filing | `228` timeline from `c2_departure_events.csv`, proxies, 10-K/10-Q passages and incident 8-Ks | `tmobile_timeline.csv`: 54 distinct accessions (list below this table); CEO succession = `0001193125-19-294093` (2019-11-18, "exec departure (v2, first disclosure) [CEO]", John J. Legere) | MATCH | |
| M39 | Written plan precedes first estimation output; exactly three exceptions, each documented before its code change | Plan `outputs/essay3_v4/ANALYSIS_PLAN_V4.md`, `6f033bc` 2026-09-19 10:56:29 | First v4 estimation output: `99ceb43` 2026-09-19 11:03:00 (f1_ladder, constants). Exceptions: see the list below this table | MATCH | Exactly three exceptions. `a2791f8` is the completion of exception 1 under the same log entry, not a fourth exception. Other deviations are listed in section 2. |

### Verbatim evidence for long rows

**M12: normalization word list** (`scripts/154_rebuild_s4_treatment.py:32-42`):

```python
def normalize(name):
    if not isinstance(name, str):
        return ""
    n = name.upper().strip()
    n = re.sub(r'[^\w\s]', ' ', n)
    n = re.sub(r'\s+', ' ', n)
    for s in [r'\bINC\b', r'\bINCORPORATED\b', r'\bCORPORATION\b', r'\bCORP\b',
              r'\bLLC\b', r'\bLLP\b', r'\bLP\b', r'\bCO\b', r'\bCOMPANY\b',
              r'\bLTD\b', r'\bLIMITED\b', r'\bNA\b', r'\bNOT FOR PROFIT\b', r'\bTHE\b']:
        n = re.sub(s, '', n)
    return re.sub(r'\s+', ' ', n).strip()
```

Name fields matched (`154:71-76`): `Legal_Name`, `doing_business_as` and `other_trade_name`; `holding_company` is candidate-only.

**M13: withheld cases by category** (each forced 0 by a rule; events counted in `CANONICAL_V4`):

| Category | Events |
|---|---:|
| Not a telecom-subscriber operation | Google 5, Time Warner 5, Citrix 3, Verizon Media 1 |
| Anachronistic holding link | Cisco 2 |
| Terminated registration before the breach | Home Box Office 3 |
| No registry match / not a carrier | NBC Sports 3 |
| Artifact system entity | ATT-Breach Notification 2 |
| Pre-divestiture DISH | 0 events |

**M14: treated parents and the matched record's `Principal_Communications_Type`** (**NEW**):

| Parent | Category |
|---|---|
| AT&T (732717) | AT&T Enterprises LLC: Interexchange Carrier; Cricket: Cellular/PCS/SMR |
| Verizon (732712) | Verizon-NY: Incumbent LEC |
| Sprint (101830) | Sprint Spectrum: Cellular/PCS/SMR |
| T-Mobile (1283699) | T-Mobile USA – CONSOLIDATED: Cellular/PCS/SMR |
| DISH (1001082) | DISH Wireless: Cellular/PCS/SMR |
| CenturyLink (18926) | Family: Incumbent LEC (67 records) |
| Frontier (20520) | Family: Incumbent LEC (37) |
| Charter (1091667) | Charter Communications Operating: Cable TV provider of local exchange |
| Comcast (1166691) | Family: CAP/LEC and Interconnected VoIP; the NBCUniversal record is Private Service Provider |
| Altice (1702780) | CSC Wireless NY (dba Altice Wireless): Cellular/PCS/SMR |
| Mediacom (1098659; not in the analysis sample) | MCC Telephony: Interconnected VoIP |
| Cable One (1632127) | Cable One Inc.: Interconnected VoIP; family also Incumbent LEC |
| **GoDaddy (1609711)** | **Other Toll** |
| **Twilio (1447669)** | **(empty: no category)** |

**M17: executive-title list** (`scripts/220_essay3_v4_classifier_v2.py:250-261`):

```python
TITLES = [
    ('CEO', r'chief\s+executive\s+officer|\bc\.?e\.?o\b|principal\s+executive\s+officer'),
    ('CFO', r'chief\s+financial\s+officer|\bc\.?f\.?o\b|principal\s+financial\s+officer'),
    ('COO', r'chief\s+operating\s+officer|\bc\.?o\.?o\b|principal\s+operating\s+officer'),
    ('PAO', r'principal\s+accounting\s+officer|chief\s+accounting\s+officer|\bcorporate\s+controller\b|'
            r'\bcontroller\b|\bcomptroller\b'),
    ('president', r'\bpresident\b'),
    ('other_exec', r'executive\s+vice\s+president|senior\s+vice\s+president|\bvice\s+president\b|group\s+president|'
                   r'chief\s+[a-z&]+(?:\s+[a-z&]+){0,3}\s+officer|general\s+counsel|named\s+executive\s+officer|'
                   r'executive\s+officer|\bofficer\b|executive\s+chair(?:man|woman|person)?|'
                   r'vice\s+chair(?:man|woman|person)?|\btreasurer\b|\bsecretary\b'),
    ('director', r'\bdirectors?\b|board\s+of\s+directors|\bboard\b|\btrustees?\b|non-executive\s+chair'),
```

**M19: person merge rule** (`scripts/220_essay3_v4_classifier_v2.py:624-646`, key lines):

```python
    # ---- ruling (1): ONE departure per person within parent CIK, dated to its earliest disclosing filing ----
    # A person's departure mentions in several filings (the original, restatements, 8-K/As, pay agreements) merge
    # into one departure event; a mention more than 540 days after the previous one starts a new event.
    # Mentions with no person name cannot be merged and stay separate events.
    ...
    for (cik, grp), g in PR.groupby(['cik', 'grp']):
        for key, gk in g[g['pkey'].notna()].groupby('pkey'):
            ...
                if cur is None or (r['fdt'] - cur['last']).days > 540:
```

**M22: rounds, seeds and commit order:**

- **Round 1** (80 filings): 50 calibration documents (seed 42) and 30 random (seed 20260911).
  - Classifier answers `validation_classifier_HIDDEN.csv`: `fd7887a` 2026-09-11 13:59:17.
  - Reference codes `VALIDATION_REFERENCE_CODES_R1.psv`: `edbf670` 14:37:51.
  - **Classifier first.**
- **Round 2** (30 filings, seed 20260912):
  - Hidden answers `validation_classifier_HIDDEN_R2.csv`: `edbf670` 14:37:51.
  - Reference codes R2: `5ec8f9e` 14:44:33.
  - **Classifier first.**
- **Stratified audit** (40 treated with seed 20260913, 40 control with seed 20260914):
  - Hidden answers `validation_classifier_HIDDEN_AUDIT.csv`: `762a4b9` 14:58:46.
  - Reference codes AUDIT: `8e18c4e` 15:16:52.
  - **Classifier first.**
- **Final round** (30 filings from the v4 rebuild, seed 20260919):
  - Reference codes `VALIDATION_REFERENCE_CODES_V4.psv`: `93bed94` 2026-09-19 10:34:06.
  - Verified codes: `3511185` 10:38:53.
  - Classifier output `c2_filing_codes.csv` and scoring `238_*`: `6147414` 10:42:50.
  - **Reference codes first.** The order is reversed from the earlier rounds. Both sides were blind: the classifier was frozen before the draw, and the codes were written without its output.
- **The three unscored audit filings** (from `VALIDATION_REFERENCE_CODES_AUDIT.psv`):
  - **Sheet 17:** Hewlett Packard Enterprise, 2023-12-15. "Interim title, not covered by the rules."
  - **Sheet 24:** AT&T, 2022-08-04. "Designation transfer only; he keeps his office. Not covered by the rules."
  - **Sheet 55:** Verizon, 2013-06-10. "Implied departure from the Controller title; the text does not say Controller is the principal accounting officer."
  - Two are treated and one is control (`d3_audit_recall_by_stratum.csv`: treated n 38, excluded 2; control n 39, excluded 1).

**M38: T-Mobile filings in the case timeline** (`tmobile_timeline.csv`, distinct accessions, **NEW** listing):

| First date | Accession | What was read |
|---|---|---|
| 2012-08-03 | `0001283699-12-000010` | director departure (v2, first disclosure) |
| 2013-05-02 | `0001193125-13-193449` | director departure; exec departure |
| 2013-05-17 | `0001193125-13-226248` | proxy: controlled-company status |
| 2013-10-25 | `0001283699-13-000120` | director departure |
| 2013-11-20 | `0001193125-13-448555` | director departure |
| 2014-02-19 | `0001193125-14-058782` | director departure |
| 2014-04-24 | `0001193125-14-157312` | proxy: controlled-company status |
| 2015-02-18 | `0001193125-15-052763` | exec departure |
| 2015-04-22 | `0001193125-15-142092` | proxy: controlled-company status |
| 2016-02-19 | `0001193125-16-470124` | exec departure |
| 2016-04-28 | `0001193125-16-564011` | proxy: controlled-company status |
| 2017-04-27 | `0001193125-17-143185` | proxy: controlled-company status |
| 2018-04-26 | `0001193125-18-134957` | proxy: controlled-company status; first committee cyber/privacy mention |
| 2018-04-30 | `0001104659-18-028086` | exec departure |
| 2018-11-02 | `0001283699-18-000063` | director departure |
| 2019-04-19 | `0001283699-19-000066` | director departure |
| 2019-04-26 | `0001193125-19-122304` | proxy: controlled-company status |
| **2019-11-18** | **`0001193125-19-294093`** | **exec departure; exec departure [CEO] (CEO succession)** |
| 2020-02-19 | `0001193125-20-041926` | exec departure |
| 2020-04-01 | `0001193125-20-093622` | director departure |
| 2020-04-21 | `0001193125-20-113504` | proxy: controlled-company status |
| 2020-04-24 | `0001193125-20-119230` | director departure |
| 2020-06-22 | `0001140361-20-014470` | director departure |
| 2020-11-12 | `0001193125-20-291827` | director departure |
| 2021-04-12 | `0001193125-21-113210` | director departure |
| 2021-04-21 | `0001193125-21-124685` | proxy: controlled-company status; first committee cyber/privacy mention |
| 2021-08-16 | `0001193125-21-248002` | incident 8-K (7.01/8.01) |
| 2021-08-18 | `0001193125-21-249635` | incident 8-K (7.01/8.01) |
| 2021-08-20 | `0001193125-21-251974` | incident 8-K (7.01/8.01) |
| 2021-08-27 | `0001193125-21-258261` | incident 8-K (7.01/8.01) |
| 2021-09-16 | `0001193125-21-275230` | exec departure |
| 2022-04-22 | `0001193125-22-115091` | director departure |
| 2022-04-27 | `0001193125-22-123750` | proxy: controlled-company status; first committee cyber/privacy mention |
| 2022-07-29 | `0001283699-22-000117` | 10-Q: charge/settlement/recovery |
| 2022-10-27 | `0001283699-22-000141` | 10-Q: charge/settlement/recovery |
| 2022-11-22 | `0001193125-22-290740` | director departure |
| 2023-01-19 | `0001193125-23-010949` | incident 8-K (7.01/8.01) |
| 2023-02-03 | `0001193125-23-024130` | director departure |
| 2023-02-13 | `0001193125-23-035719` | exec departure |
| 2023-02-14 | `0001283699-23-000016` | 10-K: charge/settlement/recovery |
| 2023-04-27 | `0001283699-23-000087` | 10-Q: charge/settlement/recovery |
| 2023-04-28 | `0001193125-23-126842` | proxy CD&A: pay metric adjusted for Aug 2021 cyberattack; controlled-company; committee cyber/privacy |
| 2023-07-27 | `0001283699-23-000134` | 10-Q: charge/settlement/recovery |
| 2023-09-08 | `0001193125-23-231377` | exec departure |
| 2023-10-25 | `0001283699-23-000151` | 10-Q: charge/settlement/recovery |
| 2024-02-02 | `0001283699-24-000008` | 10-K Item 1C: named security role; 10-K charge/settlement/recovery |
| 2024-04-26 | `0001193125-24-117940` | proxy CD&A: pay metric adjusted; controlled-company |
| 2024-04-26 | `0001283699-24-000065` | 10-Q: charge/settlement/recovery |
| 2024-07-31 | `0001283699-24-000111` | 10-Q: charge/settlement/recovery |
| 2024-10-23 | `0001283699-24-000142` | 10-Q: charge/settlement/recovery |
| 2025-01-31 | `0001283699-25-000012` | 10-K Item 1C; 10-K charge/settlement/recovery |
| 2025-04-18 | `0001193125-25-085753` | proxy: controlled-company status |
| 2026-02-11 | `0001283699-26-000010` | 10-K Item 1C; 10-K charge/settlement/recovery |
| 2026-04-27 | `0001193125-26-181884` | proxy CD&A: pay metric adjusted; controlled-company; committee cyber/privacy |

**M39: the three freeze exceptions** (log entry in `docs/claude/POST_DEFENSE.md`, then the code change):

| # | Exception | Log commit | Code commit | Order |
|---|---|---|---|---|
| 1 | SIC FE on Compustat SIC | `2d0ee01` 2026-09-24 10:46:02 | `7d78990` 10:49:03 (`224:302-320`, targeted `scripts/241`); completed by `a2791f8` 10:53:51 (227 re-run whole for bootstrap-stream reproducibility, same log entry) | Log first |
| 2 | Earliest reported date for collapsed events | `bfeb08c` 2026-09-24 11:21:46 | `cc9a8cc` 11:33:56 (`214:328-395`) | Log first |
| 3 | Health indicator reads every record | `0a4ad57` 2026-09-25 12:15:44 | `609a898` 12:23:00 (`214:399-472`) | Log first |

---

## Summary

| Verdict | Count |
|---|---:|
| MATCH | 33 |
| MISMATCH | 4 |
| NOT IN CODE | 0 |
| CANNOT VERIFY | 2 |
| **Total** | **39** |

### 1. Every MISMATCH and CANNOT VERIFY (there is no NOT IN CODE)

- **M6, MISMATCH: conflicting breach types.**
  - **Essay:** "Adjacent events with conflicting breach types stay separate."
  - **Code:** a type conflict does not keep events separate. It sends the chain to the Gate 2 sitting (`152:130-132` `'FLAG - SITTING'`). The signed verdicts collapsed three of the four flagged chains (`153:48-49`): Verizon CH-06 (HACK+INSD) and Intuit CH-09 and CH-10 (HACK+INSD). Only T-Mobile CH-27 (HACK+PHYS) stayed separate.
- **M11, MISMATCH: snapshot date.**
  - **Essay:** registry snapshot "file date 2026-07-31".
  - **Code:** prints the filesystem modification time (`154:51` `snap.stat().st_mtime`). The snapshot itself states `Updated="2026-07-21"`. Committed, not live: correct.
- **M12, MISMATCH: normalization word list.**
  - **Essay:** removes "Inc., Corp., LLC, Co., Ltd., and 'The'".
  - **Code:** also removes INCORPORATED, CORPORATION, LLP, LP, COMPANY, LIMITED, NA and NOT FOR PROFIT (`154:38-40`).
  - No fuzzy matching, coverage and clause two are correct.
- **M24, MISMATCH (one event): prior breaches.**
  - **Essay:** "the parent entity's other events in the 365 days before the breach date."
  - **Code:** counts at the v3 CIK (`156:104-105`). The v4 re-parenting does not recompute it, except for Sprint. Aon Corporation PLC 2020-12-29 (control, re-parented 1808065 → 315293) is stored as 0; under its v4 parent it is 1 (**NEW**).
- **M3, CANNOT VERIFY: PRC version and retrieval date.**
  - **Essay:** "PRC Data Breach Chronology v2.1, retrieved 2025-10-15".
  - **Repo:** no file records either. The reported-date range and the inherited-column claims verify.
- **M4, CANNOT VERIFY: BSO filter.**
  - **Essay:** restricted to organization type BSO.
  - **Repo:** no chain script applies a BSO filter. The universe file is already 1,054 of 1,054 BSO (**NEW**), so the restriction happened before the repo.

### 2. Rules the code applies that the Methods section does not mention

**Event construction and linking**

1. **Chain span.** The ≤3-day campaign test is on consecutive gaps, so a chain can span 4 days: Gray Television CH-03 and FIS CH-25 (`152:116`).
2. **Re-collapse after equity re-parenting** keeps the row with the most source records, and that row's treatment value (`154:200-203`).
3. **Equity-parent maps by Gate 1 class.** Comcast Cable, NBCUniversal and HBO were re-parented by Gate 1 verdict class, not Exhibit 21 (`154:185-195`).
4. **Share code 12** (non-US-incorporated ordinary common) is admitted (`212:118`).
5. **Identity gate details.** The gate is a shared-token test (≥4 characters). Exact-ncusip links are not gated (`212:39-49`).
6. **Link tie-break order:** priusa issue, then shrcd 11 over 10, then the later namedt (`212:22-25`).
7. **Outcome filer rule.** The outcome filer is the first candidate CIK with ≥1 8-K in the fetch window (`234:21-29`).
8. **8-K/A in scope.** 8-K/A filings carrying a 5.02 tag are in the retrieval scope (`187:93` `form.startswith('8-K')`).

**Treatment**

9. **Form 499 coverage edge cases.** A start date of 1997-01-01 is treated as no start date (`154:92`). Unparseable dates count as covering (`154:94-101`).
10. **Adjudication rules override clause (a).** The rule loop runs on every event, including events clause (a) already treated (`154:169-178`).

**Classifier and outcome**

11. **540-day person merge.** A person's mention more than 540 days after their previous one is a new departure. Unnamed mentions are never merged (`220:625-646`).
12. **Director-only exclusion.** A director departure is not director-only if the same person has an executive departure within 540 days (`220:656-661`).
13. **Pre-announced 'unclear'** (a "previously" phrase with no earlier date) is excluded together with 'Y' in the no-pre-announced sensitivity (`220:549-550`, `687-688`).
14. **Classifier coding rulings:** vacancy mentions count for directors only, committee-only moves are not departures, departures from a prior employer are ignored, and there is a narrow implied-succession rule (`220:6-21`).

**Controls and sample**

15. **Prior return.** The return window is in calendar days, and missing VW index days are filled with 0 (`224:286`, `224:289`).
16. **Censoring details.** The censoring test uses the outcome CIK's last filing of any form; when reported_date is missing, t0 falls back to breach_date (`232:19-21`, `232:110-111`).
17. **Covariates require `at > 0`** (`219:142`).
18. **SIC lookup key.** The SIC-FE header row is looked up by `final_cik` through Compustat's `cik` field, not by gvkey (`224:315-319`). Year FE uses the notification year (`227:259`).

**Inference and recall correction**

19. **Bootstrap details.** The bootstrap t is studentised with the CV1 SE. The inversion CI uses 24 bisection steps within ±8 CV1 SEs (`227:149`, `227:155-164`).
20. **Recall source.** The recall correction uses the v3-era audit's recall (`227:239`). This is declared in `ANALYSIS_PLAN_V4.md` but is not an exception.

**Other deviations found**

These are not among the three exceptions and none moves a reported estimate:

- `scripts/220` keys filings on `outcome_cik` instead of `final_cik` (`6147414`, before the plan commit).
- `scripts/227:148` was corrected in the unused unrestricted branch (2026-11-22, outputs byte-identical).
- The 30-day logit did not converge and was not refit (POST_DEFENSE 2026-09-25).
- `outputs/defense_supplement/e3_placebo_2018_flag.csv` re-runs the placebo with one miscoded T-Mobile filing set to 0. It is labelled "outside the analysis plan; not in the test ledger".

### 3. What was audited

- HEAD `4653bea4ef46c7b3e423ca20bb56b8cfcb487ae1` on `main`.
- Tag `defense-final` = `902a8ea50092256d91747a2055d1c2ae093dcda8`.
- Essay 3 v4 scripts and outputs are identical at both, except as noted at the top of this file. No verdict changes between them.

---

## Appendix: NEW read-only computations

Each was run from the repo root and wrote nothing.

```python
# M3/M4/M9: universe columns, types, dates
import pandas as pd
u = pd.read_excel('Data/processed/master_breach_dataset.xlsx')
print(len(u)); print(u['organization_type'].value_counts()); print(u['breach_type'].value_counts())
for c in ['reported_date', 'breach_date']:
    d = pd.to_datetime(u[c], errors='coerce'); print(c, d.min(), d.max())

# M5: grade counts
d = pd.read_csv('Data/processed/rebuild/stage2_signed.csv', low_memory=False)
print(d['final_grade'].value_counts(dropna=False))

# M6: Gate 2 flagged chains and chain spans; CANONICAL_V4 duplicate firm-days
a = pd.read_csv('outputs/rebuild/GATE2_ADJACENCY_SHEET.csv')
print(a[a['PROPOSED'] != 'COLLAPSE (proposed)'][['chain', 'org', 'dates', 'types']])
a['span'] = a['dates'].apply(lambda s: (pd.to_datetime(s.split(',')[-1].strip()) - pd.to_datetime(s.split(',')[0].strip())).days)
v = pd.read_csv('Data/processed/rebuild_v4/CANONICAL_V4.csv', low_memory=False)
print(v.duplicated(['final_cik', 'breach_date']).sum(), (v['orig_cik'] != v['final_cik']).sum())

# M13/M15: withheld categories and DISH events (CANONICAL_V4, treatment_evidence, matched to in_analysis_sample on final_cik+breach_date)
# M13: rule commits
#   for each rule prefix p:  git log --reverse --format='%h %ad' --date=iso -S"<p>" -- scripts/154_rebuild_s4_treatment.py | head -1

# M14: registry categories
import xml.etree.ElementTree as ET
root = ET.parse('Data/edgar/form499_registry.xml').getroot()
# for each <Filer>: Form_499_ID, FRN, Legal_Name, Principal_Communications_Type, holding_company, start/end;
# printed the records whose FRN or 499 ID is named in treatment_evidence, plus family counts by name pattern.

# M24: prior breaches on v4 parent CIKs
from datetime import timedelta
v['bdt'] = pd.to_datetime(v.breach_date)
v['p_new'] = [int(((v.final_cik == r.final_cik) & (v.bdt < r.bdt) & (v.bdt >= r.bdt - timedelta(days=365))).sum())
              for r in v.itertuples()]
# compared with e_analysis_sample.csv prior_breaches_1yr for in_analysis_sample == 1 (merge on final_cik, breach_date[:10])

# M38: distinct accessions in tmobile_timeline.csv where source matches r'^\d{10}-\d{2}-\d{6}$'
```
