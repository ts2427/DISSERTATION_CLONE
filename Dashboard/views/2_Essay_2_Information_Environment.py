"""
Essay 2 - the information environment around breach notifications.

Canonical source: the Essay 2 v5 chain (scripts/263-274), outputs/essay2_v5/. The v2 tables
under outputs/tables/essay2_v2/ are the earlier raw-return specification; they appear only as rows
labelled 'earlier specification (superseded)', plus the frozen sample file t1_final_sample.csv that
the v5 chain itself asserts on load.

Every number on this page is read at run time from committed pipeline outputs (Dashboard/data.py
loaders). Text describes results qualitatively and interpolates the loaded values; nothing is typed in.
No event-level returns are listed: the final-sample file is used only for aggregate counts and the
disclosure-delay distribution (a non-licensed variable).
"""
import re
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import ui  # noqa: E402
from data import (e2_ledger_md, e2_table, e2v5_appendix, e2v5_constants, e2v5_table,  # noqa: E402
                  guard, read_csv, read_json, read_text, source)
from ui import COLORS, CONTROL, TREATED, fmt_ci, fmt_int, fmt_num, fmt_p  # noqa: E402

E2 = 'outputs/tables/essay2_v2'
T1 = f'{E2}/t1_final_sample.csv'
CONTRAST_MD = 'outputs/ESSAY2_ANNOUNCEMENT_CONTRAST.md'
V5 = 'outputs/essay2_v5'
V5_FAM = f'{V5}/v5_t09_announcement.csv'            # family of four + BH (scripts/265)
V5_LAD = f'{V5}/v5_t09b_announcement_ladder.csv'    # eight-rung ladder (scripts/265)
V5C = f'{V5}/constants_essay2.json'                 # constants of record (scripts/270)
FIN_CELLS = f'{V5}/inline/appendix_financial_cells.csv'   # Table A1 cells (scripts/274)
SUPERSEDED = 'earlier specification (superseded)'


def v5_announcement():
    """The v5 announcement test (scripts/265): the family of four and the registrant row."""
    fam = read_csv(V5_FAM)
    fam = fam[~fam['test'].astype(str).str.startswith('BRIDGE')].reset_index(drop=True)
    reg = fam[fam['test'].str.startswith('Form 499')].iloc[0]
    return fam, reg
LEDGER_MD = 'outputs/ESSAY2_SAMPLE_ATTRITION_LEDGER.md'


def fix_text(s):
    """Repair UTF-8 text that was double-encoded through cp1252 (e.g. dashes in some notes)."""
    if not isinstance(s, str):
        return s
    out = []
    for line in s.split('\n'):
        try:
            out.append(line.encode('cp1252').decode('utf-8'))
        except (UnicodeEncodeError, UnicodeDecodeError):
            out.append(line)
    return '\n'.join(out)


# ---------------------------------------------------------------- inference-rung vocabulary
def rung_kind(name: str) -> str:
    """'governing' | 'comparison' | 'robustness' | 'hc3' for a rung label from the outputs."""
    n = str(name).lower()
    if 'hc3' in n:
        return 'hc3'
    if 'cv3' in n or 'jackknife' in n:
        return 'governing'
    if 'webb' in n:
        return 'robustness'
    if 'wcr' in n or ('restricted' in n and 'unrestricted' not in n):
        return 'governing'
    return 'comparison'


def rung_name(name: str) -> str:
    """Plain-words name for a rung label from the outputs."""
    n = str(name).lower()
    if 'hc3' in n:
        return 'HC3 (comparison only)'
    if 'cv3' in n or 'jackknife' in n:
        return 'CV3 cluster jackknife (governing)'
    if 'webb' in n:
        return 'Wild cluster bootstrap, Webb weights (robustness)'
    if 'wcu' in n or 'unrestricted' in n:
        return 'Wild cluster bootstrap, unrestricted (comparison)'
    if 'wcr' in n or 'restricted' in n:
        return 'Wild cluster bootstrap, restricted (governing)'
    if 'cv1' in n or 'cluster' in n:
        return 'CV1 clustered on parent filer entity (comparison)'
    return str(name)


ROLE = {
    'governing': 'Governing',
    'comparison': 'Comparison',
    'robustness': 'Robustness',
    'hc3': 'Comparison only',
}
KIND_COLOR = {
    'governing': COLORS['navy'],
    'comparison': COLORS['comparison'],
    'robustness': COLORS['comparison'],
    'hc3': COLORS['disqualified'],
}
KIND_LEGEND = {
    'governing': 'Governing rung',
    'comparison': 'Comparison rung',
    'robustness': 'Comparison rung',
    'hc3': 'HC3 (comparison only)',
}


def coef3(v):
    return fmt_num(v, 3, signed=True)


def coef3(v):
    """Signed, 3 decimals: the essay tables' precision for coefficients."""
    return fmt_num(v, 3, signed=True)


def num3(v):
    return fmt_num(v, 3)


def add_ci(df, lo='ci_lo', hi='ci_hi', d=3, col='ci'):
    df = df.copy()
    df[col] = [fmt_ci(a, b, d) for a, b in zip(df[lo], df[hi])]
    return df


def legend_top():
    return dict(orientation='h', yanchor='bottom', y=1.02, xanchor='left', x=0)


def ladder_chart(df, coef_col, name_col, xlab):
    """Point estimate with CI per rung; zero line; governing rungs navy, HC3 lightest."""
    d = df.dropna(subset=['ci_lo', 'ci_hi']).copy()
    fig = go.Figure()
    shown = set()
    for _, r in d.iterrows():
        kind = rung_kind(r[name_col])
        col = KIND_COLOR[kind]
        leg = KIND_LEGEND[kind]
        label = rung_name(r[name_col])
        p_txt = fmt_p(r['p']) if 'p' in r else '—'
        fig.add_trace(go.Scatter(
            x=[r[coef_col]], y=[label], mode='markers', name=leg, legendgroup=leg,
            showlegend=leg not in shown,
            marker=dict(size=15, color=col, line=dict(color='white', width=1)),
            error_x=dict(type='data', symmetric=False,
                         array=[r['ci_hi'] - r[coef_col]],
                         arrayminus=[r[coef_col] - r['ci_lo']],
                         color=col, thickness=3, width=6),
            hovertemplate=(f"{label}<br>coefficient {coef3(r[coef_col])}<br>"
                           f"95% CI {fmt_ci(r['ci_lo'], r['ci_hi'], 3)}<br>"
                           f"p {p_txt}<extra></extra>")))
        shown.add(leg)
    fig.add_vline(x=0, line_dash='dash', line_color=COLORS['muted'])
    fig.update_layout(xaxis_title=xlab, height=150 + 60 * len(d), legend=legend_top(),
                      margin=dict(l=10, r=20, t=50, b=50),
                      yaxis=dict(autorange='reversed'))
    return fig


def ladder_table(d, name_col, download=None):
    show = add_ci(d)
    show['rung_label'] = show[name_col].map(rung_name)
    show['role'] = show[name_col].map(lambda s: ROLE[rung_kind(s)])
    cols = {'rung_label': 'Inference rung', 'role': 'Role', 'coef': 'Coefficient', 'se': 'SE',
            'ci': '95% CI', 'p': 'p-value'}
    if 'df' in show.columns:
        cols['df'] = 'df'
    if 'B' in show.columns:
        cols['B'] = 'Bootstrap draws (B)'
    ui.table(show, columns=cols,
             formats={'Coefficient': coef3, 'SE': num3, 'p-value': fmt_p, 'df': fmt_int,
                      'Bootstrap draws (B)': fmt_int},
             download=download)


# ====================================================================== header
ui.page_header('Essay 2 — Information environment around breach notifications',
               'Is FCC Form 499 registration associated with how long a firm takes to notify the '
               'public of a breach, or with a lasting change in its return volatility afterwards?')
ui.framing_note()


def delay_v5():
    """Delay ladders on the v5 control (scripts/271); BRIDGE rows (old control) dropped."""
    d = e2v5_table('v5_t17_delay')
    return d[d['control'].astype(str).str.startswith('v5')].reset_index(drop=True)


def bridge_delay():
    d = e2v5_table('v5_t17_delay')
    return d[d['control'].astype(str).str.startswith('BRIDGE')].reset_index(drop=True)


def sec_findings():
    dl = delay_v5()
    d_cv3 = dl[(dl['outcome'] == dl['outcome'].iloc[0]) & dl['rung'].str.startswith('CV3')].iloc[0]
    vlad = e2v5_table('v5_t03_ladder')
    v_cv3 = vlad[vlad['rung'].str.startswith('CV3')].iloc[0]
    dr = e2v5_table('v5_t04_design_resolution').iloc[0]
    fam5, reg5 = v5_announcement()
    bh_txt = ('survives Benjamini–Hochberg' if str(reg5['bh_reject_05']) == 'True'
              else 'does not survive Benjamini–Hochberg')
    n_fam = len(fam5)

    def verdict(p):
        return 'null' if p >= 0.05 else 'rejects at 5%'

    ui.key_findings([
        f'**Primary 1 — disclosure delay ({verdict(d_cv3["p"])}).** Form 499 registrant events '
        f'notify {fmt_num(d_cv3["coef"], 1, signed=True)} days later on average '
        f'({d_cv3["outcome"]}), CV3 p = {fmt_p(d_cv3["p"])}; the design detects only effects of about '
        f'{fmt_num(d_cv3["mde80_cv3"], 0)} days or more with 80% power.',
        f'**Primary 2 — post-notification abnormal return volatility ({verdict(v_cv3["p"])}).** '
        f'Registrant coefficient {coef3(v_cv3["coef"])} daily pp (M4), CV3 p = {fmt_p(v_cv3["p"])}; '
        f'MDE at 80% power {num3(dr["mde80_daily"])} daily pp '
        f'({fmt_num(dr["mde80_ann"], 2)} pp annualized), {fmt_num(dr["mde_over_sesoi"], 2)} times the '
        'smallest effect of interest'
        + (' — an underpowered null, not evidence of equivalence.' if not bool(dr['ci90_inside_sesoi'])
           else '.'),
        f'**Secondary (exploratory, added after the primary nulls) — announcement-window '
        f'elevation.** Registrant coefficient {coef3(reg5["coef"])} daily pp, CV3 p = '
        f'{fmt_p(reg5["p"])}; {bh_txt} within its {n_fam}-test exploratory family.',
    ])


guard(sec_findings)

st.markdown(
    'The essay asks two descriptive questions about publicly traded firms that notified a data breach '
    'after the CPNI breach rule (47 CFR 64.2011) took effect: **(a)** is FCC Form 499 registration '
    'status associated with how long a firm takes to notify the public, and **(b)** is it associated '
    'with a persistent change in the firm\'s abnormal return volatility after notification? '
    'The rule sets a notification clock for law enforcement and an embargo on public disclosure until '
    'that clock runs — a *floor* on how soon a registered carrier may go public, not a ceiling on how '
    'late it may do so. Both primary answers are nulls; an exploratory secondary result on the '
    'announcement window is reported with its full history below.')

# ====================================================================== sample
ui.section('Sample')


def sec_sample():
    d = read_csv(T1)[['final_cik', 'fcc_form499']]
    v = e2v5_constants()
    n = len(d)
    tr = d[d['fcc_form499'] == 1]
    g = d['final_cik'].nunique()
    g1 = tr['final_cik'].nunique()
    c = st.columns(5)
    c[0].metric('Events (N)', fmt_int(n))
    c[1].metric('Form 499 registrant events', fmt_int(len(tr)), help=f'{n - len(tr):,} other events')
    c[2].metric('Registrant parents (G1)', fmt_int(g1))
    c[3].metric('Clusters (parent filer entities, G)', fmt_int(g))
    c[4].metric('Effective clusters (G*)', fmt_num(v['primary_G_star'], 1),
                help=f'Carter–Schnepel–Steigerwald; cluster-size CV {fmt_num(v["cluster_size_cv_ddof0"], 2)}')
    if not (int(v['primary_N']) == n and int(v['primary_G']) == g and int(v['primary_G1']) == g1):
        st.warning('The v5 constants report a different N/G/G1 than the final-sample file — '
                   'check the pipeline outputs.')
    st.caption(f'With G1 = {g1} registrant parents, conventional clustered SEs are unreliable; the '
               'governing inference rung throughout is CV3 (cluster jackknife on the parent filer '
               'entity) with the restricted wild cluster bootstrap. HC3 is shown only for comparison.')
    source(T1 + ' (aggregate counts only; the frozen sample scripts/263 asserts)', V5C)
    with st.expander('Sample attrition ledger'):
        st.markdown(fix_text(e2_ledger_md()))
        source(LEDGER_MD)


guard(sec_sample)

# ====================================================================== primary 1: delay
ui.section('Primary result 1 — Disclosure delay')


def sec_delay():
    lad = delay_v5()
    outcomes = list(dict.fromkeys(lad['outcome']))
    first = lad.iloc[0]
    st.markdown(
        f'Disclosure delay (days from breach to the agency reporting date) regressed on Form 499 '
        f'registration and the M4 controls, with the v5 pre-window volatility as the volatility control; '
        f'N = {fmt_int(first["N"])}, {fmt_int(first["n_treated"])} registrant events, '
        f'G = {fmt_int(first["G"])}, G1 = {fmt_int(first["G1"])}. Three codings of the outcome; every '
        'rung of the inference ladder is shown. Navy = governing rungs.')
    tabs = st.tabs([oc[0].upper() + oc[1:] for oc in outcomes])
    for tab, oc in zip(tabs, outcomes):
        with tab:
            d = lad[lad['outcome'] == oc].copy()
            gov = d[d['rung'].str.startswith('CV3')].iloc[0]
            wcr = d[d['rung'].str.startswith('WCR restricted')].iloc[0]
            unit = 'days' if 'log' not in oc else 'log(1+days)'
            dp = 2 if 'log' not in oc else 3   # the essay's Table 14 precision
            c = st.columns(4)
            c[0].metric('Registrant coefficient', fmt_num(gov['coef'], dp, signed=True), help=unit)
            c[1].metric('CV3 p (governing)', fmt_p(gov['p']))
            c[2].metric('Bootstrap p (governing)', fmt_p(wcr['p']))
            c[3].metric('MDE, 80% power', fmt_num(gov['mde80_cv3'], dp), help=f'units: {unit}')
            ui.chart(ladder_chart(d, 'coef', 'rung', f'Registrant coefficient ({unit}), 95% CI'))
            slug = re.sub(r'[^a-z0-9]+', '_', oc.lower()).strip('_')
            ladder_table(d, 'rung', download=f'essay2_delay_ladder_{slug}.csv')
            st.caption(
                f'The smallest effect this design could detect with 80% power on the governing rung is '
                f'{fmt_num(gov["mde80_cv3"], 2)} ({unit}). The null is therefore uninformative about '
                'smaller effects; it is reported as an underpowered null, not as evidence of no '
                'association.')
    source(f'{V5}/v5_t17_delay.csv (v5 control rows)')

    with st.expander(f'Delay on the earlier volatility control — {SUPERSEDED}'):
        b = bridge_delay()
        b = b[b['rung'].str.startswith('CV3')]
        ui.table(add_ci(b), columns={'outcome': 'Outcome', 'coef': 'Coefficient', 'se': 'CV3 SE',
                                     'ci': '95% CI', 'p': 'CV3 p', 'N': 'N'},
                 formats={'Coefficient': coef3, 'CV3 SE': num3, 'CV3 p': fmt_p, 'N': fmt_int})
        st.caption('The same regressions with the earlier raw-return pre-window SD as the control '
                   '(the defense-supplement ladder, scripts/249). Bridge rows only; the v5 rows above '
                   'are current.')
        source(f'{V5}/v5_t17_delay.csv (BRIDGE rows)')

    st.subheader('Delay distribution by group')
    d = read_csv(T1)[['fcc_form499', 'disclosure_delay_days']].dropna()
    q = e2v5_appendix('25D_delay_distribution')
    cap = float(q['p95'].max())
    fig = go.Figure()
    for grp, val, col in [('Form 499 registrant', 1, TREATED), ('Other firm', 0, CONTROL)]:
        x = d.loc[d['fcc_form499'] == val, 'disclosure_delay_days'].clip(upper=cap)
        fig.add_trace(go.Histogram(x=x, name=grp, marker_color=col, opacity=0.7,
                                   histnorm='percent', nbinsx=30))
    fig.update_layout(barmode='overlay', legend=legend_top(),
                      xaxis_title=f'Disclosure delay, days (top-coded at the larger group p95, '
                                  f'{cap:.0f} days, for display)',
                      yaxis_title='% of group', height=400, margin=dict(l=10, r=20, t=50, b=50))
    ui.chart(fig)
    tq = q.set_index('group')
    qd = q.copy()
    qd['group'] = qd['group'].map(lambda s: 'Form 499 registrant' if s == 'treated'
                                  else 'Other firm' if s == 'control' else s)
    f0 = lambda v: fmt_num(v, 0)  # noqa: E731
    f1 = lambda v: fmt_num(v, 1)  # noqa: E731
    ui.table(qd, columns={'group': 'Group', 'n': 'Events', 'zeros': 'Zero delay', 'p25': 'p25',
                          'p50': 'Median', 'p75': 'p75', 'p90': 'p90', 'p95': 'p95', 'max': 'Max',
                          'mean': 'Mean', 'sd': 'SD'},
             formats={'Events': fmt_int, 'Zero delay': fmt_int, 'p25': f0, 'Median': f0, 'p75': f0,
                      'p90': f0, 'p95': f0, 'Max': f0, 'Mean': f1, 'SD': f1})
    te = e2v5_table('v5_t17d_delay_distribution_tests')
    bf = te[te['test'] == 'Brown-Forsythe, all delays'].iloc[0]
    st.caption(
        f'Medians are close (registrant {tq.loc["treated", "p50"]:.0f} vs other '
        f'{tq.loc["control", "p50"]:.0f} days) and both groups have a mass of zero delays '
        f'({tq.loc["treated", "zeros"]:.0f} of {tq.loc["treated", "n"]:.0f} registrant, '
        f'{tq.loc["control", "zeros"]:.0f} of {tq.loc["control", "n"]:.0f} other). The registrant mean '
        'is pulled up by a long right tail, which is why the capped and log codings are reported; the '
        f'Brown–Forsythe test of equal spread gives p = {fmt_p(bf["p"])}. All values in days.')
    source(f'{V5}/appendix/25D_delay_distribution.csv', f'{V5}/v5_t17d_delay_distribution_tests.csv',
           T1 + ' (delay variable only)')


guard(sec_delay)

# ====================================================================== primary 2: volatility
ui.section('Primary result 2 — Post-notification abnormal return volatility')

DESC_LABELS = {
    'dv': 'Change in abnormal return volatility (daily pp)',
    'pre_sd': 'Pre-window abnormal return volatility, [−60, −11] (daily pp)',
    'post_sd': 'Post-window abnormal return volatility, [+1, +20] (daily pp)',
    'delay_w': 'Disclosure gap, capped at p99 (days)',
    'firm_size_log': 'Log total assets',
    'leverage': 'Leverage',
    'roa': 'Return on assets',
    'health_breach': 'Health-breach flag (share)',
    'prior_events': 'Prior breach events',
}


def sec_vol():
    lad = e2v5_table('v5_t03_ladder')
    coef = lad['coef'].iloc[0]
    gov = lad[lad['rung'].str.startswith('CV3')].iloc[0]
    wcr = lad[lad['rung'].str.startswith('WCR restricted')].iloc[0]
    hc3 = lad[lad['rung'] == 'HC3'].iloc[0]
    c = st.columns(4)
    c[0].metric('Registrant coefficient (daily pp)', coef3(coef))
    c[1].metric('CV3 p (governing)', fmt_p(gov['p']))
    c[2].metric('Bootstrap p (governing)', fmt_p(wcr['p']))
    c[3].metric('HC3 p (comparison only)', fmt_p(hc3['p']))
    st.markdown(
        f'The dependent variable is the SD of daily abnormal returns (stock return minus the CRSP '
        f'value-weighted market return) over trading days [+1, +20] after the agency reporting date '
        f'minus the same SD over [−60, −11], in percentage points; primary model M4, '
        f'N = {fmt_int(gov["N"])}. The estimate is positive ({coef3(coef)}) but every calibrated rung '
        f'includes zero: CV3 95% CI {fmt_ci(gov["ci_lo"], gov["ci_hi"], 3)}. Even the HC3 rung, which '
        f'ignores clustering, does not reject (p = {fmt_p(hc3["p"])}).')
    ui.chart(ladder_chart(lad, 'coef', 'rung', 'Registrant coefficient (daily pp), 95% CI'))
    ladder_table(lad, 'rung', download='essay2_volatility_ladder.csv')
    st.caption('OLS, HC1 and HC3 treat events as independent and understate the SE when treatment '
               'varies across few parents; CV1 clusters on the parent filer entity but is biased '
               'downward with few treated clusters; CV3 and the restricted bootstrap govern; the '
               'unrestricted and Webb bootstraps are robustness rows and report a p-value only.')
    source(f'{V5}/v5_t03_ladder.csv')

    st.subheader('What the design can and cannot rule out')
    dr = e2v5_table('v5_t04_design_resolution').iloc[0]
    c = st.columns(4)
    c[0].metric('MDE80, daily pp', num3(dr['mde80_daily']))
    c[1].metric('MDE80, annualized pp', fmt_num(dr['mde80_ann'], 2))
    c[2].metric('SESOI, daily pp', num3(dr['sesoi_daily']))
    c[3].metric('90% CI inside ± SESOI?', 'Yes' if bool(dr['ci90_inside_sesoi']) else 'No')
    s = dr['sesoi_daily']
    fig = go.Figure()
    fig.add_shape(type='rect', x0=-s, x1=s, y0=-0.5, y1=0.5, fillcolor=COLORS['band'],
                  line=dict(color=COLORS['navy'], width=1, dash='dot'))
    fig.add_trace(go.Scatter(
        x=[coef], y=['90% CI'], mode='markers', name='Estimate with 90% CI',
        marker=dict(size=15, color=COLORS['navy']),
        error_x=dict(type='data', symmetric=False, array=[dr['ci90_hi'] - coef],
                     arrayminus=[coef - dr['ci90_lo']], color=COLORS['navy'], thickness=4, width=10),
        hovertemplate=(f'estimate {coef3(coef)}<br>90% CI '
                       f'{fmt_ci(dr["ci90_lo"], dr["ci90_hi"], 3)}<extra></extra>')))
    fig.add_trace(go.Scatter(x=[None], y=[None], mode='markers', name=f'± SESOI ({num3(s)})',
                             marker=dict(size=14, symbol='square', color=COLORS['band'],
                                         line=dict(color=COLORS['navy'], width=1))))
    fig.add_vline(x=0, line_dash='dash', line_color=COLORS['muted'])
    fig.update_layout(height=230, xaxis_title='Registrant coefficient, daily pp',
                      legend=legend_top(), margin=dict(l=10, r=20, t=50, b=50))
    ui.chart(fig)
    st.caption(
        f'TOST: the lower test rejects (p = {fmt_p(dr["tost_p_lower"])}), so effects below −SESOI are '
        f'ruled out; the upper test does not (p = {fmt_p(dr["tost_p_upper"])}), so a positive effect as '
        f'large as SESOI ({num3(s)} daily pp, {fmt_num(dr["sesoi_ann"], 2)} annualized) cannot be '
        f'excluded. The 90% CI {fmt_ci(dr["ci90_lo"], dr["ci90_hi"], 3)} is not inside ± SESOI: a '
        f'directional, underpowered null. An MDE80 of 5 pp annualized would need '
        f'{fmt_int(dr["required_parents_5pp_ann"])} treated parents; as treated parents grow without '
        f'limit the MDE80 falls only to {num3(dr["floor_daily"])} daily pp.'
        if not bool(dr['ci90_inside_sesoi']) else
        f'The 90% CI {fmt_ci(dr["ci90_lo"], dr["ci90_hi"], 3)} lies inside ± {num3(s)}.')
    t4 = add_ci(e2v5_table('v5_t04_design_resolution'), 'ci90_lo', 'ci90_hi')
    ui.table(t4, columns={'sesoi_daily': 'SESOI, daily pp', 'mde80_daily': 'MDE80, daily pp',
                          'mde80_ann': 'MDE80, annualized pp', 'mde_over_sesoi': 'MDE80 / SESOI',
                          'ci': '90% CI', 'tost_p_lower': 'TOST p (lower)',
                          'tost_p_upper': 'TOST p (upper)',
                          'required_parents_5pp_ann': 'Treated parents for MDE80 = 5 pp ann.'},
             formats={'SESOI, daily pp': num3, 'MDE80, daily pp': num3, 'TOST p (lower)': fmt_p,
                      'TOST p (upper)': fmt_p, 'Treated parents for MDE80 = 5 pp ann.': fmt_int})
    source(f'{V5}/v5_t04_design_resolution.csv')

    with st.expander('Descriptive statistics by registration'):
        a = e2v5_appendix('02A_descriptives_v5')
        b = e2v5_appendix('02B_descriptives_v5_differences').set_index('variable')
        tr = a[a['group'] == 'treated'].set_index('variable')
        co = a[a['group'] == 'control'].set_index('variable')
        t2 = pd.DataFrame({'variable': tr.index, 'mean_t': tr['mean'].values, 'sd_t': tr['sd'].values,
                           'mean_c': co.loc[tr.index, 'mean'].values, 'sd_c': co.loc[tr.index, 'sd'].values,
                           'diff': b.loc[tr.index, 'diff'].values, 'p': b.loc[tr.index, 'p'].values})
        t2['variable'] = t2['variable'].map(lambda v_: DESC_LABELS.get(v_, v_))
        ui.table(t2, columns={'variable': 'Variable', 'mean_t': 'Mean (registrant)',
                              'sd_t': 'SD (registrant)', 'mean_c': 'Mean (other)', 'sd_c': 'SD (other)',
                              'diff': 'Difference', 'p': 'Welch p'},
                 formats={c_: num3 for c_ in ('Mean (registrant)', 'SD (registrant)', 'Mean (other)',
                                              'SD (other)', 'Difference')} | {'Welch p': fmt_p})
        st.caption('Registrant events come from markedly larger firms (log total assets), the main '
                   'reason the size-quartile checks below exist.')
        source(f'{V5}/appendix/02A_descriptives_v5.csv', f'{V5}/appendix/02B_descriptives_v5_differences.csv')


guard(sec_vol)

# ====================================================================== secondary
ui.section('Secondary result — Announcement-window elevation')


def sec_announce():
    fam, reg = v5_announcement()
    lad = read_csv(V5_LAD)
    old = e2_table('t50_announcement_contrast').query("level == 'L3'").iloc[0]
    v = read_json('outputs/essay2_v5/constants_essay2.json')['values']
    n_full = len(read_csv(T1))
    cv3 = lad[lad['rung'].str.startswith('CV3')].iloc[0]
    wcr = lad[lad['rung'].str.startswith('WCR restricted')].iloc[0]

    st.info(
        f'**History — read before the number.** This test is not one of the essay\'s original '
        f'hypotheses. It was added by the rescoping directive after the primary tests had returned '
        f'nulls. It is exploratory: one of a {len(fam)}-test exploratory family, and the test and its '
        f'first result appear together in commit 115a72f. It is reported as a secondary result, '
        f'estimated on all N = {fmt_int(cv3["N"])} of {fmt_int(n_full)} events (market-adjusted '
        f'returns need no estimation window).', icon=':material/history:')

    c = st.columns(4)
    c[0].metric('Coefficient (daily pp)', coef3(cv3['coef']))
    c[1].metric('CV3 p (governing)', fmt_p(cv3['p']))
    c[2].metric('Bootstrap p (governing)', fmt_p(wcr['p']))
    c[3].metric('N', fmt_int(cv3['N']))
    rungs = lad.assign(label=lad['rung'].map(rung_name),
                       role=lad['rung'].map(lambda r_: ROLE[rung_kind(r_)]))
    ui.table(rungs, columns={'label': 'Inference rung', 'role': 'Role', 'coef': 'Coefficient',
                             'se': 'SE', 'p': 'p-value', 'ci_lo': '95% CI low', 'ci_hi': '95% CI high'},
             formats={'Coefficient': coef3, 'SE': num3, 'p-value': fmt_p, '95% CI low': num3,
                      '95% CI high': num3},
             download='essay2_v5_announcement_ladder.csv')
    st.markdown(
        f'Announcement-window elevation is the SD of market-adjusted returns over trading days '
        f'[−4, +4] around the agency reporting date minus the SD over [−25, −5]. Form 499 events show '
        f'more elevation than other events by {coef3(cv3["coef"])} daily pp after controls '
        f'(CV3 p = {fmt_p(cv3["p"])}; restricted bootstrap p = {fmt_p(wcr["p"])}). The mean elevation is '
        f'{coef3(v["ann_treated_elev"])} for registrant events and {coef3(v["ann_control_elev"])} for '
        'other events, so the differential describes other firms\' notifications as slightly '
        'volatility-damping and registrants\' as roughly neutral.')
    st.caption(
        f'{SUPERSEDED[0].upper() + SUPERSEDED[1:]}: market-model residuals, N = {fmt_int(old["n"])}, '
        f'coefficient {coef3(old["coef"])}, CV3 p = {fmt_p(old["p_cv3"])} (scripts/175, t50). '
        'Replaced by the v5 estimate above.')
    source(V5_LAD, f'{E2}/t50_announcement_contrast.csv')

    st.subheader('Breach notifications vs the same firms\' earnings announcements')
    lab = {'earnings elevation (mean)': 'Earnings elevation', 'breach elevation (mean)': 'Breach elevation',
           'breach minus earnings (contrast)': 'Contrast (breach − earnings)'}
    l1 = fam[fam['test'].isin(list(lab))].copy()
    l1['label'] = l1['test'].map(lab)

    def bar_color(r_):
        if 'contrast' in r_:
            return COLORS['red']
        return TREATED if 'earn' in r_ else CONTROL

    fig = go.Figure(go.Bar(
        x=l1['label'], y=l1['coef'], marker_color=[bar_color(r_) for r_ in l1['test']],
        error_y=dict(type='data', array=1.96 * l1['se'], color=COLORS['text'], thickness=1.5),
        hovertemplate='%{x}<br>%{y:+.3f}<extra></extra>'))
    fig.add_hline(y=0, line_color=COLORS['muted'])
    fig.update_layout(yaxis_title='daily pp (bars = ± 1.96 SE)', height=380, showlegend=False,
                      margin=dict(l=10, r=20, t=30, b=50))
    ui.chart(fig)
    ui.table(l1, columns={'label': 'Quantity', 'coef': 'Coefficient', 'se': 'SE', 'N': 'N'},
             formats={'Coefficient': coef3, 'SE': num3, 'N': fmt_int})
    e = l1[l1['test'].str.startswith('earnings')].iloc[0]
    b = l1[l1['test'].str.startswith('breach elevation')].iloc[0]
    st.caption(
        f'The same instrument that registers earnings announcements ({coef3(e["coef"])}, '
        f'N = {fmt_int(e["N"])}) registers essentially nothing at breach notifications '
        f'({coef3(b["coef"])}, N = {fmt_int(b["N"])}). This is the design-validation result: the '
        'persistent-window null is not an artifact of an insensitive measure.')
    source(V5_FAM)

    st.subheader('Multiplicity — Benjamini–Hochberg within the exploratory family')
    bh = fam.assign(test=fam['test'].map(lambda t_: t_[0].upper() + t_[1:]),
                    decision=fam['bh_reject_05'].map(lambda x: 'Reject' if str(x) == 'True' else 'Fail to reject'))
    ui.table(bh, columns={'test': 'Test', 'p': 'p-value', 'bh_adj_p': 'BH-adjusted p', 'inference': 'SE',
                          'decision': 'Decision (FDR 5%)'},
             formats={'p-value': fmt_p, 'BH-adjusted p': fmt_p})
    st.caption(
        f'The Form 499 test is evaluated at its CV3 p-value and '
        f'{"survives" if str(reg["bh_reject_05"]) == "True" else "does not survive"} BH within its '
        f'{len(fam)}-test exploratory family (BH-adjusted p = {fmt_p(reg["bh_adj_p"])}). Program-wide, '
        f'the v5 analysis enumerates {fmt_int(v["program_tests_total"])} tests. This is the only Form 499 '
        'coefficient in the essay that survives calibrated inference; it is one rejection among many '
        'tests and is reported as such.')
    source(V5_FAM, 'outputs/essay2_v5/constants_essay2.json')
    with st.expander(f'Full announcement-contrast report — {SUPERSEDED}'):
        st.caption('Defense-era report (scripts/175): its numbers are the superseded market-model '
                   'specification, and its "pre-specified" wording predates the exploratory label.')
        st.text(fix_text(read_text(CONTRAST_MD)))
        source(CONTRAST_MD)


guard(sec_announce)

# ====================================================================== chair's checks
ui.section('Chair\'s checks',
           'Two checks requested after the defense (scripts/264 and 269, committed b7c0b13).')


def sec_chair():
    v = e2v5_constants()
    st.markdown('**Primary model M4 on events reported before December 18, 2023**')
    rows = pd.DataFrame([
        dict(sample='Full sample (primary)', N=v['primary_N'], treated=v['primary_treated'],
             G1=v['primary_G1'], G=v['primary_G'], G_star=v['primary_G_star'], coef=v['primary_coef'],
             se=v['primary_se_cv3'], p=v['primary_p_cv3'], p_wcr=v['primary_p_wcr']),
        dict(sample=f'Reported before {v["pre20231218_cutoff"]}', N=v['pre20231218_N'],
             treated=v['pre20231218_treated'], G1=v['pre20231218_G1'], G=v['pre20231218_G'],
             G_star=v['pre20231218_G_star'], coef=v['pre20231218_coef'], se=v['pre20231218_se_cv3'],
             p=v['pre20231218_p_cv3'], p_wcr=v['pre20231218_p_wcr']),
    ])
    ui.table(rows, columns={'sample': 'Sample', 'N': 'N', 'treated': 'Registrant events',
                            'G1': 'Registrant parents', 'G': 'G', 'G_star': 'G*',
                            'coef': 'Coefficient', 'se': 'CV3 SE', 'p': 'CV3 p', 'p_wcr': 'WCR p'},
             formats={'N': fmt_int, 'Registrant events': fmt_int, 'Registrant parents': fmt_int,
                      'G': fmt_int, 'G*': lambda x: fmt_num(x, 1), 'Coefficient': coef3,
                      'CV3 SE': num3, 'CV3 p': fmt_p, 'WCR p': fmt_p})
    st.caption(
        f'The restriction drops {fmt_int(v["pre20231218_dropped_treated"])} registrant and '
        f'{fmt_int(v["pre20231218_dropped_control"])} other events and keeps every registrant parent; '
        'the estimate stays positive and the test still does not reject. Full ladder, seed 499. This '
        'check is reported as a robustness constant and is not counted in the program test total.')
    source(V5C + ' (pre20231218_* keys, scripts/269)')

    st.markdown('**Event outcomes by type of information exposed (descriptive, Table A1)**')
    cells = read_csv(FIN_CELLS)
    lab = {'financial': 'Financial', 'non-financial': 'Non-financial', 'unknown': 'Unknown'}
    cells['cell'] = [f'{lab.get(c_, c_)}, {"Form 499 registrant" if r_ == 1 else "other firm"}'
                     for c_, r_ in zip(cells['info_class'], cells['registrant'])]
    ui.table(cells, columns={'cell': 'Information type, group', 'events': 'Events',
                             'parents': 'Parent filer entities', 'car_mean': 'CAR [−1, +1] %, mean',
                             'car_median': 'CAR [−1, +1] %, median', 'dvol_mean': 'Change in volatility, mean',
                             'dvol_median': 'Change in volatility, median'},
             formats={'Events': fmt_int, 'Parent filer entities': fmt_int,
                      'CAR [−1, +1] %, mean': coef3, 'CAR [−1, +1] %, median': coef3,
                      'Change in volatility, mean': coef3, 'Change in volatility, median': coef3})
    st.caption(
        'Descriptive only: no regression is estimated, no test is reported, and no inference is drawn. '
        'An event is financial when the Privacy Rights Clearinghouse information-affected field (the '
        'field the health flag uses) mentions payment cards, bank or financial accounts, routing '
        'numbers, Social Security numbers, tax identifiers, financial information or records, payment '
        'information, CVVs or security codes; a bare account number does not count (carrier service '
        'accounts). Missing or all-unknown fields are coded unknown. The rule is stored as '
        '`fin_info_rule` in the constants. CAR is the sum of daily market-adjusted returns over trading '
        f'days [−1, +1] around the agency reporting date, in percent. Smallest cell: '
        f'{fmt_int(cells["parents"].min())} parent filer entities.')
    source(FIN_CELLS + ' (scripts/274 --appendix-financial)', f'{V5}/v5_event_panel.csv (scripts/264)')


guard(sec_chair)

# ====================================================================== robustness
ui.section('Robustness',
           'Each check re-estimates the primary volatility result (M4, CV3 by parent filer entity) '
           'unless the table says otherwise.')


def rob_windows():
    dp = e2v5_table('v5_t05_dynamic_path')
    bm = e2v5_table('v5_t06_benchmarks')
    blab = {'mkt_adj': 'Market-adjusted (primary)', 'mm': 'Market model', 'ff3': 'Fama–French 3-factor'}
    bm['label'] = [f'{blab.get(b_, b_)}, {w_}' for b_, w_ in zip(bm['benchmark'], bm['post_window'])]
    fig = go.Figure()
    for _, r in bm.iterrows():
        prim = r['benchmark'] == 'mkt_adj' and r['post_window'] == '[+1,+20]'
        col = COLORS['navy'] if prim else COLORS['comparison']
        fig.add_trace(go.Scatter(
            x=[r['coef']], y=[r['label']], mode='markers', showlegend=False,
            marker=dict(size=14, color=col),
            error_x=dict(type='data', symmetric=False, array=[r['ci3_hi'] - r['coef']],
                         arrayminus=[r['coef'] - r['ci3_lo']], color=col, thickness=3, width=6),
            hovertemplate=(f"{r['label']}<br>coefficient {coef3(r['coef'])}<br>CV3 p "
                           f"{fmt_p(r['p_cv3'])}<extra></extra>")))
    fig.add_vline(x=0, line_dash='dash', line_color=COLORS['muted'])
    fig.update_layout(xaxis_title='Registrant coefficient (daily pp), CV3 95% CI',
                      height=150 + 45 * len(bm), yaxis=dict(autorange='reversed'),
                      margin=dict(l=10, r=20, t=30, b=50))
    ui.chart(fig)
    ui.table(dp, columns={'post_window': 'Post-window', 'coef': 'Coefficient', 'se_cv3': 'CV3 SE',
                          'p_cv3': 'CV3 p', 'p_wcr': 'WCR p', 'bh_adj_p': 'BH-adjusted p', 'N': 'N'},
             formats={'Coefficient': coef3, 'CV3 SE': num3, 'CV3 p': fmt_p, 'WCR p': fmt_p,
                      'BH-adjusted p': fmt_p, 'N': fmt_int})
    st.caption(f'Post-windows ending at +5, +10 and +20 form one BH family of {len(dp)}; '
               f'{int((dp["p_cv3"] < 0.05).sum())} has CV3 p below .05. Model benchmarks need 80% of '
               f'[−250, −30], leaving N = {fmt_int(bm["N"].min())}.')
    source(f'{V5}/v5_t05_dynamic_path.csv', f'{V5}/v5_t06_benchmarks.csv')


def rob_placebo():
    t = e2v5_table('v5_t11_placebo')
    ui.table(t, columns={'outcome': 'Outcome', 'actual': 'Actual coefficient',
                         'placebo_mean': 'Placebo mean', 'placebo_sd': 'Placebo SD',
                         'draws_abs_ge_actual': 'Draws with |coef| ≥ actual', 'draws': 'Draws'},
             formats={'Actual coefficient': coef3, 'Placebo mean': coef3, 'Placebo SD': num3,
                      'Draws with |coef| ≥ actual': fmt_int, 'Draws': fmt_int})
    p = t[t['outcome'] == 'primary DV'].iloc[0]
    st.caption(f'Each draw gives every security a random quiet date (at least 120 trading days from any '
               f'breach notification and 30 from any earnings date; seed 499) and re-estimates M4. For '
               f'the primary outcome {fmt_int(p["draws_abs_ge_actual"])} of {fmt_int(p["draws"])} draws '
               'are at least as large in absolute value as the actual estimate.')
    source(f'{V5}/v5_t11_placebo.csv')


def rob_spec():
    t = e2v5_table('v5_t15b_spec_curve_permutation')
    ui.table(t, columns={'statistic': 'Statistic', 'observed': 'Observed', 'perm_p': 'Permutation p',
                         'null_mean': 'Null mean', 'draws': 'Draws', 'detail': 'Detail'},
             formats={'Observed': num3, 'Permutation p': fmt_p, 'Null mean': num3, 'Draws': fmt_int})
    st.caption('144 specifications (pre-window × post-window × benchmark × return type × '
               'winsorization); registration is permuted across parent filer entities. No permutation '
               'p is below .05.' if (t['perm_p'] >= 0.05).all() else
               'At least one permutation p is below .05.')
    source(f'{V5}/v5_t15b_spec_curve_permutation.csv')


def rob_fe():
    t = e2v5_table('v5_t13_fixed_effects')
    t['label'] = t['spec'].map(lambda s_: s_[0].upper() + s_[1:])
    ui.table(t, columns={'label': 'Fixed effects', 'coef': 'Coefficient', 'se_cv3': 'CV3 SE',
                         'p_cv3': 'CV3 p', 'p_hc3': 'HC3 p (comparison)', 'N': 'N',
                         'effective_obs': 'Events in mixed strata',
                         'effective_treated': 'Registrant events in mixed strata'},
             formats={'Coefficient': coef3, 'CV3 SE': num3, 'CV3 p': fmt_p, 'HC3 p (comparison)': fmt_p,
                      'N': fmt_int, 'Events in mixed strata': fmt_int,
                      'Registrant events in mixed strata': fmt_int})
    st.caption('With fixed effects the coefficient is identified only within strata holding both '
               'registrant and other events; the last two columns give that effective sample.')
    source(f'{V5}/v5_t13_fixed_effects.csv')


def rob_size():
    t = e2v5_table('v5_t12_size_quartiles')
    ci = e2v5_table('v5_t18c_quartile_ci90').set_index('quartile')
    fig = go.Figure(go.Bar(
        x=t['quartile'], y=t['coef'], marker_color=COLORS['comparison'],
        error_y=dict(type='data', symmetric=False, array=t['ci3_hi'] - t['coef'],
                     arrayminus=t['coef'] - t['ci3_lo'], color=COLORS['text'], thickness=1.5),
        hovertemplate='%{x}<br>%{y:+.3f}<extra></extra>'))
    fig.add_hline(y=0, line_color=COLORS['muted'])
    fig.update_layout(yaxis_title='Registrant coefficient (daily pp), CV3 95% CI', height=360,
                      showlegend=False, margin=dict(l=10, r=20, t=30, b=50))
    ui.chart(fig)
    t['ci90_inside'] = t['quartile'].map(lambda q_: 'Yes' if bool(ci.loc[q_, 'inside_sesoi']) else 'No')
    ui.table(t, columns={'quartile': 'Size quartile (log total assets)', 'N': 'N',
                         'treated_events': 'Registrant events', 'treated_parents': 'Registrant parents',
                         'coef': 'Coefficient', 'se_cv3': 'CV3 SE', 'p_cv3': 'CV3 p',
                         'bh_adj_p_cv3': 'BH-adjusted CV3 p', 'p_hc3': 'HC3 p (comparison)',
                         'mde80_cv3': 'MDE80', 'ci90_inside': '90% CI inside ± SESOI'},
             formats={'N': fmt_int, 'Registrant events': fmt_int, 'Registrant parents': fmt_int,
                      'Coefficient': coef3, 'CV3 SE': num3, 'CV3 p': fmt_p, 'BH-adjusted CV3 p': fmt_p,
                      'HC3 p (comparison)': fmt_p, 'MDE80': num3})
    few = t['treated_parents'] < 5
    st.caption(
        f'{int(few.sum())} of {len(t)} quartiles have fewer than five registrant parents; the smallest '
        f'quartile rests on {fmt_int(t["treated_events"].iloc[0])} registrant events at '
        f'{fmt_int(t["treated_parents"].iloc[0])} parent. HC3 p-values ignore clustering and are shown '
        'only to document over-rejection; no CV3 quartile estimate rejects.')
    source(f'{V5}/v5_t12_size_quartiles.csv', f'{V5}/v5_t18c_quartile_ci90.csv')


def rob_clusters():
    lp = e2v5_table('v5_t14b_leave_one_parent_out')
    inf = e2v5_table('v5_t14_influence')
    full = inf['coef'].iloc[0]
    fig = go.Figure(go.Scatter(
        x=lp['events'], y=lp['coef_without'], mode='markers', showlegend=False,
        marker=dict(size=10, color=COLORS['navy'], opacity=0.6, line=dict(color='white', width=1)),
        text=lp['parent'],
        hovertemplate='%{text}<br>events %{x}<br>coefficient without this parent %{y:+.3f}<extra></extra>'))
    fig.add_hline(y=full, line_dash='dot', line_color=COLORS['navy'],
                  annotation_text=f'full sample {coef3(full)}', annotation_position='top right')
    fig.add_hline(y=0, line_color=COLORS['muted'])
    fig.update_layout(xaxis_title='Events at the parent filer entity',
                      yaxis_title='Coefficient with this parent deleted', height=400,
                      margin=dict(l=10, r=20, t=30, b=50))
    ui.chart(fig)
    st.caption(
        f'{len(lp)} parent filer entities; leave-one-out coefficients range from '
        f'{coef3(lp["coef_without"].min())} to {coef3(lp["coef_without"].max())}, '
        f'{int((lp["coef_without"] < 0).sum())} with a negative sign.')
    ui.table(inf, columns={'check': 'Check', 'coef': 'Coefficient', 'se_cv3': 'CV3 SE', 'p_cv3': 'CV3 p',
                           'N': 'N', 'detail': 'Detail'},
             formats={'Coefficient': coef3, 'CV3 SE': num3, 'CV3 p': fmt_p, 'N': fmt_int})
    source(f'{V5}/v5_t14b_leave_one_parent_out.csv', f'{V5}/v5_t14_influence.csv')


ROB = [('Windows and benchmarks', rob_windows), ('Placebo dates', rob_placebo),
       ('Specification curve', rob_spec), ('Fixed effects', rob_fe), ('Size quartiles', rob_size),
       ('Influence', rob_clusters)]
for tab, (_, fn) in zip(st.tabs([n for n, _ in ROB]), ROB):
    with tab:
        guard(fn)
