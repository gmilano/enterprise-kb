#!/bin/bash
# Noise census #449-#456 (enterprise's OWN series; 68-L0: the field is per-industry).
# Arms: NORM-coined vs INDUSTRY-coined (P8), plus a NEGATIVE CONTROL (energy 69-L0).
OUT=censo_449_456.tsv
printf "id\tcoiner\ttoken\ttotal_count\ttop_hit_path\ton_function\n" > $OUT
probe () { # id coiner token
  local id=$1 coiner=$2 tok=$3
  local n=$(gh api -X GET search/code -f q="$tok" --jq '.total_count' 2>/dev/null)
  local p=$(gh api -X GET search/code -f q="$tok" -f per_page=1 --jq '.items[0]? | "\(.repository.full_name)::\(.path)"' 2>/dev/null)
  printf "%s\t%s\t%s\t%s\t%s\t?\n" "$id" "$coiner" "$tok" "${n:-ERR}" "${p:-NONE}" >> $OUT
  sleep 2
}
probe 449 NORM     '"post-market monitoring"'
probe 450 NORM     '"instructions for use"'
probe 451 NORM     '"human oversight"'
probe 452 NORM     '"without undue delay"'
probe 453 INDUSTRY '"kill switch"'
probe 454 INDUSTRY '"circuit breaker"'
probe 455 NORM     '"suspend the use"'
probe 456 CONTROL- 'zzqq_identificador_inventado_68'
awk -F'\t' 'NR>1{printf "#%-5s %-9s %-28s %-10s %s\n",$1,$2,$3,$4,$5}' $OUT
