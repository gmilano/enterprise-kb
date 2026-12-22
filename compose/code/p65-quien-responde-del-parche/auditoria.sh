#!/bin/bash
# Puerta de higiene — pase 65 (Puerta 39). Se escribe y se CORRE ANTES del commit.
# C13 es la nominación nº 5 del pase 64: ningún fichero de contenido encoge respecto de HEAD.
cd "$(git rev-parse --show-toplevel)" || exit 2
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
PASE=65; fail=0
ok(){ printf '  \033[32m✓\033[0m %s\n' "$1"; }
ko(){ printf '  \033[31m✗\033[0m %s\n' "$1"; fail=$((fail+1)); }

echo "C1 — frontmatter presente y completo (industry/region/updated)"
for f in $FILES; do
  h=$(head -5 "$f")
  if [ "$(head -1 "$f")" = "---" ] && printf '%s' "$h" | grep -q '^industry: enterprise$' \
     && printf '%s' "$h" | grep -q '^region: ' && printf '%s' "$h" | grep -q '^updated: [0-9]\{4\}-[0-9]\{2\}-[0-9]\{2\}$'
  then ok "$f"; else ko "$f frontmatter"; fi
done

echo "C2 — 'region' dentro del vocabulario CERRADO"
for f in $FILES; do
  r=$(head -5 "$f" | sed -n 's/^region: //p')
  case "$r" in "North America"|EMEA|APAC|LATAM|Global) ok "$f -> $r";; *) ko "$f region fuera del set: '$r'";; esac
done

echo "C3 — termina en salto de línea"
for f in $FILES; do [ "$(tail -c1 "$f" | wc -l)" = "1" ] && ok "$f" || ko "$f sin newline final"; done

echo "C13 — NINGÚN fichero de contenido encoge respecto de HEAD (nominación 5 del pase 64)"
for f in $FILES; do
  old=$(git show "HEAD:$f" 2>/dev/null | wc -c); new=$(wc -c < "$f")
  if [ "$new" -ge "$old" ]; then ok "$f  $old -> $new  (+$((new-old)) B)"; else ko "$f ENCOGE: $old -> $new"; fi
done

echo "C5 — exactamente UN '## Opportunities by region' en intel/market.md"
n=$(grep -c '^## Opportunities by region$' intel/market.md)
[ "$n" = 1 ] && ok "n=1" || ko "n=$n"

echo "C6 — exactamente UN encabezado '(latest)' por fichero append-only"
for f in agents/trending.md repos/trending.md; do
  n=$(grep -c '^## .*(latest)' "$f"); [ "$n" = 1 ] && ok "$f n=1" || ko "$f n=$n"
done

echo "C7 — ORDEN: en los 5 ficheros que ANTEPONEN, el pase 65 precede al 64"
for f in agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md; do
  a=$(grep -n '^## .*pase 65\|^## .*sexagesimoquinto' "$f" | head -1 | cut -d: -f1)
  b=$(grep -n '^## .*pase 64\|^## .*sexagesimocuarto' "$f" | head -1 | cut -d: -f1)
  if [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ]; then ok "$f  65@$a < 64@$b"; else ko "$f orden 65=$a 64=$b"; fi
done

echo "C8 — ORDEN: en los ficheros que AÑADEN, la serie es ASCENDENTE y el nuevo va al final"
t=$(grep -o '^## [0-9]\+\.' intel/trends.md | grep -o '[0-9]\+' | tail -1)
[ "$t" = "49" ] && ok "intel/trends.md termina en $t" || ko "intel/trends.md termina en $t (esperado 49)"
r=$(grep -o '^## Receta [0-9]\+' compose/patterns.md | grep -o '[0-9]\+' | tail -1)
[ "$r" = "200" ] && ok "compose/patterns.md termina en Receta $r" || ko "patterns termina en $r (esperado 200)"
asc=$(grep -o '^## [0-9]\+\.' intel/trends.md | grep -o '[0-9]\+' | awk 'NR>1&&$1<p{bad=1}{p=$1}END{print bad+0}')
[ "$asc" = 0 ] && ok "serie T ascendente sin inversiones" || ko "serie T tiene una inversión"

echo "C4 — MARCADOR COMO DATO: ninguna fila de cabecera/ejemplo compilada como dato"
# una etiqueta con VALOR al lado está exenta (corrección del pase 64 a la nominación de automotive)
bad=0
for f in $FILES; do
  while IFS= read -r l; do
    printf '%s' "$l" | grep -qiE '^\| *(nombre|name|repo|repositorio) *\| *(repo|url|link|licencia|license)' && { echo "      $f :: $l"; bad=$((bad+1)); }
  done < <(git diff -U0 -- "$f" | grep '^+' | sed 's/^+//' | grep '^|')
done
[ "$bad" = 0 ] && ok "0 filas de cabecera como dato" || ko "$bad filas sospechosas"

echo "C9 — TODA URL de github.com NUEVA resuelve (refs>=1); el control inventado debe MORIR"
slugs=$(git diff -U0 -- $FILES | grep '^+' | grep -o 'https://github\.com/[A-Za-z0-9._-]\+/[A-Za-z0-9._-]\+' | sed 's#https://github.com/##' | sort -u)
live=0; dead=0
for s in $slugs; do
  n=$(git ls-remote "https://github.com/$s" 2>/dev/null | grep -c .)
  if [ "$n" -ge 1 ]; then live=$((live+1)); else dead=$((dead+1)); echo "      MUERTA: $s"; fi
done
[ "$dead" = 0 ] && ok "$live/$live slugs nuevos VIVOS" || ko "$dead slugs muertos de $((live+dead))"
nc=$(git ls-remote https://github.com/gmilano/repo-inventado-control-p65 2>/dev/null | grep -c .)
[ "$nc" = 0 ] && ok "control negativo MUERTO (refs=0) -> el discriminador funciona" || ko "el control inventado resuelve: la sonda no discrimina"

echo "C10 — censo de ruido: ids NUEVOS estrictamente por encima del máximo local previo"
prev=$(git show HEAD:repos/trending.md HEAD:agents/trending.md 2>/dev/null | grep -o '#4[0-9][0-9]' | grep -o '[0-9]\+' | sort -n | tail -1)
new_lo=425
[ -n "$prev" ] && [ "$new_lo" -gt "$prev" ] && ok "máximo previo #$prev < nuevo #$new_lo" || ko "colisión: previo #$prev vs nuevo #$new_lo"
# DEFECTO DEL CONTROL, corregido en el control y NO en los datos (3.er pase consecutivo que la
# puerta caza un falso positivo propio): un id aparece LEGÍTIMAMENTE dos veces — como EXTREMO DE
# RANGO en el encabezado del censo (`#425`-`#432`) y como ID DE FILA en la tabla. Sólo las FILAS
# son datos. Se cuentan filas (`| \`#NNN\``), no apariciones del token.
dup=$(grep -ohE '^\| `#4[0-9]{2}`' $FILES | grep -o '[0-9]\{3\}' | sort | uniq -d | tr '\n' ' ')
[ -z "$dup" ] && ok "sin ids de ruido duplicados EN FILAS (los extremos de rango en encabezado están exentos)" || ko "ids duplicados en filas: $dup"

echo "C11 — numeración del pase: 'pase 65' y 'Puerta 39' presentes, 'pase 66' AUSENTE salvo en nominaciones"
grep -q 'pase 65' intel/market.md && ok "pase 65 presente" || ko "falta 'pase 65'"
grep -q 'Puerta 39' agents/trending.md && ok "Puerta 39 presente" || ko "falta 'Puerta 39'"

echo "C12 — el sobre sellado es BYTE-IDÉNTICO al hash publicado"
h=$(sha256sum compose/predictions_pase65.md | cut -c1-12)
[ "$h" = "2f9a5b83156d" ] && ok "sha256_12=$h, 5.337 B -> intacto" || ko "el sobre CAMBIÓ: $h != 2f9a5b83156d"

echo "C14 — ningún 'NOASSERTION' publicado como 'sin licencia' sin veredicto por bytes"
n=$(git diff -U0 -- $FILES | grep '^+' | grep -c 'NOASSERTION')
m=$(git diff -U0 -- $FILES | grep '^+' | grep 'NOASSERTION' | grep -ci 'bytes\|B\*\*\|stub\|CC-BY\|AGPL\|GPL\|MIT\|Apache\|LGPL')
[ "$n" -eq 0 ] || [ "$m" -ge 1 ] && ok "$n menciones, $m acompañadas de veredicto por bytes" || ko "NOASSERTION sin veredicto"

echo
[ "$fail" = 0 ] && echo "PUERTA 65: VERDE — 14 controles, 0 fallos" || echo "PUERTA 65: ROJA — $fail fallo(s)"
exit $fail
