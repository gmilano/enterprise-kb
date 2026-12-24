#!/bin/bash
# P4 — energy's ladder, ORDER-ONLY (AGPL before GPL), token searched ANYWHERE in the file.
# This is the instrument 67-L1 says is broken. One-line test on a known GPL-3.0 file.
fam_unanchored () {
  local f="$1"
  if   grep -qi 'affero'                      "$f"; then echo AGPL
  elif grep -qi 'lesser general public'       "$f"; then echo LGPL
  elif grep -qi 'gnu general public license'  "$f"; then echo GPL
  elif grep -qi 'apache license'              "$f"; then echo Apache
  else echo UNKNOWN; fi
}
fam_anchored () {   # 67-L1: anchored to the TITLE LINE
  local f="$1"
  local txt=$(grep -m1 -iE '^[[:space:]]*(GNU AFFERO GENERAL PUBLIC LICENSE|GNU LESSER GENERAL PUBLIC LICENSE|GNU GENERAL PUBLIC LICENSE|Apache License)' "$f" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
  shopt -s nocasematch
  if   [[ $txt == "GNU AFFERO GENERAL PUBLIC LICENSE"* ]]; then echo AGPL
  elif [[ $txt == "GNU LESSER GENERAL PUBLIC LICENSE"* ]]; then echo LGPL
  elif [[ $txt == "GNU GENERAL PUBLIC LICENSE"*        ]]; then echo GPL
  elif [[ $txt == "Apache License"*                    ]]; then echo Apache
  else echo UNKNOWN; fi
  shopt -u nocasematch
}
printf "%-26s %-10s %-12s %-12s %s\n" FILE TRUTH UNANCHORED ANCHORED VERDICT
for spec in "erpnext_develop.txt:GPL-3.0"; do
  f=${spec%%:*}; truth=${spec##*:}
  u=$(fam_unanchored "$f"); a=$(fam_anchored "$f")
  v="ok"; [ "$u" != "${truth%%-*}" ] && v="UNANCHORED WRONG"
  printf "%-26s %-10s %-12s %-12s %s\n" "$f" "$truth" "$u" "$a" "$v"
done
echo
echo "--- why: where 'Affero' appears in a GPL-3.0 file ---"
grep -n -i 'affero' erpnext_develop.txt | head -5
