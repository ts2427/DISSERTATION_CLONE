"""
run_all.py - the dissertation pipeline, end to end
==================================================

Runs every live step in order, each in its own process, with all output captured to
outputs/logs/analysis_log_<timestamp>.txt. Step 0 stops the run before anything executes if a
required input is missing or is still a Git LFS placeholder (verify_data), or if a committed
script is neither staged nor explained in NOT_STAGED (verify_script_inventory). After the last
step, verify_outputs requires every critical output to have been WRITTEN by this run, not merely
to exist. A step whose licensed input is absent is reported as SKIPPED (declared), not failed.

Live chains: the v3 rebuild (150-160, 247) and Essay 1; Essay 3 v4 (212-246, 240, 217, 210);
the Essay 2 v3 chain (163-182: sample and gate targets); the defense supplement (249-258);
Essay 2 v5 (264-274), the Essay 3 inline tables (279) and the defense audit (273, 275-278).

Author: Timothy D. Spivey
Dissertation: Data Breach Disclosure Timing and Market Reactions
University of South Alabama
Date: February 2026 (last revised 2026-12-02)

DATA PIPELINE ROOT
==================
  -> Data/processed/rebuild/CANONICAL_V3.csv, built by scripts/150-157.

Treatment variable: fcc_form499 (Form 499 filer at breach date), which replaced the
SIC-based fcc_reportable proxy. The 7/28/2026 membership adjudications still hold
(Cricket treated, Boost treated, DISH untreated, Aero Charter excluded); the DISH
adjudication was revisited 2026-09-04 and is date-conditional.

HISTORY, NOT CURRENT: this block previously named
Data/processed/FINAL_DISSERTATION_DATASET_FORM499_CORRECTED.csv as the source of truth,
with 118 treated / 37 firms in the CRSP sample and 115 treated in an N = 648 regression
sample. Those are PRE-REBUILD figures, superseded by the v3 rebuild (1,054 notification
records -> 758 -> 524 -> 489 events). The live sample sizes are not restated here, so
that this docstring cannot go stale again: read them from
outputs/rebuild/constants_v3.json (Essay 1) and outputs/tables/essay2_v2/ (Essay 2).
The rebaseline is done (tag v3-rebaseline-final): constants_v3.json agrees with
CANONICAL_V3, and scripts/247 asserts that on every run.

The old regeneration chain named here was 46 -> 53 -> 99 -> 98 -> 121a-c -> 122.
Scripts 46 and 99 were retired on 2026-09-29 (Part H): both read the pre-rebuild dataset
and feed nothing cited. 53 still runs, merging 46's committed output.

ESSAY 3 OUTCOME — CURRENT (v4 chain, 2026-09-29 ruling)
=======================================================
AUTHORITATIVE: the v4 chain, scripts 212-246, with its baseline in
outputs/essay3_v4/constants_essay3_v4.json and its appendix in outputs/essay3_appendix/.
v4 changes the SAMPLE, not the method: the classifier functions are byte-identical to
scripts/195 by AST and the estimator is identical line for line, but the point-in-time
CRSP relink moves the sample to N = 405 with 109 treated events across 13 parent CIKs
(G = 119). Six steps in the chain assert against their own outputs.

The Query 2 chain below is RETIRED (2026-09-29). It stays staged only because its
outputs are the v3 side of the scripts/239 side-by-side. Its description follows.

Executive departure reported under Item 5.02(b), coded from the filing text by the
final deterministic classifier scripts/195 (v2, commit 6f7be7a; validated in two blind
rounds + a stratified recall audit; stopping rule in outputs/ESSAY3_QUERY2_REPORT.md).
Chain: 187 (text fetch, cached) -> 195 (classifier) -> 199 (sample) -> 202 (estimation,
asserts vs outputs/essay3_q2/constants_essay3_q2.json) -> 190/191 (T-Mobile data) -> 203.
RETIRED 2026-09-11: script 46's any-Item-5.02 flags as the Essay 3 outcome (Item 5.02
covers appointments, elections and pay, not only departures). Script 46 itself was
retired 2026-09-29 (Part H); script 53 continues to merge its committed output,
Data/enrichment/executive_changes.csv, which stays tracked.

IF YOU ARE RUNNING THIS FOR THE FIRST TIME, READ THIS
=====================================================
What the dissertation's current results are, and where they come from:

  Essay 1 (market reaction)      canonical v3 chain, scripts 150-158
                                 -> outputs/rebuild/constants_v3.json (assertion baseline)
                                 -> outputs/rebuild/appendix_v3/ (16 tables; Word build scripts/160)
  Essay 2 (information asymmetry) v5 chain, scripts 263-274 (CURRENT, 2026-11-07 committee rerun)
                                 -> outputs/essay2_v5/constants_essay2.json (constants of record, 270)
                                 -> outputs/essay2_v5/appendix/ (269) and inline/ (274, Tables 1-19 + A1)
                                    on the frozen 333-event sample built by scripts 163-182
                                    (outputs/tables/essay2_v2/t1_final_sample.csv); the v2 estimates
                                    in outputs/tables/essay2_v2/ are the earlier specification.
  Essay 3 (governance response)  v4 chain, scripts 212-246 (AUTHORITATIVE, 2026-09-29)
                                 -> outputs/essay3_v4/ and outputs/essay3_appendix/
                                 -> its own baseline, outputs/essay3_v4/constants_essay3_v4.json.
                                    Essay 3 results do NOT come from scripts/158 or constants_v3.json;
                                    since 2026-09-29 scripts/158 writes no Essay 3 value at all.
                                    The Query 2 chain (187/195/199/202/190/191/203/204) is RETIRED.

All three essays report NULL results. The design is post-2007 cross-sectional: there are no treated
events before the rule took effect, so nothing here supports a causal or natural-experiment claim.
Inference is CV3 (cluster jackknife) plus a wild cluster bootstrap; HC3 is reported for comparison
only and is DISQUALIFIED as a significance test. Start from README.md and, for Essay 3,
outputs/essay3_q2/ESSAY3_STARTING_POINT.md.

WHAT THIS PIPELINE DOES NOT REGENERATE (know this before trusting a clean run):
  1. Git LFS. FIXED 2026-09-29 (Part I3): the filter=lfs attribute was dropped for 87 committed
     pointer files in 5f5c950, so a clean clone wrote 130-byte placeholders with NO error and every
     reader of them degraded silently. All 87 rules are restored in .gitattributes, and Part I1 adds
     an executable guard that scans for placeholder content before any step runs and aborts. A
     placeholder begins "version https://git-lfs.github.com/spec/v1"; the fix is `git lfs pull`.
  2. outputs/tables/essay2_appendix/*.csv (41 files) have NO committed generator. scripts/178 only
     renders them into ESSAY2_APPENDIX.docx (itself gitignored). They are committed artifacts only.
  3. Data/wrds/crsp_quotes_topup.csv is CRSP-licensed and gitignored, so scripts/167 (microstructure
     channel) and scripts/170 (intent-scope restriction and equivalence bounds) cannot be reproduced
     from a clean clone without a WRDS login. 167 is not staged; 170 is staged as a DECLARED SKIP
     (reported SKIPPED, not failed). scripts/268 (Essay 2 v5 spreads) is the second declared skip:
     it also needs the DISH quotes pulled by scripts/267 (Data/wrds_e2v5/, gitignored).
  4. scripts/173 and scripts/179 are one-time licensed WRDS pulls. Their outputs ARE committed
     (Data/wrds/q6_*.csv, Data/wrds/crsp_daily_topup_dish.csv), so do NOT re-run them.
  5. The Essay 3 validation and audit scripts (196, 197, 198, 200, 201) draw blind samples once and
     are not staged here; their outputs are committed under outputs/essay3_q2/.
  6. Retired chains are kept for provenance, not for citation: see outputs/RETIREMENT_LEDGER.md and
     outputs/STALE_RESULTS_MANIFEST.txt. Files marked TOMBSTONE must not be cited.

CURRENT RESULTS
===============
Results are not restated here, so this docstring cannot go stale. They live in:
  Essay 1  outputs/rebuild/constants_v3.json and outputs/rebuild/appendix_v3/
  Essay 2  outputs/essay2_v5/constants_essay2.json, outputs/essay2_v5/appendix/ and inline/
  Essay 3  outputs/essay3_v4/constants_essay3_v4.json and outputs/essay3_appendix/
  Defense  outputs/defense_supplement/constants_defense_supplement.json, outputs/defense_audit/
Superseded values, including the 7/28/2026 audit-era figures this block used to quote, are listed
in outputs/STALE_RESULTS_MANIFEST.txt and outputs/RETIREMENT_LEDGER.md.
"""

import sys
import os
import subprocess
from pathlib import Path
import time
from datetime import datetime
import io

# Force UTF-8 encoding for entire script
os.environ['PYTHONIOENCODING'] = 'utf-8'

# Set stdout to UTF-8 (for Windows terminal support)
if sys.stdout.encoding.lower() != 'utf-8':
    # Recreate stdout with UTF-8 encoding
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

def print_section(title):
    """Print formatted section header"""
    separator = "\n" + "=" * 80
    print(f"{separator}\n  {title}\n{'=' * 80}\n")

def print_to_both(message, log_file):
    """Print to both console and log file"""
    print(message)
    log_file.write(message + "\n")
    log_file.flush()

# Scripts that legitimately need more than the default 10-minute timeout
LONG_RUNNING_SCRIPTS = {
    'scripts/46_executive_changes_item5_02_with_cache.py': 2400,  # SEC 8-K download, 20-30 min first run
    'scripts/187_essay3_q2_fetch_502_text.py': 3600,  # Item 5.02 text; skips documents already on disk
    'scripts/191_essay3_q2_tmobile_proxy_periodic.py': 2400,  # T-Mobile DEF 14A/10-K/10-Q; skips cached files
    'scripts/202_essay3_q2_estimation.py': 3600,  # wild cluster bootstrap, B = 99,999
    'scripts/163_essay2_rerun_form499.py': 3600,  # Essay 2 ground truth: full DV rebuild + nested models
    'scripts/166_essay2_spec_grid.py': 3600,  # 193-specification measurement grid
    'scripts/181_essay2_spec_curve_permutation.py': 3600,  # permutation null across the 193-spec grid
    'scripts/182_essay2_test_ledger.py': 3600,  # re-executes six Essay 2 scripts via runpy
}

def run_script(script_path, description, log_file, script_args=None):
    """
    Run a Python script and capture output to log.
    Returns True if successful.

    script_args (added 2026-10-01): optional command-line arguments, supplied by a step's
    third tuple element. Defaults to none, so every two-element step is invoked exactly as
    before. This exists because scripts/219 needs --assemble-only to build its covariates
    from the committed Compustat pull instead of attempting a WRDS pull; without it the
    script aborts rather than overwrite committed data, which is what made the clean-clone
    run fail.
    """
    script_args = list(script_args or [])
    shown = script_path + (' ' + ' '.join(script_args) if script_args else '')
    header = f"\nRunning: {description}\nScript: {shown}\n" + "-" * 80
    print_to_both(header, log_file)

    start_time = time.time()

    # Set environment
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'

    script_timeout = LONG_RUNNING_SCRIPTS.get(script_path.replace('\\', '/'), 600)

    try:
        result = subprocess.run(
            [sys.executable, script_path] + script_args,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace',
            timeout=script_timeout,
            env=env
        )

        elapsed = time.time() - start_time

        # Write output to log
        if result.stdout:
            log_file.write(result.stdout)
            print(result.stdout)

        if result.stderr:
            log_file.write("\nSTDERR:\n" + result.stderr)
            if result.returncode != 0:
                print(result.stderr)

        # Check result
        if result.returncode == 0:
            status = f"[OK] Completed in {elapsed:.1f} seconds\n"
            print_to_both(status, log_file)
            return True
        else:
            status = f"[ERROR] Script failed (return code {result.returncode}) after {elapsed:.1f} seconds\n"
            print_to_both(status, log_file)
            return False

    except subprocess.TimeoutExpired:
        status = f"[ERROR] Script timeout (>{script_timeout//60} minutes)\n"
        print_to_both(status, log_file)
        return False

    except Exception as e:
        status = f"[ERROR] Exception: {str(e)}\n"
        print_to_both(status, log_file)
        return False

LFS_PLACEHOLDER_MAGIC = "version https://git-lfs"

# Inputs no step can supply for itself. A missing one, or one that is still an LFS
# placeholder, stops the pipeline before step 1 rather than degrading some regression
# 40 minutes in. Each is annotated with what needs it, so the list can be maintained.
REQUIRED_INPUTS = [
    ("Data/processed/rebuild/CANONICAL_V3.csv",
     "the canonical event table; 18 live steps read it, including 156-158 and the v4 chain"),
    ("outputs/rebuild/constants_v3.json",
     "the Essay 1 assertion baseline; 7 live steps read it (156, 158, 163, 199, 202, 210, 247)"),
    ("outputs/essay3_v4/constants_essay3_v4.json",
     "the Essay 3 assertion baseline; scripts/227 asserts every ladder value against it"),
    # RETIRED 2026-10-01 (publish-ready prune): the two pre-rebuild inputs below were
    # required only by steps that the prune retired. FINAL_DISSERTATION_DATASET_FORM499_
    # CORRECTED.csv was read by 122, 86c, 90b, 143 and 144, and executive_changes.csv was
    # merged by 53 - all six are now commented out, so no live step reads either file and
    # the guard no longer enforces them. Both remain committed.
    ("Data/wrds/crsp_daily_returns.csv", "returns for every market-model step"),
    ("Data/wrds/market_indices.csv", "the market index for every market-model step"),
]


# Steps whose declared input is licensed and cannot ship in the repository. When the input
# is absent the step is recorded as SKIPPED - not failed - because a clean clone is EXPECTED
# not to have it. Each entry names the missing file and the document that declares it, and
# both are printed, so a skip can never be mistaken for a silent pass. If the input IS
# present the step runs normally, so a licensed checkout gets the full pipeline.
DECLARED_SKIPS = {
    'scripts/170_essay2_scope_and_bounds.py': (
        'Data/wrds/crsp_quotes_topup.csv',
        'docs/claude/REPRODUCE_ESSAY2.md',
        'intraday quotes for the effective-spread measure; WRDS licence required'),
    # Essay 2 v5 spreads (2026-11-13): needs the same licensed quotes extract as 170 plus the DISH
    # quotes pulled by scripts/267 (Data/wrds_e2v5/, gitignored). Its committed output
    # outputs/essay2_v5/v5_t16_spreads.csv is checked for presence only.
    'scripts/268_e2v5_spreads.py': (
        'Data/wrds_e2v5/crsp_quotes_topup_e2v5.csv',
        'docs/claude/REPRODUCE_ESSAY2.md',
        'daily quotes for CPQS/EDGE/OCAM (Data/wrds/crsp_quotes_topup.csv + scripts/267 DISH pull); WRDS licence required'),
}


# Every committed script under scripts/ that is NOT a live step, with the reason it is not run.
# Added 2026-12-02 so the inventory is closed: verify_script_inventory() (step 0) lists every
# committed scripts/*.py and stops the run if one is neither a live step, nor a commented-out
# (retired) step of this file, nor named here. A new script therefore has to be staged or
# explained before the pipeline will run.
_LEGACY_T24 = ('pre-rebuild document/analysis script kept in scripts/ only because scripts/164 (A4) '
               'scans scripts/*.py and lists it in the cited table t24_a4_deadline_scan.csv; moving it '
               'would change that table (outputs/REPO_CLEANUP_REPORT.md). Reads nothing current.')
NOT_STAGED = {
    # -- licensed or network pulls: outputs are committed and are inputs to live steps ------------
    'scripts/173_q6_wrds_pull.py': 'licensed WRDS pull (interactive login) -> Data/wrds/q6_*.csv, committed; do NOT re-run',
    'scripts/211_wrds_pull_v4.py': 'licensed WRDS pull, v4 CUSIP route (interactive login); outputs committed under Data/wrds_v4/',
    'scripts/213_stage3_verify.py': 'v4 Stage 3 EDGAR verification of the linker worklist (network); verdicts committed and read by 214',
    'scripts/231_fetch_outcome_data_v4.py': 'v4 SEC fetch for outcome data (network, declared User-Agent); fetched filings committed',
    'scripts/267_e2v5_quotes_pull.py': 'licensed WRDS pull of DISH quotes for scripts/268 (Data/wrds_e2v5/, gitignored); 268 is a declared skip without it',
    # -- shared modules: imported by live steps, never run on their own ---------------------------
    'scripts/218_v4_common.py': 'shared constants module imported by the v4 scripts',
    'scripts/236_essay3_v4_loader.py': 'shared loader imported by scripts 220-229 and 232',
    'scripts/254_crsp_daily.py': 'shared de-duplicated CRSP daily loader imported by the market-model steps',
    'scripts/263_e2v5_lib.py': 'shared Essay 2 v5 library imported by scripts 264-272',
    # -- one-time blind draws, validation and audit scoring (draw once; outputs committed) ----------
    'scripts/189_essay3_q2_validation_sheet.py': 'Essay 3 round-1 blind validation sheet; one-time draw, outputs committed under outputs/essay3_q2/',
    'scripts/196_essay3_q2_validation_sheet_r2.py': 'Essay 3 round-2 blind validation sheet; one-time draw (docstring item 5)',
    'scripts/197_essay3_q2_validation_r2_flag_changes.py': 'Essay 3 round-2 scoring and v1->v2 flag changes; scores the one-time draw (docstring item 5)',
    'scripts/200_essay3_q2_recall_audit_sheet.py': 'Essay 3 differential-recall audit sheet; one-time stratified draw (docstring item 5)',
    'scripts/201_essay3_q2_recall_audit_scoring.py': 'Essay 3 recall-audit scoring of the one-time draw (docstring item 5)',
    'scripts/221_essay3_v4_validation_sheet_r2.py': 'v4 copy of 196: one-time blind draw, outputs committed under outputs/essay3_v4/',
    'scripts/222_essay3_v4_validation_r2_flag_changes.py': 'v4 copy of 197: scores the one-time draw',
    'scripts/223_essay3_v4_differential_recall.py': 'v4 differential-recall listing over the one-time validation rounds',
    'scripts/225_essay3_v4_recall_audit_sheet.py': 'v4 copy of 200: one-time stratified draw',
    'scripts/226_essay3_v4_recall_audit_scoring.py': 'v4 copy of 201: scores the one-time draw',
    # -- superseded development steps of the retired Essay 3 Query 2 chain --------------------------
    'scripts/186_essay3_q2_chain_reconciliation.py': 'Query 2 Part A reconciliation (re-ran 158 in a sandbox); one-time diagnostic, superseded by the rebaseline (tag v3-rebaseline-final)',
    'scripts/188_essay3_q2_classifier.py': 'classifier v1, superseded by v2 (scripts/195, staged); kept as the round-1 record',
    'scripts/192_essay3_q2_ceo_exhibits.py': 'one-time EX-99 fetch for CEO-departure filings (network); outputs committed',
    'scripts/193_essay3_q2_pending_rebaseline.py': 'print-only pending-rebaseline ledger; obsolete since the rebaseline was completed',
    # -- tools and one-off reconciliations that are not pipeline steps --------------------------------
    'scripts/260_essay1_chair_tables.py': ('Essay 1 chair-feedback table relabelling (labels and notes only). Re-run 2026-12-02: '
                                           'byte-identical except its "Generated ... from commit <hash>" line, so it is not staged '
                                           'to keep the frozen Essay 1 files unchanged by a run'),
    'scripts/261_essay1_vintage_diff.py': 'one-off vintage diff for the Essay 1 Word draft; re-run 2026-12-02, byte-identical',
    'scripts/262_e2v5_guard.py': 'session guard over a local hash snapshot (working tree only; documented not to pass in a clone)',
    # -- legacy files kept in scripts/ for the t24 scan ----------------------------------------------
    'scripts/99_cvss_complexity_heterogeneity_BROKEN_June22.py': _LEGACY_T24,
    'scripts/99_cvss_complexity_heterogeneity_essay2.py': _LEGACY_T24,
    'scripts/create_regression_formulas_document.py': _LEGACY_T24,
    'scripts/create_regression_tables_word.py': _LEGACY_T24,
    'scripts/h1_comprehensive_power_analysis.py': _LEGACY_T24,
    'scripts/update_existing_proposal.py': _LEGACY_T24,
    'scripts/update_proposal_documents.py': _LEGACY_T24,
}


def _committed_scripts():
    """scripts/*.py under version control (git ls-files), or on disk when git is unavailable."""
    try:
        out = subprocess.run(['git', 'ls-files', 'scripts'], capture_output=True, text=True, check=True).stdout
        files = [f for f in out.split('\n') if f.endswith('.py') and f.count('/') == 1]
        if files:
            return sorted(files)
    except (OSError, subprocess.CalledProcessError):
        pass
    return sorted(p.as_posix() for p in Path('scripts').glob('*.py'))


def verify_script_inventory(log_file):
    """Every committed script is a live step, a retired (commented) step, or in NOT_STAGED."""
    import re
    live, retired = set(), set()
    for line in Path(__file__).read_text(encoding='utf-8', errors='replace').split('\n'):
        m = re.match(r"^\s*\(\s*'(scripts/[^']+\.py)'\s*,", line)
        if m:
            live.add(m.group(1))
        m = re.match(r"^\s*#\s*\(\s*'(scripts/[^']+\.py)'", line)
        if m:
            retired.add(m.group(1))
    committed = _committed_scripts()
    both = sorted(live & set(NOT_STAGED))
    unknown = [f for f in committed if f not in live and f not in retired and f not in NOT_STAGED]
    stale = sorted(f for f in NOT_STAGED if f not in committed)
    msg = (f"Script inventory: {len(committed)} committed scripts/*.py = "
           f"{len(set(committed) & live)} live + {len(set(committed) & (retired - live))} retired (commented) + "
           f"{len(set(committed) & set(NOT_STAGED))} not staged (NOT_STAGED, with reasons)")
    print_to_both(msg, log_file)
    for label, items in (('live AND in NOT_STAGED', both), ('committed but not accounted for', unknown),
                         ('in NOT_STAGED but not committed', stale)):
        for f in items:
            print_to_both(f"  [!] {label}: {f}", log_file)
    return not (both or unknown or stale)


def _declared_skip(script_path):
    """(missing_input, doc, why) if this step must be skipped, else None."""
    ent = DECLARED_SKIPS.get(script_path.replace(chr(92), '/'))
    if ent and not Path(ent[0]).exists():
        return ent
    return None


def _is_lfs_placeholder(path):
    """True if the file on disk is a git-lfs pointer rather than its content.

    A pointer is ~130 bytes of text beginning with the magic line. The size test keeps
    this cheap enough to run over the whole tree.
    """
    try:
        if path.stat().st_size > 1024:
            return False
        with open(path, "rb") as fh:
            return fh.read(len(LFS_PLACEHOLDER_MAGIC)).decode("ascii", "ignore") == LFS_PLACEHOLDER_MAGIC
    except OSError:
        return False


def _live_step_sources():
    """The text of every step declared live in this file, for the reference check."""
    import re
    out = {}
    for line in Path(__file__).read_text(encoding="utf-8", errors="replace").split("\n"):
        if line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s*\(\s*'(scripts/[^']+\.py)'\s*,", line)
        if m and Path(m.group(1)).exists():
            out[m.group(1)] = Path(m.group(1)).read_text(encoding="utf-8", errors="replace")
    return out


def verify_data(log_file):
    """Fail loudly on a missing input, or on one that is still a Git LFS placeholder.

    Added 2026-09-29 (Part I1). Until then this function checked a single pre-rebuild
    file for existence. That was the wrong test twice over: it named a dataset the v3
    rebuild had superseded, and existence says nothing about content. 87 committed files
    lost their filter=lfs attribute in 5f5c950, so a clean clone wrote 130-byte
    placeholders in their place with NO error, and every script that read one carried on
    with a column of nonsense. Part I3 restored the attributes; this guard is what makes
    the failure loud if it ever happens again - a placeholder here stops the run instead
    of producing a plausible number.
    """
    print_section("STEP 0: DATA VERIFICATION AND LFS GUARD")
    log_file.write("\n" + "=" * 80 + "\nSTEP 0: DATA VERIFICATION AND LFS GUARD\n" + "=" * 80 + "\n\n")

    missing, placeholder, ok = [], [], []
    for rel, why in REQUIRED_INPUTS:
        path = Path(rel)
        if not path.exists():
            missing.append((rel, why))
        elif _is_lfs_placeholder(path):
            placeholder.append((rel, why))
        else:
            ok.append((rel, path.stat().st_size / (1024 * 1024)))

    msg = "Required inputs\n"
    for rel, mb in ok:
        msg += "  [OK]      %-62s %8.1f MB\n" % (rel, mb)
    for rel, why in missing:
        msg += "  [MISSING] %-62s %s\n" % (rel, why)
    for rel, why in placeholder:
        msg += "  [LFS]     %-62s %s\n" % (rel, why)
    print_to_both(msg, log_file)

    # Every other placeholder in the tree. Not fatal on its own - some belong to retired
    # chains - but fatal if a live step names the file, which is the silent-degradation case.
    others, sources = [], _live_step_sources()
    for base in ("Data", "outputs"):
        root = Path(base)
        if not root.exists():
            continue
        for path in root.rglob("*"):
            if not path.is_file() or any(r == str(path).replace("\\", "/") for r, _ in REQUIRED_INPUTS):
                continue
            if _is_lfs_placeholder(path):
                others.append(path.as_posix())

    read_by = {}
    for rel in others:
        name = rel.rsplit("/", 1)[-1]
        users = sorted(step for step, text in sources.items() if name in text)
        if users:
            read_by[rel] = users

    if others:
        msg = "\nGit LFS placeholders elsewhere in the tree: %d\n" % len(others)
        for rel in sorted(others)[:20]:
            msg += "  [~] %s%s\n" % (rel, "   <- READ BY A LIVE STEP" if rel in read_by else "")
        if len(others) > 20:
            msg += "  ... and %d more\n" % (len(others) - 20)
        msg += "  These are pointer text, not data. Fix with: git lfs pull\n"
        print_to_both(msg, log_file)

    fatal = missing or placeholder or read_by
    if fatal:
        msg = "\n[FATAL] The pipeline will not start.\n"
        if missing:
            msg += "  %d required input(s) are missing.\n" % len(missing)
        if placeholder:
            msg += "  %d required input(s) are Git LFS placeholders, not data.\n" % len(placeholder)
        if read_by:
            msg += "  %d placeholder file(s) are read by a live step:\n" % len(read_by)
            for rel, users in sorted(read_by.items()):
                msg += "      %s  <- %s\n" % (rel, ", ".join(users))
        msg += ("\n  Run `git lfs pull` and start again. Do NOT run individual scripts to work\n"
                "  around this: a placeholder read as data produces a plausible wrong number\n"
                "  rather than an error.\n")
        print_to_both(msg, log_file)
        return False

    print_to_both("  [OK] %d required inputs present, none a placeholder. Ready to proceed.\n"
                  % len(ok), log_file)
    return True

def verify_outputs(log_file, run_start=None):
    """Verify that this run produced the outputs the three essays are built from.

    REBUILT 2026-10-01 by ruling. The list this replaced was assembled before the
    publish-ready prune and had become unsatisfiable: of its 33 entries, 2 were written
    only by scripts 86c and 90b - retired by the prune and never committed, so permanently
    MISSING - and ~20 more were outputs of other retired steps, present only because they
    are committed and therefore permanently STALE. A run in which all 59 live steps
    succeeded still failed here. Its definition of a clean run no longer matched the
    pipeline, so this is what a clean run means now.

    THREE CATEGORIES.

    1. FRESHNESS REQUIRED (`CRITICAL_FRESH`). Every file in the essay keep-set that a LIVE
       step writes, plus the direct inputs that live steps write for each other. These must
       exist AND have an mtime at or after `run_start`: existing is not enough, because a
       committed copy would otherwise mask a step that silently did nothing. Each one was
       confirmed written during the verification run of 2026-10-01 before being listed
       here, so a failure in this category means a real regression, not a stale list.

    2. PRESENCE ONLY (`CRITICAL_PRESENT`). Files a live step deliberately does NOT rewrite.
       Two are assertion baselines: scripts/202 and scripts/227 each compare their results
       against a committed constants file and write it only if it is absent, which is the
       mechanism that makes the Essay 3 verdicts reproducible rather than re-derived. A
       freshness test on those two would demand the opposite of what they are for. The
       third is an input, not an output: no live step writes it. These are checked for
       existence, which is the only thing that can meaningfully be checked.

    3. DROPPED. Entries written only by steps the prune retired. They are not outputs of
       this pipeline any more, so asserting on them says nothing about whether this run was
       clean. The files themselves stay committed and nothing reads them; each dropped
       entry is named in outputs/RETIREMENT_LEDGER.md.

    `run_start` is epoch seconds recorded when the pipeline began. Passing None restores
    existence-only behaviour for both categories. Until 2026-09-11 this function tested
    existence alone, so a clean-clone run in which six scripts failed - including the
    Stage 8 assertion - still reported SUCCESS on files that had come straight from git.
    """
    print_section("OUTPUT VERIFICATION")
    log_file.write("\n" + "=" * 80 + "\nOUTPUT VERIFICATION\n" + "=" * 80 + "\n\n")

    # ---- 1. FRESHNESS REQUIRED ---------------------------------------------------
    CRITICAL_FRESH = [
        # v3 chain and Essay 1 (scripts 150-158, 247)
        Path('Data/processed/rebuild/CANONICAL_V3.csv'),
        Path('outputs/rebuild/STAGE7_VERIFICATION.md'),
        Path('outputs/rebuild/constants_v3.json'),
        Path('outputs/ESSAY1_SAMPLE_ATTRITION_LEDGER_V3.md'),
    ] + [Path('outputs/rebuild/appendix_v3/table_%d.csv' % i) for i in range(1, 17)] + [
        # Essay 2 canonical chain (scripts 163-182)
        Path('outputs/tables/essay2_v2/t1_final_sample.csv'),
        Path('outputs/tables/essay2_v2/t51_elevation_calibration.csv'),
        Path('outputs/tables/essay2_v2/t52_spec_curve_permutation.csv'),
        Path('outputs/tables/essay2_v2/t53_test_ledger.csv'),
        # Essay 3 Query 2 chain (scripts 187-204) - its outputs are read by the v4 chain
        Path('outputs/essay3_q2/c2_outcomes_events.csv'),
        Path('outputs/essay3_q2/e_analysis_sample.csv'),
        Path('outputs/essay3_q2/e_ledger.csv'),
        Path('outputs/essay3_q2/f1_ladder.csv'),
        Path('outputs/essay3_q2/f1_se_diagnostics.csv'),
        Path('outputs/essay3_q2/tmobile_timeline.csv'),
        # v4 chain - Essay 3 of record (scripts 212-247)
        Path('Data/processed/rebuild_v4/CANONICAL_V4.csv'),
        Path('outputs/rebuild_v4/v4_212_links.csv'),
        Path('outputs/essay3_v4/e_analysis_sample.csv'),
        Path('outputs/essay3_v4/e_ledger.csv'),
        Path('outputs/essay3_v4/f1_ladder.csv'),
        Path('outputs/essay3_v4/tmobile_timeline.csv'),
        Path('outputs/essay3_v4/g6_case_table.csv'),
        Path('outputs/essay3_v4/g6_restatement_dated.csv'),
        Path('outputs/essay3_q3/tmobile_case.csv'),
    ] + [Path('outputs/essay3_q4/table%02d.csv' % i) for i in range(1, 12)] + [
        Path('outputs/essay3_appendix/ESSAY3_APPENDIX_TABLES.md'),
        # Defense supplement (scripts 249-252, added 2026-10-02)
        Path('outputs/defense_supplement/e2_delay_ladder.csv'),
        Path('outputs/defense_supplement/e3_randomization_inference.csv'),
        Path('outputs/defense_supplement/e3_placebo_2018_flag.csv'),  # scripts/258 (added 2026-10-06)
        Path('outputs/defense_supplement/e1_notification_anchored.csv'),
        Path('outputs/defense_supplement/e1_cluster_ladder.csv'),    # scripts/255 (added 2026-10-04)
        Path('outputs/essay3_appendix/ESSAY3_APPENDIX_SUPPLEMENT.md'),  # scripts/256 (added 2026-10-05)
        Path('outputs/essay3_appendix/ESSAY3_APPENDIX.md'),             # scripts/257 (added 2026-10-06)
        Path('outputs/defense_supplement/deck_exhibits.csv'),
        Path('outputs/defense_supplement/deck_exhibits.json'),
        # Essay 2 v5 (scripts 264-272, added 2026-11-13)
        Path('outputs/essay2_v5/v5_event_panel.csv'),
        Path('outputs/essay2_v5/v5_t03_ladder.csv'),
        Path('outputs/essay2_v5/v5_t04_design_resolution.csv'),
        Path('outputs/essay2_v5/v5_t09_announcement.csv'),
        Path('outputs/essay2_v5/v5_t12_size_quartiles.csv'),
        Path('outputs/essay2_v5/v5_t15_spec_curve.csv'),
        Path('outputs/essay2_v5/v5_t17_delay.csv'),
        Path('outputs/essay2_v5/v5_t18_supplement.csv'),
        Path('outputs/essay2_v5/v5_t18d_announcement_leave_one_treated_parent_out.csv'),
        Path('outputs/essay2_v5/v5_t18e_quartile_ladder.csv'),
        Path('outputs/essay2_v5/appendix/ESSAY2_V5_APPENDIX.md'),
        Path('outputs/essay2_v5/constants_essay2.json'),
        Path('outputs/defense_audit/defense_facts.csv'),                # scripts/273
        # Added 2026-12-02: inline tables (scripts/274), Essay 3 methods facts (240), defense audit 275-278
        Path('outputs/essay2_v5/parent_filer_names.csv'),
        Path('outputs/essay2_v5/missed_registrants_by_firm.csv'),
        Path('outputs/essay2_v5/constants_parts/274.json'),
    ] + [Path('outputs/essay2_v5/inline/set_%d.md' % i) for i in range(1, 10)] + [
        Path('outputs/essay2_v5/inline/Essay2_Tables_All.docx'),
        Path('outputs/essay2_v5/inline/appendix_financial.md'),
        Path('outputs/essay2_v5/inline/appendix_financial_cells.csv'),
        Path('outputs/essay3_v4/methods/METHODS_FACTS.md'),
        Path('outputs/defense_audit/graphics/g8_ri_histograms.csv'),
        Path('outputs/defense_audit/final/item1_e1_lotpo.csv'),
        Path('outputs/defense_audit/final/item2_descriptives.csv'),
        Path('outputs/defense_audit/final/item3_sample_period.csv'),
        Path('outputs/essay3_v4/inline/Essay3_Tables_All.docx'),        # scripts/279
        Path('outputs/essay3_check/inline_tables_check.md'),            # scripts/279
    ]

    # ---- 2. PRESENCE ONLY --------------------------------------------------------
    CRITICAL_PRESENT = [
        # Assertion baselines: written only when absent, then asserted against forever.
        (Path('outputs/essay3_q2/constants_essay3_q2.json'),
         'assertion baseline; scripts/202 asserts against it and writes it only if absent'),
        (Path('outputs/essay3_v4/constants_essay3_v4.json'),
         'assertion baseline; scripts/227 asserts against it and writes it only if absent'),
        (Path('outputs/defense_supplement/constants_defense_supplement.json'),
         'assertion baseline; scripts/253 asserts against it and writes it only if absent'),
        # An input, not an output: no live step writes it; scripts/245 reads it.
        (Path('outputs/essay3_q4/tmobile_502_text.md'),
         'committed input to scripts/245; written by no live step (184/185 are retired)'),
        # Written by scripts/268, a declared skip in a clean clone (licensed quotes); read by 269/270.
        (Path('outputs/essay2_v5/v5_t16_spreads.csv'),
         'scripts/268 output; declared skip without the licensed quotes, so presence only'),
    ]
    # NOT in this category: outputs/rebuild/constants_v3.json. scripts/158 rewrites it on
    # every run - confirmed written during the verification run - so it is held to the
    # freshness test above, even though it is also an assertion baseline for Essay 1.

    # ---- 3. DROPPED, for the record ----------------------------------------------
    # Written only by retired steps; see outputs/RETIREMENT_LEDGER.md.
    #   scripts/86c  outputs/h1_h4_form499_corrected_summary.csv
    #                outputs/h1_h4_form499_corrected_regression_results.txt   (never committed)
    #   scripts/90b  outputs/h5_form499_corrected_heterogeneity.csv
    #                outputs/h5_form499_corrected_regression_results.txt      (never committed)
    #   scripts/96   outputs/economic_significance/economic_impact_summary.csv
    #                outputs/economic_significance/economic_significance_report.txt
    #   scripts/98   outputs/tables/TABLE_GOVERNANCE_HETEROGENEITY_RESULTS.csv
    #   pre-rebuild  outputs/tables/TABLE_RANSOMWARE_HETEROGENEITY_RESULTS.csv
    #                outputs/tables/TABLE_MEDIA_COVERAGE_HETEROGENEITY_RESULTS.csv
    #                outputs/tables/TABLE_DIVERSITY_HETEROGENEITY_RESULTS.csv
    #                outputs/tables/TABLE1_COMBINED.txt
    #                outputs/H1_timing_fcc_interaction_results.csv
    #   SIC-era      outputs/tables/essay2/TABLE2_baseline_disclosure.txt
    #                outputs/tables/essay2/TABLE3_fcc_regulation.txt
    #                outputs/tables/essay2/TABLE4_prior_breaches.txt
    #                outputs/tables/essay2/TABLE5_breach_severity.txt
    #                outputs/tables/essay2/TABLE_B8_post_2007_interaction.txt
    #                outputs/tables/essay2/TABLE_B9_clustered_vs_hc3_comparison.txt
    #                outputs/tables/essay2/H1_TOST_Equivalence_Test.txt
    #                outputs/tables/essay2/DIAGNOSTICS_VIF_summary.txt
    #                outputs/tables/essay3/TABLE2_volatility_changes.txt
    #                outputs/tables/essay3/TABLE3_information_asymmetry.txt
    # 22 entries dropped, 11 retained; 33 -> 54 entries (51 freshness + 3 presence-only).
    # 2026-10-02 defense supplement: +5 freshness, +1 presence-only -> 60 entries (56 + 4).
    # 2026-10-04 Essay 1 cluster ladder (scripts/255): +1 freshness -> 61 entries (57 + 4).
    # 2026-10-05 Essay 3 appendix supplement (scripts/256): +1 freshness -> 62 entries (58 + 4).

    critical_files = CRITICAL_FRESH + [f for f, _ in CRITICAL_PRESENT]

    present_files = []
    missing_files = []
    stale_files = []

    present_only = {f for f, _ in CRITICAL_PRESENT}
    presence_ok = []
    for filepath in critical_files:
        if not filepath.exists():
            missing_files.append(str(filepath))
        elif filepath in present_only:
            presence_ok.append(str(filepath))      # freshness deliberately not tested
        elif run_start is not None and filepath.stat().st_mtime < run_start:
            stale_files.append(str(filepath))
        else:
            present_files.append(str(filepath))

    # Report results
    msg = f"\nCritical Output Files:\n"
    msg += f"  Written by this run: {len(present_files)}/{len(critical_files)}\n"
    msg += f"  Stale (pre-existing, NOT written by this run): {len(stale_files)}/{len(critical_files)}\n"
    msg += f"  Presence-only (baselines/inputs, freshness not tested): {len(presence_ok)}/{len(critical_files)}\n"
    msg += f"  Missing: {len(missing_files)}/{len(critical_files)}\n"

    if present_files:
        msg += f"\n[OK] Files found:\n"
        for f in sorted(present_files):
            msg += f"  [+] {f}\n"

    if missing_files:
        msg += f"\n[!] Files missing:\n"
        for f in sorted(missing_files):
            msg += f"  [-] {f}\n"
        msg += f"\nNote: Some expected files may not be present if certain scripts were skipped.\n"

    if stale_files:
        msg += f"\n[!] Files NOT written by this run (they exist only because they are committed):\n"
        for f in sorted(stale_files):
            msg += f"  [~] {f}\n"
        msg += ("\nA stale file means the script that produces it failed or did not run. Do NOT read these\n"
                "as results of this run - check the [FAILED] list above.\n")

    print_to_both(msg, log_file)

    return len(missing_files) == 0 and len(stale_files) == 0

def run_all():
    """Execute complete dissertation analytics pipeline"""
    
    # Create log file with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_dir = Path('outputs/logs')
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / f'analysis_log_{timestamp}.txt'
    
    with open(log_path, 'w', encoding='utf-8') as log_file:
        
        # Header
        header = f"""
{'=' * 80}
  DISSERTATION ANALYTICS PIPELINE
  Data Breach Disclosure Timing and Market Reactions
  Timothy D. Spivey - University of South Alabama
  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'=' * 80}

Log file: {log_path}
"""
        print_to_both(header, log_file)
        
        start_time = time.time()
        
        # Define pipeline
        pipeline = [
            {
                'category': 'DATA PREPARATION - OUTCOME EXTRACTION',
                'scripts': [
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET and
                    # feeds nothing cited. Its committed output Data/enrichment/executive_changes.csv
                    # (779 rows, executive_change_180d sum 521) stays on disk, so scripts/53 still runs
                    # without it - the check the ledger left open is now closed.
                    # ('scripts/46_executive_changes_item5_02_with_cache.py', 'Essay 3 Outcome: Executive Turnover from 8-K Item 5.02 (cached; 20-30 min on first run, 2-5 min after) [MUST RUN BEFORE SCRIPT 53]'),
                ]
            },
            {
                'category': 'DATA PREPARATION - ENRICHMENTS',
                'scripts': [
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild enrichment merge
                    # ('scripts/53_merge_CONFIRMED_enrichments.py', 'Merge All Enrichments (Prior breaches, breach severity, media coverage, Item 5.02 executive turnover, enforcement) → FINAL_DISSERTATION_DATASET_DEDUPLICATED_ENRICHED.csv'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/99_add_cpni_hhi_variables.py', 'Add CPNI & HHI Variables (Essay 1 Alternative Explanations)'),
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild governance merge + heterogeneity table
                    # ('scripts/98_sox404_heterogeneity.py', 'Governance Enrichment: SOX 404 proxy → FINAL_DISSERTATION_DATASET_WITH_GOVERNANCE.csv (required by 121c)'),
                ]
            },
            {
                'category': 'REBUILD DIRECTIVE V2 — CANONICAL V3 CHAIN (8/4/2026; supersedes the pre-audit base)',
                'scripts': [
                    ('scripts/150_rebuild_s2_entity_resolution.py', 'Stages 1-2: universe assertion + fresh exact-and-abstain entity resolution (placeholder reasoning-pass excluded; CORP/INCORPORATED normalizer fix) → Gate 1 ledger'),
                    ('scripts/151_rebuild_gate1_apply.py', 'Gate 1 signed verdicts (52 rules; ticker-file authoritative; Sprint-era=101830 SEC-verified) → stage2_signed'),
                    ('scripts/152_rebuild_s3_dedup.py', 'Stage 3: CIK+date always-collapse (758→524) + adjacency chains → Gate 2 sheet'),
                    ('scripts/153_rebuild_gate2_apply.py', 'Gate 2 signed verdicts (31 chains collapsed; Fox→News Corp; TALX→EFX) → 489 events'),
                    ('scripts/154_rebuild_s4_treatment.py', 'Stage 4: Form 499 from committed snapshot (clause-b adjudicated never mechanized; family rules for "-CONSOLIDATED" suffix; equity-parent maps) → 116 treated'),
                    ('scripts/159_wrds_coverage_topup.py', 'WRDS coverage top-up (pre-specified amendment; IDEMPOTENT — skips when the three *_topup.csv artifacts exist; needs WRDS pgpass only on re-pull) → Sprint/CenturyLink daily returns + fundamentals'),
                    ('scripts/155_rebuild_s5_outcomes.py', 'Stage 5: all market outcomes, recovered script-20 conventions; PERMNO date-aware with share-class volume rule'),
                    ('scripts/156_rebuild_s6_assembly.py', 'Stage 6: keyed covariates (NO positional joins); Item 5.02 from live EDGAR (cached) → CANONICAL_V3.csv'),
                    ('scripts/157_rebuild_s7_verification.py', 'Stage 7: disclosure-date armor, OCR health check (bounded), CRSP-attrition balance'),
                    ('scripts/158_rebuild_s8_regenerate.py', 'Stage 8: all three essays + ROA amendment + appendix v3 + CONSTANTS BLOCK V3 (assertion baseline)'),
                    ('scripts/160_appendix_v3_to_word.py', 'Essay 1 appendix v3 -> Word: renders the 16 tables 158 writes (must follow 158)'),
                    ('scripts/247_essay1_ledger_attrition_v3.py', 'Essay 1 attrition ledger, computed live from the v3 chain (10 assertions against constants_v3.json; the rebaseline is done - tag v3-rebaseline-final - so all 10 pass and a nonzero exit is a real regression)'),
                ]
            },
            {
                'category': 'ESSAY 3 — QUERY 2 CHAIN (RETIRED 2026-09-29; superseded by the v4 chain below. Kept staged because its outputs are the v3 side of the 239 side-by-side; its constants file is NOT authoritative)',
                'scripts': [
                    ('scripts/187_essay3_q2_fetch_502_text.py', 'Essay 3 B: Item 5.02 filing text for the scope events (cached; asserts the fixed validation/dev draws reproduce)'),
                    ('scripts/195_essay3_q2_classifier_v2.py', 'Essay 3 C: FINAL classifier v2 (6f7be7a) -> c2_* codes, one-departure-per-person events, outcomes'),
                    # Added 2026-10-02 (defense supplement G4): the two classifier-validation scorers that
                    # reproduce byte-identically offline from committed inputs. 194 scores frozen classifier
                    # v1 against the round-1 reference codes; 198 tabulates misses and recall by treatment
                    # across both rounds (imports 195's functions, so it follows 195). 197 and 201 also
                    # reproduce every CSV and log, but rewrite ADJUDICATION.xlsx, whose bytes openpyxl
                    # cannot reproduce (docProps timestamp) - documented in REPRODUCE_ESSAY3_V4.md instead.
                    ('scripts/194_essay3_q2_validation_agreement.py', 'Essay 3 D3 round 1: frozen classifier v1 vs reference codes R1 -> d3_agreement / d3_disagreements (committed blind sheet; offline)'),
                    ('scripts/198_essay3_q2_differential_recall.py', 'Essay 3 D3: classifier misses and recall by treatment status across both validation rounds (offline)'),
                    ('scripts/199_essay3_q2_sample_e.py', 'Essay 3 E: outcome-data requirement, CIK fixes, prior-return control, ledger (asserts its outcome helper reproduces v2 for every T-Mobile event)'),
                    ('scripts/202_essay3_q2_estimation.py', 'Essay 3 F/I: H6 inference ladder, placebo, sensitivities, tests (asserts against outputs/essay3_q2/constants_essay3_q2.json)'),
                    ('scripts/190_essay3_q2_tmobile_sprint_case.py', 'Essay 3 G1/G2/G5: T-Mobile and Sprint data collection (cached)'),
                    ('scripts/191_essay3_q2_tmobile_proxy_periodic.py', 'Essay 3 G3/G4: T-Mobile DEF 14A / 10-K / 10-Q passages (cached)'),
                    ('scripts/203_essay3_q2_tmobile_case_timeline.py', 'Essay 3 G6: T-Mobile case table on the notification anchor + dated timeline'),
                    ('scripts/204_essay3_q2_se_diagnostics.py', 'Essay 3 F1 diagnostics: SE at each inference rung, CV3 jackknife variance shares, leave-one-cluster-out ranges, base rates (asserts against f1_ladder.csv)'),
                    # NOT STAGED - one-off blind validation draws; outputs committed under outputs/essay3_q2/:
                    #   196 (round-2 sheet), 197 (round-2 scoring), 198 (differential recall),
                    #   200 (recall-audit sheet), 201 (recall-audit scoring).
                    # scripts/195 is FROZEN (commit 6f7be7a). Do not edit it: any revision invalidates the
                    # blind validation and requires a fresh round.
                ]
            },
            {
                'category': 'ESSAY 3 — v4 CHAIN (AUTHORITATIVE, 2026-09-29 ruling; point-in-time CRSP relink; '
                            'constants in outputs/essay3_v4/constants_essay3_v4.json)',
                'scripts': [
                    # Order is REPRODUCE_ESSAY3_V4.md's, which diverges from numeric order in two
                    # places: 232 must precede 224 (224's ledger reads the censoring result) and
                    # 233 must precede 224 (224 aborts unless every reconciliation row says agree).
                    # 212 runs TWICE, by design - see commit 218d3d9, which introduced the
                    # --canonical and --out-prefix arguments for exactly this.
                    #
                    # PASS 1 reads CANONICAL_V3 and writes the UNPREFIXED 212_*.csv, including
                    # stage3_candidates.csv - the worklist scripts/213 verifies and the evidence
                    # the re-parenting in 214 is built on. It must therefore run BEFORE 214.
                    ('scripts/212_pit_linker_v4.py', 'v4 Stage 2 PASS 1 of 2: point-in-time CIK->gvkey->CUSIP->permno linker on CANONICAL_V3; writes the unprefixed 212_* files and the Stage 3 worklist 213 verifies'),
                    ('scripts/214_corrections_v4.py', 'v4 correction ledger -> CANONICAL_V4 (Sprint anchor, Carnival, CIK re-parenting, Gate-2 notification anchor, health indicator)'),
                    # PASS 2 reads CANONICAL_V4, whose final_cik is the RE-PARENTED registrant,
                    # and writes the v4_-prefixed files. 13 live steps read v4_212_links.csv -
                    # among them 227, which writes constants_essay3_v4.json - so without this
                    # pass the v4 linkage is never derived and that file is only ever a committed
                    # artefact. 214's own rule says why the order is this way: a subsidiary's CIK
                    # has no Compustat gvkey, so re-parenting points the event at the registrant
                    # 'so the second linker pass can find it'. The v4_ prefix keeps pass 2 from
                    # overwriting stage3_candidates.csv, which is 213's evidence base.
                    ('scripts/212_pit_linker_v4.py', 'v4 Stage 2 PASS 2 of 2: re-link on CANONICAL_V4 (re-parented CIKs) -> v4_212_* files, the linkage 13 live steps read', ['--canonical', 'Data/processed/rebuild_v4/CANONICAL_V4.csv', '--out-prefix', 'v4_']),
                    ('scripts/215_ledger_v4.py', 'v4 linkage ledger and symmetry report'),
                    # --assemble-only is REQUIRED (REPRODUCE_ESSAY3_V4.md:30). Without it
                    # 219 attempts the WRDS pull and aborts at 219:181 rather than
                    # overwrite Data/wrds_v4/comp_funda.csv, which is committed.
                    ('scripts/219_wrds_funda_v4.py', 'v4 covariates from the committed Compustat pull (gvkey-joined; 550-day staleness rule verbatim from 156)', ['--assemble-only']),
                    ('scripts/234_outcome_cik_v4.py', 'v4 outcome filer resolved by rule (the CIK whose Form 8-K filings are read)'),
                    ('scripts/233_resolve_reconciliation.py', 'PREREQUISITE of 224: reconciles outcome_cik against the v3 patch list; every row must say agree'),
                    ('scripts/230_outcome_gap_v4.py', 'v4 outcome-CIK gap and the fetch window per event'),
                    ('scripts/235_fetch_completeness_v4.py', 'v4 fetch completeness; also writes the b_* scope files 220 and 224 read'),
                    ('scripts/237_validation_draw_v4.py', 'v4 out-of-sample validation draw (pool = documents v4 added, against the v3-frozen tree; seed 20260919)'),
                    ('scripts/220_essay3_v4_classifier_v2.py', 'v4 classifier: byte-identical METHOD to scripts/195; only the data sources move. Slow (~1,500 filings)'),
                    ('scripts/238_score_new_documents_v4.py', 'v4 new-document accuracy against the blind reference codes'),
                    ('scripts/232_censoring_report_v4.py', 'MUST PRECEDE 224: censoring report on the outcome filer last filing'),
                    ('scripts/224_essay3_v4_sample_e.py', 'v4 sample E: censoring rule, 8-K activity, 150-return rule, ledger (asserts its ledger closes)'),
                    ('scripts/227_essay3_v4_estimation.py', 'v4 F/I: H6 ladder, placebo, 27 sensitivities, BH (ASSERTS against outputs/essay3_v4/constants_essay3_v4.json). Slow (B = 99,999)'),
                    ('scripts/229_essay3_v4_se_diagnostics.py', 'v4 SE diagnostics (ASSERTS its recomputed HC3/CV1/CV3 equal f1_ladder.csv at all three windows)'),
                    ('scripts/228_essay3_v4_tmobile_case_timeline.py', 'v4 T-Mobile case timeline'),
                    ('scripts/239_v3_vs_v4_sidebyside.py', 'v3-overlap sensitivity and the v3-vs-v4 constants side-by-side'),
                    ('scripts/242_essay3_q3_results_pull.py', 'Results-section pull (ASSERTS t and p reproduce f1_ladder.csv within its stored precision)'),
                    ('scripts/243_essay3_q4_readouts.py', 'Control coefficients and logit diagnostics (ASSERTS both reproduce f1_ladder.csv and f1_logit_ame.csv)'),
                    ('scripts/244_essay3_q4_tables.py', 'The eleven table CSVs (24 assertions: ledger closure, subgroup sums, 27 sensitivity rows, 26 T-Mobile events)'),
                    ('scripts/246_essay3_descriptive_counts.py', 'Descriptive counts the appendix cites (ASSERTS all 14 against the Results figures)'),
                    ('scripts/245_essay3_appendix.py', 'Renders the appendix, .md and .docx (36 assertions incl. label, title, note-text and case integrity)'),
                    ('scripts/240_methods_toolkit_v4.py', 'v4 methods facts: every Essay 3 Methods number with its source file and field -> outputs/essay3_v4/methods/METHODS_FACTS.md', ['facts']),
                    ('scripts/240_methods_toolkit_v4.py', 'v4 methods checks: the ledger closes step to step, treated + control = N, subgroup tables sum (nonzero exit on any FAIL)', ['check']),
                    ('scripts/217_v4_offline_tests.py', 'v4 offline test suite; must be all-pass'),
                    ('scripts/210_verify_v3_frozen.py', 'v3 freeze gate; must be PASS. Run it AFTER staging, or it cannot see newly added files'),
                    # NOT STAGED, and deliberately so:
                    #   211, 216 (WRDS pulls: subscription), 213, 231 (SEC fetches: network + declared
                    #   User-Agent). Their outputs are committed and are treated as inputs.
                    #   221, 222, 223, 225, 226 (one-off blind validation and audit draws; outputs
                    #   committed under outputs/essay3_v4/).
                    #   236 (loader) and 218 (common) are imported, not run.
                    #   241 was a targeted re-estimation under freeze exception 1; 227 supersedes it.
                    # scripts/220 is FROZEN and byte-identical in METHOD to scripts/195.
                ]
            },
            {
                'category': 'ESSAY 2 — v3 CHAIN (scripts 163-182): the frozen 333-event sample (t1) and the t26/t28 gate targets the v5 chain reads; its estimates are the earlier specification, SUPERSEDED by Essay 2 v5 below',
                'scripts': [
                    ('scripts/163_essay2_rerun_form499.py', 'Essay 2 ground truth on CANONICAL_V3: DV (e2_vol_change), sample ledger, nested models, diagnostics -> outputs/tables/essay2_v2/'),
                    ('scripts/164_essay2_rule_delay_classification.py', 'Rule text (47 CFR 64.2011), disclosure-delay tests, classification audits, census'),
                    ('scripts/165_essay2_inference_ladder.py', 'Inference ladder on parent CIK: CV1/CV3, wild cluster bootstrap, G/G1/G* diagnostics'),
                    ('scripts/166_essay2_spec_grid.py', 'Measurement grid (193 specifications) + gradient decomposition'),
                    ('scripts/169_essay2_spec_repairs.py', 'Abnormal-volatility DV, leakage tests, calendar clustering, balance'),
                    ('scripts/170_essay2_scope_and_bounds.py', 'Intent-scope restriction (64.2011(e)) and equivalence bounds — REQUIRES the licensed Data/wrds/crsp_quotes_topup.csv (same file as 167); FAILS in a clean clone without a WRDS login'),
                    ('scripts/171_essay2_figures.py', 'Specification-curve and power-curve figures'),
                    ('scripts/175_essay2_announcement_contrast.py', 'Announcement-window contrast — the rescoped primary Essay 2 result'),
                    ('scripts/176_q7_composition_check.py', 'Composition check on the announcement-window differential'),
                    ('scripts/177_q7_damping_anatomy.py', 'Descriptive anatomy of the control-side damping'),
                    ('scripts/180_essay2_elevation_calibration.py', 'Elevation calibration: c4(n) bias correction, placebo dates, earnings benchmark'),
                    ('scripts/181_essay2_spec_curve_permutation.py', 'Permutation null for the specification curve (treatment permuted at parent-entity level)'),
                    ('scripts/174_q6_closeout.py', 'Query 6 closeout: T-Mobile focal case, carrier denominator, Sprint seam, earnings control (parts needing the uncommitted quotes top-up skip loudly)'),
                    ('scripts/182_essay2_test_ledger.py', 'Program-wide test ledger -> outputs/tables/essay2_v2/t53_test_ledger.csv (re-executes 164/169/170/174/175/176 via runpy to collect their N_TESTS ledgers)'),
                    # scripts/172_essay2_run_all.py is a standalone Essay 2 runner covering 163-171 only; it
                    # predates 174-182. It is not staged here to avoid running those scripts twice.
                    # NOT STAGED - licensed WRDS pulls whose outputs are already committed; do NOT re-run:
                    #   scripts/173_q6_wrds_pull.py    -> Data/wrds/q6_{gics,gics_hist,rdq,stocknames}.csv
                    #   scripts/179_dish_crsp_topup.py -> Data/wrds/crsp_daily_topup_dish.csv
                    # BLOCKED - scripts/167_essay2_microstructure.py needs Data/wrds/crsp_quotes_topup.csv
                    #   (CRSP-licensed, gitignored). The microstructure channel cannot be reproduced from a
                    #   clean clone without a WRDS login.
                    # NOT REGENERABLE - outputs/tables/essay2_appendix/*.csv has no committed generator;
                    #   scripts/178 only renders those CSVs into ESSAY2_APPENDIX.docx.
                ]
            },
            {
                'category': 'DEFENSE SUPPLEMENT (2026-10-02) - supplementary estimates on the frozen samples',
                'scripts': [
                    # Every step asserts its sample against the committed ledgers before estimating and
                    # writes only to outputs/defense_supplement/. None replaces a primary estimate. They
                    # run last because 252 reads all three essays' outputs; 249 follows 164/165 (t16,
                    # t26, t28), 250 follows 227, 251 follows 155/158.
                    ('scripts/249_defsup_e2_delay_ladder.py', 'Essay 2: full inference ladder (HC3/CV1/CV3/WCR/WCU/Webb, MDE80) for Form 499 on disclosure delay; 165 ladder code lifted by ast, gated on reproducing t26/t28 and t16 exactly'),
                    ('scripts/250_defsup_e3_randomization_inference.py', 'Essay 3: parent-CIK randomization inference (13 of 119, 9,999 draws, seed 250) for the 30/90/180-day LPM and the placebo; all-parents and size-matched variants'),
                    ('scripts/258_defsup_e3_placebo_2018_flag.py', 'Essay 3: placebo sensitivity to one miscoded T-Mobile filing (8-K of 2018-04-30), outside the analysis plan and not in the test ledger; re-runs the committed placebo specification, which must reproduce f4_placebo.csv, and the same with one placebo flag set to 0 (B = 99,999, seed 258), plus the window table for that filing'),
                    ('scripts/251_defsup_e1_notification_anchored.py', 'Essay 1: notification-anchored CARs (0,+1)/(0,+5)/(0,+30) and the baseline H1-H4 spec on each (HC3, TOST +/-2.10, MDE80, CV1 parent CIK)'),
                    ('scripts/255_defsup_e1_cluster_ladder.py', 'Essay 1: cluster rungs for H1-H4 on the unchanged baseline spec (CV1, CV3 jackknife, restricted wild cluster bootstrap B=99,999, CV3 CIs/MDE80/TOST); 165 ladder code lifted by ast; gated on reproducing appendix tables 4 and 8 exactly'),
                    ('scripts/252_defsup_deck_exhibits.py', 'Deck exhibits: 90% CIs, dollar translation, Essay 2 volatility scaling, Essay 3 MDEs as departures, T-Mobile 2021-08-17 worked example, CAAR -10..+30 (arithmetic on committed outputs; hard asserts)'),
                    ('scripts/256_essay3_appendix_supplement.py', 'Essay 3 appendix supplement, an internal source under its old table numbers 12-15 (randomization inference, CEO counts, director-only counts, T-Mobile filings quoted verbatim) plus the classifier-provenance note to Table 5; reads committed outputs only and does not touch what 245 writes (follows 250, whose output it reads). The appendix of record is written by 257'),
                    ('scripts/257_essay3_appendix_combined.py', 'Essay 3 appendix of record: one combined document (ESSAY3_APPENDIX.md and .docx) assembled from the 245 and 256 outputs, Tables 1-13 in citation order, with TABLE_NUMBER_CROSSWALK.csv mapping old numbers to new; labels, notes and display format only, every cell checked against its source (follows 245 and 256)'),
                    ('scripts/279_essay3_inline_tables.py', 'Essay 3 inline Results tables (12 tables, Word) from committed outputs only; every cell re-read from its source file:line:col and checked; the build stops on any unsourced cell or unregistered note number (follows 257)'),
                    ('scripts/253_defsup_constants.py', 'Defense-supplement constants block + assertion baseline (constants_defense_supplement.json; asserts against it, writes it only if absent)'),
                ]
            },
            {
                'category': 'ESSAY 2 v5 — COMMITTEE RERUN (2026-11-07; CURRENT Essay 2 of record; scripts 263-274 on the frozen 333-event sample) + DEFENSE AUDIT (273, 275-278)',
                'scripts': [
                    # scripts/263 is the shared library (imported, not run). scripts/262 is a session
                    # guard over a local hash snapshot and is not a pipeline step. NOT STAGED - licensed
                    # WRDS pull whose output is gitignored: scripts/267_e2v5_quotes_pull.py.
                    # Every committed script that is not a live step is accounted for in NOT_STAGED
                    # (top of this file); verify_script_inventory() stops the run if one is not.
                    ('scripts/264_e2v5_primary.py', 'Essay 2 v5 primary: market-adjusted volatility change [-60,-11]/[+1,+20], 80% coverage, nested M1-M4, eight-rung ladder (165 lifted by ast, gated on t26/t28), design resolution, dynamic path, benchmarks, contamination, alternatives, v4 dates'),
                    ('scripts/265_e2v5_results.py', 'Essay 2 v5 results: announcement test and BH family, placebo dates, earnings benchmark, size quartiles, fixed effects, influence'),
                    ('scripts/266_e2v5_spec_curve.py', 'Essay 2 v5 specification curve (144 specs) + parent-level permutation test (1,000 draws)'),
                    ('scripts/268_e2v5_spreads.py', 'Essay 2 v5 spreads (CPQS, EDGE, OCAM; BH family of 3) — REQUIRES licensed quotes (declared skip in a clean clone)'),
                    ('scripts/271_e2v5_delay.py', 'Essay 2 v5 delay tests with the v5 pre-window control (old control as gated bridge; follows 249)'),
                    ('scripts/272_e2v5_supplement.py', 'Essay 2 v5 supplementary constants: anchor check, HC3 MDE, CAR-bound TOST, SIC clustering, descriptives, announcement sensitivities and leave-one-treated-parent-out, quartile ladder'),
                    ('scripts/269_e2v5_appendix.py', 'Essay 2 v5 appendix generator (Tables 1-33 in citation order; classification tables recomputed and gated against the tombstoned CSVs; pre-2023-12-18 M4 robustness constants)'),
                    # scripts/274 renders the essay's 19 inline tables. Its three emitters write committed
                    # inputs the renderer reads (filer names, missed registrants) and constants_parts/274.json,
                    # which 270 merges, so they precede 270; the sets read constants_essay2.json and follow it.
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables: treated-parent filer names (Compustat conml, gated against the SEC ticker file) -> parent_filer_names.csv', ['--parent-names']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables: registrants the industry codes miss -> missed_registrants_by_firm.csv', ['--missed-registrants']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables: prose counts with no other committed source -> constants_parts/274.json (merged by 270)', ['--constants']),
                    ('scripts/270_e2v5_constants.py', 'Essay 2 v5 constants of record -> outputs/essay2_v5/constants_essay2.json'),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 1 (Tables 1-2), .md + .docx; every note number checked against its source', ['--set', '1', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 2 (Tables 3-5)', ['--set', '2', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 3 (Tables 6-8)', ['--set', '3', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 4 (Tables 9-11)', ['--set', '4', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 5 (Table 12)', ['--set', '5', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 6 (Table 13)', ['--set', '6', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 7 (Tables 14-15)', ['--set', '7', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 8 (Table 16)', ['--set', '8', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 inline tables, set 9 (Tables 17-19) + Essay2_Tables_All.docx', ['--set', '9', '--docx']),
                    ('scripts/274_e2v5_inline_tables.py', 'Essay 2 v5 descriptive Table A1: financial-data flag x registration (no inference)', ['--appendix-financial']),
                    ('scripts/273_defaud_facts.py', 'Defense audit descriptive facts (counts and arithmetic on the frozen samples; asserts every sample first)'),
                    ('scripts/275_defaud_graphics_ri.py', 'Defense audit G8: Essay 3 randomization-inference draw histograms (re-runs scripts/250 draw loop, seed 250; asserts the committed headline values; follows 250)'),
                    ('scripts/276_defaud_e1_lotpo.py', 'Defense audit item 1: Essay 1 leave-one-treated-parent-out on the baseline specification (supplementary only)'),
                    ('scripts/277_defaud_descriptives.py', 'Defense audit item 2: firm size and total assets by treatment group, all three essay samples (asserts each sample)'),
                    ('scripts/278_defaud_sample_period.py', 'Defense audit item 3: sample period by essay and treatment group (asserts each sample)'),
                ]
            },
            {
                'category': 'DATA PREPARATION - FORM 499 CLASSIFICATION',
                'scripts': [
                    # --assemble-only is REQUIRED from a clean clone: the live FCC endpoint
                    # returns HTTP 403, so the step parses the committed registry snapshot
                    # Data/edgar/form499_registry.xml instead (docs/claude/REPRODUCE_ESSAY2.md).
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Form 499 entity matching
                    # ('scripts/121a_form499_entity_matching.py', 'Form 499 Entity Matching: Exact-string match (normalized) PRC firms to FCC registry (107/779 matched)', ['--assemble-only']),
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Form 499 coverage validation
                    # ('scripts/121b_form499_coverage_validation.py', 'Form 499 Coverage Validation: Validate matches against start/end dates (88 date-valid)'),
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Form 499 classification merge
                    # ('scripts/121c_merge_form499_classification.py', 'Merge Form 499 Classification: Add fcc_form499 binary to dataset (79 treated in regression sample)'),
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Form 499 manual corrections
                    # ('scripts/122_manual_form499_corrections.py', 'Manual Form 499 Corrections: Apply two-clause rule to SIC-flagged firms (add +36 treated via parent-brand rule) → FINAL_DISSERTATION_DATASET_FORM499_CORRECTED.csv'),
                ]
            },
            {
                'category': 'FORM 499 CORRECTED ANALYSES [LEGACY — superseded 8/4/2026 by the CANONICAL V3 chain above; retained to regenerate the old base for the old-vs-new data-quality comparison exhibit]',
                'scripts': [
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Essay 1 H1-H4 regressions
                    # ('scripts/86c_essay1_h1_h4_form499_corrected.py', 'H1-H4 Re-estimation with Form 499 Corrected Classification (n=115 treated, authoritative regulatory status)'),
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Essay 2 H5 heterogeneity
                    # ('scripts/90b_essay2_h5_form499_corrected.py', 'H5 Volatility Re-estimation with Form 499 Corrected (First real result, post-deduplication)'),
                    # RETIRED 2026-09-11 (Essay 3 Query 2 Part H): 7/28-chain H6 on the any-5.02 outcome; superseded by the Query 2 chain
                    # ('scripts/91m_essay3_h6_form499_corrected.py', 'H6 Executive Turnover Re-estimation with Form 499 Corrected (First real result, MDE/TOST)'),
                    # RETIRED 2026-08-30 (Query 5 Part F): 7/28-vintage chain superseded by appendix_v3 (scripts/158/160).
                    # The script itself was DELETED in 0e75740; the entry below is provenance only. The current
                    # Essay 1 appendix is outputs/rebuild/appendix_v3/ (scripts/158, Word build scripts/160).
                    # RETIRED 2026-08-30 (Query 5 Part F): 7/28-vintage chain; v3 ledger lives in CANONICAL_V3_LINEAGE.md + ESSAY2 ledgers.
                    # The script itself was DELETED in 0e75740; the entry below is provenance only. Do not revive it:
                    # outputs/SAMPLE_ATTRITION_LEDGER.md is now a TOMBSTONE and regenerating it would overwrite that.
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Essay 1 results supplements
                    # ('scripts/143_essay1_results_supplements.py', 'Essay 1 Results Supplements (timing x FCC interaction, 5-day CAR, TOST min bounds, overlap share, 60/90d horizons under uniform convention; CONTAINS car_30d provenance finding - stored column inherits pre-audit computation) → outputs/ESSAY1_RESULTS_SUPPLEMENTS.md'),
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild residual duplicate audit
                    # ('scripts/144_residual_duplicate_audit.py', 'Residual-Duplicate Audit (name-variant twins defeating exact-key dedup: 26 groups/30 excess rows → 754-event candidate set; ±3-day adjacency candidates reported not collapsed; NOTHING canonical overwritten) → outputs/RESIDUAL_DUPLICATE_AUDIT.md + FINAL_DATASET_DEDUP_V2_CANDIDATE.csv'),
                ]
            },
            {
                'category': 'MAIN ANALYSIS (REFERENCE)',
                'scripts': [
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/70_summary_statistics.py', 'Summary Statistics (Table 1)'),
                    # RETIRED 2026-10-01 (publish-ready prune): pre-rebuild Essay 1 CAR regressions
                    # ('scripts/80_essay1_car_regressions.py', 'Essay 1 Main Regressions (H1-H4: CAR on disclosure/FCC/reputation/severity) - HC3 robust SEs as primary [REFERENCE - SIC-BASED]'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/h1_timing_fcc_interaction.py', 'H1 Theoretical Test: Timing × FCC Interaction (formal test of differential effects by regulatory status, canonical specification)'),
                    # ARCHIVED: Pre-2007 causal ID replaced by SCM. Runs as robustness check only.
                    # ('scripts/81_post_2007_interaction_test.py', 'FCC Causal Identification (TABLE B8: Post-2007 Interaction Test - Market Returns)'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/82_clustered_vs_hc3_comparison.py', 'Standard Errors Robustness (TABLE B9: Clustered vs HC3 Comparison)'),
                    # RETIRED 2026-08-30 (Query 5 Part G): Rule-37.3/DiD-era content; no causal-identification claim survives zero treated pre-rule observations
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/90_essay2_volatility_regressions.py', 'Essay 2 Volatility Analysis (FCC effect on post-breach volatility, Tables 2-3) [COMPLETE]'),
                    # ARCHIVED: Pre-2007 causal ID replaced by SCM. Runs as robustness check only.
                    # ('scripts/84_essay2_post_2007_interaction_test_volatility.py', 'Essay 2 Volatility Causal ID (TABLE B8: Post-2007 Test)'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/86_essay3_fcc_causal_identification.py', 'Essay 2 Volatility Causal ID (Industry FE, Size Sensitivity)'),
                    # RETIRED 2026-09-11 (Essay 3 Query 2 Part H): legacy Essay 3 scripts on the SIC treatment and the
                    # any-Item-5.02 outcome (91, 91b, 91c, 91e, 91f, 91g, 91k, 91j) and the 7/28 Cox (91h); superseded by the
                    # Query 2 chain. The TOST description "confirms FCC effect is economically negligible" is withdrawn.
                    # See outputs/RETIREMENT_LEDGER.md.
                ]
            },
            {
                'category': 'CAUSAL IDENTIFICATION: SYNTHETIC CONTROL METHOD',
                'scripts': [
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/scm_mahalanobis_distance.py', 'Essay 1 H2 Causal Identification: Mahalanobis Distance Weighted SCM (Abadie et al. 2010) - breach-event level matching with 500 permutations'),
                ]
            },
            {
                'category': 'NATURAL EXPERIMENT VALIDATION (ARCHIVED: Pre-2007 tests replaced by SCM)',
                'scripts': [
                    # ARCHIVED: Parallel trends and balance test used pre-2007/post-2007 comparison.
                    # Causal ID now uses Synthetic Control Matching. These run as archived checks only.
                ]
            },
            {
                'category': 'PUBLICATION READINESS: DATA INTEGRITY & CAUSAL ROBUSTNESS',
                'scripts': [
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/00_data_validation_checks.py', 'Data Validation Checks (logical consistency, duplicates, outliers, missing data)'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/99_firm_fixed_effects_analysis.py', 'Firm Fixed Effects (H1-H4 within-firm variation, controls unobserved heterogeneity)'),
                    # RETIRED 8/4/2026 (Rebuild Directive v2, data decision 3): enforcement columns are
                    # pre-audit provenance; enforcement enters as prose citation-armor only.
                    # ('scripts/92_enforcement_analysis.py', 'H6 Enforcement Analysis (regulatory enforcement prevalence and predictors)'),
                ]
            },
            {
                'category': 'MACHINE LEARNING',
                'scripts': [
                    # RETIRED 2026-10-01 (publish-ready prune): ML feature-importance models and figures
                    # ('scripts/60_train_ml_model.py', 'Train ML Model'),
                    # RETIRED 2026-10-01 (publish-ready prune): ML validation figures and robustness text
                    # ('scripts/61_ml_validation.py', 'ML Validation & Robustness Text'),
                ]
            },
            {
                'category': 'ECONOMIC SIGNIFICANCE & COMPREHENSIVE HETEROGENEITY ANALYSIS',
                'scripts': [
                    # RETIRED 2026-10-01 (publish-ready prune): economic-significance figures
                    # ('scripts/96_economic_significance.py', 'Economic Significance Analysis: FCC costs, volatility impact, governance disruption in dollar terms'),
                    # RETIRED 2026-10-01 (publish-ready prune): heterogeneous-mechanism figures
                    # ('scripts/97_heterogeneous_mechanisms.py', 'Heterogeneous Mechanisms: Effects vary by firm size, breach type, prior history'),
                    # J1 2026-09-29: DUPLICATE declaration removed (the step is already staged
                    # earlier in the DATA PREPARATION category, where 121c needs it). It was
                    # running twice per pipeline.
                    # ('scripts/98_sox404_heterogeneity.py', 'HETEROGENEITY PHASE 1: Governance Quality (SOX 404 proxy) - FCC x Governance interaction'),
                    # RETIRED 8/4/2026 (Rebuild Directive v2, data decision 1): NVD/CVSS variables are
                    # vendor-level threat-environment measures, not breach severity; belong to no hypothesis.
                    # ('scripts/99_cvss_complexity_heterogeneity.py', 'HETEROGENEITY PHASE 2: CVSS Technical Complexity - FCC x Complexity interaction [RETIRED - SIC-era +6.27% claim stale-manifested]'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/100_ransomware_heterogeneity.py', 'HETEROGENEITY ANALYSIS #3: Ransomware Attack Vector - FCC x Ransomware interaction'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/101_media_coverage_heterogeneity.py', 'HETEROGENEITY ANALYSIS #4: Media Coverage Moderation - FCC x Media interaction (+7.08%**)'),
                    # RETIRED 2026-09-11 (Essay 3 Query 2 Part H): script 102 is entirely Essay 3 (any-5.02 outcome, SIC treatment)
                    # ('scripts/102_extended_governance_windows.py', 'HETEROGENEITY ANALYSIS #5: Extended Governance Time Windows - 30d/90d/180d comparison'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/103_breach_type_diversity.py', 'HETEROGENEITY ANALYSIS #6: Breach Type Diversity - Multi-type complexity'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/104_restatement_summary.py', 'HETEROGENEITY ANALYSIS #7: Restatement Prediction - Data limitation documentation'),
                    # RETIRED 8/4/2026 (Rebuild Directive v2, data decision 1): CVE-based complexity index retired with NVD.
                    # ('scripts/105_complexity_index_heterogeneity.py', 'HETEROGENEITY ANALYSIS #8: Complexity Index - Unified severity/CVE/type complexity mechanism'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/106_information_environment_composite.py', 'HETEROGENEITY ANALYSIS #9: Information Environment Composite - Media attention & reputation interaction (Spec A/B/C)'),
                ]
            },
            {
                'category': 'ROBUSTNESS CHECKS',
                'scripts': [
                    # RETIRED 2026-09-11 (Essay 3 Query 2 Part H; decision L3: no mediation analysis)
                    # ('scripts/91_essay3_mediation_analysis.py', 'Mediation Analysis (Essay 3): Does volatility mediate timing→turnover relationship?'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/92_heterogeneity_analysis.py', 'Heterogeneity Analysis: CAR/volatility effects vary by firm size quartiles?'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/93_market_model_sensitivity.py', 'Event Window Sensitivity: Robustness across 5d, 10d, 30d, 60d, 90d CARs'),
                    # RETIRED 2026-08-30 (Query 5 Part G): Rule-37.3-era content
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/95_low_r2_sensitivity.py', 'Low R² Sensitivity: Model adequacy with alternative specifications'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/robustness_1_alternative_windows.py', 'Alternative Event Windows: CAR across multiple breach-to-event intervals'),
                    # RETIRED 2026-10-01 (publish-ready prune): robustness figure set R02
                    # ('scripts/robustness_2_timing_thresholds.py', 'Timing Thresholds: Disclosure timing effects (1d, 3d, 7d, 14d, 30d)'),
                    # RETIRED 2026-10-01 (publish-ready prune): robustness figure set R03
                    # ('scripts/robustness_3_sample_restrictions.py', 'Sample Restrictions: Results stratified by FCC, data type, firm size'),
                    # RETIRED 2026-10-01 (publish-ready prune): robustness figure set R04
                    # ('scripts/robustness_4_standard_errors.py', 'Standard Errors: HC3, Clustered, Bootstrap comparison'),
                    # RETIRED 2026-10-01 (publish-ready prune): robustness figure set R05
                    # ('scripts/robustness_5_fixed_effects.py', 'Fixed Effects: Industry 2-digit, 4-digit SIC, Year, and Firm FE'),
                    # RETIRED 2026-09-29 (Part H): reads no data at all - it hardcodes the pre-rebuild
                    # n = 653 (line 19) and computes an MDE from it. Feeds nothing; output untracked.
                    # ('scripts/power_analysis_h3_h4.py', 'Power Sensitivity Analysis: H3/H4 null hypothesis assessment (MDE at 80% power)'),
                ]
            },
            {
                'category': 'LONG-HORIZON ANALYSIS & MITCHELL-STAFFORD ROBUSTNESS',
                'scripts': [
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/overlap_audit_fcc_clustering.py', 'Overlap Audit: Quantify event clustering in FCC sample (72.7% overlap at 90d) - diagnose Mitchell-Stafford problem severity'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/corrected_longrun_car_clustering.py', 'Corrected Long-Horizon CAR: Compute CAR at 60d/90d (not BHAR), test with calendar-month clustering and non-overlapping sample'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/calendar_month_clustering_60_90.py', 'Calendar-Month Clustering Test: Check whether 60d/90d results survive clustering correction for overlapping events'),
                ]
            },
            {
                'category': 'FACTOR MODEL & PERSISTENCE TESTING',
                'scripts': [
                    # RETIRED 2026-09-29 (Part H): builds Data/wrds/fama_french_factors.csv, which stays
                    # committed. Every script that reads that file is itself retired here, so no live
                    # step consumes it.
                    # ('scripts/extract_merge_fama_french.py', 'Extract and Merge Fama-French Factors: Process Ken French data files (FF3, Momentum, FF5) locally with proper header handling'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/sample_composition_diagnostic.py', 'Sample Composition Diagnostic: Isolate model choice effects from sample loss (critical: market-adjusted remains p=0.058 on restricted N=519 sample)'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/ff3_simple_merge.py', 'FF3 Simple Merge Robustness: Test H1-H4 under FF3 specification (N=519, coefficient stable -2.12%, p-value inflation from factor adjustment, not sample loss)'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/factor_model_carhart_ff5.py', 'Factor Model Robustness: Test H1-H4 under market model, Carhart 4-factor, FF5 (coefficient stable across all specifications)'),
                    # RETIRED 2026-09-29 (Part H): reads the pre-rebuild FINAL_DISSERTATION_DATASET*
                    # and feeds no constants key, appendix table, ledger or cited figure.
                    # ('scripts/extended_bhar_60d_90d.py', 'Extended BHAR Windows: Compute 60-day and 90-day BHAR from daily returns, test persistence vs mean reversion (Mitchell-Stafford test)'),
                ]
            },
            {
                'category': 'DEFENSE PREPARATION',
                'scripts': [
                    # RETIRED 2026-10-01 (publish-ready prune): defense-prep text
                    # ('scripts/defense_prep_all_tasks.py', 'Pre-Defense Preparation: Five critical tasks - FCC economic significance, deduplication summary, H2 stability, power analysis, SCM vs OLS comparison'),
                ]
            }
        ]
        
        # Track results
        results = {}
        
        # Step 0: Verify data
        if not verify_data(log_file):
            msg = "\n[FATAL] Cannot proceed without data file\n"
            print_to_both(msg, log_file)
            return False
        if not verify_script_inventory(log_file):
            msg = ("\n[FATAL] A committed script is neither staged nor explained. Stage it, or add it to "
                   "NOT_STAGED in run_all.py with the reason it is not run.\n")
            print_to_both(msg, log_file)
            return False

        # Run all scripts
        for section in pipeline:
            category = section['category']
            scripts = section['scripts']
            
            # Category header
            cat_header = f"\n{'=' * 80}\n{category}\n{'=' * 80}\n"
            print_to_both(cat_header, log_file)
            
            for step in scripts:
                # A step is (path, description) or, since 2026-10-01, an optional third
                # element: a list of command-line arguments. Two-element steps are
                # unaffected - they resolve to an empty argument list and the invocation
                # is byte-identical to before.
                script_path, description = step[0], step[1]
                script_args = list(step[2]) if len(step) > 2 else []

                # Check if script exists
                if not Path(script_path).exists():
                    msg = f"\n[SKIP] Script not found: {script_path}\n"
                    print_to_both(msg, log_file)
                    results[description] = False
                    continue

                # A declared skip: the licensed input is absent, which is the expected
                # state of a clean clone. Recorded as SKIPPED, not as a failure.
                skip = _declared_skip(script_path)
                if skip:
                    missing_input, doc, why = skip
                    msg = (f"\n[SKIPPED] {script_path}\n"
                           f"  declared exception: {missing_input} is not present\n"
                           f"  reason            : {why}\n"
                           f"  declared in       : {doc}\n"
                           f"  This is NOT a failure. Supply the licensed input to run it.\n")
                    print_to_both(msg, log_file)
                    results[description] = 'SKIPPED'
                    continue

                # Run script
                success = run_script(script_path, description, log_file, script_args)
                results[description] = success
        
        # Calculate timing
        total_time = time.time() - start_time
        
        # Summary
        summary_header = f"\n{'=' * 80}\nPIPELINE SUMMARY\n{'=' * 80}\n"
        print_to_both(summary_header, log_file)
        
        # Identity comparisons, so the SKIPPED marker cannot be counted as a success
        # by truthiness nor as a failure by falsiness.
        successful = [name for name, st in results.items() if st is True]
        skipped = [name for name, st in results.items() if st == 'SKIPPED']
        failed = [name for name, st in results.items() if st is False]

        summary = f"""
Results:
  [OK] Successful: {len(successful)}/{len(results)}
  [--] Skipped:    {len(skipped)}/{len(results)} (declared exceptions; not failures)
  [XX] Failed:     {len(failed)}/{len(results)}

Total Execution Time: {total_time/60:.1f} minutes
"""
        print_to_both(summary, log_file)

        if successful:
            success_list = "\n[SUCCESS] Completed:\n" + "\n".join([f"  [+] {s}" for s in successful]) + "\n"
            print_to_both(success_list, log_file)

        if skipped:
            skip_list = ("\n[SKIPPED] Declared exceptions (not failures):\n"
                         + "\n".join([f"  [~] {s_}" for s_ in skipped]) + "\n")
            print_to_both(skip_list, log_file)

        if failed:
            fail_list = "\n[FAILED] Incomplete:\n" + "\n".join([f"  [-] {f}" for f in failed]) + "\n"
            print_to_both(fail_list, log_file)
        
        # Output locations
        outputs = f"""
{'=' * 80}
OUTPUT LOCATIONS
{'=' * 80}

Summary Statistics:
  outputs/tables/TABLE1_PANEL_A_full_sample.csv
  outputs/tables/TABLE1_PANEL_B_crsp_sample.csv
  outputs/tables/TABLE1_PANEL_C_by_fcc.csv
  outputs/tables/TABLE1_PANEL_D_by_timing.csv
  outputs/tables/TABLE1_COMBINED.txt

ARCHIVED (Pre-2007 comparison):
  outputs/figures/FIGURE_PARALLEL_TRENDS.png (Archived: Parallel trends, 2004-2010)
  outputs/tables/TABLE_BALANCE_TEST.csv (Archived: Pre-2007 balance test)

Essay 2 Regression Tables (Firm-Clustered SEs):
  outputs/tables/essay2/TABLE2_baseline_disclosure.txt
  outputs/tables/essay2/TABLE3_fcc_regulation.txt
  outputs/tables/essay2/TABLE4_prior_breaches.txt
  outputs/tables/essay2/TABLE5_breach_severity.txt
  outputs/tables/essay2/TABLE_APPENDIX_alternative_explanations.txt (CPNI & HHI robustness)

Synthetic control (SCM): RETIRED 2026-10-02 - the dissertation is descriptive and makes no
  causal claims; no essay or deck cites SCM. Scripts and outputs stay committed for audit;
  see outputs/RETIREMENT_LEDGER.md (2026-10-02, SCM).

Essay 2 Robustness Checks (Post-2007 sample restriction test):
  outputs/tables/essay2/TABLE_B8_post_2007_interaction.txt (Robustness: FCC effect in post-2007 sample)
  outputs/tables/essay2/TABLE_FCC_Industry_FE_Comparison.txt (Robustness: FCC effect with industry FE)
  outputs/tables/essay2/TABLE_FCC_Size_Sensitivity.txt (Robustness: FCC effect by firm size)
  outputs/tables/essay2/FCC_Causal_ID_Summary.txt (Robustness summary)
  outputs/tables/essay2/TABLE_B9_clustered_vs_hc3_comparison.txt (Standard errors robustness)
  outputs/tables/essay2/H1_TOST_Equivalence_Test.txt (H1 null hypothesis equivalence test)
  outputs/tables/essay2/DIAGNOSTICS_VIF_summary.txt (Multicollinearity diagnostics)

Essay 3 — CURRENT (Query 2 chain): outputs/ESSAY3_QUERY2_REPORT.md, outputs/essay3_q2/
  (f1_ladder.csv, f4_placebo.csv, f3_sensitivities.csv, constants_essay3_q2.json, tmobile_timeline.csv)

Essay 3 Governance Response — RETIRED 2026-09-11 (legacy outputs, kept on disk; not regenerated):
  outputs/tables/essay3_governance/reduced_form_h6_results.csv (Reduced form: FCC effect on turnover, N=651)
  outputs/tables/essay3_governance/mediator_first_stage_results.csv (First stage; the 14.52pp figure is RETIRED — no computed source)
  outputs/tables/essay3_governance/with_mediator_model_coefficients.csv (Mediation model: FCC + immediate_disclosure)
  outputs/tables/essay3_governance/mediation_bootstrap_indirect_effects.csv (Bootstrap indirect effects, 1,000 iterations)
  outputs/tables/essay3_governance/h6_tost_equivalence_results.csv (TOST equivalence test, N=651, ±10pp bounds)
  outputs/tables/essay3_governance/H6_TOST_Equivalence_Test.txt (TOST interpretation and results)
  outputs/tables/essay3_governance/h6_reduced_form_all_coefficients.csv (Control variable significance: which predictors reach p<.10)
  outputs/tables/essay3_governance/h6_firm_size_heterogeneity_full.csv (Heterogeneity by firm size: 30d/90d/180d quartile analysis)
  outputs/tables/essay3_governance/CAUSAL_ID_COVARIATE_BALANCE.csv (Balance test: FCC vs non-FCC firms)
  outputs/tables/essay3_governance/CAUSAL_ID_PLACEBO_TESTS.csv (Placebo tests: alternative governance outcomes)
  outputs/tables/essay3_governance/CAUSAL_ID_DOSE_RESPONSE.csv (Dose-response: FCC effect by severity)
  outputs/tables/essay3_governance/cox_model_all_turnover.csv (Cox PH: FCC HR=1.127, p=.702; Schoenfeld p=.020 for FCC)
  outputs/tables/essay3_governance/H6_Cox_Model_Results.txt (Cox interpretation: PH violation noted, logistic regression is primary spec)
  outputs/tables/essay3_governance/ols_lpm_h6_results.csv (OLS LPM: FCC effects 0.024pp, 0.0015pp, -0.0138pp; all p>.63)
  outputs/tables/essay3_governance/negative_binomial_h6_results.csv (Neg Binomial: FCC IRR=1.220, p=.069; marginally NS)
  outputs/tables/essay3_governance/robustness_check2_disclosure_thresholds.csv (Alternative thresholds 5/10/14-day: FCC all null p>.35)
  outputs/tables/essay3_governance/robustness_check3_restricted_samples.csv (Restricted samples: unambiguous dates, large firms, complete data all N=651, identical results)

Essay 3 Robustness Checks (Volatility):
  outputs/tables/essay3/TABLE2_volatility_changes.txt
  outputs/tables/essay3/TABLE3_information_asymmetry.txt
  outputs/tables/essay3/TABLE_B8_post_2007_interaction_volatility.txt (Robustness: FCC volatility effect in post-2007 sample)
  outputs/tables/essay3/TABLE_FCC_Industry_FE_Comparison_Volatility.txt (Robustness: FCC volatility effect with industry FE)
  outputs/tables/essay3/TABLE_FCC_Size_Sensitivity_Volatility.txt (Robustness: FCC volatility effect by firm size)
  outputs/tables/essay3/FCC_Causal_ID_Summary_Volatility.txt (Robustness summary)

Heterogeneity Analysis Results (Publication Appendix Tables B11-B17):
  outputs/tables/TABLE_GOVERNANCE_HETEROGENEITY_RESULTS.csv (Phase 1: Governance quality, B11)
  outputs/tables/TABLE_CVSS_COMPLEXITY_HETEROGENEITY_RESULTS.csv (Phase 2: CVSS complexity, B12) [BREAKTHROUGH: +6.27%**]
  outputs/tables/TABLE_RANSOMWARE_HETEROGENEITY_RESULTS.csv (Analysis #3: Ransomware, B13)
  outputs/tables/TABLE_MEDIA_COVERAGE_HETEROGENEITY_RESULTS.csv (Analysis #4: Media coverage, B14) [+7.08%**]
  outputs/tables/TABLE_EXTENDED_GOVERNANCE_WINDOWS_RESULTS.csv (Analysis #5: Time windows, B15)
  outputs/tables/TABLE_DIVERSITY_HETEROGENEITY_RESULTS.csv (Analysis #6: Type diversity)
  outputs/tables/TABLE_COMPLEXITY_INDEX_VOLATILITY_RESULTS.csv (Analysis #8: Complexity index, Essay 2 mechanism)
  outputs/tables/TABLE_INFO_ENVIRONMENT_COMPOSITE_RESULTS.csv (Analysis #9: Information environment, Essay 2 mechanism - Spec A/B/C)

Enriched Datasets:
  Data/processed/FINAL_DISSERTATION_DATASET_WITH_GOVERNANCE.csv (Phase 1)
  Data/processed/FINAL_DISSERTATION_DATASET_WITH_CVSS.csv (Phase 2, used by Analyses #3-7)

ML Outputs:
  outputs/ml_models/ml_model_summary.csv
  outputs/ml_models/feature_importance_car30d.csv
  outputs/ml_models/feature_importance_car30d.png
  outputs/validation/dissertation_robustness_section.txt

Robustness Tables:
  outputs/robustness/tables/R01_alternative_windows_summary.csv
  outputs/robustness/tables/R02_timing_thresholds_summary.csv
  outputs/robustness/tables/R03_sample_restrictions_summary.csv
  outputs/robustness/tables/R04_standard_errors_summary.csv
  outputs/robustness/tables/R05_fixed_effects_summary.csv

Robustness Figures:
  outputs/robustness/figures/R02_timing_thresholds.png
  outputs/robustness/figures/R03_sample_restrictions.png
  outputs/robustness/figures/R04_standard_errors.png
  outputs/robustness/figures/R05_fixed_effects.png

{'=' * 80}
CANONICAL RESULTS (AUDIT CLOSED 7/28/2026)
{'=' * 80}

Authoritative figures live in ESSAY_RESULTS_SUMMARY_CORRECTED.md - read that,
not this log, when drafting. Superseded values: outputs/STALE_RESULTS_MANIFEST.txt.

Essay 1 (N=648, treated 115, Form 499 classification):
  H1 +0.61pp p=.482, TOST .045  -> BOUNDED NULL
  H2 -0.42pp p=.575, TOST .013  -> BOUNDED NULL
  H3 +0.03pp p=.645, TOST <.001 -> BOUNDED NULL
  H4 -0.39pp p=.811, TOST .148  -> INCONCLUSIVE (underpowered)
  Frame: three bounded nulls and one underpowered.
  First stage 16.71pp: RETIRED 2026-09-11 (no computed source; outputs/ESSAY3_QUERY1_REPORT.md C1).

Essay 2 (H5, N=644, spec includes return_volatility_pre, R2=.42):
  Main +0.12pp p=.914, MDE 3.23pp, TOST +-2.10pp p=.044 -> BOUNDED NULL
  Quartiles: only Q2 significant (one cell of four, no gradient) -> noise.

Essay 3 (H6, Query 2 chain; see outputs/ESSAY3_QUERY2_REPORT.md): executive departure
  (Item 5.02(b), classifier v2), notification anchor, N=338 (107 treated / 12 parent CIKs).
  The 7/28-chain figures (N=646, any-5.02 outcome, AMEs, Cox HR 1.43) are RETIRED.

Membership (final, 7/28 adjudications): Cricket treated (caught defect),
Boost treated (clause b), DISH untreated, Aero Charter excluded.
118 treated / 37 firms CRSP; 115 in regression.

Data-quality contribution: four documented failure modes
(DATA_QUALITY_DOCUMENTATION.md) - CIK duplicates, name-token collisions,
SIC-as-regulatory-proxy, silent Item 5.02 extraction failure.

Open questions (Dr. Johnson): identification path (descriptive vs state-law
staggered adoption) and Essay 2 / job-talk center. SCM: RETIRED 2026-10-02
(outputs/RETIREMENT_LEDGER.md).

Complete log saved to: {log_path}

{'=' * 80}
"""
        print_to_both(outputs, log_file)
        
        # RETIRED 2026-10-01: the Form 499 "critical keys" gate. It named the descriptions
        # of scripts 86c and 90b, the pre-rebuild H1-H4 and H5 re-estimations - both retired
        # by the publish-ready prune. Left in place it would have failed every run from now
        # on: results.get() on a step that no longer exists is False, so a run with zero
        # failures still fell through to the "[WARNING] Primary Form 499 analyses did not
        # all succeed" branch and returned False. The rule that replaced it on 2026-09-11 -
        # any failure fails the pipeline - already covers what this was for, across all
        # live steps rather than two hand-picked pre-rebuild ones.

        # Verify critical outputs exist regardless of status
        outputs_verified = verify_outputs(log_file, run_start=start_time)

        # 2026-09-11: ANY script failure now fails the pipeline. Previously this returned True whenever
        # the two Form 499 "critical keys" succeeded, so a clean-clone run with six failed scripts -
        # including scripts/158, whose assertion caught a stale baseline - still exited 0 and printed
        # SUCCESS. Exit status must reflect the whole run, not two hand-picked scripts.
        if failed:
            final = (f"\n[FAILED] {len(failed)} of {len(results)} scripts did not complete. This is NOT a clean run.\n"
                     + "\n".join(f"  [-] {f}" for f in failed)
                     + f"\n{'=' * 80}\n")
            print_to_both(final, log_file)
            return False

        if not outputs_verified:
            final = ("\n[FAILED] Every script ran, but required outputs are missing or were not written by this\n"
                     f"run - see OUTPUT VERIFICATION above.\n{'=' * 80}\n")
            print_to_both(final, log_file)
            return False

        note = ("" if not skipped else
                f"  {len(skipped)} declared exception(s) skipped; see the SKIPPED list above.\n")
        final = (f"\n[***] [SUCCESS] Core dissertation analysis complete and outputs verified.\n"
                 + note + f"{'=' * 80}\n")
        print_to_both(final, log_file)
        return True

def main():
    """Main entry point"""
    try:
        success = run_all()
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        print("\n\n[INTERRUPTED] Pipeline stopped by user")
        sys.exit(1)
        
    except Exception as e:
        print(f"\n\n[FATAL ERROR] Pipeline crashed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()