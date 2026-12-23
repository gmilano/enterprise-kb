#!/bin/bash
# Puerta de higiene del pase 66 (Puerta 40) — enterprise-kb
# Se corre ANTES del commit. VERDE/ROJO por control, con controles POSITIVOS y NEGATIVOS plantados.
cd "$(dirname "$0")/../../.." || exit 1
V=0; R=0
ok(){ printf "  \033[32mVERDE\033[0m  %s\n" "$1"; V=$((V+1)); }
ko(){ printf "  \033[31mROJO \033[0m  %s\n" "$1"; R=$((R+1)); }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== C1: los 8 ficheros obligados existen y llevan frontmatter al dia =="
for f in $FILES; do
  [ -f "$f" ] || { ko "$f NO EXISTE"; continue; }
  if [ "$(sed -n '2p' "$f")" = "industry: enterprise" ] && [ "$(sed -n '4p' "$f")" = "updated: 2026-12-23" ]; then
    ok "$f frontmatter"
  else ko "$f frontmatter incorrecto"; fi
done

echo "== C2: region es vocabulario CERRADO (5 valores) en los 8 =="
for f in $FILES; do
  r=$(sed -n '3p' "$f" | sed 's/^region: //')
  case "$r" in
    "North America"|EMEA|APAC|LATAM|Global) ok "$f region=$r" ;;
    *) ko "$f region FUERA DE VOCABULARIO: '$r'" ;;
  esac
done

echo "== C3: cabecera-como-dato = cabecera SIN separador debajo (regla CORREGIDA) =="
# 65-L7 de energy: un extractor roto no da falsos VERDES, da falsos ROJOS y acusa al pase equivocado.
# La version anterior de este control marcaba TODA cabecera de tabla, incluidas las legitimas.
# Una cabecera con '|---|' debajo es una TABLA; sin el, es una FILA COMPILABLE como entidad.
hdr_sin_sep () { # $1 = fichero
  awk '/^\| *(Nombre|Name) *\| *Repo *\|/ { h=NR; hl=$0; getline nx; if (nx !~ /^\|[ -]*-[ -]*\|/) print FILENAME":"h": "hl }' "$1"
}
# control POSITIVO plantado: cabecera SIN separador -> debe disparar
printf '| Nombre | Repo | Licencia |\n| mcp-x | github.com/a/b | MIT |\n' > /tmp/c3_pos_$$.md
if [ "$(hdr_sin_sep /tmp/c3_pos_$$.md | wc -l)" -eq 1 ]; then
  ok "C3 control POSITIVO: cabecera SIN separador dispara"
else ko "C3 control POSITIVO NO dispara: el patron esta roto"; fi
# control NEGATIVO plantado: cabecera CON separador -> NO debe disparar
printf '| Nombre | Repo | Licencia |\n|---|---|---|\n| mcp-x | github.com/a/b | MIT |\n' > /tmp/c3_neg_$$.md
if [ "$(hdr_sin_sep /tmp/c3_neg_$$.md | wc -l)" -eq 0 ]; then
  ok "C3 control NEGATIVO: cabecera CON separador no dispara"
else ko "C3 control NEGATIVO dispara: el patron acusa tablas legitimas"; fi
rm -f /tmp/c3_pos_$$.md /tmp/c3_neg_$$.md
h=0
for f in $FILES; do h=$((h + $(hdr_sin_sep "$f" | wc -l))); done
if [ "$h" -eq 0 ]; then ok "0 cabeceras sin separador en los 8 ficheros"; else ko "$h cabeceras SIN separador (compilables como entidad)"; fi

echo "== C4: toda fila NUEVA DE ESTE PASE con URL de repo lleva licencia EN LA MISMA FILA =="
# UNIDAD: solo las lineas ANADIDAS en este pase. Este pase responde de lo que escribe,
# no de las filas de los pases 24-65, que tienen sus propias convenciones.
LIC_RE='MIT|Apache|GPL|AGPL|LGPL|EPL|MPL|BSD|ISC|CC-BY|CC0|EUPL|OpenMDW|FCL|NOASSERTION|NocoBase License|Community Specification|Licencia|License|sin fichero|SIN FICHERO|sin licencia|SIN LICENCIA|prototipo'
added=$(git diff HEAD --unified=0 -- $FILES | grep '^+' | grep -v '^+++' | sed 's/^+//' | grep 'github.com/' | grep -E '^> *\||^\|')
tot=$(printf '%s\n' "$added" | grep -c 'github.com/')
bad=$(printf '%s\n' "$added" | grep -vcE "$LIC_RE")
if [ -z "$added" ]; then ko "C4 no midio nada: 0 filas nuevas con repo (extractor sospechoso)"
elif [ "$bad" -eq 0 ]; then ok "C4: $tot filas nuevas con repo, todas con licencia en la fila"
else ko "C4: $bad de $tot filas nuevas con repo SIN licencia en la fila"
     printf '%s\n' "$added" | grep -vE "$LIC_RE" | head -5 | sed 's/^/        /'
fi
# control POSITIVO plantado: una fila con repo y sin licencia DEBE disparar
if printf '| x | https://github.com/a/b | 12 |\n' | grep -vqE "$LIC_RE"; then
  ok "C4 control POSITIVO: fila con repo y sin licencia dispara"
else ko "C4 control POSITIVO NO dispara"; fi
# control NEGATIVO plantado: una fila con licencia NO debe disparar
if printf '| x | https://github.com/a/b | MIT | 12 |\n' | grep -vqE "$LIC_RE"; then
  ko "C4 control NEGATIVO dispara sobre una fila con MIT"
else ok "C4 control NEGATIVO: fila con MIT no dispara"; fi
# ASERCION DE TAMANO (65-L7): el extractor debe ver un numero plausible de filas
if [ "$tot" -ge 20 ] && [ "$tot" -le 200 ]; then ok "C4 asercion de tamano: $tot filas nuevas con repo, en [20,200]"
else ko "C4 asercion de tamano FALLA: $tot filas (fuera de [20,200]) -> extractor roto"; fi

echo "== C5: las 4 regiones canonicas de market.md siguen siendo 4 y estan en orden =="
got=$(grep -n '^### North America$\|^### EMEA$\|^### APAC$\|^### LATAM$' intel/market.md | wc -l)
if [ "$got" -eq 4 ]; then ok "4 cabeceras regionales canonicas (enterprise NO tiene ### Global)"; else ko "se esperaban 4 cabeceras regionales, hay $got"; fi

echo "== C6: cada bloque '#### Pase 66' cae DENTRO del span de SU region =="
na=$(grep -n '^### North America$' intel/market.md | cut -d: -f1)
em=$(grep -n '^### EMEA$'          intel/market.md | cut -d: -f1)
ap=$(grep -n '^### APAC$'          intel/market.md | cut -d: -f1)
la=$(grep -n '^### LATAM$'         intel/market.md | cut -d: -f1)
pg=$(grep -n '^## Posicionamiento Globant$' intel/market.md | cut -d: -f1)
n=0
for ln in $(grep -n '^#### 📌 Pase 66,' intel/market.md | cut -d: -f1); do n=$((n+1)); done
if [ "$n" -eq 4 ]; then ok "4 bloques '#### Pase 66' (uno por region)"; else ko "hay $n bloques '#### Pase 66', se esperaban 4"; fi
chk(){ # $1 inicio span, $2 fin span, $3 nombre
  c=$(awk -v a="$1" -v b="$2" 'NR>a && NR<b && /^#### 📌 Pase 66,/' intel/market.md | wc -l)
  if [ "$c" -eq 1 ]; then ok "span $3 contiene exactamente 1 bloque del pase 66"; else ko "span $3 contiene $c bloques del pase 66"; fi
}
chk "$na" "$em" "North America"; chk "$em" "$ap" "EMEA"; chk "$ap" "$la" "APAC"; chk "$la" "$pg" "LATAM"
# control NEGATIVO: fuera de los 4 spans no debe haber ninguno
out=$(awk -v b="$pg" 'NR>b && /^#### 📌 Pase 66,/' intel/market.md | wc -l)
if [ "$out" -eq 0 ]; then ok "C6 control NEGATIVO: 0 bloques del pase 66 tras 'Posicionamiento Globant'"; else ko "$out bloques del pase 66 fuera de los spans regionales"; fi

echo "== C7: series ascendentes sin huecos ni duplicados =="
t=$(grep -c '^## 5[012]\. ' intel/trends.md)
if [ "$t" -eq 3 ]; then ok "intel/trends.md: T50, T51, T52 presentes"; else ko "intel/trends.md: se esperaban 3 tendencias nuevas, hay $t"; fi
if [ "$(grep -c '^## 49\. ' intel/trends.md)" -eq 1 ]; then ok "intel/trends.md: T49 conservada (serie ascendente, sin reescritura)"; else ko "T49 perdida"; fi
r=$(grep -c '^## Receta 20[123] ' compose/patterns.md)
if [ "$r" -eq 3 ]; then ok "compose/patterns.md: Recetas 201-203 presentes"; else ko "se esperaban 3 recetas nuevas, hay $r"; fi
if [ "$(grep -c '^## Receta 200 ' compose/patterns.md)" -eq 1 ]; then ok "compose/patterns.md: Receta 200 conservada"; else ko "Receta 200 perdida"; fi

echo "== C8: los dos trending tienen UN solo '(latest)', y es el del pase 66 =="
for f in agents/trending.md repos/trending.md; do
  c=$(grep -c '^## .*(latest)' "$f")   # UNIDAD: CABECERAS, no menciones en prosa
  d=$(grep -c '^## 2026-12-23 — sexagesimosexto pase (latest) —' "$f")
  if [ "$c" -eq 1 ] && [ "$d" -eq 1 ]; then ok "$f: 1 '(latest)' y es el del pase 66"; else ko "$f: $c '(latest)', $d del pase 66"; fi
done

echo "== C9 (C13 heredado): NINGUN fichero de contenido encoge respecto de HEAD =="
for f in $FILES; do
  old=$(git show HEAD:"$f" 2>/dev/null | wc -l); new=$(wc -l < "$f")
  if [ "$new" -ge "$old" ]; then ok "$f $old -> $new (+$((new-old)))"; else ko "$f ENCOGE: $old -> $new"; fi
done

echo "== C10: el sobre sellado no se toco despues de sellarlo =="
if git diff --quiet HEAD -- compose/predictions_pase66.md; then ok "predictions_pase66.md intacto desde el sello"; else ko "predictions_pase66.md MODIFICADO tras el sello"; fi
# control POSITIVO: el comparador debe detectar una mutacion de 1 byte
cp compose/predictions_pase66.md /tmp/env66_$$ && printf 'x' >> /tmp/env66_$$
if cmp -s compose/predictions_pase66.md /tmp/env66_$$; then ko "C10 control POSITIVO: cmp NO detecta mutacion de 1 byte"; else ok "C10 control POSITIVO: cmp detecta mutacion de 1 byte"; fi
rm -f /tmp/env66_$$

echo
printf "RESULTADO: \033[32mVERDE %d\033[0m · \033[31mROJO %d\033[0m\n" "$V" "$R"
[ "$R" -eq 0 ]
