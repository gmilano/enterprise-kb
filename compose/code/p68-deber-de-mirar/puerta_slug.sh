#!/bin/bash
# Fleet nomination #3 (energy 69-L5): no single channel validates a URL.
# Channel A: search/repositories item present?  Channel B: git ls-remote responds?
# Disagreement = signal (rename / de-index), agreement = CURRENT or GONE.
printf "slug\tA_search_api\tB_ls_remote\tverdict\n" > puerta_slug.tsv
for r in openclaw/openclaw GetBusbar/busbar maximhq/bifrost hcengineering/platform \
         crewAIInc/crewAI microsoft/agent-framework openai/openai-agents-python \
         pydantic/pydantic-ai modelcontextprotocol/python-sdk langchain-ai/langgraph \
         microsoft/autogen frappe/erpnext apache/ofbiz-framework krayin/laravel-crm \
         mcekikj/eu-ai-act-knowledge-graph lexifina/european-union-law CycloneDX/specification; do
  a=$(gh api -X GET search/repositories -f q="repo:$r" --jq '.items[0].full_name // "ABSENT"' 2>/dev/null); sleep 2
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then b="RESPONDS"; else b="NO"; fi
  v="?"
  case "$a:$b" in
    "$r:RESPONDS") v="CURRENT";;
    "ABSENT:RESPONDS") v="DISAGREE/rename-or-deindex";;
    "ABSENT:NO") v="GONE";;
    *) [ "$b" = RESPONDS ] && v="RENAMED->$a" || v="ODD";;
  esac
  printf "%s\t%s\t%s\t%s\n" "$r" "$a" "$b" "$v" >> puerta_slug.tsv
done
awk -F'\t' 'NR>1{printf "%-42s A=%-40s B=%-9s %s\n",$1,$2,$3,$4}' puerta_slug.tsv
echo; echo "--- tally ---"; awk -F'\t' 'NR>1{c[$4]++} END{for(k in c) printf "  %-30s %d\n",k,c[k]}' puerta_slug.tsv
