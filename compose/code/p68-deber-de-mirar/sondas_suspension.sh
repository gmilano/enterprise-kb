#!/bin/bash
# Puerta 42 industry probe: art. 26(5) commands DETECT -> INFORM -> SUSPEND.
# Does the industry implement the SUSPENSION half, or only the detection half?
# Same 7-framework cohort as pases 66/67 (no new sample).
OUT=sondas_suspension.tsv
printf "repo\tsuspend\tkill_switch\tcircuit_breaker\thalt\tpause\n" > $OUT
for r in crewAIInc/crewAI microsoft/agent-framework openai/openai-agents-python pydantic/pydantic-ai modelcontextprotocol/python-sdk microsoft/autogen langchain-ai/langgraph; do
  row="$r"
  for t in 'suspend' '"kill switch"' '"circuit breaker"' 'halt' 'pause'; do
    n=$(gh api -X GET search/code -f q="repo:$r $t" --jq '.total_count' 2>/dev/null)
    row="$row	${n:-ERR}"
    sleep 2
  done
  printf "%s\n" "$row" >> $OUT
done
column -t -s$'\t' $OUT
