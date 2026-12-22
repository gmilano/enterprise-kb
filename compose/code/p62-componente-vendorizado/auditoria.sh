#!/usr/bin/env bash
# Puerta 36 / pase 62 — gate run BEFORE the commit, never after.
# Invariants are ASSERTED here, not merely measured in prose (64-L13 de energy).
KB="${1:-/home/user/enterprise-kb}"; cd "$KB" || exit 2
FAIL=0; WARN=0
ok(){ printf '  ✅ %s\n' "$1"; }
bad(){ printf '  ❌ %s\n' "$1"; FAIL=$((FAIL+1)); }
warn(){ printf '  ⚠️  %s\n' "$1"; WARN=$((WARN+1)); }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "C1 — frontmatter on all 8 content files + envelope"
for f in $FILES compose/predictions_pase62.md; do
  if [ "$(head -1 "$f")" = "---" ] && sed -n '2,4p' "$f" | grep -q '^industry: enterprise$' \
     && sed -n '2,5p' "$f" | grep -q '^updated: 2026-12-22$' && sed -n '5p' "$f" | grep -q '^---$'; then :; else bad "frontmatter malformed: $f"; fi
done; [ $FAIL -eq 0 ] && ok "9/9 frontmatter blocks well-formed"

echo "C2 — region vocabulary is the CLOSED set of five"
for f in $FILES; do r=$(sed -n '2,5p' "$f" | grep '^region:' | sed 's/^region: *//');
  case "$r" in "North America"|"EMEA"|"APAC"|"LATAM"|"Global") ;; *) bad "region '$r' outside closed set in $f";; esac; done
ok "region field inside {North America,EMEA,APAC,LATAM,Global} in 8/8"

echo "C3 — trailing newline"
for f in $FILES; do [ -n "$(tail -c1 "$f")" ] && bad "no trailing newline: $f"; done; ok "newline 8/8"

echo "C4 — MARKER-AS-DATA: no header/placeholder row compiled as data"
# Detector NARROWED by inspecting the rows first (61-L9), never relaxed. See c4_marker.py.
if python3 -I compose/code/p62-componente-vendorizado/c4_marker.py $FILES; then
  ok "0 rows compiled as data (headers with a separator, and labels with a value beside them, are exempt by inspection)"
else bad "placeholder row(s) present as data"; fi

echo "C5 — liveness of every published slug by refs (NEVER by a pipe's exit code — 64-L2)"
n=0; while IFS=$'\t' read -r slug lic canal capa; do
  [ "$slug" = "slug" ] && continue
  refs=$(git ls-remote --heads "https://github.com/$slug" 2>/dev/null | wc -l)
  if [ "$refs" -ge 1 ]; then n=$((n+1)); else bad "DEAD slug refs=0: $slug"; fi
done < compose/code/p62-componente-vendorizado/repos.tsv
ok "$n/27 slugs live by refs>=1"

echo "C6 — negative control MUST be dead"
refs=$(git ls-remote --heads https://github.com/gmilano/repo-inventado-control-p62 2>/dev/null | wc -l)
[ "$refs" -eq 0 ] && ok "control gmilano/repo-inventado-control-p62 refs=0 (discriminator works)" || bad "control is ALIVE refs=$refs"

echo "C7 — intel/trends.md: ASCENDING, contiguous, count==max (NOT energy's descending T-series)"
mx=$(grep -o '^## [0-9]\+\.' intel/trends.md | grep -o '[0-9]\+' | sort -n | tail -1)
ct=$(grep -c '^## [0-9]\+\.' intel/trends.md)
srt=$(grep -o '^## [0-9]\+\.' intel/trends.md | grep -o '[0-9]\+' | tr '\n' ' ')
asc=$(echo "$srt" | tr ' ' '\n' | grep -v '^$' | sort -n | tr '\n' ' ')
[ "$mx" = "40" ] && [ "$ct" = "40" ] && ok "trends 1..40 contiguous (count==max==40)" || bad "trends count=$ct max=$mx (expected 40/40)"
[ "$srt" = "$asc" ] && ok "trends written ASCENDING in file order" || bad "trends order is NOT ascending — energy's descending convention leaked in"

echo "C8 — compose/patterns.md: Receta ASCENDING, max 190"
rmx=$(grep -o '^## Receta [0-9]\+' compose/patterns.md | grep -o '[0-9]\+$' | sort -n | tail -1)
rsrt=$(grep -o '^## Receta [0-9]\+' compose/patterns.md | grep -o '[0-9]\+$' | tr '\n' ' ')
rasc=$(echo "$rsrt" | tr ' ' '\n' | grep -v '^$' | sort -n | tr '\n' ' ')
[ "$rmx" = "190" ] && ok "Receta max = 190" || bad "Receta max=$rmx (expected 190)"
[ "$rsrt" = "$rasc" ] && ok "Recetas ASCENDING in file order" || bad "Recetas not ascending"

echo "C9 — sliding window of 4 in the three prepend files"
for f in agents/top.md repos/foundations.md verticals/solutions.md; do
  c=$(grep -c '^> ## 🔄 Pase ' "$f"); h=$(grep -o '^> ## 🔄 Pase [0-9]\+' "$f" | grep -o '[0-9]\+' | head -1)
  [ "$c" = "4" ] && [ "$h" = "62" ] && ok "$f stack=4, head=pase 62" || bad "$f stack=$c head=$h (expected 4 / 62)"
done

echo "C10 — market.md: 4 regions, 4 passes each, head is pase 62"
for r in "North America" "EMEA" "APAC" "LATAM"; do
  c=$(awk -v a="### $r" 'index($0,a)==1&&length($0)==length(a){f=1;next} f&&/^### /{exit} f&&/^#### 📌 Pase /{n++} END{print n+0}' intel/market.md)
  h=$(awk -v a="### $r" 'index($0,a)==1&&length($0)==length(a){f=1;next} f&&/^### /{exit} f&&/^#### 📌 Pase /{match($0,/[0-9]+/);print substr($0,RSTART,RLENGTH);exit}' intel/market.md)
  [ "$c" = "4" ] && [ "$h" = "62" ] && ok "$r: 4 passes, head=62" || bad "$r: passes=$c head=$h"
done

echo "C11 — one 'Opportunities by region' heading, and NO LATAM-only section"
[ "$(grep -c '^## Opportunities by region' intel/market.md)" = "1" ] && ok "single Opportunities-by-region heading" || bad "heading count != 1"
grep -qE '^## .*(LATAM|Latam|Latin America).*only|^## Oportunidades LATAM' intel/market.md && bad "LATAM-only section present" || ok "no LATAM-only section"

echo "C12 — sealed envelope is byte-identical to the seal"
s=$(sha256sum compose/predictions_pase62.md | cut -c1-12)
[ "$s" = "b23f87ac753a" ] && ok "envelope sha256_12=$s matches the seal" || bad "envelope CHANGED after sealing: $s != b23f87ac753a"

echo; echo "RESULT: $FAIL fallo(s), $WARN aviso(s)"
[ $FAIL -eq 0 ] && echo "🟢 VERDE — apto para commit" || echo "🔴 ROJO — NO COMMIT"
exit $FAIL
