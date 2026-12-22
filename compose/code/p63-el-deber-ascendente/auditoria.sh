#!/bin/bash
# Puerta de higiene del pase 63 (Puerta 37). Se corre ANTES del commit.
# 64-L13: medir una convencion no basta, hay que ASERTARLA EN CODIGO.
cd "$(dirname "$0")/../../.." || exit 2
FAIL=0
ok(){ printf "  \033[32mGREEN\033[0m  %s\n" "$1"; }
no(){ printf "  \033[31m RED \033[0m  %s\n" "$1"; FAIL=1; }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== C1 frontmatter en los 8 ficheros =="
n=0; for f in $FILES; do
  head -1 "$f" | grep -q '^---$' && grep -q '^industry: enterprise$' "$f" && grep -q '^updated: 2026-12-22$' "$f" && n=$((n+1)) || no "C1 $f"
done; [ $n -eq 8 ] && ok "C1 8/8 con industry+updated"

echo "== C2 vocabulario CERRADO de region =="
bad=$(for f in $FILES; do sed -n '1,6p' "$f" | grep '^region:' ; done | sed 's/^region: *//' | sort -u | grep -vxE 'North America|EMEA|APAC|LATAM|Global')
[ -z "$bad" ] && ok "C2 region dentro del conjunto cerrado" || no "C2 valores fuera del vocabulario: $bad"

echo "== C3 newline final =="
n=0; for f in $FILES; do [ -n "$(tail -c1 "$f")" ] && no "C3 sin newline: $f" || n=$((n+1)); done
[ $n -eq 8 ] && ok "C3 8/8 terminan en newline"

echo "== C4 pila PREPEND == 4 exactos y la cima es 63 =="
for f in agents/top.md repos/foundations.md verticals/solutions.md; do
  st=$(grep -c '^> ## 🔄 Pase ' "$f")
  top=$(grep -oE '^> ## 🔄 Pase [0-9]+' "$f" | head -1 | grep -oE '[0-9]+')
  if [ "$st" = "4" ] && [ "$top" = "63" ]; then ok "C4 $f pila=4 cima=63"; else no "C4 $f pila=$st cima=$top (se esperaba 4 / 63)"; fi
done

echo "== C5 trending: UNA sola cabecera (latest), y es la del pase 63 =="
for f in agents/trending.md repos/trending.md; do
  c=$(grep -c '^## .*(latest)' "$f")
  first=$(grep -n '^## 2026-' "$f" | head -1 | cut -d: -f1)
  isl=$(sed -n "${first}p" "$f" | grep -c '(latest)')
  if [ "$c" = "1" ] && [ "$isl" = "1" ]; then ok "C5 $f exactamente 1 (latest) y esta arriba"; else no "C5 $f cabeceras-latest=$c arriba=$isl"; fi
done

echo "== C6 market.md: 4 regiones, pila 4, cima 63 =="
for r in "North America" "EMEA" "APAC" "LATAM"; do
  st=$(awk -v r="### $r" 'BEGIN{on=0} $0==r{on=1;next} on&&/^### /&&!/^#### /{exit} on&&/^#### 📌 Pase /{print}' intel/market.md | wc -l)
  top=$(awk -v r="### $r" 'BEGIN{on=0} $0==r{on=1;next} on&&/^### /&&!/^#### /{exit} on&&/^#### 📌 Pase /{print; exit}' intel/market.md | grep -oE '[0-9]+' | head -1)
  if [ "$st" = "4" ] && [ "$top" = "63" ]; then ok "C6 $r pila=4 cima=63"; else no "C6 $r pila=$st cima=$top"; fi
done
grep -q '^## Opportunities by region$' intel/market.md && ok "C6b una sola cabecera 'Opportunities by region'" || no "C6b falta la cabecera unica"
[ "$(grep -c '^## Opportunities by region$' intel/market.md)" = "1" ] || no "C6b hay mas de una"

echo "== C7 trends.md ASCENDENTE y SIN SALTOS (count == max) =="
cnt=$(grep -cE '^## [0-9]+\.' intel/trends.md)
mx=$(grep -oE '^## [0-9]+\.' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1)
asc=$(grep -oE '^## [0-9]+\.' intel/trends.md | grep -oE '[0-9]+' | awk 'NR>1&&$1<p{print "BAD"} {p=$1}' | head -1)
if [ "$cnt" = "$mx" ] && [ "$mx" = "43" ] && [ -z "$asc" ]; then ok "C7 count=max=43, ascendente, sin saltos"; else no "C7 count=$cnt max=$mx asc=$asc"; fi

echo "== C8 patterns.md ASCENDENTE; max=193. OJO: count != max es CORRECTO aqui (serie con huecos) =="
cnt=$(grep -cE '^## Receta [0-9]+' compose/patterns.md)
mx=$(grep -oE '^## Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1)
asc=$(grep -oE '^## Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | awk 'NR>1&&$1<p{print "BAD"} {p=$1}' | head -1)
if [ "$mx" = "193" ] && [ -z "$asc" ]; then ok "C8 max=193 ascendente (count=$cnt < max por huecos historicos: NO es un fallo)"; else no "C8 max=$mx asc=$asc"; fi

echo "== C9 MARKER-AS-DATA: ninguna fila de cabecera/ejemplo compilada como dato =="
# El control vive en marcador_como_dato.py y trae SUS PROPIOS CONTROLES, que se corren aqui
# en la misma pasada. Tres defectos medidos de este control, corregidos en el control y no en
# los datos: (1) marco 5 cabeceras legitimas; (2) marco 6 filas clave-valor; (3) una version
# anidada en heredoc PETO y la puerta la dio por VERDE SIN EJECUTARLA.
GATE_DIR="compose/code/p63-el-deber-ascendente"
printf '| Nombre | Repo | Licencia |\n| x | y | z |\n' > /tmp/c9_pos.md
printf '| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| real | r | MIT |\n' > /tmp/c9_neg1.md
printf '| Repo | [falcosecurity/prempti](https://github.com/falcosecurity/prempti) |\n| Licencia | Apache-2.0 |\n' > /tmp/c9_neg2.md
python3 -I "$GATE_DIR/marcador_como_dato.py" /tmp/c9_pos.md  >/dev/null 2>&1; pos=$?
python3 -I "$GATE_DIR/marcador_como_dato.py" /tmp/c9_neg1.md >/dev/null 2>&1; n1=$?
python3 -I "$GATE_DIR/marcador_como_dato.py" /tmp/c9_neg2.md >/dev/null 2>&1; n2=$?
if [ "$pos" != "1" ] || [ "$n1" != "0" ] || [ "$n2" != "0" ]; then
  no "C9 EL CONTROL NO DISCRIMINA (pos=$pos/1 neg1=$n1/0 neg2=$n2/0) -> su verde no vale"
else
  sus=$(python3 -I "$GATE_DIR/marcador_como_dato.py" $FILES); rc=$?
  if [ "$rc" = "2" ]; then no "C9 el control no llego a ejecutarse"
  elif [ "$rc" = "0" ]; then ok "C9 0 filas marcador-como-dato (control positivo + 2 negativos verificados en esta misma corrida)"
  else no "C9 filas sin separadora y sin valor al lado, compiladas como dato:
$sus"; fi
fi

echo "== C10 toda URL de github.com publicada en el pase 63 resuelve (refs>=1) + control negativo =="
SL=$(cut -f1 compose/code/p63-el-deber-ascendente/repos.tsv | tail -n +2)
live=0; dead=0
for s in $SL; do
  r=$(git ls-remote --heads "https://github.com/$s" 2>/dev/null | wc -l)
  if [ "$r" -ge 1 ]; then live=$((live+1)); else dead=$((dead+1)); no "C10 MUERTO: $s"; fi
done
ctl=$(git ls-remote --heads https://github.com/gmilano/repo-inventado-control-p63 2>/dev/null | wc -l)
if [ "$dead" = "0" ] && [ "$ctl" = "0" ]; then ok "C10 $live/$live vivos y el control inventado refs=0 (el discriminador funciona)"; else no "C10 muertos=$dead control_refs=$ctl"; fi

echo "== C11 serie de ruido estrictamente por encima del maximo local previo (401) =="
for n in 402 403 404 405 406 407 408; do grep -q "#$n" agents/trending.md || no "C11 falta la sonda #$n"; done
grep -qE '#39[5-9]|#40[01]' agents/trending.md && ok "C11 el historico #395-#401 sigue presente (append-only respetado)" || no "C11 se perdio el historico de ruido"

echo
if [ $FAIL -eq 0 ]; then printf "\033[32m== PUERTA VERDE: 11 controles, 0 rojos ==\033[0m\n"; else printf "\033[31m== PUERTA ROJA ==\033[0m\n"; fi
exit $FAIL
