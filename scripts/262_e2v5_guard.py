"""ESSAY 2 v5 — closed-essay guard (hash snapshot / verify).

Essays 1 and 3 are closed. Before the v5 Essay 2 rerun this script records a
SHA-256 for every file under outputs/, Data/, docs/ and scripts/ (tracked or
not), and afterwards asserts that none of them changed.

    python scripts/262_e2v5_guard.py snapshot
    python scripts/262_e2v5_guard.py verify

Rules enforced by `verify`:
  * no file in the snapshot may be modified or deleted (any essay);
  * new files are allowed only under the v5 paths (ALLOWED_NEW);
  * the Essay 1 / Essay 3 subset (E13 pattern) is reported separately and must
    be byte-identical unless a change is accepted below (pinned or allowed); the PASS
    line counts those accepted changes rather than calling the subset byte-identical.
The snapshot lives at outputs/essay2_v5/guard/snapshot.json.
It checks this working tree only and is not expected to pass in a clone (the snapshot holds untracked local files and this checkout's line endings).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOTS = ['outputs', 'Data', 'docs', 'scripts']
# scripts/274 (inline Results tables) and its outputs are edited per set; excluded 2026-11-18 (Tim)
# so the snapshot is not re-taken per set. outputs/essay2_v5/ already covers outputs/essay2_v5/inline/.
SKIP = re.compile(r'^(outputs/essay2_v5/|outputs/essay2_v5/inline/|outputs/essay2_check/|'
                  r'scripts/274_e2v5_inline_tables\.py$)|/__pycache__/|\.pyc$')
# 2026-12-02: Essay 3 inline Results tables (scripts/279) and their check/audit folder added; the
# 210 bound moved 278 -> 279 with 217's rows to match, and both are re-pinned below.
ALLOWED_NEW = re.compile(r'^(outputs/essay2_v5/|outputs/essay2_check/|Data/wrds_e2v5/|outputs/defense_audit/|'
                         r'outputs/essay3_check/|outputs/essay3_v4/inline/|scripts/279_essay3_inline_tables\.py$|'
                         r'scripts/2(6[2-9]|7[0-9])_e2v5_[a-z0-9_]+\.py$|'
                         r'scripts/27[3-8]_[a-z0-9_]+\.py$)')
# Accepted changes to snapshot files (Tim, 2026-11-19; snapshot NOT re-taken):
#  * outputs/defense_audit/ (incl. graphics/, final/) and scripts 273-278 may change;
#  * scripts 210 and 217 may differ only by the one-line SCRIPT_HI edits of 3cce615 and the
#    defense-audit-final commit (210 allowlist bound 274 -> 275 -> 278; 217 test rows to match). Each is pinned to the SHA-256 of
#    that exact version, so any further edit to either file fails the guard.
#  * this guard file itself, whose accepted-change list is edited here (it cannot pin its own hash).
ACCEPTED_MOD = re.compile(r'^(outputs/defense_audit/|scripts/27[3-8]_[a-z0-9_]+\.py$|scripts/262_e2v5_guard\.py$)')
ACCEPTED_PIN = {
    # Tim, 2026-11-19 (approved): line 430 reworded (it described 64.2011 with a day-count label the rule does not have); pinned to that version only.
    'scripts/260_essay1_chair_tables.py': 'f07d2ce0958ec6dee979b3141ce2d51f2536684dc6701f50f68de5dab7bdcef4',
    # Same rewording in the definition line only: 260 re-run (variable_definitions.csv line 6) and a
    # hand edit of the find-list (line 90). ESSAY1_CHAIR_TABLES.md kept at its committed version.
    'outputs/essay1_chair/variable_definitions.csv': 'c2198d4d5d5c857f9a7e539f2dcb2ba2cae709cb2901948027a5023608cb9fa2',
    'outputs/essay1_chair/ESSAY1_CHAIR_NOTES_AND_FINDLIST.md': 'd74f1c9e398392427a403ec304357d7bc0114b62f6713fa00c80ced5a052cf09',
    # Tim, 2026-11-19 (approved): the old day-count rule label -> 47 C.F.R. § 64.2011 at lines 68 and 134, with the matching
    # 210 exception row appended to docs/claude/V3_FREEZE_EXCEPTIONS.md.
    'docs/DATA_QUALITY_DOCUMENTATION.md': '2c8ecbcb1d67ce3807b774fccfd44152dfb6644a08ea7e3827e5c77b66d90ed1',
    'docs/claude/V3_FREEZE_EXCEPTIONS.md': '497d663ed703dd4b3159a6dbf124cfa366dbde833146185702532e61818dacb9',
    'scripts/210_verify_v3_frozen.py': '60423e676f3b8507105733a862b07e407cd8bd47e0f34198bd59683239a935c5',
    'scripts/217_v4_offline_tests.py': '42c8c36cd201fff69e3065cb15d16fcff6262e8e88463619065898c63d78ae25',
    # Tim, 2026-11-22 (approved): unrestricted bootstrap centring fix (165:173) and the WCU values it moves.
    # The 217 pin above now also covers that fix's unit test; the exceptions pin covers its 210 rows.
    # The defense_supplement files are Essay 2 delay results, although E13 matches their folder.
    'scripts/165_essay2_inference_ladder.py': '5b325f0e4f73151df87f066a5931ea8427edcd1e2fd17719ad561c9b20c74f42',
    'outputs/tables/essay2_v2/t26_inference_ladder.csv': '27cebeb60dc05833fe2ebc7eaf5c807fc28b8b9a4d54ebc61dd73c6f8b43f6ce',
    'outputs/ESSAY2_QUERY4_PART_DE.md': '70f3e983fc6432ad1cabcd49500118bc527e384066332042a78f409c95baa46c',
    'outputs/defense_supplement/e2_delay_ladder.csv': 'f92f7541c8cc605d69f75c7bf2fbf914e890ad55ee8f75fa9a70208aa89d3c91',
    'outputs/defense_supplement/e2_delay_ladder.log': 'c8e6b60aadabd8b7869343874952ae88dd8337178bd34ce2148ed53b54412798',
    'outputs/defense_supplement/constants_defense_supplement.json': 'd7499ca38602ae4068373b5d6d0e1a1095444d6a642c2d5f300a777fd3dc85a5',
    # Tim, 2026-11-22 (follow-ups to bec3f2d): the same centring line in the unused unrestricted
    # branch of 202/227 (outputs byte-identical) with its POST_DEFENSE log row; 265's announcement
    # labels 'pre-specified' -> 'exploratory'. The 210 pin above covers its exception-matching change.
    'scripts/202_essay3_q2_estimation.py': '563b63f3062fde4b6a2cd25ffe0b3e25d01b9c42ef061d0d3ab60788201124e4',
    'scripts/227_essay3_v4_estimation.py': '999df4d906d736eee9ede4b8cc70d592ffbe257d5e293abce5b56161cb4985f3',
    'scripts/265_e2v5_results.py': '9a50c22979119eae6f6d3640585feaa51685055d442078aeeff78b3d471b1d31',
    'docs/claude/POST_DEFENSE.md': '5deb8381bcee0f6667580e6cc07b3e3488ddc2ebf447665e192705c8957f13ae',
    # Tim, 2026-12-02 (chair's checks): 264 appends the descriptive financial-data flag and the
    # [-1,+1] CAR to v5_event_panel.csv (existing columns byte-identical); 269 adds the
    # pre-2023-12-18 M4 robustness to constants_parts/269.json (appendix tables byte-identical).
    'scripts/264_e2v5_primary.py': '2fb7d529c383ccf814a23785b058a35538d7dfe76462a49adb9578019efc075c',
    'scripts/269_e2v5_appendix.py': 'e7d3f38245af427f31c024e84ee43c73a1248c8006a9e4c51b774470d56180cc',
    # 2026-12-02: catch-up ledger entry for the post-defense changes and the run_all inventory (appended only).
    'outputs/RETIREMENT_LEDGER.md': '89aa48ba391e054ab2d9fccbabb8863be81f5704cbb3110a720a81698cf84867',
    # 2026-12-02: the freeze gate's manifest (not an essay result; E13 matches its folder name).
    # Only the run_all.py and RETIREMENT_LEDGER.md rows moved; 210 PASS.
    'outputs/rebuild_v4/V3_FREEZE_MANIFEST.csv': '350d8b7b20d42275011070f4644c9234ef023e0de4ccabe09940dc02c425175d',
}
# Essay 1 / Essay 3 outputs and constants (the closed essays)
E13 = re.compile(r'(essay1|essay3|ESSAY1|ESSAY3|e1_|e3_|constants_v3|CONSTANTS_BLOCK|'
                 r'constants_essay3|rebuild_v4|essay3_v4|defense_supplement|'
                 r'APPENDIX_V3|INTEXT_TABLES|essay1_chair)', re.I)
SNAP = Path('outputs/essay2_v5/guard/snapshot.json')


def digest(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def scan():
    out = {}
    for r in ROOTS:
        for p in Path(r).rglob('*'):
            if p.is_file():
                rel = p.as_posix()
                if not SKIP.search(rel):
                    out[rel] = digest(p)
    return out


def main(mode):
    if mode == 'snapshot':
        assert not SNAP.exists(), f'{SNAP} exists; refusing to overwrite a baseline'
        cur = scan()
        SNAP.parent.mkdir(parents=True, exist_ok=True)
        SNAP.write_text(json.dumps(cur, indent=0, sort_keys=True), encoding='utf-8')
        n13 = sum(1 for k in cur if E13.search(k))
        print(f'snapshot: {len(cur)} files hashed ({n13} Essay 1 / Essay 3 files) -> {SNAP}')
        return
    base = json.loads(SNAP.read_text(encoding='utf-8'))
    cur = scan()
    changed = sorted(k for k in base if k in cur and cur[k] != base[k])
    accepted = [k for k in changed if ACCEPTED_MOD.search(k) or ACCEPTED_PIN.get(k) == cur[k]]
    modified = [k for k in changed if k not in accepted]
    deleted = sorted(k for k in base if k not in cur)
    for k in accepted:
        print('  accepted change:', k)
    new = sorted(k for k in cur if k not in base)
    bad_new = [k for k in new if not ALLOWED_NEW.search(k)]
    e13 = [k for k in base if E13.search(k)]
    e13_bad = [k for k in modified + deleted if E13.search(k)]
    print(f'baseline files {len(base)}; Essay 1 / Essay 3 files {len(e13)}')
    print(f'modified {len(modified)}, deleted {len(deleted)}, new {len(new)} '
          f'(outside allowed v5 paths: {len(bad_new)})')
    for k in modified + deleted:
        print('  CHANGED:', k)
    for k in bad_new:
        print('  NEW OUTSIDE V5 PATHS:', k)
    for k in new:
        if k not in bad_new:
            print('  new (allowed):', k)
    assert not e13_bad, f'ESSAY 1/3 FILES CHANGED: {e13_bad}'
    assert not modified and not deleted, 'files changed outside the v5 paths'
    assert not bad_new, 'new files outside the v5 paths'
    e13_acc = [k for k in accepted if E13.search(k)]
    if e13_acc:
        print(f'PASS: {len(e13) - len(e13_acc)} of {len(e13)} Essay 1 / Essay 3 files byte-identical; '
              f'{len(e13_acc)} changed under an accepted pin or rule (listed above); '
              f'{len(accepted)} accepted changes in all, no other baseline file changed.')
    else:
        print(f'PASS: all {len(e13)} Essay 1 / Essay 3 files byte-identical; '
              f'{len(accepted)} accepted changes elsewhere (listed above); no other baseline file changed.')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'verify')
