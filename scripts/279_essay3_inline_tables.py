"""
ESSAY 3 INLINE RESULTS TABLES - one Word document, every cell read from committed outputs
========================================================================================
Builds the twelve Essay 3 tables that move from the appendix into the Results text, in the
Essay 1 inline format (the same Word layout as scripts/274 for Essay 2). It estimates
nothing, re-runs nothing and computes no new statistic. Every displayed number, name, title,
date and accession number is read from a committed output file. Totals, shares and date
differences are arithmetic on those values, and the check file labels them ARITH.

Rules this script enforces, and stops on:
  * every data cell carries a reference (file, physical line, column). Each one is
    re-read independently with the csv module (not pandas), re-formatted, and compared
    with the displayed text;
  * no label cell, table title or panel title contains a digit (no typed numbers);
  * every number in a note is registered with its source value. A note number that is
    not registered, and is not one of the citation tokens in CITATION_TOKENS, stops the
    build;
  * no note contains a file path, script name, commit hash or pipeline vocabulary.
If any check fails the script exits with status 1 and writes no document.

The appendix of record (scripts/244, 245, 256, 257 and their outputs) is not touched.

Outputs:
  outputs/essay3_v4/inline/Essay3_Tables_All.docx
  outputs/essay3_check/inline_tables_check.md
"""

import csv
import json
import os
import re
import sys
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import pandas as pd

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)

V4 = 'outputs/essay3_v4'
Q4 = 'outputs/essay3_q4'
Q3 = 'outputs/essay3_q3'
APP = 'outputs/essay3_appendix'
OUT_DOCX = Path(V4) / 'inline' / 'Essay3_Tables_All.docx'
OUT_CHECK = Path('outputs/essay3_check') / 'inline_tables_check.md'
MINUS = '\u2212'
NBSP = '\u00a0'
DASH = '\u2014'

# Citation tokens that may appear in notes without a data source: a legal citation and
# author-year references. They are not data.
CITATION_TOKENS = {'47', '64.2011', '2017'}
BANNED_IN_NOTES = ['outputs/', 'scripts/', '.csv', '.py', '.md', '`', 'commit', 'pipeline',
                   'v3', 'v4', 'Query', 'CANONICAL', 'Gate 1', 'Gate 2', 'Stage ', 'script',
                   'ledger', 'F1', 'F3', 'F4', 'H6']
HASH_RE = re.compile(r'\b[0-9a-f]{7,40}\b')

FAILS = []


def fail(msg):
    FAILS.append(msg)


def stop_if_failed():
    if FAILS:
        print('STOP: %d check(s) failed; no document written.' % len(FAILS))
        for f in FAILS:
            print('  FAIL: ' + f)
        sys.exit(1)


# ====================================================================== source readers
_CSV_CACHE = {}


def csv_records(path):
    """{physical start line: {column: raw string}} read with the csv module (not pandas)."""
    if path not in _CSV_CACHE:
        recs = {}
        with open(path, encoding='utf-8-sig', newline='') as f:
            rd = csv.reader(f)
            header = next(rd)
            end = rd.line_num
            for rec in rd:
                start = end + 1
                end = rd.line_num
                recs[start] = dict(zip(header, rec))
        _CSV_CACHE[path] = recs
    return _CSV_CACHE[path]


def load(path):
    """pandas frame of a committed CSV plus `_line`, the physical start line of each record."""
    df = pd.read_csv(path, dtype=str, keep_default_na=False, encoding='utf-8-sig')
    lines = sorted(csv_records(path))
    if len(lines) != len(df):
        fail(f'{path}: pandas read {len(df)} rows, csv module {len(lines)}')
        stop_if_failed()
    df['_line'] = lines
    return df


def text_lines(path):
    return Path(path).read_text(encoding='utf-8').split('\n')


class Ref:
    """Where a value lives. kind: csv | json | text | count."""

    def __init__(self, kind, path, line=None, col=None, part=None, rx=None, key=None,
                 value=None, upto=None):
        self.kind, self.path, self.line, self.col = kind, path, line, col
        self.part, self.rx, self.key, self.value, self.upto = part, rx, key, value, upto

    def raw(self):
        """Re-read the raw source string independently."""
        if self.kind == 'csv':
            rec = csv_records(self.path).get(self.line)
            if rec is None or self.col not in rec:
                raise KeyError(f'{self.path}:{self.line} has no column {self.col}')
            s = rec[self.col]
        elif self.kind == 'json':
            s = str(json.loads(Path(self.path).read_text(encoding='utf-8'))[self.key])
        elif self.kind == 'text':
            lines = text_lines(self.path)
            s = ' '.join(x.strip() for x in lines[self.line - 1:(self.upto or self.line)])
        elif self.kind == 'count':
            s = str(sum(1 for r in csv_records(self.path).values() if r[self.col] == self.value))
        else:
            raise ValueError(self.kind)
        if self.rx is not None:
            m = re.search(self.rx, s)
            if not m:
                raise KeyError(f'{self.where()}: pattern {self.rx!r} not found')
            s = m.group(1)
        if self.part is not None:
            nums = re.findall(r'-?\d+(?:\.\d+)?', s)
            s = nums[self.part]
        return s

    def where(self):
        if self.kind == 'csv':
            return f'{self.path}:{self.line} [{self.col}]'
        if self.kind == 'json':
            n = next((i for i, x in enumerate(text_lines(self.path), 1) if f'"{self.key}"' in x), '?')
            return f'{self.path}:{n} ["{self.key}"]'
        if self.kind == 'text':
            if self.rx is not None and self.upto and self.upto != self.line:
                # the line on which the matched value starts
                lines = text_lines(self.path)[self.line - 1:self.upto]
                joined, starts = '', []
                for x in lines:
                    starts.append(len(joined))
                    joined += x.strip() + ' '
                m = re.search(self.rx, joined)
                if m:
                    k = max(i for i, st in enumerate(starts) if st <= m.start(1))
                    return f'{self.path}:{self.line + k}'
            rng = f'{self.line}' + (f'-{self.upto}' if self.upto and self.upto != self.line else '')
            return f'{self.path}:{rng}'
        return f'{self.path} [count of {self.col} == {self.value}]'


def R(df, i, col, **kw):
    """Ref to row i (positional) of a frame loaded with load()."""
    return Ref('csv', df.attrs['path'], int(df.iloc[i]['_line']), col, **kw)


def L(path):
    df = load(path)
    df.attrs['path'] = path
    return df


# ====================================================================== formatters
def _minus(s):
    return s.replace('-', MINUS)


def _q(v, dp, scale=1.0):
    """Round half up on the decimal value (no binary-float ties): Decimal(repr(v)) * scale."""
    d = Decimal(repr(float(v))) * Decimal(repr(float(scale)))
    return d.quantize(Decimal(1).scaleb(-dp), rounding=ROUND_HALF_UP)


def f_int(v):
    d = _q(v, 0)
    return _minus(f'{int(d):,}') if d != 0 else '0'


def f_dp(dp, scale=1.0):
    def f(v):
        d = _q(v, dp, scale)
        s = f'{d:.{dp}f}'
        if re.fullmatch(r'-0\.0*', s):
            s = s[1:]
        return _minus(s)
    f.scale, f.dp = scale, dp
    return f


def f_nolead(dp):
    def f(v):
        d = _q(v, dp)
        s = f'{abs(d):.{dp}f}'
        if s.startswith('0.'):
            s = s[1:]
        return (MINUS if d < 0 else '') + s
    f.scale, f.dp = 1.0, dp
    return f


def f_p(v):
    x = float(v)
    if _q(x, 3) < Decimal('0.001'):
        return '<' + NBSP + '.001'
    return f_nolead(3)(x)


f_p.scale, f_p.dp = 1.0, 3
f_int.scale, f_int.dp = 1.0, 0
PP2 = f_dp(2, 100.0)       # proportion -> percentage points, 2 dp
PCT1 = f_dp(1, 100.0)      # share -> percent, 1 dp
D1, D2, D3 = f_dp(1), f_dp(2), f_dp(3)
K3 = f_nolead(3)


def f_yn(v):
    return {'1': 'Y', '0': 'N'}[str(v)]


def f_date(v):
    return str(v)[:10]


def f_longdate(v):
    d = date.fromisoformat(str(v)[:10])
    return f'{d:%B} {d.day}, {d.year}'


def f_monthyear(v):
    return str(v)


# ====================================================================== cells
CELLS = []   # every data cell, for the check file


class Cell:
    """A displayed value tied to its source.

    num:  display = fmt(value); value comes from ref (re-read and re-formatted at check time).
    text: display = transform(raw string).
    arith: display = fmt(func(*values of refs)); labelled ARITH.
    comp: a template whose slots are other cells.
    """

    def __init__(self, display, kind, refs=(), fmt=None, func=None, desc='', parts=(),
                 template=None, numeric=True):
        self.display, self.kind, self.refs, self.fmt = display, kind, list(refs), fmt
        self.func, self.desc, self.parts, self.template = func, desc, list(parts), template
        self.numeric = numeric
        self.table = self.panel = self.row = self.col = ''

    def __str__(self):
        return self.display


def num(ref, fmt, value):
    """value: the pandas-read value used for display; ref is re-read at check time."""
    c = Cell(fmt(value), 'num', [ref], fmt=fmt)
    CELLS.append(c)
    return c


def txt(ref, value, transform=str, numeric=False):
    c = Cell(transform(value), 'text', [ref], fmt=transform, numeric=numeric)
    CELLS.append(c)
    return c


def arith(refs, func, fmt, desc, values):
    c = Cell(fmt(func(*values)), 'arith', refs, fmt=fmt, func=func, desc=desc)
    CELLS.append(c)
    return c


def comp(template, *parts, numeric=True):
    """Template with {} slots filled by cells; the composite itself is not a separate check row."""
    disp = template.format(*[p.display for p in parts])
    return Cell(disp, 'comp', parts=parts, template=template, numeric=numeric)


def share(nref, nval, dref, dval, desc, emitted=None):
    """Percent from a count and its denominator (ARITH); the emitted 4-dp share must agree."""
    c = arith([nref, dref], lambda a, b: a / b, PCT1, desc, [float(nval), float(dval)])
    if emitted not in (None, '') and abs(float(nval) / float(dval) - float(emitted)) > 5e-5:
        fail(f'{desc}: count/denominator {float(nval) / float(dval):.6f} disagrees with emitted share {emitted}')
    return c


def blank(s=DASH):
    return Cell(s, 'blank', numeric=True)


# ====================================================================== notes registry
class Note:
    """Note text built from registered values; every number in the text must be registered."""

    def __init__(self):
        self.parts, self.cells = [], []

    def __call__(self, cell):
        c = clone(cell)
        self.cells.append(c)
        return c.display

    def text(self, s):
        self.parts.append(s)

    def final(self, where):
        t = ' '.join(self.parts)
        allowed = set(CITATION_TOKENS)
        for c in self.cells:
            allowed |= set(_num_tokens(c.display))
            for cc in [c] + _all_parts(c):
                cc.table, cc.panel, cc.row, cc.col = where.split()[-1], 'note', 'note', ''
        for tok in _num_tokens(strip_names(t)):
            if tok not in allowed:
                fail(f'{where} note: number "{tok}" is not registered to a source')
        for b in BANNED_IN_NOTES:
            hit = (re.search(r'' + re.escape(b.strip()) + r's?', t) if b.strip().isalnum()
                   else b in t)
            if hit:
                fail(f'{where} note: banned token {b!r}')
        if HASH_RE.search(t):
            fail(f'{where} note: looks like a commit hash: {HASH_RE.search(t).group(0)}')
        return t


# fixed names that contain digits but are not data: table cross-references, form and item names,
# the treatment clauses, the degrees-of-freedom expression
FIXED_NAMES = [r'Tables? \d+', r'Item 5\.02', r'Form 8-K', r'Form 499', r'[Cc]lause \d', r'G − 1']


def strip_names(s):
    for rx in FIXED_NAMES:
        s = re.sub(rx, ' ', s)
    return s


def _all_parts(c):
    out = []
    for p in getattr(c, 'parts', []):
        out += [p] + _all_parts(p)
    return out


def clone(cell):
    if cell.kind == 'blank':
        return cell
    if cell.kind == 'comp':
        return comp(cell.template, *[clone(p) for p in cell.parts], numeric=cell.numeric)
    c = Cell(cell.display, cell.kind, cell.refs, fmt=cell.fmt, func=cell.func, desc=cell.desc,
             numeric=cell.numeric)
    CELLS.append(c)
    return c


def _num_tokens(s):
    s = s.replace(MINUS, '-')
    return [m.rstrip('.,') for m in re.findall(r'(?<![\w.])\.?\d[\d,]*(?:\.\d+)?', s)]


# ====================================================================== table assembly
TABLES = []


def table(new, title, panels, note_text):
    """panels: list of (panel title or '', header, rows). rows: list of lists of Cell/str."""
    where = f'Table {new}'
    typed = lambda s: re.search(r'(?<![A-Za-z])\d', strip_names(str(s)))
    if typed(title):
        fail(f'{where}: title contains a digit: {title!r}')
    for pt, header, rows in panels:
        if typed(pt):
            fail(f'{where}: panel title contains a digit: {pt!r}')
        for r in rows:
            if isinstance(r, tuple) and r[0] == 'SPAN':
                for cc in [r[1]] + _all_parts(r[1]):
                    cc.table, cc.panel, cc.row, cc.col = new, pt or '(single panel)', r[2], 'quoted text'
                continue
            if len(r) != len(header):
                fail(f'{where} {pt}: row has {len(r)} cells, header {len(header)}')
            for j, c in enumerate(r):
                if isinstance(c, Cell):
                    for cc in [c] + _all_parts(c):
                        cc.table, cc.panel = new, pt or '(single panel)'
                        cc.row = str(r[0])
                        cc.col = header[j]
                elif typed(c):
                    fail(f'{where} {pt}: label cell contains a digit (typed number?): {c!r}')
    TABLES.append(dict(new=new, title=title, panels=panels, note=note_text))


def by(df, **eq):
    m = pd.Series(True, index=df.index)
    for k, v in eq.items():
        m &= df[k] == v
    out = df[m]
    if len(out) != 1:
        fail(f'{df.attrs.get("path")}: {eq} matched {len(out)} rows, expected 1')
        stop_if_failed()
    return out.index[0]


def pos(df, idx):
    return df.index.get_loc(idx)


# ====================================================================== load sources
LEDG = L(f'{V4}/e_ledger.csv')
ATTR = L(f'{Q3}/attrition.csv')
DC = L(f'{APP}/descriptive_counts.csv')
T02 = L(f'{Q4}/table02.csv')
T03 = L(f'{Q4}/table03.csv')
T04 = L(f'{Q4}/table04.csv')
T05 = L(f'{Q4}/table05.csv')
T06 = L(f'{Q4}/table06.csv')
T08 = L(f'{Q4}/table08.csv')
T11 = L(f'{Q4}/table11.csv')
LAD = L(f'{V4}/f1_ladder.csv')
SED = L(f'{V4}/f1_se_diagnostics.csv')
AME = L(f'{V4}/f1_logit_ame.csv')
LOGD = L(f'{Q4}/c_logit_diagnostics.csv')
BCC = L(f'{Q4}/b_control_coefficients.csv')
T07 = L(f'{Q4}/table07.csv')
PLA = L(f'{V4}/f4_placebo.csv')
SEN = L(f'{V4}/f3_sensitivities.csv')
ITS = L(f'{V4}/i_tests.csv')
SIC = L(f'{V4}/f3_sic2_cells.csv')
F5 = L(f'{V4}/f5_ceo.csv')
LOCO = L(f'{V4}/f3_loco.csv')
VS = L(f'{V4}/f1_cv3_variance_shares.csv')
OVL = L(f'{V4}/239_v3_overlap_sensitivity.csv')
C2D = L(f'{V4}/c2_departure_events.csv')
C2P = L(f'{V4}/c2_person_rows.csv')
T15 = L(f'{APP}/supp_table15_tmobile_departures.csv')
CANON = L('Data/processed/rebuild_v4/CANONICAL_V4.csv')
S2 = 'Data/processed/rebuild/stage2_signed.csv'
KJ = f'{V4}/constants_essay3_v4.json'
K = json.loads(Path(KJ).read_text(encoding='utf-8'))
PLAN = f'{V4}/ANALYSIS_PLAN_V4.md'
TXT = f'{Q4}/tmobile_502_text.md'
S224 = 'scripts/224_essay3_v4_sample_e.py'
APPX = f'{APP}/ESSAY3_APPENDIX.md'


def kref(key):
    return Ref('json', KJ, key=key)


def kc(key, fmt=f_int):
    return num(kref(key), fmt, K[key])


def line_of(path, pattern):
    """Physical line (1-based) of the first line matching pattern; stops if none or ambiguous."""
    hits = [i for i, x in enumerate(text_lines(path), 1) if re.search(pattern, x)]
    if len(hits) != 1:
        fail(f'{path}: pattern {pattern!r} matched {len(hits)} lines, expected 1')
        stop_if_failed()
    return hits[0]


def tref(path, pattern, rx, upto_offset=0):
    n = line_of(path, pattern)
    return Ref('text', path, n, rx=rx, upto=n + upto_offset if upto_offset else None)


def tcell(path, pattern, rx, fmt=f_int, transform=None, upto_offset=0):
    r = tref(path, pattern, rx, upto_offset)
    v = r.raw()
    if transform is not None:
        return txt(r, v, transform, numeric=False)
    return num(r, fmt, v)


def dcv(key, fmt=f_int):
    i = by(DC, key=key)
    return num(R(DC, pos(DC, i), 'value'), fmt, DC.loc[i, 'value'])


def dct(key, transform=str):
    i = by(DC, key=key)
    return txt(R(DC, pos(DC, i), 'value'), DC.loc[i, 'value'], transform)


WINDOWS = list(LAD['window'])


def win_cell(df, i, col='window'):
    return num(R(df, i, col), f_int, df.iloc[i][col])


# ====================================================================== TABLE 1
def table_1():
    STEP = [('PRC notification records', 'Privacy Rights Clearinghouse notification records'),
            ('Gate 1: signed parent CIK', 'Records resolved to a parent CIK'),
            ('Stage 3: CIK+date firm-day events', 'Firm-day events'),
            ('Gate 2 adjacency collapse', 'After merging rolling campaigns'),
            ('Stage 4/5 canonical events', 'Breach events after equity re-parenting'),
            ('CRSP data', 'Point-in-time security link to CRSP'),
            ('Compustat covariates', 'Compustat fiscal year within the covariate window'),
            ('Fully observed outcome window', 'Outcome window fully observed'),
            ('Outcome-data requirement', 'Form 8-K activity requirement'),
            ('Prior 12-month market-adjusted return', 'Prior-year daily returns (analysis sample)')]
    cols = ['N', 'treated', 'control', 'treated_parent_ciks', 'pre_rule_treated', 'pre_rule_control']
    rows = []
    for i in range(len(LEDG)):
        step = LEDG.iloc[i]['step']
        lab = [b for a, b in STEP if step.startswith(a)]
        if len(lab) != 1:
            fail(f'Table 1: ledger step without a reader label: {step!r}')
            continue
        r = [lab[0]]
        for c in cols:
            v = LEDG.iloc[i][c]
            r.append(num(R(LEDG, i, c), f_int, v) if v != '' else blank(''))
        rows.append(r)
        if step.startswith('CRSP data'):
            for lab2, key in [('    Rejected by the identity check', 'identity-gate rejection'),
                              ('    No acceptable security link', 'no acceptable CUSIP')]:
                j = pos(ATTR, ATTR.index[ATTR['step'].str.contains(key, regex=False)][0])
                sub = [lab2]
                for c in ['N', 'treated', 'control']:
                    sub.append(num(R(ATTR, j, c), f_int, ATTR.iloc[j][c]))
                rows.append(sub + [blank('')] * 3)
    hdr = ['Step', 'N', 'Treated events', 'Control events', 'Treated parent CIKs',
           'Pre-rule treated', 'Pre-rule control']
    # Panel B: record resolution grades, counted from the signed resolution file
    LABEL = {'VERIFIED': 'Verified', 'VERIFIED-GATE1': 'Verified at the review stage',
             'VERIFIED-REASONING': 'Verified by reasoning', 'ADJUDICATED': 'Adjudicated',
             'AMBIGUOUS': 'Unresolved ambiguity',
             'EXCLUDED-UNRESOLVED': 'No matching registrant',
             'EXCLUDED-PRIVATE': 'Private company',
             'EXCLUDED-PRIVATE-WINDOW': 'Private during the breach window',
             'EXCLUDED-PRE-IPO': 'Not yet public', 'EXCLUDED-NO-US-LISTING': 'No U.S. listing'}
    s2 = pd.read_csv(S2, usecols=['final_grade'], dtype=str)
    vc = s2['final_grade'].value_counts()
    rows_b, grade_cells = [], []
    for g, n in vc.items():
        if g not in LABEL:
            fail(f'Table 1 Panel B: grade {g!r} has no reader label')
            continue
        c = num(Ref('count', S2, col='final_grade', value=g), f_int, n)
        grade_cells.append(c)
        rows_b.append([LABEL[g], c])
    tot = arith([c.refs[0] for c in grade_cells], lambda *v: sum(v), f_int,
                'sum of the grade counts', [float(c.display.replace(',', '')) for c in grade_cells])
    rows_b.append(['Total', tot])
    app = text_lines(APPX)
    # note
    n = Note()
    first_n = num(R(LEDG, 0, 'N'), f_int, LEDG.iloc[0]['N'])
    rule = tref(S224, r"^RULE = pd\.Timestamp", r"'(\d{4}-\d\d-\d\d)'")
    rule_c = txt(rule, rule.raw(), f_longdate)
    days550 = tcell(PLAN, r'550-day', r'(\d+)-day')
    ret150 = tcell(PLAN, r'≥150 daily returns', r'≥(\d+) daily')
    li8k = pos(LEDG, LEDG.index[LEDG['step'].str.startswith('Outcome-data requirement')][0])
    pre8k = num(R(LEDG, li8k, 'step', rx=r't0-(\d+)d'), f_int, re.search(r't0-(\d+)d', LEDG.iloc[li8k]['step']).group(1))
    post8k = num(R(LEDG, li8k, 'step', rx=r't0\+(\d+)d'), f_int, re.search(r't0\+(\d+)d', LEDG.iloc[li8k]['step']).group(1))
    i_crsp = pos(LEDG, LEDG.index[LEDG['step'].str.startswith('CRSP data')][0])
    i_can = i_crsp - 1
    lost = arith([R(LEDG, i_can, 'N'), R(LEDG, i_crsp, 'N')], lambda a, b: a - b, f_int,
                 'canonical events minus CRSP-linked events',
                 [float(LEDG.iloc[i_can]['N']), float(LEDG.iloc[i_crsp]['N'])])
    n.text('Panel A follows the Privacy Rights Clearinghouse notification records to the analysis sample.')
    n.text('The first four rows count records or firm-day events before treatment is assigned, so their '
           'treatment columns are blank; from the breach events down, each row counts events and splits them by '
           'treatment. A firm-day event collects the records of one parent CIK on one breach date, and a rolling '
           'campaign of the same breach type over consecutive days is merged into one event. Breach events then '
           'follow equity re-parenting, which assigns each event to the parent that held the equity on the breach '
           'date.')
    n.text(f'Records per breach event have a mean of {n(dcv("records_per_event_mean", D2))} and a maximum of '
           f'{n(dcv("records_per_event_max"))} ({n(dct("records_per_event_max_org"))}, '
           f'{n(dct("records_per_event_max_date"))}).')
    n.text('The security link is point-in-time: a CIK is linked to the CRSP security valid on the breach date, and a '
           'link is rejected by the identity check when the CRSP name on that date does not match the breached '
           f'organization. The two indented rows divide the {n(lost)} events lost at that step.')
    n.text('Covariates come from the last Compustat fiscal year ending before the breach and no more than '
           f'{n(days550)} days earlier. An outcome window is fully observed when the outcome filer was still filing '
           'when the longest window closed. The Form 8-K activity requirement asks for at least one Form 8-K from '
           f'the outcome filer between {n(pre8k)} days before and {n(post8k)} days after notification. The analysis '
           f'sample requires at least {n(ret150)} daily returns in the year before notification.')
    n.text(f'Treated parent CIKs counts parent CIKs with at least one treated event. Pre-rule events were breached '
           f'before {n(rule_c)}, the effective date of the breach-notification rule for telecommunications carriers '
           '(47 C.F.R. § 64.2011); they stay in the sample.')
    n.text(f'Panel B gives the resolution grade of each of the {n(first_n)} notification records. Records verified '
           'directly, at the review stage, by reasoning, or by adjudication carry a parent CIK; the other grades are '
           'excluded.')
    table(1, 'Sample Construction From Notification Records to the Analysis Sample',
          [('Attrition from records to the analysis sample', hdr, rows),
           ('Resolution grades of the notification records', ['Resolution grade', 'Records'], rows_b)],
          n.final('Table 1'))
    # Panel B against the appendix of record (same counts, different reader)
    blk = '\n'.join(app)
    m = re.search(r'\| Total \| ([\d,]+) \|', blk.split('Record resolution grades', 1)[1])
    if not m or m.group(1) != tot.display:
        fail('Table 1 Panel B total differs from the appendix of record')


# ====================================================================== TABLE 2
def table_2():
    rows, c1s, c2s, tts, ccs = [], [], [], [], []
    for i in range(len(T02)):
        r = T02.iloc[i]
        cik = txt(R(T02, i, 'final_cik'), r['final_cik'], str, numeric=True)
        name = txt(R(T02, i, 'org_name'), r['org_name'])
        a = num(R(T02, i, 'treated_events_clause1'), f_int, r['treated_events_clause1'])
        b = num(R(T02, i, 'treated_events_clause2'), f_int, r['treated_events_clause2'])
        t = num(R(T02, i, 'treated_events'), f_int, r['treated_events'])
        cc = num(R(T02, i, 'control_events_same_cik'), f_int, r['control_events_same_cik'])
        if int(r['treated_events_clause1']) + int(r['treated_events_clause2']) != int(r['treated_events']):
            fail(f'Table 2: clause counts do not sum for CIK {r["final_cik"]}')
        c1s.append(a); c2s.append(b); tts.append(t); ccs.append(cc)
        rows.append([cik, name, a, b, t, cc])

    def colsum(cells, col):
        return arith([c.refs[0] for c in cells], lambda *v: sum(v), f_int, f'sum of {col}',
                     [float(c.display) for c in cells])
    rows.append(['Total', blank(''), colsum(c1s, 'clause 1'), colsum(c2s, 'clause 2'),
                 colsum(tts, 'treated'), colsum(ccs, 'control on treated CIKs')])
    if rows[-1][4].display != str(K['treated']):
        fail('Table 2: treated total differs from the constants')
    hdr = ['CIK', 'Name', 'Clause 1 events', 'Clause 2 events', 'Treated events', 'Control events on the same CIK']

    # Panel B: cluster structure
    lad0 = 0
    tm_i = int(T02['treated_events'].astype(int).idxmax())
    tm_p = pos(T02, tm_i)
    fam = T02['corporate_family_cik']
    sp_idx = T02.index[(fam == T02.loc[tm_i, 'final_cik']) & (T02['final_cik'] != T02.loc[tm_i, 'final_cik'])]
    if len(sp_idx) != 1:
        fail('Table 2: expected one other CIK in the largest treated parent\'s corporate family')
        stop_if_failed()
    sp_p = pos(T02, sp_idx[0])
    tm_n = num(R(T02, tm_p, 'treated_events'), f_int, T02.iloc[tm_p]['treated_events'])
    sp_n = num(R(T02, sp_p, 'treated_events'), f_int, T02.iloc[sp_p]['treated_events'])
    ntr = kc('treated')
    tm_pct = arith([tm_n.refs[0], kref('treated')], lambda a, b: a / b, PCT1, 'T-Mobile treated events / treated',
                   [float(tm_n.display), float(K['treated'])])
    both = arith([tm_n.refs[0], sp_n.refs[0]], lambda a, b: a + b, f_int, 'T-Mobile + Sprint treated events',
                 [float(tm_n.display), float(sp_n.display)])
    both_pct = arith([tm_n.refs[0], sp_n.refs[0], kref('treated')], lambda a, b, c: (a + b) / c, PCT1,
                     '(T-Mobile + Sprint) / treated',
                     [float(tm_n.display), float(sp_n.display), float(K['treated'])])
    mixed = [txt(R(T02, i, 'org_name'), T02.iloc[i]['org_name'])
             for i in range(len(T02)) if int(T02.iloc[i]['control_events_same_cik']) > 0]
    rows_b = [
        ['Parent CIKs (G)', num(R(LAD, lad0, 'G'), f_int, LAD.iloc[lad0]['G'])],
        ['Clusters with a treated event (G1)', num(R(LAD, lad0, 'G1'), f_int, LAD.iloc[lad0]['G1'])],
        ['Effective number of clusters (G*)', num(R(LAD, lad0, 'G_star'), D1, LAD.iloc[lad0]['G_star'])],
        ['Coefficient of variation of cluster size', num(R(LAD, lad0, 'cluster_size_cv'), D3,
                                                         LAD.iloc[lad0]['cluster_size_cv'])],
        ['Single-event clusters', dcv('singleton_clusters')],
        ['Largest cluster', dct('largest_cluster_name')],
        ['Largest cluster, events (share of all events)',
         comp('{} ({}%)', dcv('largest_cluster_events'), dcv('largest_cluster_share', D1))],
        ['Clusters with both treated and control events', comp('; '.join(['{}'] * len(mixed)), *mixed,
                                                               numeric=False)],
        [comp('{} share of treated events', txt(R(T02, tm_p, 'org_name'), T02.iloc[tm_p]['org_name']),
              numeric=False), comp('{} of {} ({}%)', tm_n, ntr, tm_pct)],
        [comp('{} and {} share of treated events', txt(R(T02, tm_p, 'org_name'), T02.iloc[tm_p]['org_name']),
              txt(R(T02, sp_p, 'org_name'), T02.iloc[sp_p]['org_name']), numeric=False),
         comp('{} of {} ({}%)', both, ntr, both_pct)]]
    # note
    n = Note()
    k1 = [i for i in range(len(T02)) if int(T02.iloc[i]['treated_events_clause1']) > 0]
    k2 = [i for i in range(len(T02)) if int(T02.iloc[i]['treated_events_clause2']) > 0]
    kb = [i for i in k1 if i in k2]
    cnt = lambda idx, d: arith([R(T02, i, 'final_cik') for i in idx] or [R(T02, 0, 'final_cik')],
                               lambda *v: len(idx), f_int, d, [0] * max(1, len(idx)))
    fam_n = num(R(LEDG, pos(LEDG, LEDG.index[LEDG['step'].str.startswith('Prior 12-month')][0]),
                  'treated_corporate_families'), f_int,
                LEDG.loc[LEDG['step'].str.startswith('Prior 12-month'), 'treated_corporate_families'].iloc[0])
    dish = CANON[CANON['treatment_evidence'].str.contains('date-conditional', regex=False)]
    if dish['final_cik'].nunique() != 1:
        fail('Table 2: expected one parent CIK under the date-conditional rule')
        stop_if_failed()
    d0 = dish.index[0]
    dref = Ref('csv', CANON.attrs['path'], int(CANON.loc[d0, '_line']), 'treatment_evidence',
               rx=r'from the (\d{4}-\d\d-\d\d)')
    ddate = txt(dref, dref.raw(), f_longdate)
    dates_ok = all(str(x)[:10] >= dref.raw() for x in dish['breach_date'])
    if not dates_ok:
        fail('Table 2: a date-conditional treated event precedes the condition date')
    dish_row = pos(T02, by(T02, final_cik=dish['final_cik'].iloc[0]))
    dish_name = txt(R(T02, dish_row, 'org_name'), T02.iloc[dish_row]['org_name'])
    dish_n = num(R(T02, dish_row, 'treated_events'), f_int, T02.iloc[dish_row]['treated_events'])
    tm_name = txt(R(T02, tm_p, 'org_name'), T02.iloc[tm_p]['org_name'])
    sp_name = txt(R(T02, sp_p, 'org_name'), T02.iloc[sp_p]['org_name'])
    both_names = '; '.join(n(txt(R(T02, i, 'org_name'), T02.iloc[i]['org_name'])) for i in kb)
    n.text('Panel A lists every parent CIK with a treated event. A parent CIK is treated when it, or a company it '
           'holds, appears in the FCC Form 499 filer registry and the registration covers the breach date. Clause 1 '
           'is a direct registry match on the company name; clause 2 is an adjudicated holding-company or '
           'parent-brand relationship to a registered filer. Control events on the same CIK are events of a treated '
           'parent that the rule does not treat.')
    n.text(f'Clause 1 events occur at {n(cnt(k1, "CIKs with clause 1 events"))} CIKs and clause 2 events at '
           f'{n(cnt(k2, "CIKs with clause 2 events"))}; {n(cnt(kb, "CIKs with both"))} CIKs have both '
           f'({both_names}).')
    n.text(f'{n(dish_name)} is treated only for breaches on or after {n(ddate)}, the date it became a '
           f'facilities-based wireless carrier; its {n(dish_n)} events all fall after that date.')
    n.text(f'{n(tm_name)} and {n(sp_name)} are separate parent CIKs and separate clusters; counted as corporate '
           f'families, the treated parents number {n(fam_n)}.')
    n.text('In Panel B, G is the number of parent-CIK clusters, G1 the number with a treated event, and G* the '
           'effective number of clusters for the treatment coefficient (Carter, Schnepel and Steigerwald 2017), '
           'which falls as treated events concentrate in a few clusters. Standard errors throughout cluster on '
           'parent CIK.')
    table(2, 'Treated Parent CIKs and Cluster Structure',
          [('Treated parent CIKs by treatment clause', hdr, rows),
           ('Cluster structure', ['Cluster statistic', 'Value'], rows_b)], n.final('Table 2'))


# ====================================================================== TABLE 3
def table_3():
    rows, tn, cn = [], [], []
    for i in range(len(T03)):
        r = T03.iloc[i]
        a = num(R(T03, i, 'treated_events'), f_int, r['treated_events'])
        b = num(R(T03, i, 'control_events'), f_int, r['control_events'])
        tn.append(a); cn.append(b)
        rows.append([txt(R(T03, i, 'breach_type'), r['breach_type']), a,
                     share(R(T03, i, 'treated_events'), r['treated_events'], kref('treated'), K['treated'],
                           'treated events of this type / treated events', r['treated_share']), b,
                     share(R(T03, i, 'control_events'), r['control_events'], kref('control'), K['control'],
                           'control events of this type / control events', r['control_share'])])
    ts = arith([c.refs[0] for c in tn], lambda *v: sum(v), f_int, 'sum of treated counts',
               [float(c.display) for c in tn])
    cs = arith([c.refs[0] for c in cn], lambda *v: sum(v), f_int, 'sum of control counts',
               [float(c.display) for c in cn])
    tp = arith([c.refs[0] for c in tn], lambda *v: sum(v) / sum(v), PCT1, 'treated counts / treated total',
               [float(c.display) for c in tn])
    cp = arith([c.refs[0] for c in cn], lambda *v: sum(v) / sum(v), PCT1, 'control counts / control total',
               [float(c.display) for c in cn])
    if ts.display != str(K['treated']) or cs.display != str(K['control']):
        fail('Table 3: group totals differ from the constants')
    rows.append(['Total', ts, tp, cs, cp])
    n = Note()
    n.text(f'Sample: the {n(kc("N"))} events of the analysis sample, {n(kc("treated"))} treated and '
           f'{n(kc("control"))} control. Breach types are the Privacy Rights Clearinghouse codes: HACK, hacking or '
           'malware; INSD, insider; PHYS, physical records; PORT, portable device; DISC, unintended disclosure. A '
           'combined code such as HACK+INSD marks an event that merges records of more than one type. Percentages '
           'are column percentages within each group. No test is performed.')
    table(3, 'Breach Type by Treatment Group',
          [('', ['Breach type', 'Treated n', 'Treated %', 'Control n', 'Control %'], rows)], n.final('Table 3'))


# ====================================================================== TABLE 4
def table_4():
    VAR = [('prior_breaches_1yr', 'Prior breaches in the past year', D2),
           ('health_breach', 'Health information breached', D3),
           ('firm_size_log', 'Firm size (log total assets)', D2),
           ('leverage', 'Leverage (total liabilities / total assets)', D3),
           ('roa', 'Return on assets (net income / total assets)', D3),
           ('baseline_exec_rate_py_rd', 'Baseline executive departures per year', D2),
           ('prior12m_mktadj_ret_rd', 'Prior-year market-adjusted return', D3)]
    rows = []
    for v, lab, f in VAR:
        it = pos(T04, by(T04, part='C3', group='treated', variable=v))
        ic = pos(T04, by(T04, part='C3', group='control', variable=v))
        rows.append([lab,
                     comp('{} ({})', num(R(T04, it, 'mean'), f, T04.iloc[it]['mean']),
                          num(R(T04, it, 'sd'), f, T04.iloc[it]['sd'])),
                     comp('{} ({})', num(R(T04, ic, 'mean'), f, T04.iloc[ic]['mean']),
                          num(R(T04, ic, 'sd'), f, T04.iloc[ic]['sd'])),
                     num(R(T04, it, 'std_diff'), D2, T04.iloc[it]['std_diff'])])
    it = pos(T04, by(T04, part='C3', group='treated', variable='firm_size_log'))
    ic = pos(T04, by(T04, part='C3', group='control', variable='firm_size_log'))
    rng = lambda i: comp('[{}, {}]', num(R(T04, i, 'min'), D2, T04.iloc[i]['min']),
                         num(R(T04, i, 'max'), D2, T04.iloc[i]['max']))
    rows_b = [['Range of log total assets, treated', rng(it)],
              ['Range of log total assets, control', rng(ic)],
              ['Control events inside the treated range',
               comp('{} of {} ({}%)', dcv('control_in_treated_range_n'), dcv('control_in_treated_range_denom'),
                    dcv('control_in_treated_range_pct', D1))],
              ['Treated events inside the control range',
               comp('{} of {} ({}%)', dcv('treated_in_control_range_n'), dcv('treated_in_control_range_denom'),
                    dcv('treated_in_control_range_pct', D1))]]
    at = pos(T04, by(T04, part='C2', group='treated'))
    ac = pos(T04, by(T04, part='C2', group='control'))
    def sh(i, ncol, scol):
        return comp('{}% ({})', share(R(T04, i, ncol), T04.iloc[i][ncol], R(T04, i, 'n'), T04.iloc[i]['n'],
                                      f'{ncol} / group events', T04.iloc[i][scol]),
                    num(R(T04, i, ncol), f_int, T04.iloc[i][ncol]))
    rows_c = [
        ['Breach date equals notification date', sh(at, 'same_day', 'same_day_share'),
         sh(ac, 'same_day', 'same_day_share')],
        ['Days from breach to notification, median',
         num(R(T04, at, 'lag_median'), f_int, T04.iloc[at]['lag_median']),
         num(R(T04, ac, 'lag_median'), f_int, T04.iloc[ac]['lag_median'])],
        ['Days from breach to notification, interquartile range',
         comp('[{}, {}]', num(R(T04, at, 'lag_q25'), f_int, T04.iloc[at]['lag_q25']),
              num(R(T04, at, 'lag_q75'), D1 if float(T04.iloc[at]['lag_q75']) % 1 else f_int, T04.iloc[at]['lag_q75'])),
         comp('[{}, {}]', num(R(T04, ac, 'lag_q25'), f_int, T04.iloc[ac]['lag_q25']),
              num(R(T04, ac, 'lag_q75'), D1 if float(T04.iloc[ac]['lag_q75']) % 1 else f_int, T04.iloc[ac]['lag_q75']))],
        [comp('Breach-anchored {}-day window closes before notification', win_cell(LAD, len(LAD) - 1),
              numeric=False), sh(at, 'bd180_before_rd', 'bd180_share'), sh(ac, 'bd180_before_rd', 'bd180_share')]]
    n = Note()
    n.text(f'Sample: the {n(kc("N"))} events of the analysis sample, {n(kc("treated"))} treated and '
           f'{n(kc("control"))} control. Panel A reports means with standard deviations in parentheses. Prior '
           'breaches counts the parent\'s other breach events in the year before the breach. Health information '
           'breached equals one when any source record reports medical or health information. Firm size, leverage and '
           'return on assets come from the last fiscal year ending before the breach. The baseline rate is the '
           'parent\'s disclosed executive departures per year over the period from two years to six months before '
           'notification. The prior-year return is the firm\'s buy-and-hold return over the year before notification '
           'minus the CRSP value-weighted index return. The standardized difference is the treated mean minus the '
           'control mean, divided by the pooled standard deviation.')
    n.text('Panel B compares the ranges of log total assets: the imbalance in firm size is a shift in means within '
           'a well-overlapping distribution, not a failure of common support.')
    n.text('Panel C compares the breach date with the notification date. The last row gives the share of events '
           'whose longest outcome window, if it started at the breach date, would close before notification. No '
           'balance test is performed.')
    table(4, 'Covariate Balance, Common Support, and Date Anchors',
          [('Covariates', ['Covariate', 'Treated M (SD)', 'Control M (SD)', 'Standardized difference'], rows),
           ('Common support in firm size', ['Statistic', 'Value'], rows_b),
           ('Breach and notification dates', ['Statistic', 'Treated', 'Control'], rows_c)],
          n.final('Table 4'))


# ====================================================================== TABLE 5
def _ci(df, i, col, value):
    s = df.iloc[i][col]
    if not s.startswith('['):
        return None
    lo, hi = re.findall(r'-?\d+(?:\.\d+)?', s)
    return comp('[{}, {}]', num(R(df, i, col, part=0), K3, lo), num(R(df, i, col, part=1), K3, hi))


def _pr(df, i, col, cicol):
    v = df.iloc[i][col]
    if v == '':
        return blank()
    c = num(R(df, i, col), K3, v)
    ci = _ci(df, i, cicol, None) if cicol else None
    return comp('{} {}', c, ci) if ci is not None else c


def table_5():
    RL = [('round 1', 'First round'), ('round 2', 'Second round'), ('recall audit', 'Stratified audit'),
          ('v4 final', 'Final round')]
    FL = {'exec': 'Executive', 'ceo': 'Chief executive', 'dir': 'Director only'}
    sel = []
    r1 = T05['round'].str.startswith('round 1') & (T05['variant'] == 'A') & (T05['sample'] == 'all 80')
    for f, k in [('exec_departure', 'exec'), ('ceo_departure', 'ceo'), ('director_only_departure', 'dir')]:
        sel.append(('round 1', k, T05.index[r1 & (T05['field'] == f)]))
    r2 = T05['round'].str.startswith('round 2')
    for f, k in [('exec departure (A: any)', 'exec'), ('CEO departure (A: any)', 'ceo'),
                 ('director-only departure', 'dir')]:
        sel.append(('round 2', k, T05.index[r2 & (T05['field'] == f)]))
    ra = (T05['round'].str.startswith('recall audit') & (T05['panel'] == 'agreement')
          & (T05['scoring'] == 'PRIMARY (verified)'))
    for f, k in [('exec departure (A)', 'exec'), ('CEO departure', 'ceo'), ('director-only departure', 'dir')]:
        sel.append(('recall audit', k, T05.index[ra & (T05['field'] == f)]))
    rf = T05['round'].str.startswith('v4 final')
    for f, k in [('PRIMARY (verified) | exec departure (A: any)', 'exec'),
                 ('PRIMARY (verified) | CEO departure (A: any)', 'ceo'),
                 ('PRIMARY (verified) | director-only departure', 'dir')]:
        sel.append(('v4 final', k, T05.index[rf & (T05['field'] == f)]))
    rows = []
    for rd, k, idx in sel:
        if len(idx) != 1:
            fail(f'Table 5: {rd}/{k} matched {len(idx)} rows')
            continue
        i = pos(T05, idx[0])
        r = T05.iloc[i]
        kap = num(R(T05, i, 'kappa'), K3, r['kappa']) if r['kappa'] != '' else blank()
        rows.append([dict(RL)[rd], num(R(T05, i, 'n'), f_int, r['n']), FL[k], kap,
                     _pr(T05, i, 'precision', 'precision_ci95' if r['precision_ci95'] else None),
                     _pr(T05, i, 'recall', 'recall_ci95' if r['recall_ci95'] else None)])
    rb = []
    sb = ((T05['panel'] == 'stratified recall') & (T05['field'] == 'exec departure (A)')
          & (T05['scoring'] == 'PRIMARY (verified)'))
    for st, lab in [('treated', 'Treated'), ('control', 'Control')]:
        i = pos(T05, by(T05.assign(_m=sb), _m=True, stratum=st))
        r = T05.iloc[i]
        rb.append([lab, num(R(T05, i, 'ref_Y'), f_int, r['ref_Y']), num(R(T05, i, 'tp'), f_int, r['tp']),
                   num(R(T05, i, 'fp'), f_int, r['fp']), num(R(T05, i, 'fn'), f_int, r['fn']),
                   _pr(T05, i, 'precision', 'precision_ci95'), _pr(T05, i, 'recall', 'recall_ci95')])
    n = Note()
    i1 = pos(T05, sel[0][2][0])
    ia = pos(T05, sel[6][2][0])
    ifn = pos(T05, sel[9][2][0])
    r1txt = T05.iloc[i1]['round']
    ratxt = T05.iloc[ia]['round']
    n.text('Each row compares the classifier\'s code for a filing with a reference code assigned by hand, blind to '
           'the classifier. κ is Cohen\'s kappa; precision is the share of classifier positives that the reference '
           'confirms, and recall is the share of reference positives the classifier finds. Brackets give '
           'Clopper-Pearson confidence intervals where the scoring produced them. A dash marks a statistic that '
           'is undefined because the field had no reference positives, or no positives of either kind.')
    n.text(f'The first round scored {n(num(R(T05, i1, "round", part=2), f_int, re.findall(r"[0-9]+", r1txt)[2]))} '
           f'calibration filings and {n(num(R(T05, i1, "round", part=3), f_int, re.findall(r"[0-9]+", r1txt)[3]))} '
           'random filings with an earlier classifier version. The second round scored out-of-sample filings. The '
           f'stratified audit drew {n(num(R(T05, ia, "round", part=1), f_int, re.findall(r"[0-9]+", ratxt)[1]))} '
           f'treated and {n(num(R(T05, ia, "round", part=2), f_int, re.findall(r"[0-9]+", ratxt)[2]))} control '
           f'filings; {n(num(R(T05, ia, "excluded_unclear"), f_int, T05.iloc[ia]["excluded_unclear"]))} filings whose '
           'reference code was unresolved are excluded from the executive-departure scoring. The final round scored '
           'documents the classifier had never been run on, with the reference codes fixed first.')
    n.text('Panel B splits the stratified audit by treatment group; TP, FP and FN are true positives, false '
           'positives and false negatives against the reference.')
    table(5, 'Classifier Validation',
          [('Agreement with the reference codes, by round',
            ['Round', 'Filings scored', 'Departure field', 'κ', 'Precision [95% CI]', 'Recall [95% CI]'], rows),
           ('Stratified audit of executive departures, by treatment group',
            ['Group', 'Reference departures', 'TP', 'FP', 'FN', 'Precision [95% CI]', 'Recall [95% CI]'], rb)],
          n.final('Table 5'))


# ====================================================================== TABLE 6
def table_6():
    rows, rb = [], []
    for i in range(len(T06)):
        r = T06.iloc[i]
        g = r['group']
        lab = {'treated': 'Treated', 'control': 'Control', 'POOLED': 'All events'}[g]
        w = win_cell(T06, i)
        if g != 'POOLED':
            cs = lambda c, s: comp('{} ({}%)', num(R(T06, i, c), f_int, r[c]),
                                   share(R(T06, i, c), r[c], R(T06, i, 'n'), r['n'], f'{c} / group events', r[s]))
            rows.append([w, lab, num(R(T06, i, 'n'), f_int, r['n']), cs('any_502', 'any_502_rate'),
                         cs('exec_departure', 'exec_rate'), cs('ceo_departure', 'ceo_rate'),
                         cs('director_only', 'director_rate')])
        fe = num(R(T06, i, 'filing_no_exec'), f_int, r['filing_no_exec'])
        rb.append([w, lab, fe,
                   comp('{}% ({} of {})', share(R(T06, i, 'filing_no_exec'), r['filing_no_exec'], R(T06, i, 'n'),
                                                r['n'], 'filing, no executive departure / group events',
                                                r['filing_no_exec_over_all_events']),
                        num(R(T06, i, 'filing_no_exec'), f_int, r['filing_no_exec']),
                        num(R(T06, i, 'n'), f_int, r['n'])),
                   comp('{}% ({} of {})', share(R(T06, i, 'filing_no_exec'), r['filing_no_exec'],
                                                R(T06, i, 'any_502'), r['any_502'],
                                                'filing, no executive departure / events with a filing',
                                                r['filing_no_exec_over_filers']),
                        num(R(T06, i, 'filing_no_exec'), f_int, r['filing_no_exec']),
                        num(R(T06, i, 'any_502'), f_int, r['any_502']))])
    n = Note()
    gate = tcell(PLAN, r'≥ 10 events', r'≥ (\d+) events')
    n.text(f'Sample: the {n(kc("N"))} events of the analysis sample, {n(kc("treated"))} treated and '
           f'{n(kc("control"))} control. Each window runs from the day after notification to the end of the window '
           '(a filing dated on the notification date itself is in no outcome window). Panel A counts events with at '
           'least one filing of each kind in the window; percentages are of the group\'s events. An Item 5.02 '
           'filing is any Form 8-K reporting Item 5.02, which covers appointments, elections and compensation as '
           'well as departures. An executive departure is the disclosed departure of a chief executive, president, '
           'chief financial, operating or accounting officer, or another executive officer; a chief executive '
           'departure is the subset naming the chief executive; a director-only departure is a board member who is '
           'not also an executive officer.')
    n.text('Panel B counts events whose window holds an Item 5.02 filing but no executive departure, as a share of '
           'all events and of events with a filing.')
    n.text(f'The chief executive outcome is estimated only when each group has at least {n(gate)} departures; it '
           'has fewer at every window, so its counts are descriptive.')
    table(6, 'Item 5.02 Filings and Disclosed Departures by Window',
          [('Events with each kind of filing, by window and group',
            ['Window (days)', 'Group', 'N', 'Any Item 5.02 filing', 'Executive departure',
             'Chief executive departure', 'Director-only departure'], rows),
           ('Item 5.02 filings that report no executive departure',
            ['Window (days)', 'Group', 'Filing, no executive departure', 'Share of all events',
             'Share of events with a filing'], rb)],
          n.final('Table 6'))


# ====================================================================== TABLE 7
def table_7():
    rows = []
    for i in range(len(LAD)):
        r = LAD.iloc[i]
        w = win_cell(LAD, i)
        b = lambda: num(R(LAD, i, 'coef'), PP2, r['coef'])
        ci = lambda lo, hi: comp('[{}, {}]', num(R(LAD, i, lo), PP2, r[lo]), num(R(LAD, i, hi), PP2, r[hi]))
        t7 = pos(T07, by(T07, panel='ladder (treatment)', window=r['window']))
        rows += [
            [w, 'HC3', b(), num(R(LAD, i, 'se_hc3'), PP2, r['se_hc3']), num(R(LAD, i, 'p_hc3'), f_p, r['p_hc3']),
             blank('')],
            [blank(''), 'CV1', b(), num(R(LAD, i, 'se_cv1'), PP2, r['se_cv1']),
             num(R(LAD, i, 'p_cv1'), f_p, r['p_cv1']), blank('')],
            [blank(''), 'CV3', b(), num(R(LAD, i, 'se_cv3'), PP2, r['se_cv3']),
             num(R(LAD, i, 'p_cv3'), f_p, r['p_cv3']), ci('ci_cv3_lo', 'ci_cv3_hi')],
            [blank(''), 'Wild cluster restricted bootstrap', b(), blank(''),
             num(R(LAD, i, 'p_wcr'), f_p, r['p_wcr']), ci('ci_wcr_lo', 'ci_wcr_hi')]]
        e = [blank(''), blank(''), blank('')]
        rows += [[blank(''), 'Control departure rate (%)', num(R(LAD, i, 'control_mean'), PP2, r['control_mean'])] + e,
                 [blank(''), 'MDE (pp)', num(R(LAD, i, 'mde80_cv3'), PP2, r['mde80_cv3'])] + e,
                 [blank(''), 'MDE ÷ control rate', num(R(T07, t7, 'mde_over_control'), D2,
                                                       T07.iloc[t7]['mde_over_control'])] + e]
    # Panel B: logit AMEs
    rb = []
    conv = {}
    for i in range(len(LOGD)):
        r = LOGD.iloc[i]
        w = win_cell(LOGD, i)
        conv[r['window']] = (i, r['converged'] == 'True')
        if r['converged'] == 'True':
            j = pos(AME, by(AME, window=r['window']))
            rb.append([w, num(R(AME, j, 'ame'), PP2, AME.iloc[j]['ame']),
                       num(R(AME, j, 'se_cluster'), PP2, AME.iloc[j]['se_cluster']),
                       num(R(AME, j, 'p'), f_p, AME.iloc[j]['p'])])
        else:
            rb.append([w, blank(), blank(), blank()])
    # Panel C: all terms
    TERM = {'(intercept)': 'Intercept', 'fcc_form499': 'Form 499 filer (treatment)',
            'prior_breaches_1yr': 'Prior breaches in the past year', 'health_breach': 'Health information breached',
            'firm_size_log': 'Firm size (log total assets)', 'leverage': 'Leverage', 'roa': 'Return on assets',
            'baseline_exec_rate_py_rd': 'Baseline executive departures per year',
            'prior12m_mktadj_ret_rd': 'Prior-year market-adjusted return'}
    rc = []
    for i in range(len(BCC)):
        r = BCC.iloc[i]
        rc.append([win_cell(BCC, i), TERM[r['term']], num(R(BCC, i, 'coef'), PP2, r['coef']),
                   num(R(BCC, i, 'se_cv3'), PP2, r['se_cv3']), num(R(BCC, i, 'p_cv3'), f_p, r['p_cv3'])])
    n = Note()
    df_ = num(R(BCC, 0, 'df'), f_int, BCC.iloc[0]['df'])
    nc = [i for i, ok in conv.values() if not ok]
    if len(nc) != 1:
        fail('Table 7: expected exactly one non-converged logit window')
        stop_if_failed()
    ok_w = [win_cell(LOGD, i) for i, ok in conv.values() if ok]
    ok_it = [num(R(LOGD, i, 'iterations'), f_int, LOGD.iloc[i]['iterations']) for i, ok in conv.values() if ok]
    binv = tcell(PLAN, r'^inversion at B = ', r'inversion at B = ([\d,]+)', fmt=lambda v: f_int(str(v).replace(',', '')))
    if 'Rademacher' not in text_lines(PLAN)[line_of(PLAN, r'Rademacher') - 1]:
        fail('Table 7: Rademacher weights not stated in the plan')
    alpha = tcell(PLAN, r'^\*\*MDE80\*\*', r't₍(\.\d+)₎ \+', fmt=lambda v: f_int(round((1 - float(v)) * 200)))
    power = tcell(PLAN, r'^\*\*MDE80\*\*', r'\+ t₍(\.\d+)₎', fmt=lambda v: f_int(round(float(v) * 100)))
    n.text(f'Sample: N = {n(kc("N"))} events in G = {n(kc("parent_ciks"))} parent-CIK clusters. Each model is a '
           'linear probability model of an executive departure in the window on the Form 499 indicator and the '
           'seven controls; β, standard errors, confidence intervals, the control departure rate and the minimum '
           'detectable effect (MDE) are in percentage points.')
    n.text('HC3 standard errors ignore the correlation of events within a parent CIK and are shown only because '
           'the analysis plan lists them; they are not used for inference. CV1 and CV3 standard errors are '
           'cluster-robust and clustered by parent CIK; CV3 is the jackknife version, and its p-values and '
           f'confidence intervals use the t distribution with G − 1 = {n(df_)} degrees of freedom. Bootstrap '
           'p-values and confidence intervals come from the wild cluster restricted bootstrap with Rademacher '
           f'weights, {n(num(R(LAD, 0, "B_wcr"), f_int, LAD.iloc[0]["B_wcr"]))} replications for the p-value and '
           f'{n(binv)} for the interval, which is found by test inversion; the bootstrap gives no standard error. '
           f'The MDE is the effect a two-sided test at the {n(alpha)}% level would detect with {n(power)}% power, '
           'given the CV3 standard error.')
    n.text(f'Panel B reports average marginal effects from the matching logit with cluster-robust standard '
           f'errors. The {n(win_cell(LOGD, nc[0]))}-day logit did not converge (the optimizer stopped at '
           f'{n(num(R(LOGD, nc[0], "iterations"), f_int, LOGD.iloc[nc[0]]["iterations"]))} iterations), so its '
           f'marginal effect is not reported; the {n(ok_w[0])}- and {n(ok_w[1])}-day logits converged in '
           f'{n(ok_it[0])} and {n(ok_it[1])} iterations.')
    n.text('Panel C reports every term of the linear probability model with CV3 standard errors. The control '
           f'coefficients are descriptive and are not among the {n(kc("n_tests"))} planned tests.')
    table(7, 'Primary Estimates: Inference Ladder, Minimum Detectable Effects, and Logit Check',
          [('Treatment coefficient by estimator',
            ['Window (days)', 'Estimator', 'β (pp)', 'SE (pp)', 'p', '95% CI (pp)'], rows),
           ('Logit average marginal effects',
            ['Window (days)', 'AME (pp)', 'SE (pp)', 'p'], rb),
           ('All terms of the linear probability model, CV3',
            ['Window (days)', 'Term', 'β (pp)', 'CV3 SE (pp)', 'p'], rc)],
          n.final('Table 7'))


# ====================================================================== TABLE 8
def table_8():
    r = PLA.iloc[0]
    b = lambda: num(R(PLA, 0, 'coef'), PP2, r['coef'])
    ci = lambda lo, hi: comp('[{}, {}]', num(R(PLA, 0, lo), PP2, r[lo]), num(R(PLA, 0, hi), PP2, r[hi]))
    rows = [['HC3', b(), num(R(PLA, 0, 'se_hc3'), PP2, r['se_hc3']), num(R(PLA, 0, 'p_hc3'), f_p, r['p_hc3']),
             blank('')],
            ['CV1', b(), num(R(PLA, 0, 'se_cv1'), PP2, r['se_cv1']), num(R(PLA, 0, 'p_cv1'), f_p, r['p_cv1']),
             blank('')],
            ['CV3', b(), num(R(PLA, 0, 'se_cv3'), PP2, r['se_cv3']), num(R(PLA, 0, 'p_cv3'), f_p, r['p_cv3']),
             ci('ci_cv3_lo', 'ci_cv3_hi')],
            ['Wild cluster restricted bootstrap', b(), blank(''), num(R(PLA, 0, 'p_wcr'), f_p, r['p_wcr']),
             ci('ci_wcr_lo', 'ci_wcr_hi')]]
    rb = []
    for g, lab, mcol in [('treated', 'Treated', 'treated_mean'), ('control', 'Control', 'control_mean')]:
        i = pos(T08, by(T08, panel='placebo window rate', group=g))
        rate = share(R(T08, i, 'events_with_departure'), T08.iloc[i]['events_with_departure'], R(T08, i, 'n'),
                     T08.iloc[i]['n'], 'events with a placebo-window departure / group events', T08.iloc[i]['rate'])
        if abs(float(T08.iloc[i]['events_with_departure']) / float(T08.iloc[i]['n']) - float(r[mcol])) > 5e-5:
            fail(f'Table 8: {g} placebo rate differs between the two sources')
        rb.append([lab, num(R(T08, i, 'events_with_departure'), f_int, T08.iloc[i]['events_with_departure']),
                   num(R(T08, i, 'n'), f_int, T08.iloc[i]['n']), rate])
    n = Note()
    pw = tcell(PLAN, r'F4 placebo', r'\(t0 − (\d+)d, t0\]')
    n.text(f'Sample: N = {n(kc("N"))} events in G = {n(kc("parent_ciks"))} parent-CIK clusters. The placebo '
           f'outcome is an executive departure in the {n(pw)} days ending on the notification date, notification day '
           'included, so a departure dated on the notification date is in the placebo window and in no outcome '
           'window. The model and inference are those of Table 7; β, standard errors and confidence intervals are '
           'in percentage points, and HC3 is shown but not used for inference. Panel B gives the raw share of '
           'events with a departure in the placebo window.')
    table(8, 'Pre-Disclosure Placebo',
          [('Placebo coefficient by estimator', ['Estimator', 'β (pp)', 'SE (pp)', 'p', '95% CI (pp)'], rows),
           ('Departures in the placebo window', ['Group', 'Events with a departure', 'N', 'Rate (%)'], rb)],
          n.final('Table 8'))


# ====================================================================== TABLE 9
def table_9():
    SPEC = [('year FE (reported year)', 'Notification-year fixed effects'),
            ('two-digit SIC FE', 'Two-digit SIC fixed effects'),
            ('breach_date anchor', 'Windows anchored at the breach date'),
            ('excluding pre-announced departures', 'Excluding pre-announced departures'),
            ('excluding the F2 baseline control', 'Without the baseline-rate control'),
            ('restatement-dated outcome (rs)', 'Departures dated by the restating filing'),
            ('recall-corrected, audit point estimates', 'Recall-corrected (treated {}, control {})'),
            ('recall-corrected, treated recall at CI low', 'Recall-corrected bound (treated {}, control {})'),
            ('recall-corrected, treated recall at CI high', 'Recall-corrected bound (treated {}, control {})')]
    rows = []
    if not (SEN['n'] == SEN['n'].iloc[0]).all() or SEN['n'].iloc[0] != str(K['N']):
        fail('Table 9: a sensitivity row does not use the full sample')
    for key, lab in SPEC:
        for w in WINDOWS:
            idx = SEN.index[SEN['sensitivity'].str.startswith(key) & (SEN['window'] == w)]
            if len(idx) != 1:
                fail(f'Table 9: {key} {w} matched {len(idx)}')
                continue
            i = pos(SEN, idx[0])
            r = SEN.iloc[i]
            if '{}' in lab:
                nums = re.findall(r'-?\d+(?:\.\d+)?', r['sensitivity'])
                label = comp(lab, num(R(SEN, i, 'sensitivity', part=0), K3, nums[0]),
                             num(R(SEN, i, 'sensitivity', part=1), K3, nums[1]), numeric=False)
            else:
                label = lab
            test = f'F3 {r["sensitivity"]} {w}d'
            j = pos(ITS, by(ITS, test=test))
            if ITS.iloc[j]['p'] != r['p_cv3']:
                fail(f'Table 9: CV3 p differs between sensitivity and test files for {test}')
            rows.append([label, num(R(SEN, i, 'window'), f_int, r['window']),
                         num(R(SEN, i, 'coef'), PP2, r['coef']), num(R(SEN, i, 'se_cv3'), PP2, r['se_cv3']),
                         num(R(SEN, i, 'p_cv3'), f_p, r['p_cv3']), num(R(SEN, i, 'p_wcr'), f_p, r['p_wcr']),
                         num(R(ITS, j, 'p_bh'), f_p, ITS.iloc[j]['p_bh'])])
    # Panel B: SIC composition
    rb = []
    tr = SIC['treated'].astype(int)
    for i in range(len(SIC)):
        if int(SIC.iloc[i]['treated']) > 0:
            r = SIC.iloc[i]
            rb.append([comp('SIC {}', txt(R(SIC, i, 'sic2'), r['sic2'], numeric=True), numeric=False),
                       num(R(SIC, i, 'events'), f_int, r['events']), num(R(SIC, i, 'treated'), f_int, r['treated']),
                       num(R(SIC, i, 'control'), f_int, r['control'])])
    rest = [i for i in range(len(SIC)) if int(SIC.iloc[i]['treated']) == 0]
    sm = lambda col: arith([R(SIC, i, col) for i in rest], lambda *v: sum(v), f_int, f'sum of {col}, cells without '
                           'a treated event', [float(SIC.iloc[i][col]) for i in rest])
    ncell = arith([R(SIC, i, 'sic2') for i in rest], lambda *v: len(v), f_int, 'number of cells without a treated '
                  'event', [0] * len(rest))
    rb.append([comp('Other cells ({})', ncell, numeric=False), sm('events'), sm('treated'), sm('control')])
    tot = lambda col: arith([R(SIC, i, col) for i in range(len(SIC))], lambda *v: sum(v), f_int, f'sum of {col}',
                            [float(x) for x in SIC[col]])
    rb.append(['Total', tot('events'), tot('treated'), tot('control')])
    n = Note()
    fam = ITS['family'].value_counts()
    nsens = num(Ref('count', ITS.attrs['path'], col='family', value='sensitivities'), f_int, fam['sensitivities'])
    nprim = num(Ref('count', ITS.attrs['path'], col='family', value='primary H6'), f_int, fam['primary H6'])
    nplac = num(Ref('count', ITS.attrs['path'], col='family', value='placebo'), f_int, fam['placebo'])
    gate = tcell(PLAN, r'≥ 10 events', r'≥ (\d+) events')
    n.text(f'Every specification keeps all {n(kc("N"))} events and the seven controls of Table 7; β and standard '
           'errors are in percentage points. Notification-year and two-digit SIC fixed effects add those '
           'indicators. The breach-date rows anchor every window at the breach date instead of notification. The '
           'pre-announced row drops departures that a filing reports as announced before notification. The '
           'restating-filing row dates a departure by the filing that restates it rather than the first one. The '
           'recall-corrected rows divide each group\'s departure indicator by that group\'s recall from the '
           'stratified audit (Table 5); they correct missed departures only, not false positives, and the two '
           '"bound" rows, which pair one group\'s lower confidence limit with the other\'s upper limit, bound the '
           'correction and are not estimates.')
    n.text('CV3 p-values use the t distribution with G − 1 degrees of freedom; bootstrap p-values come from the '
           'wild cluster restricted bootstrap with Rademacher weights. Benjamini-Hochberg adjusted p-values are '
           f'computed within the family of {n(nsens)} sensitivity tests. The study\'s planned tests number '
           f'{n(kc("n_tests"))}: {n(nprim)} primary, {n(nplac)} placebo and {n(nsens)} sensitivities; the chief '
           f'executive model adds none, because no window has {n(gate)} chief executive departures in each group.')
    tc = [i for i in range(len(SIC)) if int(SIC.iloc[i]['treated']) > 0]
    if len(tc) != 2:
        fail('Table 9: expected two SIC cells with treated events')
        stop_if_failed()
    sic_a, sic_b = [txt(R(SIC, i, 'sic2'), SIC.iloc[i]['sic2']) for i in tc]
    if (sic_a.display, sic_b.display) != ('48', '73'):
        fail('Table 9: the SIC descriptions in the note are for cells 48 and 73')
    n.text(f'Panel B shows the two-digit SIC cells behind the fixed effects. SIC {n(sic_a)} is communications and '
           f'SIC {n(sic_b)} is business services; every other cell holds only control events, so the SIC fixed '
           'effects compare treated and control events almost entirely within those two cells.')
    table(9, 'Sensitivity Analyses',
          [('All sensitivity specifications',
            ['Specification', 'Window (days)', 'β (pp)', 'CV3 SE (pp)', 'CV3 p', 'Bootstrap p',
             'BH-adjusted p'], rows),
           ('Two-digit SIC composition of the sample', ['SIC cell', 'Events', 'Treated', 'Control'], rb)],
          n.final('Table 9'))


# ====================================================================== TABLE 10
def _cluster_name(cik, vs_i):
    hit = T02.index[T02['final_cik'] == cik]
    if len(hit) == 1:
        p = pos(T02, hit[0])
        return txt(R(T02, p, 'org_name'), T02.iloc[p]['org_name'])
    return txt(R(VS, vs_i, 'name'), VS.iloc[vs_i]['name'])


def table_10():
    rows = []
    tm_cik = T02.loc[T02['treated_events'].astype(int).idxmax(), 'final_cik']
    fam = T02['corporate_family_cik']
    sp_cik = T02.loc[(fam == tm_cik) & (T02['final_cik'] != tm_cik), 'final_cik'].iloc[0]
    for i in range(len(LOCO)):
        w_ = LOCO.iloc[i]['window']
        for col, cik in (('without_TMobile', tm_cik), ('without_Sprint', sp_cik)):
            vv = VS[(VS['window'] == w_) & (VS['final_cik'] == cik)]['coef_without']
            if len(vv) != 1 or vv.iloc[0] != LOCO.iloc[i][col]:
                fail(f'Table 10: {col} at {w_} days does not match the deletion of CIK {cik}')
        r = LOCO.iloc[i]
        w = r['window']
        flips = VS[(VS['window'] == w) & (VS['sign_flip'] == '1')].copy()
        flips['_s'] = flips['share'].astype(float)
        flips = flips.sort_values('_s', ascending=False)
        parts = []
        for vi in flips.index:
            p = pos(VS, vi)
            parts += [_cluster_name(VS.iloc[p]['final_cik'], p),
                      num(R(VS, p, 'coef_without'), PP2, VS.iloc[p]['coef_without'])]
        if len(flips) != int(r['sign_flips']):
            fail(f'Table 10: window {w} sign reversals differ between files')
        rows.append([num(R(LOCO, i, 'window'), f_int, w), num(R(LOCO, i, 'full_coef'), PP2, r['full_coef']),
                     comp('[{}, {}]', num(R(LOCO, i, 'loco_min'), PP2, r['loco_min']),
                          num(R(LOCO, i, 'loco_max'), PP2, r['loco_max'])),
                     num(R(LOCO, i, 'sign_flips'), f_int, r['sign_flips']),
                     comp('; '.join(['{} ({})'] * len(flips)), *parts, numeric=False),
                     num(R(LOCO, i, 'without_TMobile'), PP2, r['without_TMobile']),
                     num(R(LOCO, i, 'without_Sprint'), PP2, r['without_Sprint'])])
    rb = []
    for w in WINDOWS:
        sub = VS[VS['window'] == w].copy()
        sub['_s'] = sub['share'].astype(float)
        for vi in sub.sort_values('_s', ascending=False).index[:10]:
            p = pos(VS, vi)
            r = VS.iloc[p]
            rb.append([num(R(VS, p, 'window'), f_int, w), _cluster_name(r['final_cik'], p),
                       txt(R(VS, p, 'treated_cluster'), r['treated_cluster'],
                           lambda v: {'1': 'Treated', '0': 'Control'}[v]),
                       num(R(VS, p, 'n_events'), f_int, r['n_events']), num(R(VS, p, 'share'), PCT1, r['share']),
                       num(R(VS, p, 'coef_without'), PP2, r['coef_without'])])
    rc = []
    for i in range(len(OVL)):
        r = OVL.iloc[i]
        lab = 'Events also linked by the CCM link' if r['sample'] == 'v3-overlap' else 'Full sample'
        rc.append([num(R(OVL, i, 'window'), f_int, r['window']), lab, num(R(OVL, i, 'n'), f_int, r['n']),
                   num(R(OVL, i, 'G'), f_int, r['G']) if r['G'] != '' else
                   num(kref('parent_ciks'), f_int, K['parent_ciks']),
                   num(R(OVL, i, 'coef'), PP2, r['coef']), num(R(OVL, i, 'p_cv3'), f_p, r['p_cv3']),
                   num(R(OVL, i, 'p_wcr'), f_p, r['p_wcr'])])
    i0 = pos(OVL, by(OVL, window=WINDOWS[0], sample='v3-overlap'))
    dropped = arith([kref('N'), R(OVL, i0, 'n')], lambda a, b: a - b, f_int, 'full N minus restricted N',
                    [float(K['N']), float(OVL.iloc[i0]['n'])])
    if 'all' not in text_lines(PLAN)[line_of(PLAN, r'control group restricted to events also linked') - 1] or \
            'treated kept' not in text_lines(PLAN)[line_of(PLAN, r'treated kept') - 1]:
        fail('Table 10: the plan does not state that all treated events are kept')
    for i in range(len(OVL)):
        if OVL.iloc[i]['sample'] == 'v3-overlap':
            w = OVL.iloc[i]['window']
            full = LAD[LAD['window'] == w]['treated_mean'].iloc[0]
            if OVL.iloc[i]['treated_mean'] != full:
                fail(f'Table 10: treated mean changes under the restriction at {w} days')
    n = Note()
    n.text(f'Sample: {n(kc("N"))} events in G = {n(kc("parent_ciks"))} parent-CIK clusters; β is in percentage '
           'points. Panel A re-estimates the primary model once without each cluster in turn. The range is the '
           'smallest and largest β across those deletions; a sign reversal is a deletion that changes the sign of '
           'β, and the reversing clusters are listed with β estimated without them. The last two columns delete the '
           f'{n(_cluster_name(tm_cik, 0))} and {n(_cluster_name(sp_cik, 0))} clusters.')
    n.text('Panel B lists, for each window, the ten clusters with the largest share of the CV3 jackknife variance '
           'of β, that is, the clusters whose deletion moves β the most relative to the other deletions.')
    n.text('Panel C re-estimates the primary model on the events that the earlier CRSP-Compustat Merged (CCM) '
           'security link also found. The study replaced that link with a point-in-time link built without CCM, '
           f'which found {n(dropped)} more events; the restriction keeps every treated event, so all '
           f'{n(dropped)} removed events are control events. p-values are CV3 and wild cluster restricted bootstrap, '
           'as in Table 7.')
    table(10, 'Cluster Concentration and the Security-Link Restriction',
          [('Leave-one-cluster-out',
            ['Window (days)', 'Full-sample β (pp)', 'Range across deletions (pp)', 'Sign reversals',
             'Reversing clusters (β without, pp)', 'T-Mobile deleted (pp)', 'Sprint deleted (pp)'], rows),
           ('Clusters with the largest share of CV3 jackknife variance',
            ['Window (days)', 'Cluster', 'Group', 'Events', 'Share of variance (%)', 'β without (pp)'], rb),
           ('Restriction to events also linked by the CCM link',
            ['Window (days)', 'Sample', 'N', 'G', 'β (pp)', 'CV3 p', 'Bootstrap p'], rc)],
          n.final('Table 10'))


# ====================================================================== TABLES 11 and 12: T-Mobile
TXT_LINES = text_lines(TXT)


def txt_sections():
    """[(accession, header line, filing-date line, first block line, last block line)] of the stored text."""
    secs = [(m.group(1), i) for i, ln in enumerate(TXT_LINES, 1)
            for m in [re.match(r'^## (\d{10}-\d\d-\d{6})', ln)] if m]
    out = []
    for k, (acc, start) in enumerate(secs):
        end = secs[k + 1][1] - 1 if k + 1 < len(secs) else len(TXT_LINES)
        fd = next(i for i in range(start, end + 1) if TXT_LINES[i - 1].startswith('- **Filing date:**'))
        vb = next(i for i in range(start, end + 1) if TXT_LINES[i - 1].startswith('### Item 5.02 section, verbatim'))
        b0 = next(i for i in range(vb + 1, end + 1) if TXT_LINES[i - 1].startswith('```')) + 1
        b1 = next(i for i in range(b0, end + 1) if TXT_LINES[i - 1].startswith('```')) - 1
        out.append((acc, start, fd, b0, b1))
    return out


# A title is the appositive after the person's name, up to the first of these phrases; a leading
# "the Company's" or "the current" is not part of the title.
TERMINATORS = [', agreed', ' of T-Mobile', ', setting forth', ' setting forth', ', will ', ' (the “']
TITLE_PREFIX = ['the Company’s ', 'the current ']


def name_rx(variants):
    return r'((?:[A-Z]\. )?(?:' + '|'.join(re.escape(v) for v in variants) + r')), '


def person_in_block(b0, b1, variants):
    """(name as written, title as written) at the first 'Name, title' in the Item 5.02 block."""
    s = Ref('text', TXT, b0, upto=b1).raw()
    m = re.search(name_rx(variants), s)
    if not m:
        return None
    rest = s[m.end():]
    cut = min([rest.find(t) for t in TERMINATORS if rest.find(t) > 0] or [len(rest)])
    title = rest[:cut]
    for p in TITLE_PREFIX:
        if title.startswith(p):
            title = title[len(p):]
    return m.group(1), title


def tmobile():
    tm_cik = T02.loc[T02['treated_events'].astype(int).idxmax(), 'final_cik']
    tm_row = pos(T02, T02.index[T02['final_cik'] == tm_cik][0])

    def tm_name():
        return txt(R(T02, tm_row, 'org_name'), T02.iloc[tm_row]['org_name'])
    # ---------- Panel A: the T-Mobile events
    if not (T11['treated'] == '1').all():
        fail('Table 11: a T-Mobile row is not treated')
    rows = []
    for i in range(len(T11)):
        r = T11.iloc[i]
        d = r['days_to_first']
        rows.append([txt(R(T11, i, 'breach_date'), r['breach_date'], f_date, numeric=True),
                     txt(R(T11, i, 'reported_date'), r['reported_date'], f_date, numeric=True),
                     txt(R(T11, i, 'placebo_exec'), r['placebo_exec'], f_yn, numeric=True),
                     txt(R(T11, i, 'exec_30'), r['exec_30'], f_yn, numeric=True),
                     txt(R(T11, i, 'exec_90'), r['exec_90'], f_yn, numeric=True),
                     txt(R(T11, i, 'exec_180'), r['exec_180'], f_yn, numeric=True),
                     num(R(T11, i, 'days_to_first'), f_int, d) if d != '' else blank()])
    if str(len(T11)) != T02.iloc[tm_row]['treated_events']:
        fail('Table 11: T-Mobile rows differ from its treated events in Table 2')
    # ---------- the filings in the stored text, and the people in them
    secs = txt_sections()
    tmd = C2D[(C2D['cik'] == tm_cik) & (C2D['grp'] == 'exec')]
    people = []
    for acc, h, fd, b0, b1 in secs:
        fdate = Ref('text', TXT, fd, rx=r'(\d{4}-\d\d-\d\d)')
        accref = Ref('text', TXT, h, rx=r'^## (\S+)')
        hits = tmd[tmd['first_accession'] == acc]
        if len(hits) == 0:
            fail(f'T-Mobile: no coded executive departure has first filing {acc}')
            continue
        found_here = []
        for ci in hits.index:
            c2 = C2D.loc[ci]
            if c2['first_date'] != fdate.raw():
                fail(f'T-Mobile: {acc} filing date {fdate.raw()} differs from the coded first date {c2["first_date"]}')
            variants = [x.strip() for x in c2['persons'].split('|')]
            got = person_in_block(b0, b1, variants)
            if got is None:
                fail(f'T-Mobile: {variants} not found with a title in the Item 5.02 text of {acc}')
                continue
            name, title = got
            surname = variants[0].split()[-1]
            out_ev = [i for i in range(len(T11)) if acc in T11.iloc[i]['outcome_accessions'].split('; ')
                      and surname in T11.iloc[i]['outcome_persons']]
            pl_ev = [i for i in range(len(T11)) if acc in T11.iloc[i]['placebo_accessions'].split('; ')
                     and surname in T11.iloc[i]['placebo_persons']]
            place = 'Outcome' if out_ev else ('Placebo' if pl_ev else None)
            if place is None:
                fail(f'T-Mobile: {name} ({acc}) is in no window of a T-Mobile event')
                continue
            s_pos = Ref('text', TXT, b0, upto=b1).raw().find(name + ', ')
            found_here.append((s_pos, dict(
                acc=acc, accref=accref, fdate=fdate, variants=variants, surname=surname, name=name, title=title,
                name_ref=Ref('text', TXT, b0, upto=b1, rx=name_rx(variants)),
                title_ref=Ref('text', TXT, b0, upto=b1, rx=re.escape(name) + r', (?:' + '|'.join(
                    re.escape(x) for x in TITLE_PREFIX) + r')?(' + re.escape(title) + r')'),
                out_ev=out_ev, pl_ev=pl_ev, place=place, b0=b0, b1=b1)))
        people += [p for _, p in sorted(found_here, key=lambda x: x[0])]
    # every outcome-window departure of a T-Mobile event must be listed
    listed_acc = {p['acc'] for p in people}
    for i in range(len(T11)):
        for a in [a for a in T11.iloc[i]['outcome_accessions'].split('; ') if a]:
            if a not in listed_acc:
                fail(f'Table 11: outcome-window filing {a} of event {T11.iloc[i]["breach_date"]} is not listed')

    def cnt(ev, col, d):
        # refs: the rows that list the filing; for a count of zero, every row scanned
        refs = [R(T11, i, col) for i in ev] if ev else [R(T11, i, col) for i in range(len(T11))]
        return arith(refs, lambda *v, k=len(ev): k, f_int, d + ('' if ev else ' (none of the rows scanned)'),
                     [0] * len(refs))

    def pcells(p):
        return dict(name=txt(p['name_ref'], p['name']), title=txt(p['title_ref'], p['title']),
                    date=txt(p['fdate'], p['fdate'].raw(), numeric=True),
                    acc=txt(p['accref'], p['acc'], numeric=True))
    rows_b = []
    for p in people:
        c = pcells(p)
        rows_b.append([c['name'], c['title'], c['date'], p['place'],
                       cnt(p['out_ev'], 'outcome_accessions', 'T-Mobile events with this filing in the outcome window'),
                       cnt(p['pl_ev'], 'placebo_accessions', 'T-Mobile events with this filing in the placebo window')])
    # ---------- Table 11 note
    n = Note()
    n_tm = arith([R(T11, i, 'breach_date') for i in range(len(T11))], lambda *v: len(v), f_int,
                 'number of T-Mobile events', [0] * len(T11))
    n180 = arith([R(T11, i, 'exec_180') for i in range(len(T11))], lambda *v: sum(v), f_int,
                 'T-Mobile events with a 180-day departure', [float(x) for x in T11['exec_180']])
    out_people = [p for p in people if p['place'] == 'Outcome']
    n_out = arith([p['accref'] for p in out_people], lambda *v: len(v), f_int, 'distinct outcome-window departures',
                  [0] * len(out_people))
    if sum(len(p['out_ev']) for p in out_people) != int(n180.display):
        fail('Table 11: outcome-window events per person do not sum to the events with a 180-day departure')
    pl_people = [p for p in people if p['place'] == 'Placebo']
    if len({p['acc'] for p in pl_people}) != 1:
        fail('Table 11: expected one placebo-window filing in the stored text')
        stop_if_failed()
    ev = pl_people[0]['pl_ev']
    first = min(ev, key=lambda i: T11.iloc[i]['breach_date'])
    fdate = pl_people[0]['fdate']
    days = lambda a, b: (date.fromisoformat(str(a)[:10]) - date.fromisoformat(str(b)[:10])).days
    d_b = arith([R(T11, first, 'breach_date'), fdate], days, f_int, 'breach date minus filing date (days)',
                [T11.iloc[first]['breach_date'], fdate.raw()])
    d_r = arith([R(T11, first, 'reported_date'), fdate], days, f_int, 'notification date minus filing date (days)',
                [T11.iloc[first]['reported_date'], fdate.raw()])
    listed_accs = {p['acc'] for p in people}
    pl_flag = [i for i in range(len(T11)) if T11.iloc[i]['placebo_exec'] == '1']
    other = [i for i in pl_flag if set(T11.iloc[i]['placebo_accessions'].split('; ')) - listed_accs]
    only_other = [i for i in pl_flag if not (set(T11.iloc[i]['placebo_accessions'].split('; ')) & listed_accs)]
    n_pl = arith([R(T11, i, 'placebo_exec') for i in range(len(T11))], lambda *v: sum(v), f_int,
                 'T-Mobile events with a placebo-window departure', [float(x) for x in T11['placebo_exec']])
    n_other = cnt(other, 'placebo_accessions', 'placebo-flagged events with a placebo filing not in Panel B')
    n_only = cnt(only_other, 'placebo_accessions', 'placebo-flagged events resting only on filings not in Panel B')
    pl_names = ' and '.join(n(txt(p['name_ref'], p['name'])) for p in pl_people)
    n.text(f'Panel A lists all {n(n_tm)} {n(tm_name())} events in the analysis sample; every one is treated. Y '
           'marks an event with at least one executive departure in that window, and the last column gives the days '
           'from notification to the first such filing.')
    n.text(f'The {n(n180)} events with a {n(win_cell(LAD, len(LAD) - 1))}-day departure trace to only '
           f'{n(n_out)} departures in Panel B, because one filing falls in the windows of several events. Panel B '
           'gives each person\'s name and title as written in the filing and counts the events that place the '
           'filing in the outcome window and in the placebo window; one filing can be in both kinds of window for '
           'different events.')
    n.text(f'{pl_names} appear in a filing dated {n(txt(fdate, fdate.raw(), f_longdate))}, which lies in the '
           f'placebo window of the event breached {n(txt(R(T11, first, "breach_date"), T11.iloc[first]["breach_date"], f_longdate))} '
           f'and notified {n(txt(R(T11, first, "reported_date"), T11.iloc[first]["reported_date"], f_longdate))}: '
           f'{n(d_b)} days before that breach date and {n(d_r)} days before its notification.')
    if only_other:
        dates_ = ', '.join(n(txt(R(T11, i, 'breach_date'), T11.iloc[i]['breach_date'], f_longdate))
                           for i in only_other)
        n.text(f'Of the {n(n_pl)} events with a placebo-window departure, {n(n_other)} also have one from a filing '
               f'not listed in Panel B, and for {n(n_only)} (breached {dates_}) the placebo flag rests on such a '
               'filing alone.')
    n.text('Table 12 gives each filing\'s accession number and quotes it. No filing links a departure to a '
           'breach.')
    table(11, 'T-Mobile Events and Executive Departures',
          [('The T-Mobile events in the analysis sample',
            ['Breach date', 'Notification date', 'Placebo window', 'Within 30 days', 'Within 90 days',
             'Within 180 days', 'Days to first departure'], rows),
           ('The departures and the placebo-window filing',
            ['Name', 'Title as written in the filing', 'Filing date', 'Window', 'Outcome events',
             'Placebo events'], rows_b)],
          n.final('Table 11'))
    # ---------- Table 12: the filings quoted
    q_rows = []
    supp = {T15.iloc[i]['Accession number']: i for i in range(len(T15))}
    for p in people:
        c = pcells(p)
        if p['place'] == 'Outcome':
            ev, col = p['out_ev'], 'days_to_first'
            vals = [T11.iloc[i]['days_to_first'] for i in ev]
            refs = [R(T11, i, col) for i in ev]
            dmin = arith(refs, lambda *v: min(v), f_int, 'smallest days from notification to the filing',
                         [float(x) for x in vals])
            dmax = arith(refs, lambda *v: max(v), f_int, 'largest days from notification to the filing',
                         [float(x) for x in vals])
            evn = cnt(ev, 'outcome_accessions', 'T-Mobile events with this filing in the outcome window')
        else:
            ev = p['pl_ev']
            refs = [R(T11, i, 'reported_date') for i in ev] + [p['fdate']]
            vals = [T11.iloc[i]['reported_date'] for i in ev] + [p['fdate'].raw()]
            spread = lambda fn: (lambda *v: fn(days(v[-1], x) for x in v[:-1]))
            dmin = arith(refs, spread(min), f_int, 'filing date minus notification date, smallest', vals)
            dmax = arith(refs, spread(max), f_int, 'filing date minus notification date, largest', vals)
            evn = cnt(ev, 'placebo_accessions', 'T-Mobile events with this filing in the placebo window')
        dcell = dmin if dmin.display == dmax.display else comp('{} to {}', dmin, dmax)
        quote, qref = stated_context(p)
        qc = txt(qref, quote, lambda s: '“' + s + '”')
        q_rows.append([c['name'], c['date'], c['acc'], p['place'], evn, dcell])
        q_rows.append(('SPAN', qc, c['name'].display))
        if p['acc'] in supp and p['place'] == 'Outcome':
            sq = T15.iloc[supp[p['acc']]]['Stated context (verbatim, Item 5.02)'].strip('"')
            if sq != quote:
                fail(f'Table 12: quoted context for {p["name"]} differs from the appendix of record')
    n2 = Note()
    n2.text(f'Each entry is one person in one {n2(tm_name())} Form 8-K: the filing\'s details on the first line and, '
            'beneath it, the paragraph of the filing\'s Item 5.02 section that reports the departure, quoted '
            'exactly. Events counts the T-Mobile events that place the filing in the window shown. Days from '
            'notification is the filing date minus the notification date across those events; a negative number '
            'means the filing came first. The placebo-window filing announces the chief executive succession and '
            'extends the chief financial officer\'s term; it precedes the notification dates of the events whose '
            'placebo window it falls in. No filing links a departure to a breach, and none is interpreted here.')
    table(12, 'T-Mobile Filings Quoted',
          [('', ['Executive', 'Filing date', 'Accession', 'Window', 'Events', 'Days from notification'], q_rows)],
          n2.final('Table 12'))


def stated_context(p):
    """The Item 5.02 paragraph that carries this person's coded departure, verbatim.

    First choice, the rule of the appendix of record: the first paragraph that opens with 'On ' and
    names the person, hard-wrapped lines rejoined. If that paragraph does not name this person, the
    paragraph containing the classifier's departure verb for the person (action == departure).
    """
    b0, b1 = p['b0'], p['b1']
    block = TXT_LINES[b0 - 1:b1]
    for k, line in enumerate(block):
        if line.startswith('On ') and p['surname'] in ' '.join(block[k:k + 3]):
            text, j = line.strip(), k + 1
            while len(line) < 200 and not text.endswith(('.', ':')) and j < len(block):
                text += ' ' + block[j].strip()
                j += 1
            if p['place'] == 'Outcome' or any(v in text for v in p['variants']):
                return text, Ref('text', TXT, b0 + k, upto=b0 + j - 1)
            break
    rows = C2P[(C2P['accession'] == p['acc']) & (C2P['action'] == 'departure')
               & C2P['person'].str.contains(p['surname'], regex=False)]
    for vi in rows.index:
        rx = re.escape(rows.loc[vi, 'verb']).replace('�', '.')
        for k, line in enumerate(block):
            if re.search(rx, line):
                return line.strip(), Ref('text', TXT, b0 + k)
    fail(f'Table 12: no stated-context paragraph for {p["name"]}')
    return '', Ref('text', TXT, b0)


# ====================================================================== verification
def parse_display(s):
    s = s.replace(MINUS, '-').replace(',', '').replace(NBSP, ' ').replace('\u2011', '-').strip()
    if s.startswith('<'):
        return None
    return float(s)


def is_tie(src, fmt):
    """True when the source has exactly one more decimal than the display needs and it is a 5:
    the displayed value is then half-up on the stored value, and the unstored digits could go either way."""
    m = re.fullmatch(r'-?\d*\.(\d+)', str(src).strip())
    dp = getattr(fmt, 'dp', None)
    if not m or dp is None:
        return False
    shift = {1.0: 0, 100.0: 2}.get(getattr(fmt, 'scale', 1.0))
    if shift is None:
        return False
    need = dp + shift
    return len(m.group(1)) == need + 1 and m.group(1)[-1] == '5'


def verify():
    rows = []
    for c in CELLS:
        if c.table == '':
            continue      # built but not displayed (a clone was shown instead)
        try:
            raws = [r.raw() for r in c.refs]
        except Exception as e:      # noqa: BLE001
            fail(f'Table {c.table} {c.row!r}/{c.col!r}: source unreadable: {e}')
            continue
        where = '; '.join(r.where() for r in c.refs[:3]) + (f'; +{len(c.refs) - 3} more' if len(c.refs) > 3 else '')
        if c.kind == 'num':
            v = float(raws[0].replace(',', ''))
            want = c.fmt(v)
            src = raws[0]
            label = ''
        elif c.kind == 'text':
            want = c.fmt(raws[0])
            src = raws[0]
            label = ''
        elif c.kind == 'arith':
            vals = []
            for x in raws:
                try:
                    vals.append(float(x.replace(',', '')))
                except ValueError:
                    vals.append(x)
            v = c.func(*vals)
            want = c.fmt(v)
            src = f'{v:.6g}' if isinstance(v, float) else str(v)
            label = 'ARITH: ' + c.desc
        else:
            continue
        if want != c.display:
            fail(f'Table {c.table} {c.row!r}/{c.col!r}: displayed {c.display!r}, source gives {want!r} ({where})')
            verdict = 'FAIL'
        elif c.kind == 'text':
            verdict = 'MATCH'
        else:
            dv = parse_display(c.display)
            sv = float(src) if re.fullmatch(r'-?[\d.]+(e-?\d+)?', str(src)) else None
            scale = getattr(c.fmt, 'scale', 1.0)
            verdict = 'MATCH' if (dv is not None and sv is not None and abs(dv / scale - sv) < 1e-9) else 'ROUNDING OK'
            if verdict == 'ROUNDING OK' and c.kind == 'num' and is_tie(src, c.fmt):
                verdict = 'ROUNDING OK (tie)'
        rows.append((c, src, where, label, verdict))
    return rows


# ====================================================================== Word output (274 layout)
FIXED_TIME = (1980, 1, 1, 0, 0, 0)
CHAR_IN, HEAD_CHAR_IN, PAD_IN = 0.075, 0.09, 0.16
TABLE_IN = 6.5
WRAP_IN, MIN_WRAP_IN = 1.0, 1.0


def _widths(header, rows, numeric):
    def words(t):
        return [w for w in str(t).replace('/', '/ ').replace('-', '- ').split() if w]
    nat, mn = [], []
    for j, h in enumerate(header):
        body = max([len(str(r[j])) for r in rows] + [0])
        hw = max([len(w) for w in words(h)] + [0])
        bw = max([len(w) for r in rows for w in words(r[j])] + [0])
        nat.append(max(body * CHAR_IN, hw * HEAD_CHAR_IN) + PAD_IN)
        mn.append(nat[-1] if numeric[j] else max(bw * CHAR_IN, hw * HEAD_CHAR_IN, MIN_WRAP_IN * 0) + PAD_IN)
    tot = TABLE_IN
    if sum(nat) <= tot:
        w = [x * tot / sum(nat) for x in nat]
    else:
        wrap = [x > WRAP_IN and not numeric[j] for j, x in enumerate(nat)]
        keep = sum(x for x, wr in zip(nat, wrap) if not wr)
        wmins = sum(m for m, wr in zip(mn, wrap) if wr)
        avail = tot - keep
        if any(wrap) and avail >= wmins:
            need = sum(x - m for x, m, wr in zip(nat, mn, wrap) if wr) or 1.0
            w = [m + (avail - wmins) * (x - m) / need if wr else x for x, m, wr in zip(nat, mn, wrap)]
        elif sum(mn) <= tot:
            need = sum(x - m for x, m in zip(nat, mn)) or 1.0
            w = [m + (tot - sum(mn)) * (x - m) / need for x, m in zip(nat, mn)]
        else:
            w = [m * tot / sum(mn) for m in mn]
    dxa = [int(round(x * 1440)) for x in w]
    dxa[0] += int(TABLE_IN * 1440) - sum(dxa)
    return dxa


def write_docx(path):
    import zipfile
    from datetime import datetime
    from docx import Document
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt

    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(1)
    st = doc.styles['Normal']
    st.font.name = 'Times New Roman'
    st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    st.paragraph_format.space_before = Pt(0)
    st.paragraph_format.space_after = Pt(0)
    st.paragraph_format.line_spacing = 1.0
    cs = doc.styles.add_style('Table Cell 10', WD_STYLE_TYPE.PARAGRAPH)
    cs.base_style = st
    cs.font.size = Pt(10)

    def para(text='', size=12, bold=False, italic=False, keep=False, before=0, runs=None):
        p = doc.add_paragraph()
        p.paragraph_format.keep_with_next = keep
        p.paragraph_format.space_before = Pt(before)
        for t, b_, it in (runs or [(text, bold, italic)]):
            r = p.add_run(t)
            r.font.size = Pt(size)
            r.font.name = 'Times New Roman'
            r.bold = b_
            r.italic = it
        return p

    def border(cell, edges):
        tcpr = cell._tc.get_or_add_tcPr()
        b = tcpr.find(qn('w:tcBorders'))
        if b is None:
            b = OxmlElement('w:tcBorders')
            tcpr.append(b)
        for e in edges:
            el = OxmlElement(f'w:{e}')
            el.set(qn('w:val'), 'single')
            el.set(qn('w:sz'), '6')
            el.set(qn('w:space'), '0')
            el.set(qn('w:color'), '000000')
            b.append(el)

    def add_table(header, rows):
        grid = [r for r in rows if not (isinstance(r, tuple) and r[0] == 'SPAN')]
        numeric = [all((isinstance(r[j], Cell) and r[j].numeric) or str(r[j]) in ('', DASH) for r in grid)
                   for j in range(len(header))]
        widths = _widths(header, [[str(c) for c in r] for r in grid], numeric)
        disp = [None if (isinstance(r, tuple) and r[0] == 'SPAN') else [str(c) for c in r] for r in rows]
        t = doc.add_table(rows=1 + len(rows), cols=len(header))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblpr = t._tbl.tblPr
        w = OxmlElement('w:tblW')
        w.set(qn('w:w'), str(int(TABLE_IN * 1440)))
        w.set(qn('w:type'), 'dxa')
        tblpr.append(w)
        none = OxmlElement('w:tblBorders')
        for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            el = OxmlElement(f'w:{e}')
            el.set(qn('w:val'), 'nil')
            none.append(el)
        tblpr.append(none)
        lay = OxmlElement('w:tblLayout')
        lay.set(qn('w:type'), 'fixed')
        tblpr.append(lay)
        for gc_, wd in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), widths):
            gc_.set(qn('w:w'), str(wd))
        for i, vals in enumerate([header] + disp):
            row = t.rows[i]
            trpr = row._tr.get_or_add_trPr()
            trpr.append(OxmlElement('w:cantSplit'))
            if i == 0:
                trpr.append(OxmlElement('w:tblHeader'))
            if vals is None:                      # a quoted paragraph spanning the full width
                c0 = row.cells[0].merge(row.cells[len(header) - 1])
                p = c0.paragraphs[0]
                p.style = cs
                p.paragraph_format.left_indent = Inches(0.2)
                p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.keep_with_next = i == len(rows)     # the last row stays with the note
                r = p.add_run(str(rows[i - 1][1]))
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'
                if i == len(rows):
                    border(c0, ['bottom'])
                continue
            # keep a details row with the quote that follows it
            nxt_span = i < len(rows) and isinstance(rows[i], tuple)
            for j, v in enumerate(vals):
                cell = row.cells[j]
                tcpr = cell._tc.get_or_add_tcPr()
                tcw = tcpr.find(qn('w:tcW'))
                if tcw is None:
                    tcw = OxmlElement('w:tcW')
                    tcpr.insert(0, tcw)
                tcw.set(qn('w:w'), str(widths[j]))
                tcw.set(qn('w:type'), 'dxa')
                p = cell.paragraphs[0]
                p.style = cs
                p.paragraph_format.keep_with_next = True       # rows chain to the note; cantSplit keeps each row whole
                text = str(v)
                src = rows[i - 1][j] if i > 0 else None
                is_num = isinstance(src, Cell) and src.numeric
                if i > 0 and is_num:
                    text = text.replace(' ', NBSP)
                    if re.fullmatch(r'\d[\d-]*\d', text):
                        text = text.replace('-', '\u2011')      # dates and accessions do not break
                elif i > 0:
                    text = text.replace('< .', '<' + NBSP + '.')
                r = p.add_run(text)
                r.font.size = Pt(10)
                r.font.name = 'Times New Roman'
                if i == 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif j == 0 or not numeric[j]:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                else:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                if i == 0:
                    border(cell, ['top', 'bottom'])
                elif i == len(rows):
                    border(cell, ['bottom'])

    for bi, b in enumerate(TABLES):
        if bi > 0:
            para('', size=12)
        para(f'Table {b["new"]}', bold=True, keep=True)
        para(b['title'], italic=True, keep=True)
        letters = 'ABCDEFGH'
        multi = len(b['panels']) > 1
        for pi, (pt, header, rows) in enumerate(b['panels']):
            if multi:
                para(f'Panel {letters[pi]}: {pt}', size=10, bold=True, keep=True, before=6)
            else:
                para('', size=10, keep=True)
            add_table(header, rows)
        para(size=10, before=6, runs=[('Note.', False, True), (' ' + b['note'], False, False)])

    cp = doc.core_properties
    fixed = datetime(2026, 1, 1)
    cp.author = cp.last_modified_by = 'Essay 3 tables'
    cp.created = cp.modified = cp.last_printed = fixed
    cp.revision = 1
    cp.title = 'Essay 3 tables'
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp.docx')
    doc.save(tmp)
    with zipfile.ZipFile(tmp) as zin, zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in sorted(zin.infolist(), key=lambda z: (z.filename != '[Content_Types].xml', z.filename)):
            zi = zipfile.ZipInfo(item.filename, date_time=FIXED_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zout.writestr(zi, zin.read(item.filename))
    tmp.unlink()


def write_check(rows):
    def esc(s):
        return str(s).replace('|', '\\|').replace('\n', ' ')
    out = ['# Essay 3 inline tables: cell check', '',
           'Every data cell of `outputs/essay3_v4/inline/Essay3_Tables_All.docx`, re-read from its source with the '
           'csv module (independently of the pandas read that built the table), re-formatted and compared with the '
           'displayed text. Composite cells such as "26 of 109 (23.9%)" are checked part by part. Numbers in notes '
           'are listed with table "note". ARITH marks a total, share, count or date difference computed from the '
           'listed source values. MATCH: the displayed value equals the source value. ROUNDING OK: the displayed '
           'value is the source value rounded to the displayed precision. Built by '
           '`scripts/279_essay3_inline_tables.py`; the build stops on any FAIL.', '',
           '| # | Table | Panel | Row | Column | Displayed | Source value | Source (file:line [column]) | Verdict |',
           '|---|---|---|---|---|---|---|---|---|']
    for k, (c, src, where, label, verdict) in enumerate(rows, 1):
        srcv = src if len(str(src)) <= 60 else str(src)[:57] + '...'
        disp = c.display if len(c.display) <= 60 else c.display[:57] + '...'
        out.append(f'| {k} | {c.table} | {esc(c.panel)} | {esc(str(c.row)[:50])} | {esc(c.col)} | {esc(disp)} | '
                   f'{esc(srcv)} | {esc(where)}{" (" + esc(label) + ")" if label else ""} | {verdict} |')
    from collections import Counter
    v = Counter(r[4] for r in rows)
    kinds = Counter('note' if r[0].panel == 'note' else 'table' for r in rows)
    out += ['', '## Totals', '',
            f'- Cells checked: {len(rows)} ({kinds["table"]} table cells, {kinds["note"]} note numbers)',
            f'- MATCH: {v["MATCH"]}', f'- ROUNDING OK: {v["ROUNDING OK"] + v["ROUNDING OK (tie)"]} '
            f'(of which {v["ROUNDING OK (tie)"]} ties, listed below)', f'- FAIL: {v["FAIL"]}',
            f'- of which ARITH: {sum(1 for r in rows if r[3])}', '',
            '## Rounding ties', '',
            'A tie is a stored value with exactly one decimal more than the display, ending in 5 (for example a p '
            'of 0.3445 shown to three decimals). The display rounds the stored value half up; the digits the file '
            'did not store could put the true value on either side, so these cells can differ by one in the last '
            'digit from a display that rounded differently.', '',
            '| Table | Panel | Row | Column | Displayed | Stored value | Source |', '|---|---|---|---|---|---|---|']
    out += [f'| {c.table} | {esc(c.panel)} | {esc(str(c.row)[:50])} | {esc(c.col)} | {esc(c.display)} | {src} | '
            f'{esc(where)} |' for c, src, where, label, verdict in rows if verdict == 'ROUNDING OK (tie)']
    out += ['']
    OUT_CHECK.parent.mkdir(parents=True, exist_ok=True)
    OUT_CHECK.write_text('\n'.join(out), encoding='utf-8', newline='\n')
    return v, len(rows)


def main():
    for f in (table_1, table_2, table_3, table_4, table_5, table_6, table_7, table_8, table_9, table_10, tmobile):
        f()
        stop_if_failed()
    # note cells are tagged as such for the check file
    for t in TABLES:
        pass
    rows = verify()
    stop_if_failed()
    write_docx(OUT_DOCX)
    v, n = write_check(rows)
    print(f'wrote {OUT_DOCX} ({len(TABLES)} tables)')
    print(f'wrote {OUT_CHECK}: {n} cells, MATCH {v["MATCH"]}, ROUNDING OK {v["ROUNDING OK"]}, FAIL {v["FAIL"]}')


if __name__ == '__main__':
    main()
