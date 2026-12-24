#!/bin/bash
# Anchored licence ladder (67-L1) + BOTH byte conventions (68-L1: $(...) strips trailing \n).
OUT=lic68.tsv
printf "repo\tapi_spdx\tbranch\tpath\tbytes_file\tsha12_file\tbytes_stripped\tsha12_stripped\ttitle_line\tfamily\tcell\n" > $OUT
fam_anchored () {
  local f="$1"
  local t=$(grep -n -m1 -iE '^[[:space:]]*(GNU AFFERO GENERAL PUBLIC LICENSE|GNU LESSER GENERAL PUBLIC LICENSE|GNU GENERAL PUBLIC LICENSE|Apache License|Eclipse Public License|Mozilla Public License|BSD [0-9]|MIT License|The MIT License|Creative Commons)' "$f" | head -1)
  local ln=${t%%:*}; local txt=$(sed 's/^[0-9]*://' <<<"$t" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
  local fam=UNKNOWN
  shopt -s nocasematch
  if   [[ $txt == "GNU AFFERO GENERAL PUBLIC LICENSE"* ]]; then fam=AGPL
  elif [[ $txt == "GNU LESSER GENERAL PUBLIC LICENSE"* ]]; then fam=LGPL
  elif [[ $txt == "GNU GENERAL PUBLIC LICENSE"* ]];       then fam=GPL
  elif [[ $txt == "Apache License"* ]];                    then fam=Apache
  elif [[ $txt == "Eclipse Public License"* ]];            then fam=EPL
  elif [[ $txt == "Mozilla Public License"* ]];            then fam=MPL
  elif [[ $txt == *"MIT License"* ]];                      then fam=MIT
  fi
  shopt -u nocasematch
  if [ "$fam" = UNKNOWN ]; then
    grep -qi "Permission is hereby granted, free of charge" "$f" && { fam="MIT(no-title,grant-text)"; ln=0; }
  fi
  echo "${ln:-0}|$fam|${txt:0:44}"
}
for repo in openclaw/openclaw GetBusbar/busbar maximhq/bifrost hcengineering/platform; do
  meta=$(gh api -X GET search/repositories -f q="repo:$repo" --jq '.items[0] | "\(.license.spdx_id // "NULL")\t\(.default_branch)"' 2>/dev/null)
  api=$(cut -f1 <<<"$meta"); br=$(cut -f2 <<<"$meta")
  found=""; 
  for p in LICENSE LICENSE.txt LICENSE.md LICENCE COPYING license.txt; do
    c=$(curl -s -o cand.tmp -w "%{http_code}" "https://raw.githubusercontent.com/$repo/$br/$p")
    [ "$c" = 200 ] && { found="$p"; break; }
  done
  [ -z "$found" ] && { printf "%s\t%s\t%s\tNO-LICENCE-FILE\t-\t-\t-\t-\t-\t-\tNO-FILE\n" "$repo" "$api" "$br" >> $OUT; continue; }
  bf=$(wc -c < cand.tmp); hf=$(sha256sum cand.tmp | cut -c1-12)
  printf "%s" "$(cat cand.tmp)" > cand_stripped.tmp
  bs=$(wc -c < cand_stripped.tmp); hs=$(sha256sum cand_stripped.tmp | cut -c1-12)
  IFS='|' read -r ln fam titletxt <<<"$(fam_anchored cand.tmp)"
  cell="DISCREPANT"
  case "$api:$fam" in
    AGPL-3.0:AGPL|LGPL-3.0:LGPL|GPL-3.0:GPL|Apache-2.0:Apache|MIT:MIT|MIT:"MIT(no-title,grant-text)"|EPL-2.0:EPL|MPL-2.0:MPL) cell="AGREE";;
    NOASSERTION:*) cell="API-SILENT/file-speaks";;
  esac
  printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\tL%s: %s\t%s\t%s\n" "$repo" "$api" "$br" "$found" "$bf" "$hf" "$bs" "$hs" "$ln" "$titletxt" "$fam" "$cell" >> $OUT
  sleep 1
done
awk -F'\t' 'NR>1{printf "%-26s api=%-12s @%-9s %-12s file=%-7s %-13s strip=%-7s %-13s %-34s %-7s %s\n",$1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11}' $OUT
