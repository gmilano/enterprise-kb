#!/usr/bin/env python3
"""Puerta p60 — pre-commit gate for the enterprise KB (pase 60).

Asserts THIS KB's measured conventions. `energy` 64 proved that measuring a
convention is not enough (64-L13): it has to be asserted in code. The
conventions here are the OPPOSITE of energy's on several files, so nothing is
inherited -- every invariant below was measured on the pre-pass tree.
"""
import os, re, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
PASE, DATE = 60, '2026-12-22'
REGIONS = {'North America', 'EMEA', 'APAC', 'LATAM', 'Global'}  # closed vocabulary
FILES = ['agents/top.md', 'agents/trending.md', 'repos/foundations.md', 'repos/trending.md',
         'verticals/solutions.md', 'intel/market.md', 'intel/trends.md', 'compose/patterns.md']
PREPEND_BQ = ['agents/top.md', 'repos/foundations.md', 'verticals/solutions.md']
PREPEND_DATED = ['agents/trending.md', 'repos/trending.md']

fails, checks = [], 0
def ck(cond, label):
    global checks
    checks += 1
    if not cond:
        fails.append(label)

def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()

# C1 frontmatter: present, closed region vocabulary, date bumped
for p in FILES:
    s = read(p)
    m = re.match(r'---\nindustry: (\S+)\nregion: ([^\n]+)\nupdated: (\d{4}-\d{2}-\d{2})\n---\n', s)
    ck(m is not None, f'C1 frontmatter malformed: {p}')
    if m:
        ck(m.group(1) == 'enterprise', f'C1 industry != enterprise: {p}')
        ck(m.group(2) in REGIONS, f'C1 region outside closed vocabulary: {p} -> {m.group(2)!r}')
        ck(m.group(3) == DATE, f'C1 updated not bumped: {p} -> {m.group(3)}')

# C2 exactly one trailing newline
for p in FILES:
    s = read(p)
    ck(s.endswith('\n') and not s.endswith('\n\n'), f'C2 trailing newline: {p}')

# C3 blockquote stack PREPENDS and DESCENDS (measured: 59 > 58 > 57 at open)
for p in PREPEND_BQ:
    nums = [int(n) for n in re.findall(r'^> ## 🔄 Pase (\d+),', read(p), re.M)]
    ck(bool(nums) and nums[0] == PASE, f'C3 newest blockquote is not pase {PASE}: {p} -> {nums[:1]}')
    ck(nums == sorted(nums, reverse=True), f'C3 blockquote stack does not descend: {p} -> {nums[:5]}')

# C4 dated sections PREPEND and DESCEND; exactly one heading carries (latest)
for p in PREPEND_DATED:
    s = read(p)
    heads = re.findall(r'^## (\d{4}-\d{2}-\d{2})[^\n]*$', s, re.M)
    ck(bool(heads) and heads[0] == DATE, f'C4 newest dated section is not {DATE}: {p} -> {heads[:1]}')
    ck(heads == sorted(heads, reverse=True), f'C4 dated sections do not descend: {p}')
    latest = [h for h in re.findall(r'^## [^\n]*$', s, re.M) if '(latest)' in h]
    ck(len(latest) == 1, f'C4 expected exactly 1 heading with (latest): {p} -> {len(latest)}')

# C5 market.md: all four regions, each led by a pase-60 block, pase numbers descending
s = read('intel/market.md')
lines = s.split('\n')
region_at = {l.strip(): i for i, l in enumerate(lines)
             if l.strip() in ('### North America', '### EMEA', '### APAC', '### LATAM')}
ck(len(region_at) == 4, f'C5 expected 4 region sections, found {len(region_at)}')
order = sorted(region_at.values())
for name, start in region_at.items():
    end = next((o for o in order if o > start), len(lines))
    seg = '\n'.join(lines[start:end])
    pases = [int(n) for n in re.findall(r'^#### 📌 Pase (\d+),', seg, re.M)]
    ck(bool(pases) and pases[0] == PASE, f'C5 {name}: first pase block is not {PASE} -> {pases[:1]}')
    ck(pases == sorted(pases, reverse=True), f'C5 {name}: pase blocks do not descend -> {pases[:4]}')
# never a LATAM-only opportunities section
ck(s.count('## Opportunities by region') == 1, 'C5 Opportunities by region must appear exactly once')

# C6 ASCENDING series (the inverse of C3/C4 -- measured, not assumed)
nums = [int(n) for n in re.findall(r'^## (\d+)\.', read('intel/trends.md'), re.M)]
ck(nums == sorted(nums), f'C6 intel/trends.md must ASCEND -> tail {nums[-4:]}')
ck(nums[-1] == 33, f'C6 intel/trends.md should end at 33 -> {nums[-1]}')
rec = [int(n) for n in re.findall(r'^## Receta (\d+)', read('compose/patterns.md'), re.M)]
ck(rec == sorted(rec), f'C6 compose/patterns.md Recetas must ASCEND -> tail {rec[-4:]}')
ck(rec[-1] == 184, f'C6 Recetas should end at 184 -> {rec[-1]}')

# C7 MARKER-AS-DATA: no header/example row compiled as data (the fleet's recurring bug).
# A label with a VALUE beside it is exempt -- automotive measured 6/6 false positives
# when the detector flagged key-value row labels.
PLACEHOLDER = re.compile(r'^\|\s*(nombre|name|repo|repositorio|licencia|license|descripcion|'
                         r'descripción|agente|agent|url|ejemplo|example|xxx|tbd|todo|placeholder)'
                         r'(\s*\|\s*(nombre|name|repo|repositorio|licencia|license|descripcion|'
                         r'descripción|agente|agent|url|ejemplo|example|xxx|tbd|todo|placeholder))+\s*\|?\s*$', re.I)
marker_rows = []
for p in FILES:
    for n, l in enumerate(read(p).split('\n'), 1):
        if PLACEHOLDER.match(l.strip()):
            marker_rows.append(f'{p}:{n}: {l.strip()[:60]}')
ck(not marker_rows, f'C7 marker-as-data rows: {marker_rows[:3]}')

# C8 every repo this pass publishes is LIVE by refs, and the invented control is DEAD.
# `curl -sI github.com` is blind here (403 for real AND invented names, 5 passes running),
# so liveness is `git ls-remote` refs -- and `rc` after a pipe reports the pipe (60-L2 of energy 64).
def refs(slug):
    try:
        out = subprocess.run(['git', 'ls-remote', f'https://github.com/{slug}'],
                             capture_output=True, text=True, timeout=90)
        return len([x for x in out.stdout.split('\n') if x.strip()])
    except Exception:
        return -1

NEW = ['OpenHands/OpenHands', 'crewAIInc/crewAI', 'run-llama/llama_index', 'langchain-ai/langgraph',
       'openai/openai-agents-python', 'pydantic/pydantic-ai', 'microsoft/agent-framework',
       'langgenius/dify', 'BerriAI/litellm', 'mastra-ai/mastra', 'ossf/scorecard',
       'endoflife-date/endoflife.date', 'ossf/osv-schema', 'ossf/security-baseline',
       'ossf/wg-globalcyberpolicy', 'commonhaus/foundation', 'orcwg/cra-hub',
       'ossf/security-insights-spec', 'apache/ofbiz-framework', 'apache/ofbiz',
       'ever-co/gauzy', 'frappe/erpnext', 'Dolibarr/dolibarr', 'idempiere/idempiere',
       'metasfresh/metasfresh', 'nocobase/nocobase', 'maximhq/bifrost', 'ossf/si-tooling']
CONTROL = 'qwzflarnek/jamas-existio-60-control'
if os.environ.get('SKIP_NET') != '1':
    dead = [s for s in NEW if refs(s) < 1]
    ck(not dead, f'C8 dead slugs published: {dead}')
    ck(refs(CONTROL) == 0, 'C8 negative control must be DEAD (refs=0)')
    print(f'   [C8] {len(NEW) - len(dead)}/{len(NEW)} slugs live; control dead')

# C24 (sealed in compose/predictions_pase60.md BEFORE writing): no row asserts a CESE
# without a date or a declared threshold. Historic bound: 0 firings.
cese_rows = []
for p in FILES:
    for n, l in enumerate(read(p).split('\n'), 1):
        if re.search(r'\bcesad[oa]\b|\bha cesado\b|\bdej[óo] de ser custodio\b', l, re.I):
            if not re.search(r'\d{4}-\d{2}-\d{2}|\d+\s*(meses|mes|a[nñ]os|d[ií]as)|umbral', l, re.I):
                cese_rows.append(f'{p}:{n}: {l.strip()[:70]}')
ck(not cese_rows, f'C24 cese asserted without date or threshold: {cese_rows[:3]}')

print(f'\n{"🟢 GREEN" if not fails else "🔴 RED"} — {checks - len(fails)}/{checks} gates passed')
for f in fails:
    print('  ✗', f)
sys.exit(1 if fails else 0)
