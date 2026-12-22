#!/usr/bin/env bash
# Puerta 38 / pase 64 — gate run BEFORE the commit (64-L13: measuring a convention is not enough,
# it has to be ASSERTED IN CODE). Exits non-zero on any RED.
cd "$(dirname "$0")/../../.." || exit 2
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
fail=0; g(){ printf '%-62s %s\n' "$1" "$2"; [ "$2" = "RED" ] && fail=$((fail+1)); return 0; }

# C1 frontmatter
n=0; for f in $FILES; do head -1 "$f" | grep -q '^---$' && grep -q '^industry: enterprise$' "$f" && n=$((n+1)); done
g "C1 frontmatter industry: enterprise ($n/8)" "$([ $n -eq 8 ] && echo GREEN || echo RED)"

# C2 region closed vocabulary
bad=$(for f in $FILES; do sed -n '1,6p' "$f" | grep '^region:' | sed 's/^region: *//'; done | sort -u | grep -vE '^(North America|EMEA|APAC|LATAM|Global)$' | wc -l)
g "C2 region inside closed vocabulary (off-vocab=$bad)" "$([ "$bad" -eq 0 ] && echo GREEN || echo RED)"

# C3 trailing newline
n=0; for f in $FILES; do [ -n "$(tail -c1 "$f")" ] || n=$((n+1)); done
g "C3 files ending in newline ($n/8)" "$([ $n -eq 8 ] && echo GREEN || echo RED)"

# C4 PREPEND invariant: pase numbers DESCEND in the 3 banner files
ok=0; for f in agents/top.md repos/foundations.md verticals/solutions.md; do
  s=$(grep -oE '^> ## .*Pase [0-9]+' "$f" | grep -oE '[0-9]+$' | tr '\n' ' ')
  [ "$s" = "64 63 62 61 " ] && ok=$((ok+1)) || echo "    !! $f banner order: $s"
done
g "C4 banner stack == 4 and DESCENDING 64>63>62>61 ($ok/3)" "$([ $ok -eq 3 ] && echo GREEN || echo RED)"

# C5 trending files: newest dated section first, exactly one (latest)
ok=0; for f in agents/trending.md repos/trending.md; do
  first=$(grep -nE '^## 2026-' "$f" | head -1)
  c=$(grep -cE '^## .*\(latest\)' "$f")
  case "$first" in *sexagesimocuarto*) [ "$c" -eq 1 ] && ok=$((ok+1)) || echo "    !! $f (latest) count=$c";; *) echo "    !! $f newest not first: $first";; esac
done
g "C5 trending PREPEND + exactly one (latest) ($ok/2)" "$([ $ok -eq 2 ] && echo GREEN || echo RED)"

# C6 market.md: 4 regions, 4 pase blocks each, DESCENDING
ok=0; for r in "North America" EMEA APAC LATAM; do
  s=$(awk -v R="### $r" 'index($0,R)==1{f=1;next} f&&/^### /{exit} f&&/^#### 📌 Pase /{print}' intel/market.md | grep -oE 'Pase [0-9]+' | grep -oE '[0-9]+' | tr '\n' ' ')
  [ "$s" = "64 63 62 61 60 " ] && ok=$((ok+1)) || echo "    !! $r: $s"
done
g "C6 market.md 4 regions x 5 pase blocks, descending, NONE popped ($ok/4)" "$([ $ok -eq 4 ] && echo GREEN || echo RED)"

# C7 trends.md APPEND ascending, count==max, NO gaps (measured contiguous)
grep -oE '^## [0-9]+\.' intel/trends.md | grep -oE '[0-9]+' > /tmp/t64.txt
cnt=$(wc -l </tmp/t64.txt); mx=$(sort -n /tmp/t64.txt | tail -1)
asc=$(sort -n /tmp/t64.txt | diff -q - /tmp/t64.txt >/dev/null && echo yes || echo no)
g "C7 trends.md ascending=$asc count=$cnt max=$mx (expect 46/46)" "$([ "$cnt" = "$mx" ] && [ "$mx" = 46 ] && [ "$asc" = yes ] && echo GREEN || echo RED)"

# C8 patterns.md APPEND ascending to 196. NOTE: contiguity is NOT asserted here --
# measured count=155 != max=193 at open, so this series legitimately HAS GAPS (sealed in the envelope).
grep -oE '^## Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' > /tmp/r64.txt
rmx=$(sort -n /tmp/r64.txt | tail -1); rasc=$(sort -n /tmp/r64.txt | diff -q - /tmp/r64.txt >/dev/null && echo yes || echo no)
g "C8 patterns.md ascending=$rasc max=$rmx (expect 196, gaps ALLOWED)" "$([ "$rmx" = 196 ] && [ "$rasc" = yes ] && echo GREEN || echo RED)"

# C9 MARKER-AS-DATA, three conditions (measured, NOT loosened).
# A placeholder-leading row is rot ONLY IF (a) no separator row follows it -- a real Markdown
# header ALWAYS has one -- AND (b) its remaining cells carry NO value. Measured at open:
# 278 rows are legitimate headers, and the 6 that survive condition (a) are two-column
# key-value DATA rows whose 2nd cell holds a link or a licence. That is the SAME 6 false
# positives automotive measured, reproduced here by a different route (separator-adjacency
# instead of the label list) -- so condition (b) is required, and narrowing stops there.
rot=$(python3 -I -c "
import re
F='agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md'.split()
ph=re.compile(r'^\\| *(Nombre|Name|Repo|Repositorio|Licencia|License|Licence|TBD|Ejemplo|Example|xxx|\\.\\.\\.) *\\|',re.I)
sep=re.compile(r'^\\|[\\s:|-]*\\|\\s*\$')
n=0
for f in F:
    L=open(f,encoding='utf-8').read().split('\\n')
    for i,l in enumerate(L):
        if not ph.match(l): continue
        if sep.match(L[i+1] if i+1<len(L) else ''): continue          # (a) real header
        cells=[c.strip() for c in l.strip().strip('|').split('|')][1:]
        if any(c and not re.fullmatch(r'(-+|TBD|xxx|\\.\\.\\.|)',c,re.I) for c in cells): continue  # (b) has a value
        n+=1
print(n)")
g "C9 marker-as-data rows (placeholder, no separator, no value) = $rot" "$([ "$rot" -eq 0 ] && echo GREEN || echo RED)"

# C10 every NEW slug LIVE by refs>=1 (64-L2: rc after a pipe reports wc, so use refs), invented control DEAD
live=0; tot=0
for s in ossf/criticality_score ossf/scorecard opensource-observer/oss-funding funding-manifest/go-funding-json \
         funding-manifest/dir drips-network/app ecosyste-ms/funds OpenHands/OpenHands crewAIInc/crewAI \
         langchain-ai/langgraph openai/openai-agents-python pydantic/pydantic-ai maximhq/bifrost ag2ai/ag2 \
         microsoft/agent-framework langgenius/dify CycloneDX/specification ossf/osv-schema apache/ofbiz-framework \
         ossf/s2c2f securitytxt/security-txt opensourcepledge/opensourcepledge.com odoo/odoo frappe/erpnext \
         camunda/camunda n8n-io/n8n scala-steward-org/scala-steward apache/ofbiz; do
  tot=$((tot+1)); r=$(git ls-remote "https://github.com/$s" 2>/dev/null | wc -l)
  [ "$r" -ge 1 ] && live=$((live+1)) || echo "    !! DEAD slug: $s (refs=$r)"
done
ctl=$(git ls-remote https://github.com/gmilano/repo-inventado-control-p64 2>/dev/null | wc -l)
g "C10 slugs live $live/$tot ; invented control refs=$ctl (must be 0)" "$([ "$live" -eq "$tot" ] && [ "$ctl" -eq 0 ] && echo GREEN || echo RED)"

# C11 the redirect NAMED IN THE TEXT must really be dead (E64-L5 asserted, not just claimed)
a=$(git ls-remote https://github.com/apache/ofbiz-frameworks 2>/dev/null | wc -l)
b=$(git ls-remote https://github.com/apache/ofbiz-framework 2>/dev/null | wc -l)
g "C11 ofbiz-frameworks refs=$a (must 0) vs ofbiz-framework refs=$b (must >0)" "$([ "$a" -eq 0 ] && [ "$b" -ge 1 ] && echo GREEN || echo RED)"

# C12 sealed envelope byte-identical
h=$(python3 -I -c "import hashlib;print(hashlib.sha256(open('compose/predictions_pase64.md','rb').read()).hexdigest()[:12])")
g "C12 envelope sha256_12=$h (sealed 9e015a33a795)" "$([ "$h" = 9e015a33a795 ] && echo GREEN || echo RED)"

# C13 NO MASS DELETION. The gate closed GREEN 12/12 on a tree that had lost 6.780 lines of
# intel/market.md, because C6 asserted the COUNT of '#### 📌 Pase' markers and the count was
# still right. COUNTING MARKERS IS NOT MEASURING WHAT THEY MARK: that heading does not delimit
# a block -- it is followed by the whole body of its region. This control compares every content
# file against git HEAD and REFUSES any net line loss.
shrunk=0
for f in $FILES; do
  old=$(git show "HEAD:$f" 2>/dev/null | wc -l); new=$(wc -l < "$f")
  if [ "$new" -lt "$old" ]; then echo "    !! $f SHRANK $old -> $new ($((old-new)) lines lost)"; shrunk=$((shrunk+1)); fi
done
g "C13 no content file shrank vs HEAD (shrunk=$shrunk)" "$([ "$shrunk" -eq 0 ] && echo GREEN || echo RED)"

echo "----------------------------------------------------------------------"
[ $fail -eq 0 ] && echo "GATE: GREEN (13/13)" || echo "GATE: $fail RED"
exit $fail
