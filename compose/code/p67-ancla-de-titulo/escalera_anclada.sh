#!/bin/bash
# 67-L1 — the rung must be ANCHORED to the TITLE LINE. Order alone is insufficient:
# GPL-3.0 sec.13 names the AGPL; LGPL-3.0 incorporates the entire GPL-3.0 text.
OUT=lic67_anchored.tsv
printf "repo\tspdx_code(API)\tbranch\tpath\tbytes\tsha12\ttitle_line\tspdx_content(bytes)\tcell\n" > $OUT
fam_anchored () {  # reads stdin body, echoes "lineno|family"
  local b="$1"
  # title line = first line that IS a licence title (anchored, allowing leading spaces), most specific first
  local t=$(grep -n -m1 -iE '^[[:space:]]*(GNU AFFERO GENERAL PUBLIC LICENSE|GNU LESSER GENERAL PUBLIC LICENSE|GNU GENERAL PUBLIC LICENSE|Apache License|Eclipse Public License|Mozilla Public License|BSD [0-9]|MIT License|Creative Commons|[A-Za-z]+ License Agreement)' <<<"$b" | head -1)
  local ln=${t%%:*}; local txt=$(sed 's/^[0-9]*://' <<<"$t" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
  local f=UNKNOWN-FAMILY
  shopt -s nocasematch
  if   [[ $txt == "GNU AFFERO GENERAL PUBLIC LICENSE"* ]]; then f=AGPL
  elif [[ $txt == "GNU LESSER GENERAL PUBLIC LICENSE"* ]]; then f=LGPL
  elif [[ $txt == "GNU GENERAL PUBLIC LICENSE"* ]]; then f=GPL
  elif [[ $txt == "Apache License"* ]]; then f=Apache
  elif [[ $txt == "Eclipse Public License"* ]]; then f=EPL
  elif [[ $txt == "Mozilla Public License"* ]]; then f=MPL
  elif [[ $txt == *"License Agreement"* ]]; then f=PROPRIETARY-AGREEMENT
  elif [[ $txt == "Creative Commons"* ]]; then f=CC
  elif [[ $txt == "MIT License"* ]]; then f=MIT
  fi
  shopt -u nocasematch
  # fallback only if no title line at all: operative-grant test, never a bare 0 (energy 66-L4 defect 2)
  if [ "$f" = UNKNOWN-FAMILY ]; then
    if grep -qi "Permission is hereby granted, free of charge" <<<"$b"; then f="MIT(no-title,grant-text)"; ln=0
    elif grep -qi "Redistribution and use in source and binary" <<<"$b"; then f="BSD(no-title,grant-text)"; ln=0; fi
  fi
  echo "${ln:-0}|$f|$txt"
}
for repo in odoo/odoo frappe/erpnext apache/ofbiz-framework hcengineering/platform nocobase/nocobase twentyhq/twenty krayin/laravel-crm espocrm/espocrm Dolibarr/dolibarr; do
  meta=$(gh api -X GET search/repositories -f q="repo:$repo" --jq '.items[0] | "\(.license.spdx_id // "NULL")\t\(.default_branch)"' 2>/dev/null)
  api=$(cut -f1 <<<"$meta"); br=$(cut -f2 <<<"$meta")
  found=""; body=""
  for p in LICENSE LICENSE.txt LICENSE.md LICENCE COPYING license.txt; do
    body=$(curl -s --max-time 25 "https://raw.githubusercontent.com/$repo/$br/$p")
    [ -n "$body" ] && ! grep -q '^404' <<<"$(head -1 <<<"$body")" && { found="$p"; break; }
  done
  n=$(printf "%s" "$body" | wc -c); sh=$(printf "%s" "$body" | sha256sum | cut -c1-12)
  IFS='|' read -r ln fam titletxt <<<"$(fam_anchored "$body")"
  cell="AGREE"
  case "$api:$fam" in
    AGPL-3.0:AGPL|LGPL-3.0:LGPL|GPL-3.0:GPL|Apache-2.0:Apache|MIT:MIT|EPL-2.0:EPL|MPL-2.0:MPL) cell="AGREE";;
    NOASSERTION:*) cell="API-SILENT/file-speaks";;
    *) cell="DISCREPANT";;
  esac
  printf "%s\t%s\t%s\t%s\t%s\t%s\tL%s: %s\t%s\t%s\n" "$repo" "$api" "$br" "$found" "$n" "$sh" "$ln" "${titletxt:0:46}" "$fam" "$cell" >> $OUT
  sleep 1
done
awk -F'\t' 'NR>1{printf "%-24s api=%-12s @%-8s %-12s %-7s %-13s %-52s bytes=%-22s %s\n",$1,$2,$3,$4,$5,$6,$7,$8,$9}' $OUT
