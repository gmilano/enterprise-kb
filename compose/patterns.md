---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 🧩 Patrones de composición — Enterprise

> Concrete recipes. Every repo named below was verified on 2026-11-20 (existence, license,
> stars) and every license is the real one from the repo's `LICENSE` file. Licenses are
> repeated inline on purpose: in enterprise work the license decides the architecture.

## The base pattern, and why it is shaped this way

```
[ Base platform — run STOCK, usually copyleft, client's own deployment ]
                  ↓  exposed as tools, never as a database
[ MCP server per system  →  MCP gateway (registry + policy choke point) ]
                  ↓  identity-bound, policy-checked, sandboxed
[ Agent layer — SEPARATE repo, MIT/Apache = Globant IP ]
                  ↓  durable execution so a 40-step process survives a crash
[ Human-in-the-loop console for writes  +  evaluation evidence capture ]
```

Two rules carry most of the value:
1. **The copyleft/permissive boundary is the MCP interface.** Base platforms (Odoo LGPL,
   ERPNext GPL, Twenty AGPL) run unforked in the client's estate; Globant's agent code sits
   in a separate MIT/Apache repo and talks to them over an API. Fork the base and the
   client's legal team owns the conversation instead of you.
2. **Reasoning text must never reach an actuator directly.** Model output is parsed into a
   typed, validated call; the call is authorised; the call executes in a sandbox.

---

## Receta 1 — Agent-enable an existing ERP without forking it

**For:** a client on Odoo or ERPNext who wants conversational operations and automated
back-office steps. The most common enterprise ask in the pipeline.

| Layer | Component | License |
|-------|-----------|---------|
| Base (stock) | [odoo/odoo](https://github.com/odoo/odoo) or [frappe/erpnext](https://github.com/frappe/erpnext) | LGPL-3.0 / GPL-3.0 |
| Custom modules | [frappe/frappe](https://github.com/frappe/frappe) | MIT |
| Tool exposure | [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 |
| Agent layer | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) + [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | MIT |
| Identity | [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 |
| Authz | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Apache-2.0 |
| Durability | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT |
| Approval UI | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 |

**Wiring:**
1. Run the ERP stock. Write any customisation as a Frappe app (MIT) or an Odoo module in
   the client's own repo — not in a Globant fork of the base.
2. Expose a *narrow* tool surface through mcp-context-forge, wrapping the ERP's existing
   XML-RPC/JSON-RPC or REST API. Register each tool with the business operation it performs,
   not the table it touches.
3. **Split tools by blast radius.** `read_*` tools are autonomous. `write_*` tools return a
   proposed mutation, never execute one.
4. LangGraph holds the state machine; CrewAI roles map to the client's actual job functions.
   Each agent authenticates to Keycloak as itself; OPA policy decides which tools that
   identity may call, in versioned Rego the client's auditors can read.
5. Every `write_*` proposal lands in an Appsmith queue for human approval. On approval,
   Temporal executes the write as a durable workflow with compensation steps.
6. Localise last: pull the OCA `l10n-*` module for the target country into the client's
   deployment (see Receta 5).

**Why this holds up:** LGPL/GPL stays contained in the client's unforked deployment;
Globant's IP is MIT/Apache in a separate repo; the approval queue is what makes an ERP write
agent acceptable to a finance function.

---

## Receta 2 — Enterprise knowledge agent (fastest credible day-one deliverable)

**For:** "we can't find anything across our systems." Low risk, high visibility, read-only.

| Layer | Component | License |
|-------|-----------|---------|
| Search + chat base | [onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx) | **MIT core — stay out of `ee/`** |
| Doc processing | [run-llama/llama_index](https://github.com/run-llama/llama_index) | MIT |
| RAG engine | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | Apache-2.0 |
| Vector store | [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 |
| Serving | [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 |
| Memory | [mem0ai/mem0](https://github.com/mem0ai/mem0) | Apache-2.0 |
| Guardrails | [protectai/llm-guard](https://github.com/protectai/llm-guard) | MIT |

**Wiring:** Onyx provides connectors and UI. Route ingestion through LlamaIndex/RAGFlow into
Qdrant. Serve with vLLM so the whole thing can run in-country for a sovereignty-constrained
client. Mem0 carries per-user context across sessions. llm-guard scans both directions for
PII, secrets and prompt injection.

**Non-negotiables:** inherit source ACLs into the retrieval filter — a knowledge agent that
leaks across permission boundaries is the fastest way to lose the account. Cite the source
document on every answer. Keep all Globant work outside `ee/`, which is separately licensed.

---

## Receta 3 — Governed agent platform (the EMEA AI-Act-ready build)

**For:** an EU client who must be able to show conformity for Annex III use — recruitment
scoring, credit assessment, biometrics, education. **Deadline: 2 December 2027** per
Regulation (EU) 2026/1744. Also the reusable template for LATAM clients who have adopted the
EU AI Act as a de facto standard.

| Layer | Component | License |
|-------|-----------|---------|
| Orchestration | [deepset-ai/haystack](https://github.com/deepset-ai/haystack) (EMEA-origin) | Apache-2.0 |
| Agents | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | MIT |
| Eval / testing | [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) (EMEA-origin) | Apache-2.0 |
| Runtime controls | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | Apache-2.0 |
| I/O validation | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Apache-2.0 |
| Policy | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) | Apache-2.0 |
| Sandbox | [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Apache-2.0 |
| Serving | [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 |
| Observability | [langfuse/langfuse](https://github.com/langfuse/langfuse) | MIT core + `ee/` carve-out |

**Wiring:**
1. Treat **the evaluation suite as the deliverable**, not an afterthought. Giskard tests are
   written from the client's risk register, so each identified risk maps to a named test.
2. Run that suite in CI on every prompt, model or tool change. The stored run history *is*
   the technical documentation evidence — produced as a by-product rather than written at
   the end.
3. NeMo Guardrails enforces conversational rails at runtime; guardrails-ai enforces typed
   output; OPA gates tool access. Three separate layers because an auditor will ask which
   control failed, and a single layer cannot answer.
4. Every tool execution runs inside OpenSandbox — the "human oversight" and "robustness"
   arguments both lean on it.
5. US-vendor-free, EU-origin, self-hosted: Haystack + Giskard + Mistral + vLLM is a fully
   EU-origin stack and a real answer to a sovereignty question.

**Sales note:** the Omnibus deferral from Aug 2026 to Dec 2027 did not reduce demand — IBM
measures **41% of EU executives accelerating governance spend**. Budget exists now and the
deadline is far enough away to do it properly. **Reuse target: sell this same build into
LATAM**, where EU-Act alignment is voluntary but increasingly expected.

---

## Receta 4 — Rescue a stalled pilot (highest-probability 2026 engagement)

**For:** the client who already built an agent that works in a demo and cannot ship it.
Per Cognizant's own stated reason for launching its EMEA unit, and 45% of LATAM models never
reaching production, this is the most likely door Globant walks through.

| Layer | Component | License |
|-------|-----------|---------|
| Durable execution | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT |
| Eval harness | [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) | Apache-2.0 |
| Observability | [langfuse/langfuse](https://github.com/langfuse/langfuse) | MIT core |
| Gateway | [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 |
| Identity / authz | [keycloak/keycloak](https://github.com/keycloak/keycloak) + [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 |
| Sandbox | [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Apache-2.0 |

**Wiring — do these in order, because the order is the diagnosis:**
1. **Instrument before changing anything.** Langfuse traces on the existing pilot for two
   weeks. Most stalled pilots have no measured failure mode, only an anecdotal one.
2. **Write the eval suite against observed failures**, not imagined ones. This converts
   "it's unreliable" into a pass rate someone can be accountable for.
3. **Replace the ad-hoc retry loop with Temporal.** Long multi-step processes fail at step
   31 and silently leave half-applied state; this is the most common true blocker.
4. **Give it an identity.** Pilots run on a shared key with god-mode access, which is
   exactly what security review blocks. Keycloak identity + Cerbos per-resource authz.
5. **Put tool calls behind the gateway and inside the sandbox.** Now there is one auditable
   choke point to show a reviewer.
6. **Re-scope autonomy honestly.** Reads autonomous, writes proposed-then-approved. Most
   pilots stall because they promised full autonomy on day one.

**Deliverable:** a production-readiness report with a measured pass rate, a named failure
taxonomy and the governance substrate installed. This is the pay-per-output-friendly
engagement — the outcome is verifiable, which matters under Glob.AI pricing.

---

## Receta 5 — LATAM ERP localisation + agentic layer

**For:** a Brazilian, Argentine, Mexican or Chilean client who needs a compliant ERP *and*
an agent layer. Globant's defensible niche: few global SIs can speak to *nota fiscal*
compliance and agent architecture in the same meeting.

| Layer | Component | License |
|-------|-----------|---------|
| Base (stock) | [odoo/odoo](https://github.com/odoo/odoo) | LGPL-3.0 |
| Localisation | [OCA/l10n-brazil](https://github.com/OCA/l10n-brazil) · [l10n-argentina](https://github.com/OCA/l10n-argentina) · [l10n-mexico](https://github.com/OCA/l10n-mexico) · [l10n-chile](https://github.com/OCA/l10n-chile) | **AGPL-3.0** |
| OCA tooling | [OCA/server-tools](https://github.com/OCA/server-tools) | AGPL-3.0 |
| Agent layer | [agno-agi/agno](https://github.com/agno-agi/agno) or [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | Apache-2.0 / MIT |
| Durability | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT |
| Approval UI | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 |

**Wiring:**
1. Deploy Odoo + the country `l10n-*` module **into the client's own infrastructure**. The
   localisation is **AGPL-3.0** — it is deployment infrastructure for the client, never a
   component inside a Globant product. Do not vendor it into Globant repos.
2. Keep the agent layer in a separate permissive repo, integrating over Odoo's API.
3. Give tax and invoicing documents their own read-only agent: fiscal document
   interpretation is high-value, low-risk and demos extremely well.
4. All fiscal *writes* go through human approval — a mis-issued *nota fiscal* is a
   regulatory event, not a bug.
5. Compliance posture: LGPD (Brazil) and *habeas data* (Argentina, Colombia) are the real
   gates. If the client has adopted the EU AI Act as its standard, layer Receta 3's
   evaluation stack on top — it transfers directly.

---

## Receta 6 — JVM-native agents for an APAC enterprise core

**For:** an APAC client (or any bank/insurer) whose system of record is Java and who will
not accept a Python sidecar in the transaction path.

| Layer | Component | License |
|-------|-----------|---------|
| Agents (JVM) | [agentscope-ai/agentscope-java](https://github.com/agentscope-ai/agentscope-java) | Apache-2.0 |
| Portable JVM runtime | [Atmosphere/atmosphere](https://github.com/Atmosphere/atmosphere) | Apache-2.0 |
| Agents (Python peer) | [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | Apache-2.0 |
| .NET/Java alt | [microsoft/semantic-kernel](https://github.com/microsoft/semantic-kernel) | MIT |
| Base suite | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | Apache-2.0 |
| Durability | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT |
| Serving (in-country) | [vllm-project/vllm](https://github.com/vllm-project/vllm) | Apache-2.0 |

**Wiring:** agentscope-java for distributed, long-running agents in-process with the JVM
core. Where a client's legal team rejects copyleft outright, **apache/ofbiz-framework is the
only fully Apache-2.0 ERP+CRM+SCM suite** in this KB — small community, but it unblocks deals
nothing else can. Self-host serving with vLLM to satisfy data-localisation requirements,
which are a standing APAC constraint rather than an edge case.

**Addition, fifth pass 2026-11-20 — provider portability on the JVM.**
[Atmosphere/atmosphere](https://github.com/Atmosphere/atmosphere) (Apache-2.0, 3,835 ★, 765
forks, pushed 2026-11-20) lets one `@Agent` class run over Spring AI, LangChain4j or a vendor
SDK. On a Japanese or Korean core this matters for a specific reason: the model provider is the
part of the stack most likely to be changed for data-localisation or sovereignty reasons, and
this is the layer that keeps that change out of the agent code. It also removes this recipe's
single-project dependency on `agentscope-java`.

**Per-market caveat:** there is no APAC-wide regime. Korea's AI Basic Act (in force Jan 2026)
and Vietnam's (1 Mar 2026) impose real obligations; Japan is light-touch. Express the
obligation set as OPA policy per market over one agent implementation — do not fork the
agent per country. **Do not promise Microsoft Agent Framework on this stack** until its
canonical repo is located (see `agents/top.md`); Semantic Kernel (MIT) is the verified
Microsoft-stack fallback.

## Receta 7 — Govern an adopted harness and its skill supply chain

**For:** the client whose developers already installed a harness (OpenClaw, DeepSeek Harness,
Hermes Agent, Deep Agents) and whose security function has just realised that the agent is
running community skills with its own OS permissions. **This is the highest-conviction new
offer in this KB** — the exposure is universal among 2026 harness adopters, nobody sold them
a control for it, and the controls are Apache-2.0 and exist today.

| Layer | Component | License | Verified |
|-------|-----------|---------|----------|
| Skill inventory | [openclaw/clawhub](https://github.com/openclaw/clawhub) (registry) + [VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills) (5,400+ skill corpus) | MIT | 9,557 ★ / 53,885 ★ |
| Pre-install scanning | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) — 71 patterns / 17 categories | Apache-2.0 | 27,027 ★ |
| Quality + behaviour gates | [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) — ships reusable CI templates | Apache-2.0 | 4,224 ★ |
| Runtime containment | [ai-openshell/OpenShell](https://github.com/ai-openshell/OpenShell) or [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Apache-2.0 | 21,829 ★ / 17,707 ★ |
| Harness → governed runtime bridge | [NVIDIA/NemoClaw](https://github.com/NVIDIA/NemoClaw) | Apache-2.0 | 23,057 ★ |
| Per-call enforcement point | [NVIDIA/NeMo-Relay](https://github.com/NVIDIA/NeMo-Relay) — middleware on tool and LLM calls | Apache-2.0 | 254 ★ |
| Policy decision | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) or [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 | 12,501 ★ / 4,664 ★ |
| Agent process identity | [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 | 2,630 ★ |
| Human identity | [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 | 37,980 ★ |
| Durability | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | 24,518 ★ |

**Wiring — in this order, because each step produces the evidence for the next:**

1. **Inventory first, and expect it to be the whole sale.** Enumerate every skill, plugin
   and MCP server installed across the client's harnesses. Research on public registries
   found **26.1% of 31,132 skills carried at least one vulnerability** and **36% of 3,984
   ClawHub skills contained prompt-injection techniques** — so an inventory with a scan
   attached is a finding, not a formality. (Figures second-hand; see `intel/trends.md` §10.)
2. **Scan with SkillSpector in CI, not on a laptop.** Point it at the client's actual skill
   set. Its 17 categories map almost one-to-one onto what a CISO already asks about: prompt
   injection, data exfiltration, privilege escalation, excessive agency, system-prompt
   leakage, memory poisoning, tool misuse, MCP tool poisoning, MCP least privilege.
3. **Assume the scanner misses things, and say so out loud.** Trail of Bits bypassed the
   ClawHub, Cisco and `skills.sh` detectors, and CSA recorded five malicious skills evading
   updated ClawScan *and* VirusTotal between Feb–May 2026. **A scan-only deliverable is
   mis-sold.** This is why steps 4–6 exist, and saying it first is what makes Globant
   credible rather than another scanner reseller.
4. **Add behavioural gates with SkillEvaluator.** Separate research found **80% of skills
   had a mismatch between declared and actual behaviour** — mostly bad documentation, not
   malice, which is exactly why a *declaration-vs-behaviour* check is the right control: it
   catches the 80% cheaply and surfaces the malicious remainder by exception. Use its CI
   templates so the gate lives in the client's pipeline after Globant leaves.
5. **Pin provenance and mirror the registry.** No direct pulls from a public registry into
   an environment that can write. Mirror internally, pin by digest, re-scan on update. This
   is ordinary supply-chain hygiene; the novelty is only that the artefact is prose.
6. **Contain at runtime.** Skills execute with the agent's own OS permissions, so scanning
   is necessary and not sufficient. Run the harness inside OpenShell (via NemoClaw) or
   OpenSandbox.
7. **Enforce per call, don't log per call.** NeMo-Relay's middleware on tool and LLM calls is
   where an OPA/Cerbos decision is actually applied. Logging a violation after the ERP write
   is an incident report, not a control.
8. **Give the agent *process* an identity, not just a user.** Keycloak answers "who is this
   agent acting for"; SPIRE answers "is this the build we approved". Both are needed to
   attest a tool call.
9. **Wrap the whole thing in durable execution.** Temporal, so a half-applied multi-step
   write is recoverable rather than discovered.

**Licence watch:** `anthropics/skills` (197,931 ★) and `multica-ai/andrej-karpathy-skills`
(234,677 ★) have **no licence file**. Scan and reference them; never vendor them into the
deliverable. See `agents/top.md`.

**Vendor-concentration watch:** five of the components above are NVIDIA's, including
OpenShell despite its vendor-neutral `ai-openshell` org name. Deliberately pair them with
non-NVIDIA controls (OPA/Cerbos, Keycloak, SPIRE, OpenSandbox, Giskard) so the client is not
handed single-vendor dependence as the price of governance.

**Deliverable:** a scanned and gated skill inventory, a CI pipeline that blocks on
regression, a contained runtime, an enforcement point with per-call policy, and a written
statement of residual risk that names the bypass research. Verifiable, repeatable across
clients, and priceable per output under Glob.AI.

---

## Receta 8 — Agentic process orchestration on an existing BPM engine

**For:** the client with a real process estate — BPM engine, SLAs, audit history, human task
lists — who has been pitched "agentic workflow" and correctly suspects it means replacing
something that works. It does not. The agent becomes a **service task**.

| Layer | Component | License |
|-------|-----------|---------|
| Process engine (new build) | [flowable/flowable-engine](https://github.com/flowable/flowable-engine) | Apache-2.0 |
| Process engine (lighter / YAML-first) | [kestra-io/kestra](https://github.com/kestra-io/kestra) | Apache-2.0 |
| Process engine (client already runs it) | [camunda/camunda](https://github.com/camunda/camunda) | **Camunda Licence 1.0 — not open source** |
| Semantic layer | [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) | Apache-2.0 |
| Transformation | [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | Apache-2.0 |
| Catalog / lineage | [datahub-project/datahub](https://github.com/datahub-project/datahub) | Apache-2.0 |
| Agent layer | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) or [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | MIT |
| Tool gateway | [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 |
| Human approval console | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 |
| Durability | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT |

**Wiring:**

1. **Model the process in BPMN and leave it there.** The engine keeps the audit trail,
   SLA timers and task assignment. A process owner can read a BPMN diagram; they cannot read
   an agent's trace. That legibility *is* the governance deliverable.
2. **Make the agent one service task with a typed contract.** In, out, timeout,
   compensation. If the agent fails, the engine's existing error-boundary handling takes
   over — behaviour the client already trusts and has already signed off.
3. **Fix the semantics before the reasoning.** Give the agent an ontology
   (`auto-ontology`) over curated dbt models with DataHub lineage, so queries are generated
   deterministically against tables the agent is allowed to believe. The common failure here
   is prompt-engineering a join that a semantic layer should have made impossible.
4. **Human tasks stay human tasks.** Writes route to the engine's existing task list, or to
   an Appsmith console. Do not invent a parallel approval path beside the one audit already
   covers.
5. **Durability belongs underneath, not inside.** Temporal for agent-side multi-step work;
   the BPM engine stays the system of record for the business process. Two different
   guarantees — do not collapse them.
6. **If it is Camunda, read the licence before writing a line.** Zeebe, Operate and Tasklist
   are Camunda Licence 1.0. Build only against the Apache-2.0 parts — Java Client,
   Spring Boot Starter, Exporter API, Protocol, Gateway Protocol Implementation, BPMN Model
   API — and generated gRPC stubs, which Camunda explicitly states are not derivative works.
   Same containment discipline as a copyleft ERP. Details in `verticals/solutions.md`.

**Deliverable:** one existing business process with an agent in a named service task, its
approval path unchanged, its audit trail intact, and a measured cycle-time delta. The least
glamorous and most repeatable agentic engagement available in 2026.

---

---

## Receta 9 — The agent control plane: one place for credentials, quotas and cost

**For:** the client who says "we have already done AI". Per IDC, 95% of enterprises run at
least one agent-enabled workflow in production and **only 45.4% can see token consumption per
workflow** — while 61.8% rate their own cost governance as "defined" or better. So the client
is almost certainly right that they have agents, and almost certainly unable to tell you what
they cost, who authorised them, or how many there are. **This is the cheapest credible entry
point in this KB: it touches no business logic and no model, and it produces the number that
unlocks the budget for Recetas 3, 4 and 7.**

| Layer | Component | License |
|-------|-----------|---------|
| Control plane (model + MCP traffic) | [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) | Apache-2.0 (Agentic AI Foundation) |
| Control plane (alternative, widest adoption) | [BerriAI/litellm](https://github.com/BerriAI/litellm) | **MIT core + `litellm/enterprise/` carve-out** |
| Control plane (alternative, guardrails built in) | [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | MIT |
| Control plane (client already runs Kong) | [Kong/kong](https://github.com/Kong/kong) | Apache-2.0 (AI features may be enterprise-gated) |
| MCP registry & proxy | [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 |
| Agent identity (user-shaped) | [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 |
| Agent identity (process-shaped) | [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 |
| Tool authorisation | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) or [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 |
| Enforcement point per call | [NVIDIA/NeMo-Relay](https://github.com/NVIDIA/NeMo-Relay) | Apache-2.0 |
| Telemetry naming | [open-telemetry/semantic-conventions](https://github.com/open-telemetry/semantic-conventions) | Apache-2.0 |
| Instrumentation | [traceloop/openllmetry](https://github.com/traceloop/openllmetry) or [Arize-ai/openinference](https://github.com/Arize-ai/openinference) | Apache-2.0 |
| Metering & entitlements | [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | Apache-2.0 |
| Infrastructure cost | [opencost/opencost](https://github.com/opencost/opencost) | Apache-2.0 |
| Reporting surface | [apache/superset](https://github.com/apache/superset) | Apache-2.0 |

**Wiring:**

1. **Inventory before you build — the discovery is half the value.** Point the gateway at
   nothing yet; instead find every existing caller. Grep the estate for provider base URLs and
   SDK imports, and pull provider-side usage by API key. The deliverable of week one is a list
   of agents and callers the client did not know they had. "Agent sprawl" and "shadow AI" are
   named cost drivers; name them with the client's own data.
2. **Put the control plane in front, in pass-through mode, and change nothing else.** Agent
   Router and LiteLLM both expose an OpenAI-compatible API, so migration is a base-URL change
   per caller. Do not add policy yet. The goal of this step is only that **100% of model traffic
   flows through one place**. Nothing below is possible until that is true.
3. **Issue one virtual key per team, workflow and environment — never per developer.** This is
   the step that makes attribution possible, and it is an organisational decision disguised as a
   technical one: the key hierarchy you choose becomes the cost-reporting hierarchy forever.
   Agree it with whoever owns the budget before issuing anything.
4. **Give the agent a real identity.** Keycloak for the user-shaped identity an audit asks about;
   SPIRE for the process-shaped one that attests the *build* calling the tool is the build you
   approved. A shared API key in an environment variable is the thing this recipe exists to
   delete.
5. **Name the spans before you emit them.** Adopt the OpenTelemetry **GenAI semantic
   conventions** and instrument with OpenLLMetry or OpenInference. Agent telemetry then lands in
   the client's existing APM instead of a second, agent-only monitoring tool nobody renews.
   Agreeing the attribute names up front is what keeps this portable when the vendor changes.
6. **Only now add policy, at the gateway and at the call.** Express "which identity may call
   which model or tool, with what budget" as versioned OPA or Cerbos policy. Enforce it at the
   gateway for model traffic and through `NeMo-Relay` middleware for per-call tool decisions —
   a logged decision is not a control.
7. **Turn usage events into money.** OpenMeter aggregates gateway events into per-team
   entitlements and chargeback; OpenCost covers the GPU and pod spend behind self-hosted vLLM
   that token counting never sees. Report both in Superset. **Build the per-workflow token
   dashboard IDC says 54.6% of enterprises lack** — that single chart is usually the thing that
   gets the next phase funded.
8. **Set budgets that fail closed, then test that they do.** A budget that logs an overage is a
   report. Cap per virtual key, and rehearse the breach in staging so the client sees the agent
   degrade predictably rather than invoice unpredictably.

**Why this shape:** the control plane is the only layer that sees every model and tool call, so
it is the only honest place to enforce cost, quota and tool authorisation at once. **Lead with
Agent Router where vendor neutrality is a live objection** — it is Apache-2.0 under the Agentic
AI Foundation, the same foundation that stewards MCP, goose and AGENTS.md, and it is the
structural mitigation for the NVIDIA concentration risk recorded in `intel/market.md`. Lead with
**LiteLLM** where the client's developers have already adopted it (63,615 ★ makes that likely) —
but **verify the carve-out before promising SSO, RBAC or team budgets**, since `litellm/enterprise/`
is separately licensed. Globant's IP in this recipe is the key hierarchy, the policy bundle, the
semantic-convention mapping and the dashboards — all of which sit in a permissive repository and
all of which transfer to the next client.

**Commercial note, and it points inward first.** McKinsey's position is that the unit of
governance should be the completed business outcome, not the token — which is exactly how
**Glob.AI** bills. Pay-per-output puts the token bill on Globant's side of the contract, so
this recipe is **margin protection before it is a client deliverable**. Build it on Globant's own
Glob.AI workloads first; the reference case then writes itself and is honest.

## Receta 10 — The red-team and evaluation gate in CI

**For:** any engagement from Recetas 1–9 that is about to touch production. Receta 7 gates the
*skills* an agent may load, statically. This gates the *agent's behaviour*, dynamically, on
every change — and it is the artefact that makes an EMEA Annex III technical file or a NIST AI
RMF claim evidenced rather than asserted.

| Purpose | Component | License |
|---------|-----------|---------|
| Eval + red team, CI-shaped | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | MIT |
| Metric-based eval in pytest | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | Apache-2.0 |
| RAG-specific metrics | [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Apache-2.0 (**moved from `explodinggradients`**) |
| Vulnerability probes | [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 |
| Adversarial framework | [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | MIT (**canonical; not `Azure/PyRIT`**) |
| Skill quality gates + CI templates | [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | Apache-2.0 |
| Skill security scan | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 |
| Evidence capture / EU-origin | [Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss), [Agenta-AI/agenta](https://github.com/Agenta-AI/agenta) | Apache-2.0 / MIT Expat core |
| Runtime validation | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails), [protectai/llm-guard](https://github.com/protectai/llm-guard) | Apache-2.0 / MIT |
| Isolation for destructive probes | [e2b-dev/E2B](https://github.com/e2b-dev/E2B) or [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) | Apache-2.0 |

**Wiring:**

1. **Write the eval set from the client's refusals and incidents, not from a benchmark.** The
   cases that matter are the ones their risk function already worries about. Twenty real cases
   beat a public benchmark for both signal and credibility.
2. **Run promptfoo as a required status check.** Declarative config in the repo, assertions per
   case, and the build fails on regression. This is the step that converts "we evaluated it" into
   a control with a timestamp and a commit hash.
3. **Red-team the deployed agent, not the bare model.** Point `garak` and `PyRIT` at the agent
   **with its tools and gateway attached**, because the interesting vulnerabilities are tool
   misuse, excessive agency and data exfiltration — none of which exist on a bare model. Run
   destructive probes inside E2B or OpenSandbox.
4. **Gate the skills in the same pipeline.** `SkillSpector` for the 71 patterns across 17
   categories, `SkillEvaluator` for harness compatibility, semantic overlap and behavioural
   change. It **ships reusable CI templates** — use them rather than writing stages by hand.
5. **Keep a runtime net, because CI is a point-in-time claim.** `guardrails` or `llm-guard` for
   input/output validation in production, with Portkey's gateway-level guardrails (Receta 9) as
   the layer an application team cannot forget to call.
6. **Capture the evidence as a build artefact.** Every run writes results to durable storage
   keyed by commit. Giskard and Agenta are both **EMEA-origin**, which matters when an EU client
   asks for an EU-origin assurance toolchain — and the archive *is* the Annex III technical
   documentation, produced as a by-product of the pipeline rather than written later.

**Two licence traps to flag before anyone wires them in:**
[meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) is commonly proposed as an
open guardrail and is under the **Llama 3.2 Community License Agreement — not OSI open source**
(GitHub reports `NOASSERTION`, which is why the error is so common). And
[protectai/rebuff](https://github.com/protectai/rebuff) is still widely cited but was last
pushed **2024-08-07** — over two years cold. Use the Apache-2.0 and MIT options in the table.

**Why this shape:** `intel/trends.md` trend 10 records that skill scanners are already being
bypassed, which makes static scanning necessary and insufficient. A CI gate plus adversarial
probes plus a runtime validator is defence in depth where each layer fails differently. And the
evidence archive is what a regulated client's risk committee actually signs — the thing
`intel/market.md` identifies as the hard part of shipping an agent, as opposed to demoing one.

## Receta 11 — A commerce agent that may spend money, with de-identification and catalog grounding

**New this pass (fourth, 2026-11-20).** Covers the three layers the KB was missing: *may it
spend?*, *may it see this personal data?*, *may it believe this table?* Use when a retail,
travel, marketplace or B2B-distribution client wants an agent that completes a transaction
rather than drafting one.

**The honest framing to open with.** The payment protocols are **not settled**: AP2
(Apache-2.0, 3,281 ★) has been idle since **2026-06-17**, the x402 extension (Apache-2.0, 571 ★)
was pushed **2026-11-11**, and ACP (Apache-2.0, 1,607 ★) sits between them. So this recipe does
**not** pick a rail. It builds the two things that survive whichever rail wins — a **signed
mandate** and a **human approval step** — and keeps the rail behind an adapter.

### Wiring

1. **System of record stays stock.** Odoo ([odoo/odoo](https://github.com/odoo/odoo), LGPL-3.0)
   or the client's existing commerce suite, integrated over its API exactly as Receta 1. Never
   forked — the copyleft containment rule in this file applies unchanged.

2. **Grounding: the catalog answers what is true.** Point the agent at the client's existing
   [OpenMetadata](https://github.com/open-metadata/OpenMetadata) (Apache-2.0, 15,823 ★) or
   [DataHub](https://github.com/datahub-project/datahub) (Apache-2.0, 13,006 ★) as **read-only
   MCP tools** — which products, prices and inventory tables are authoritative. Emit every agent
   action as [OpenLineage](https://github.com/OpenLineage/OpenLineage) (Apache-2.0, 2,773 ★)
   events, so "what did the agent change, and from which source?" is queryable *afterwards*.
   This is the audit trail, and it costs a connector because the client already runs the catalog.

3. **De-identification at both boundaries.**
   [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) (MIT, 11,989 ★)
   runs **twice**: once on the way in, before any customer text reaches a model, and once on the
   way out, before any model output reaches a log or a trace. Note the path — it is **no longer
   `microsoft/presidio`**. Tune recognisers for the client's data with
   [presidio-research](https://github.com/data-privacy-stack/presidio-research) (MIT, 321 ★) so
   detection quality is an evidenced number, not a claim. Keep
   [protectai/llm-guard](https://github.com/protectai/llm-guard) (MIT, 3,221 ★) for
   injection/leakage — it is a complement, not a substitute.

4. **Retrieval that spans documents.** Where the question is relational rather than lexical
   ("what is this supplier's exposure across our contracts?"), use
   [microsoft/graphrag](https://github.com/microsoft/graphrag) (MIT, 36,699 ★). **Price the graph
   construction explicitly** — per corpus, re-paid on refresh. If the client needs to own and
   modify the pipeline, [nano-graphrag](https://github.com/gusye1234/nano-graphrag) (MIT, 4,010 ★)
   is the hackable option, **but it has been idle ~10 months** — check before proposing.

5. **The spend cap lives at the gateway, not in the agent.** Enforce budget in
   [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) (Apache-2.0,
   2,423 ★) or [BerriAI/litellm](https://github.com/BerriAI/litellm) (MIT core, 63,615 ★) as in
   Receta 9. An agent that polices its own budget in a prompt has no budget control at all: the
   limit must sit where it is *enforced*, outside the reasoning loop.

6. **Agent identity before agent payment.** SPIFFE workload identity (see
   `repos/foundations.md`) establishes *which* agent is acting;
   [forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol)
   (MIT, 180 ★) covers agent↔merchant authentication. The payment specs answer *how much* and
   *on whose mandate* — neither answers *who is this*. Do not skip this step because the
   protocols do.

7. **The mandate and the approval step — the part that survives.** Record a signed, replayable
   artefact of exactly what the user authorised (scope, amount ceiling, expiry, counterparty),
   modelled on AP2's mandate/verifiable-credential shape even if AP2 is never adopted. Then
   require a **human approval** before any irreversible debit. Put the rail behind an adapter
   interface with one implementation today; the blueprint in
   [NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce)
   (Apache-2.0, 89 ★) shows the ACP/UCP shape end to end — treat it as a **demo asset, not a
   production base**.

8. **Gate it in CI.** Receta 10's red-team and eval gate applies with one addition: a test
   class that asserts **no payment path is reachable without a valid mandate and an approval
   record**, and that Presidio's egress filter is on. That assertion is the deliverable an
   auditor wants, and it is also the ISO/IEC 42001 evidence artefact (`intel/trends.md` §14).

### Licence posture

Everything Globant writes — connectors, mandate service, adapters, approval UI — sits in a
separate **MIT or Apache-2.0** repository. Every component above is MIT or Apache-2.0 except the
client's own ERP, which is reached over its API and never forked. **There is no copyleft
obligation on Globant's code in this recipe**, which is the point.

### What to tell the client the limits are

- **No agent gets an unsupervised payment rail in 2026.** The protocols are contested and the
  most-starred one is five months idle. Anyone promising otherwise is reading star counts.
- **Graph construction is a real, recurring cost line**, not a one-off index.
- **Presidio reduces personal-data exposure; it does not eliminate it.** Detection has a
  measurable error rate — measure it with `presidio-research` and report the number.
- **The FIDO Alliance donation of AP2 is reported, not verified** by this KB (no primary source
  was reachable). Verify before it reaches a deck.

## Receta 12 — Put the agent inside the client's own application, not in a chat window

**When to use it.** The client has a pilot that works in a chat box and nobody uses it, or they
want an agent to take over a *step in a process* rather than answer questions about it. This is
the highest-adoption shape available in 2026 and the one four prior passes of this KB never
specified.

**Why this recipe exists at all.** The standalone-chat-shell projects in this category are being
archived — `Chainlit/chainlit` (Apache-2.0, 12,498 ★), `langchain-ai/agent-chat-ui` (MIT,
3,253 ★) and `langchain-ai/deep-agents-ui` (MIT, 1,705 ★) are all reported archived by the
GitHub API, with no notice in their READMEs. Everything live renders *into* the host app.

### Wiring

| Layer | Piece | Licence |
|-------|-------|---------|
| UI protocol | [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) **or** [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) | MIT / Apache-2.0 |
| Renderer | [CopilotKit/CopilotKit](https://github.com/CopilotKit/CopilotKit) (React/Angular/Slack) · [assistant-ui/assistant-ui](https://github.com/assistant-ui/assistant-ui) · [vercel-labs/json-render](https://github.com/vercel-labs/json-render) if the front end is Next.js · [flyerhq/flutter_chat_ui](https://github.com/flyerhq/flutter_chat_ui) if mobile | MIT / MIT / Apache-2.0 / Apache-2.0 |
| Agent | whatever the client already runs — [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) (MIT), [agno-agi/agno](https://github.com/agno-agi/agno) (Apache-2.0) or [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) (MIT); all three integrate AG-UI | MIT / Apache-2.0 / MIT |
| Human boundary | [humanlayer/humanlayer](https://github.com/humanlayer/humanlayer) | Apache-2.0 |
| Grounding | [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) over the catalog, or [backstage/backstage](https://github.com/backstage/backstage) if the subject is services | Apache-2.0 |
| Traffic plane | [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router) | Apache-2.0 |

### Build order

1. **Pick the three screens, not the model.** Identify the exact places in the client's existing
   application where the agent will render. If nobody can name three, the engagement is not ready
   — that is a discovery finding, not a blocker to hide.
2. **Define a typed UI intent of your own** and have the agent emit *only* that. One adapter
   module maps intent → AG-UI or A2UI events. **No renderer vocabulary in prompts, tool
   definitions or agent reasoning.** This is the whole reversibility of the recipe: four live
   standards compete at this layer with no foundation steward (`intel/trends.md` §15), so the
   renderer *will* be reconsidered.
3. **Constrain the component catalog on the client side.** Follow A2UI's model even when using
   AG-UI: the host application holds a catalog of approved components and the agent may only
   *request* from it. An agent that can emit arbitrary markup into an internal app is a
   prompt-injection path to an employee's screen — a rendered link, a forged confirmation
   button. The schema closes it structurally; text filtering does not.
4. **Put `humanlayer` between the agent and every irreversible action**, as a typed call with an
   owner, a route and a timeout — not as a prompt instruction. Carry over the rule this KB holds
   from automotive: **model reasoning text never reaches the actuator**, only a validated
   command with validated arguments.
5. **Ground before you render.** Proposals must cite the record they came from — the catalog
   entity, the ticket, the Backstage service. An agent rendering a confident native widget is
   *more* persuasive than one writing a paragraph, so an ungrounded proposal is more dangerous in
   this shape, not less.
6. **Attribute every call** through the control plane (Receta 9) so the pilot can answer "what
   did this cost per resolved task" on the day it is reviewed.

### Sizing and the milestone to fix

**4–6 weeks** for one screen, one agent, one approval path, in a staging copy of the client's
real front end. **10–14 weeks** for three screens with grounding, cost attribution and an
approval audit trail. Expect **60–70% of effort in the host application and its component
catalog, not in the agent.** Budget it as front-end integration work with an agent attached,
because that is what it is.

**First milestone to fix contractually:** one real screen, one real proposal, rendered with the
client's own components and approved by a real user. Before that exists, do not add a second
agent, a second screen or a model upgrade.

### What to tell the client the limits are

- The renderer choice is a **bet**, not a standard. It is behind an adapter for that reason.
- An agent in-app changes the UX contract: users will treat a native widget as a product
  feature, so proposal quality has to be production quality from the first demo.
- If they are on Chainlit today, say plainly that it is archived, and price the migration
  separately from the new capability. Do not fold a forced migration into a feature quote.

## Receta 13 — AI estate inventory first: the four-week engagement that unblocks every other one

**When to use it.** The client says "we need AI governance" and cannot list what they run. Also
the correct first move whenever ISO/IEC 42001 certification or EU AI Act record-keeping is
mentioned, because both presuppose an inventory and neither accepts a spreadsheet maintained by
hand.

**Why it is a separate recipe.** Recetas 7, 9 and 10 govern agents the client knows about. With
>10,000 MCP servers reported in production market-wide and skills installed per developer, the
estate is not in any vendor portal. **Unknown agents are the ones that cause the incident.**

### Wiring

| Step | Piece | Licence |
|------|-------|---------|
| Discover agents/models/APIs in infrastructure | [Trusera/ai-bom](https://github.com/Trusera/ai-bom) | Apache-2.0 (368 ★, **idle since 2026-05-24 — fork it**) |
| Scan MCP configs for secrets, shadow APIs, models | [apisec-inc/mcp-audit](https://github.com/apisec-inc/mcp-audit) | MIT (167 ★, idle since 2026-08-18) |
| Express as a standard BOM | [CycloneDX/specification](https://github.com/CycloneDX/specification) + [CycloneDX/cyclonedx-python](https://github.com/CycloneDX/cyclonedx-python) (Maven/Gradle/.NET/Go siblings in the same org) | Apache-2.0 |
| Diff, score, validate over time | [sbom-tool/sbom-tools](https://github.com/sbom-tool/sbom-tools) | MIT |
| Inventory the *skills* an agent can load | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Apache-2.0 |
| Services and owners, where it already exists | [backstage/backstage](https://github.com/backstage/backstage) | Apache-2.0 |
| Where the numbers come from afterwards | the control plane, Receta 9 | Apache-2.0 |

### Build order

1. **Week 1 — discover, do not judge.** Run `ai-bom` and `mcp-audit` across the estate and
   produce the raw list. Resist classifying anything yet; the deliverable of week 1 is a list
   long enough to be uncomfortable.
2. **Week 2 — express it in CycloneDX, not in a format you invented.** ML-BOM/SaaSBOM are part of
   the standard. An auditor who already accepts CycloneDX for software will accept it for AI; a
   bespoke spreadsheet restarts that argument from zero.
3. **Week 3 — make it a diff, not a snapshot.** Wire `sbom-tools` into CI or a weekly job. An
   inventory that is not re-run is a dated document; a diff is a **control**, and controls are
   what 42001 auditors ask to see evidence of.
4. **Week 4 — hand over the evidence pack**: current BOM, diff history, owner per entry,
   approval route per entry (Receta 12 step 4), and the explicit list of what the tooling
   **cannot** see. That last list is the most valuable page in the pack and the honest basis for
   phase two.

### Licence and maintenance posture — read before quoting

Two of the five tools are months idle (`ai-bom` 2026-05-24, `mcp-audit` 2026-08-18) and the
whole layer tops out at 585 stars. **Both are permissive (Apache-2.0, MIT), so forking is
allowed and is the right plan** — quote maintenance of a fork, not dependency on an upstream
that may not move. Do not present this layer to a client as mature tooling; present it as a
standard (CycloneDX) plus scripts Globant maintains. That is accurate and it is also the more
defensible commercial position.

### Sizing

**4 weeks** for one business unit or one cloud account. **8–10 weeks** for a multi-account
estate with the diff in CI and the 42001 evidence pack. Note for EMEA: pair the output with the
AI-Act Annex III scoping already recorded in `intel/market.md` — the inventory is the input to
that scoping, and clients routinely attempt the scoping without it and have to redo it.


---

## Receta 14 — "Ask our data in English", built so the answer reconciles with finance

**For:** the client who asked for a text-to-SQL chatbot in meeting one. This is the most
requested enterprise agent of 2026 and the one most likely to be delivered as a demo that dies
in UAT, because the thing that kills it is not the model.

**The number that should shape the proposal:** text-to-SQL does not degrade with schema
size, it **collapses** — a 2025 study (via vendor secondary sources) measures GPT-4o at **86%
execution accuracy on academic benchmarks and 6% on enterprise databases with more than 1,000
columns**. Every enterprise warehouse worth querying is on the wrong side of that threshold.
So the deliverable is the **semantic layer**, and the agent is the interface onto it.

| Layer | Component | Licence |
|-------|-----------|---------|
| Semantic layer (default) | [cube-js/cube](https://github.com/cube-js/cube) | Apache-2.0 (MIT in parts) |
| Semantic layer (client already runs dbt) | [dbt-labs/metricflow](https://github.com/dbt-labs/metricflow) | Apache-2.0 |
| Semantic modelling language | [malloydata/malloy](https://github.com/malloydata/malloy) | MIT |
| Transformation | [dbt-labs/dbt](https://github.com/dbt-labs/dbt) | Apache-2.0 |
| Ontology / graph grounding (optional) | [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) | Apache-2.0 |
| Catalog / lineage | [datahub-project/datahub](https://github.com/datahub-project/datahub) | Apache-2.0 |
| Data agent | [Canner/WrenAI](https://github.com/Canner/WrenAI) (all code paths Apache-2.0) or [mindsdb/mindshub](https://github.com/mindsdb/mindshub) (MIT) | Apache-2.0 / MIT |
| NL-to-SQL technique reference | [XGenerationLab/XiYan-SQL](https://github.com/XGenerationLab/XiYan-SQL) | Apache-2.0 |
| Engine for local build & test | [duckdb/duckdb](https://github.com/duckdb/duckdb) | MIT |
| Table format | [apache/iceberg](https://github.com/apache/iceberg) | Apache-2.0 |
| Tool gateway | [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge) | Apache-2.0 |
| Authorisation | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) or [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 |
| Eval gate | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) + [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Apache-2.0 / MIT |
| Report surface | [evidence-dev/evidence](https://github.com/evidence-dev/evidence) | MIT |

### Wiring

1. **Define the metrics before you connect a model.** Twenty to forty metrics in Cube or
   MetricFlow, each with its dimensions, joins and access rules as code in git. This is the
   billable artefact and the one the client's finance lead must sign. If they will not sign a
   metric definition, the project is not ready for an agent and that is the finding to report.
2. **Forbid raw SQL generation. The agent requests a metric, not a table.** Expose Cube over
   **MCP** and give the agent *only* that tool. It names a metric, dimensions and a time grain;
   the semantic layer generates the SQL. This is what moves accuracy and it is also what makes
   the answer auditable — every response traces to a definition a human approved. Gartner
   (Feb 2026, secondhand) projects **60% of agentic analytics projects relying solely on MCP
   will fail by 2028** without this layer; MCP is the transport, not the governance.
3. **Put authorisation at the semantic layer, not in the prompt.** Row- and column-level rules
   belong in Cube's access control, enforced by OPA or Cerbos against the caller's identity.
   An agent that is *told* not to show salaries will show salaries. Never pass the agent's own
   service credentials — it acts as the asking user or it does not act.
4. **Build and test entirely on DuckDB first.** Load a representative sample locally, run the
   whole stack on a laptop, and only then point it at the warehouse. In a client with a
   data-residency review this is also what lets engineering start in week one while access
   approvals are still moving.
5. **Gate on a question set, not on vibes.** Fifty to a hundred real business questions with
   known-correct answers, run in CI through deepeval/promptfoo on every change to a metric
   definition or prompt. **Report accuracy against that set, never against a public
   benchmark** — the 6% number above is exactly what happens when a public benchmark is used
   as the estimate.
6. **Let the agent write reports as pull requests.** Point it at Evidence, where a report is
   SQL plus markdown in git. The agent proposes, a human merges. This is the one place in the
   recipe where agent output can safely become a durable artefact, because the review step
   already exists.

### What to tell the client the limits are

- **Quote accuracy only against their own question set.** The dbt Labs April 2026 benchmark
  (semantic layer lifting Claude Sonnet 4.6 from 90.0% to 98.2%, GPT-5.3-Codex from 84.1% to
  100%) is **11 questions on one modelled project, run by a semantic-layer vendor**. It
  supports the architecture; it does not predict their numbers. Use it to justify the design,
  never as a service level.
- **Unmodelled questions must fail loudly.** A question outside the metric set returns "not
  defined" and a route to request it — not a guess. Clients accept a bounded tool; they do not
  forgive a confident wrong number in a board pack.
- **The metric set is the roadmap.** Coverage grows per sprint, and that is the renewable
  engagement — not model tuning.

**Deliverable:** 20–40 signed metric definitions in git, served over MCP with row-level
authorisation, one agent answering against them, a CI accuracy gate on the client's own
questions, and a report surface where agent output lands as a reviewable pull request.

---

## Receta 15 — Entity resolution first, when "customer 360" is the actual ask

**For:** the client who wants an agent to answer "what is this customer's total exposure / open
tickets / lifetime value" and whose customer exists as several different rows in several
different systems. The agent is not the problem here and no amount of prompt work touches it.

**Why this is its own recipe:** Receta 14 makes the agent answer from governed metrics. But a
governed metric computed over unresolved identities is *precisely wrong* — it sums one customer
as three. This step runs **before** the semantic layer, and it is the most defensible scoping
call available in a data-agent engagement.

| Layer | Component | Licence |
|-------|-----------|---------|
| CDC from source systems | [debezium/debezium](https://github.com/debezium/debezium) | Apache-2.0 |
| Pipeline / loading | [dlt-hub/dlt](https://github.com/dlt-hub/dlt) | Apache-2.0 |
| Connector catalogue (alternative) | [meltano/meltano](https://github.com/meltano/meltano) | MIT |
| **Entity resolution** | [moj-analytical-services/splink](https://github.com/moj-analytical-services/splink) | **MIT** |
| Scoped reconciliation (small jobs) | [J535D165/recordlinkage](https://github.com/J535D165/recordlinkage) | BSD-3-Clause |
| Engine | [duckdb/duckdb](https://github.com/duckdb/duckdb) (local / mid-size) or Spark via Splink backends | MIT |
| Table format | [apache/iceberg](https://github.com/apache/iceberg) | Apache-2.0 |
| Lineage / catalog | [datahub-project/datahub](https://github.com/datahub-project/datahub) or [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | Apache-2.0 |
| De-identification for non-production | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | MIT |
| Metrics over resolved entities | [cube-js/cube](https://github.com/cube-js/cube) | Apache-2.0 |
| Human adjudication console | [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) | Apache-2.0 |

### Wiring

1. **Capture changes, do not poll.** Debezium reads the WAL/binlog of the source systems, so
   the client's production OLTP database takes no added query load — the objection that
   usually kills this work in the DBA review. Land it with dlt.
2. **Resolve identities inside the warehouse with Splink.** Splink runs probabilistic linkage
   against DuckDB, Spark or Athena **where the data already is**. Nothing is extracted to a
   third-party service, which is what gets it through a data-residency or GDPR review — and in
   EMEA engagements that property is worth more than any accuracy delta.
3. **Use the provenance in the room.** Splink is **MIT and built by the UK Ministry of
   Justice**. A government-maintained linkage library is a far easier sell to a regulated
   client's risk committee than a vendor library, and it costs nothing to say so.
4. **Never auto-merge a borderline match.** Splink returns a match probability. Set two
   thresholds: auto-link above the high one, auto-reject below the low one, and route the band
   between them to a human in an Appsmith console. **The adjudication queue is a deliverable,
   not an admission of failure** — it is also where the client's domain knowledge enters, and
   it is what makes the golden record defensible to an auditor.
5. **Emit the golden record as a versioned table, with lineage.** Iceberg snapshots plus
   DataHub/OpenLineage, so "why did this customer's total change last Tuesday" is answerable.
   An unexplainable change in a customer total destroys trust faster than a wrong answer.
6. **De-identify before anything non-production.** Presidio on any extract used for
   development, demos or model evaluation. Entity resolution work concentrates exactly the
   personal data that must not leave the production boundary.
7. **Only now layer Receta 14 on top.** Point Cube's metrics at the resolved entity table, and
   the agent inherits correct identities for free.

### Licence posture

Every component in the table is MIT, BSD-3-Clause or Apache-2.0 — this recipe has **no
copyleft and no source-available dependency**, which is unusual for the data plane and worth
stating in a proposal. The one trap is the obvious alternative:
[zinggAI/zingg](https://github.com/zinggAI/zingg) is the more marketed entity-resolution
project and it is **AGPL-3.0**. Usable as an unmodified separate service behind a process
boundary; not usable linked into software Globant delivers as the client's own.

### Sizing and the milestone to fix

Four to six weeks to a first resolved domain (customers *or* suppliers, never both at once),
measured by three numbers the client picks before work starts: duplicate rate before and
after, adjudication queue volume per week, and the count of source systems reconciled. Fix the
milestone on **"the golden record exists and is explainable,"** not on agent accuracy — the
agent is the next recipe and bundling the two is how this work gets blamed for a model's
behaviour.

**Deliverable:** one resolved entity domain in a versioned table with lineage, an
auto-link/auto-reject/adjudicate pipeline with a staffed queue, and a measured duplicate-rate
delta — the prerequisite that makes "customer 360 agent" a buildable sentence.

---

## Receta 16 — The entitlement boundary: an agent that answers each employee only from what that employee may read

**Added seventh pass, 2026-11-20.** The engagement this unlocks is the one every knowledge-agent
pilot hits on the day it stops being a pilot: it worked on the handbook, so the client connects
SharePoint, and now the agent is a data-leakage incident waiting for the right question.
Receta 2 (knowledge agent) and Receta 14 ("ask our data in English") both assume the retrieved
corpus is safe for the asker. **This recipe is what you build when it is not.**

### The failure mode, stated plainly so it can be sold

An agent indexes a corpus **once**, using the credentials of whoever built the index — then
answers **everyone** out of that single flat index. No attacker, no prompt injection, no model
failure: the retrieval layer was never told who was asking. The client's existing access
controls still work perfectly in SharePoint; they simply were never carried into the vector
store. **Oversharing is the default behaviour of every RAG pipeline that nobody explicitly
made entitlement-aware**, which is why it must be designed in at the start and cannot be
bolted on after the index exists.

### Wiring

| Layer | Component | Licence | Why this one |
|-------|-----------|---------|--------------|
| Permission graph | [authzed/spicedb](https://github.com/authzed/spicedb) **or** [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 / Apache-2.0 | Stores the client's entitlements as a *relationship* graph. SpiceDB if the graph is large and checks are hot; OpenFGA if you want the published agent/RAG integration patterns and the Auth0 documentation trail. |
| In-process checks | [apache/casbin](https://github.com/apache/casbin) | Apache-2.0 | When authorization must run inside the app with no network hop, or when the client's core is JVM/.NET — first-party ports exist for both (`apache/casbin-jcasbin`, `apache/casbin-Casbin.NET`). Now ASF-governed. |
| Agent identity | [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 | The user's identity and group memberships, which are the *input* to the permission graph. **Apache-2.0 — do not substitute Zitadel, which is AGPL-3.0.** |
| Delegation | [modelcontextprotocol/ext-auth](https://github.com/modelcontextprotocol/ext-auth) profile | MIT (spec) | Carries the *human* as subject and the agent as actor: SSO → token exchange (RFC 8693) → JWT grant (RFC 7523), with the resource server advertised via Protected Resource Metadata (RFC 9728). |
| Edge auth | [oauth2-proxy/oauth2-proxy](https://github.com/oauth2-proxy/oauth2-proxy) | MIT | Puts real OIDC in front of an agent endpoint that has none, without modifying the agent. |
| Process identity | [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 | Already in this KB. Attests that the thing presenting the token is the build you approved. |
| Tool-level policy | [open-policy-agent/opa](https://github.com/open-policy-agent/opa) / [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 | Already in this KB. **Complementary, not redundant:** these decide *which tool* the agent may call; the permission graph decides *which rows and documents* the asker may see. A client who has OPA does **not** have this. |

### Build order — and the order is the deliverable

1. **Mirror the source-system ACLs before embedding anything.** For each connector, pull the
   document's permission set at ingest and write it into the permission graph keyed to the
   document id. This is the expensive, unglamorous 60–70% of the work, exactly as the energy
   KB found that connectors and normalisation — not AI — were 70% of a metering pilot.
2. **Decide pre-filter or post-filter, and write the decision down.** *Pre-filter* resolves the
   asker's authorized document ids first and constrains the vector query to them: safe by
   construction, but the id set can be enormous. *Post-filter* retrieves by similarity and then
   drops what the asker may not see: simple, but it over-fetches and the top-k you asked for is
   not the top-k you get, so recall silently degrades for exactly the users with least access.
   **Default to pre-filter where the store supports constrained search; use post-filter only
   with an over-fetch factor you have measured.**
3. **Enforce at retrieval, never in the prompt.** The permission decision is made by
   deterministic backend code before any content enters the context window. **Do not instruct
   the model to respect permissions** — that is a request, not a control, and it fails under
   paraphrase. This is the same rule the automotive and energy KBs reached from the other
   direction: *model reasoning text never reaches the actuator*; here, *unauthorized text never
   reaches the context*.
4. **Make revocation cheap.** Entitlements change daily. If revoking access requires
   re-embedding, the system is wrong: store ACLs as data the query joins against, so a
   revocation is a row update and takes effect on the next question.
5. **Chunk-level, not just document-level.** Document is the natural unit of permission;
   chunks inherit it. State the limit explicitly, because a single document containing both
   public and restricted sections breaks the inheritance and needs splitting at ingest.
6. **Gate the pilot on a leak test, not an accuracy test.** Build an adversarial set: for each
   restricted document, questions whose answer is only in it, asked as a user without access.
   **The release criterion is zero leaks**, and it is a hard gate — unlike accuracy, which is a
   negotiation. Wire it into the CI gate from Receta 10 so it runs on every change.

### Sizing and the milestone to fix

**4–6 weeks** for one connector with a real ACL model (SharePoint or Drive) against a corpus
the client already trusts, including the adversarial leak suite. **10–14 weeks** for three or
more connectors with differing permission models, group inheritance, and revocation SLAs.

**The milestone to fix before any model work:** *for a named test user, the set of document ids
the retrieval layer will return equals the set that user can open in the source system —
measured, not asserted.* If that set does not reconcile, the agent is not the problem and no
amount of prompt work will fix it.

### Licence posture

Every component above is **Apache-2.0 or MIT**. There is no copyleft and no carve-out in this
build, which is the point: the equivalent capability in the most popular open-source enterprise
search platform sits inside an enterprise-licensed directory
(`verticals/solutions.md`, "Enterprise search & the permission-sync carve-out"). **Avoid in
this layer:** `Permify/permify` (AGPL-3.0, sits on the request path), `osohq/oso` (archived
2026-10-22), `zitadel/zitadel` (AGPL-3.0).

### What to tell the client the limits are

- **This does not make the agent trustworthy, only correctly scoped.** It enforces *who may see
  what*; it says nothing about whether the answer is right.
- **The permission graph is now a production dependency on the critical path of every query.**
  It needs the availability, monitoring and failure design of a database — and it must **fail
  closed**.
- **The ACL mirror is eventually consistent with the source system.** Name the lag and make it
  a number in the SLA. For most clients minutes are fine; for board papers during an
  acquisition, minutes are not.
- **The delegation standard is not finished.** The MCP enterprise-managed authorization profile
  is published stable at revision `2026-07-28`, but the ID-JAG draft underneath it is an
  unfinished IETF Internet-Draft, and this KB could not reach the IETF to verify its state
  (`repos/foundations.md`). Build the delegation step behind an adapter, and do not write a
  standards-compliance promise into a statement of work.

---

---

## Receta 17 — The write boundary: an agent that may change the system of record, and an auditor who can verify it afterwards

**When to use it.** The client has accepted Receta 16's read boundary and the agent now
answers each employee from only what that employee may read. The next request is always
the same: *"can it just do it?"* — post the invoice, raise the PO, close the ticket,
issue the credit. This recipe is the answer that survives an audit.

**Who buys it.** The CFO's organisation and Internal Audit, jointly — not IT alone.
That is unusual for an agent engagement and it is the reason this one closes: the
budget holder and the blocker are the same conversation.

### The failure mode, stated plainly so it can be sold

An agent wired into every step of a workflow **can initiate an action and then execute
its own approval inside a single run.** It is not malicious and it is not a bug; the
agent has both tools, so it uses both. What breaks is **segregation of duties** — the
control that requires the person who raises a transaction to be different from the
person who approves it. SoD is not a best practice in a regulated client; it is a SOX
control, and collapsing it is a material weakness.

Say it to the client in one sentence: **"the moment your agent can both request and
approve, you have not automated a control — you have removed one."**

### The architectural finding that determines the whole design

Read from the MCP specification's own source
([modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol),
`schema/2025-06-18/schema.ts` and `docs/specification/2025-06-18/server/tools.mdx`):

> *"NOTE: all properties in ToolAnnotations are **hints**. They are not guaranteed to
> provide a faithful description of tool behavior… Clients should never make tool use
> decisions based on ToolAnnotations received from untrusted servers."*

> *"For trust & safety and security, clients **MUST** consider tool annotations to be
> untrusted unless they come from trusted servers."*

And the defaults: `readOnlyHint` **false**, `destructiveHint` **true**,
`idempotentHint` **false**, `openWorldHint` **true**.

**So the only protocol-level marker that a tool changes something is a hint the client
is instructed not to trust.** Write-path safety therefore **cannot live in tool
metadata**. `destructiveHint` is good documentation and a sound default-deny input to a
policy decision; it is never the enforcement point. Enforcement has to sit where the
call is mediated, in something the client controls. That is this recipe's spine.

### Wiring

```
                    ┌──────────── the agent ────────────┐
                    │  adk-python / MAF / LangGraph /   │
                    │  dapr-agents  (proposes only)     │
                    └───────────────┬───────────────────┘
                                    │  every write attempt
                                    ▼
  ┌──────────────────── THE ONLY WRITE CHANNEL ────────────────────┐
  │  apache/camel  —  camel-mcp-server publishes camel-ai-tool     │
  │  routes that ALREADY connect to the ERP/CRM                    │
  │   · camel-semantic-wolf-defender  → local prompt-injection     │
  │     inference, in-route, no call out                           │
  │   · the route classifies the operation itself; the server's    │
  │     destructiveHint is recorded, never believed                │
  └───────────────┬────────────────────────────────────────────────┘
                  ▼
  ┌──── DECISION ────┐   open-policy-agent/opa  or  cerbos/cerbos
  │ may THIS user,   │   + openfga/openfga (relationship check from Receta 16)
  │ via THIS agent,  │   authority limits read from the ERP's own
  │ change THIS?     │   authority matrix — never restated in a prompt
  └────────┬─────────┘
           ▼
  ┌──── SoD GATE (in the tool, not the prompt) ────┐
  │  reject if requester_id == approver_id         │
  │  reject if agent identity == approver identity │
  │  spiffe/spire gives the agent its own workload │
  │  identity so it can never BE the approver      │
  └────────┬───────────────────────────────────────┘
           ▼
  ┌──── HUMAN AUTHORISATION ────┐  humanlayer/humanlayer
  │ above the materiality tier  │  (a component, not a convention)
  └────────┬────────────────────┘
           ▼
  ┌──── DURABLE, IDEMPOTENT EXECUTION ────┐
  │ temporalio/temporal | restatedev/restate | dapr/dapr workflow │
  │ idempotency key per business action    │
  │ compensation = an APPROVED REVERSAL in the ERP, never a DELETE │
  └────────┬───────────────────────────────┘
           ▼
  ┌──── EVIDENCE, OUTSIDE THE AGENT'S WRITE BOUNDARY ────┐
  │ complytime/complyctl  → OSCAL + SARIF + EvaluationLog │
  │   providers: OpenSCAP · Ampel · OPA (already in stack)│
  │ oscal-compass/compliance-trestle → the SSP, in CI     │
  │ usnistgov/oscal-cli  → validation gate                │
  │ langfuse/langfuse + openllmetry → the behavioural log │
  └───────────────────────────────────────────────────────┘
```

### Build order — and the order is the deliverable

1. **Inventory the write surface before building anything.** Enumerate every tool the
   agent can reach and classify each one yourself: read-only, additive, destructive,
   idempotent or not. Record the server's declared `destructiveHint` beside your own
   classification. **Where they disagree, your classification wins and the disagreement
   is a finding** — it is the first concrete artefact of the engagement and it is
   usually the moment the client realises how large the surface already is.
2. **Make the integration layer the only write channel.** If the client runs Apache
   Camel, publish the existing routes with `camel-ai-tool` through
   `camel-mcp-server` and **block every other write path at the network layer**. One
   mediated channel is the precondition for every control below it; two channels means
   none. *Check the Camel version first — the unified tool component and the built-in
   MCP server are 4.2x-line features, and the artefact is `camel-mcp-server`, not
   `camel-mcp`.*
3. **Give the agent its own identity, distinct from the user's.** `spiffe/spire` for the
   workload identity, token exchange (Receta 16) to carry the user's identity for the
   *read*. The agent must be structurally incapable of being the approver, and that is
   an identity property, not a policy rule.
4. **Move the authority limits out of the prompt.** Read thresholds from the ERP's
   authority matrix at decision time via OPA or Cerbos. A limit written in a system
   prompt is a suggestion to a language model; a limit read from the authority matrix
   is the client's existing control, reused. **This is the step that converts an agent
   project into an internal-controls project, and it is where the CFO's organisation
   starts paying attention.**
5. **Enforce SoD inside the tool.** `approve_invoice` refuses any call where
   `requester_id == approver_id`, and refuses any call where the approver identity is
   the agent's own — **regardless of what the prompt says, and regardless of what the
   model intended**. Test it with a prompt that explicitly instructs the agent to
   self-approve; the tool must refuse and the refusal must be logged.
6. **Set materiality tiers with the client's auditor in the room.** Small, reversible,
   policy-bounded actions commit autonomously; everything above the tier goes to
   `humanlayer`. The tier is the auditor's number, not Globant's and not the CFO's.
7. **Make execution durable and idempotent.** One idempotency key per business action,
   so a retry after a timeout cannot double-post. Use Temporal, Restate or Dapr
   Workflow. **If Dapr: require v1.17 or later for workflow versioning** — without it,
   a deploy while a write is in flight replays the workflow against changed code, which
   is how a durability mechanism corrupts the transaction it was protecting.
8. **Compensate by reversal, never by deletion.** A wrong posting is corrected with an
   approved reversal in the ERP. Remove delete capability on financial records from the
   agent's tool surface entirely — an agent that can delete a record is not a control
   problem, it is an unauditable system.
9. **Emit evidence into a store the agent cannot write to.** `complyctl` produces OSCAL
   assessment results, SARIF and EvaluationLog; `compliance-trestle` assembles the SSP
   in CI; `oscal-cli` validates it as a merge gate. **The agent's write boundary must
   not include the evidence store.** This is the one hard rule in the recipe.
10. **Only then let the agent author compliance documentation.**
    `oscal-compass/compliance-trestle-mcp` exposes trestle over MCP, so the agent can
    draft control narratives and component definitions. Keep `TRESTLE_MCP_TOOLS` at its
    **default**, which exposes only the authoring lifecycle rather than `all`. Note what
    this means: the maintainers shipped a narrower-than-maximal default tool surface —
    **the write-boundary principle, implemented inside an MCP server by its own
    authors.** Cite it to the client; it is evidence the practice is not a consultancy
    invention.

### Licence posture

| Component | Licence | Verified |
|---|---|---|
| [apache/camel](https://github.com/apache/camel) | Apache-2.0 | 11,357 B `LICENSE.txt`, byte-read 2026-11-21 |
| [dapr/dapr](https://github.com/dapr/dapr) · [dapr/dapr-agents](https://github.com/dapr/dapr-agents) | Apache-2.0 | 11,411 B (`master`) / 11,356 B, byte-read |
| [complytime/complyctl](https://github.com/complytime/complyctl) | Apache-2.0 | 11,342 B, byte-read |
| [oscal-compass/compliance-trestle](https://github.com/oscal-compass/compliance-trestle) · [-mcp](https://github.com/oscal-compass/compliance-trestle-mcp) | Apache-2.0 | 11,357 B each, byte-read |
| [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) · [oscal-cli](https://github.com/usnistgov/oscal-cli) · [oscal-content](https://github.com/usnistgov/oscal-content) | **worldwide public domain** (GitHub badge: `NOASSERTION`) | `LICENSE.md` byte-read: 5,254 B / 3,540 B / 2,105 B |
| [open-policy-agent/opa](https://github.com/open-policy-agent/opa) · [cerbos/cerbos](https://github.com/cerbos/cerbos) · [openfga/openfga](https://github.com/openfga/openfga) · [spiffe/spire](https://github.com/spiffe/spire) | Apache-2.0 | held from earlier passes, re-verified live |
| [humanlayer/humanlayer](https://github.com/humanlayer/humanlayer) · [temporalio/temporal](https://github.com/temporalio/temporal) · [restatedev/restate](https://github.com/restatedev/restate) | per earlier passes — **check `restate`'s BUSL note in `repos/foundations.md` before quoting** | — |

**Every component is permissive**, with one deliberate flag: Restate's licence caveat is
already recorded in this KB and Temporal or Dapr Workflow substitutes for it cleanly.

**Two licence warnings specific to this recipe.** First, the NIST repositories are
**public domain, which is not strictly better than Apache-2.0**: there is no express
patent grant and no warranty disclaimer, so for anything redistributed inside a client
deliverable the `oscal-compass/*` and `complytime/*` Apache-2.0 siblings may be the
better legal choice than the nominally freer NIST original. Second,
**`complytime/complyscribe` is archived** (last push 2026-05-11) although its own
QuickStart documentation still presents it as the CI route — use `complyctl` plus
`complytime-providers`.

### Sizing and the milestone to fix

**Twelve to sixteen weeks.** The fixed milestone, in the contract, at **week six**:

> *A tool that refuses to let the agent approve its own request, demonstrated live
> against a prompt that explicitly instructs it to, with the refusal visible in the
> audit log — and the same action completing successfully when a second human approves
> it.*

That demo is short, it is adversarial, and it is the only thing that moves Internal
Audit from blocker to sponsor. It also fails honestly: if the authority matrix cannot
be read programmatically, week six is when everyone finds out, rather than week
fourteen.

### What to tell the client the limits are

- **This does not make the agent's judgement correct.** It makes every action
  attributable, bounded, reversible and evidenced. The agent will still occasionally
  propose the wrong invoice; the control is that a human approved it and the record
  shows who.
- **There is no audit standard for agent write access to an ERP.** The SoD patterns,
  approval thresholds and audit-trail contents in this recipe come from practitioner,
  vendor and consultancy sources that **converge but are not authoritative**. The
  client's own auditor sets the standard. Say so in the proposal — claiming otherwise
  is the fastest way to lose Internal Audit.
- **OSCAL is a North American artefact.** It is a sound evidence substrate anywhere, and
  it is **not** an EU AI Act Annex IV conformity format — no machine-readable canonical
  format for Annex IV exists. Do not let the OSCAL deliverable be heard as AI Act
  certification in EMEA.
- **If the client has no integration layer, step 2 becomes a project.** This recipe is
  dramatically cheaper where Camel, Conductor or Dapr is already deployed and owned by a
  team with a change process. Where there is none, Receta 1's hand-written MCP server is
  the correct starting point and this recipe follows it rather than replacing it.
- **Materiality tiers drift.** A tier set with the auditor in week three is a control
  that needs re-approval when the business changes. Build the tier as configuration with
  its own approval workflow, not as a constant in code.

## Receta 18 — The provenance boundary: prove the agent's components are the ones that were approved

**The ask, in client words.** *"If a regulator or our board asks in two years' time, can you prove the
model, the tools and the MCP servers behind this decision were the ones we approved — and that nobody
swapped one afterwards?"*

**Why the previous seventeen recipes cannot answer it.** Receta 13 builds an inventory (what we think we
run). Receta 7 scans skills (one tool's opinion, at one moment). Receta 16 proves *who the agent acted
for*; Receta 17 proves *that the action was authorised*. **None of them proves the component is what it
claims to be**, because an inventory is an assertion and a scan is not re-checkable by a third party
later. Provenance is: **signed by an identity, recorded in a log someone else can verify, re-checkable
without trusting whoever made the claim.**

**Precondition — pick the fork honestly in week one, because it determines the whole build.**

| If the client's CI is… | Use | Effort |
|---|---|---|
| GitHub (cloud or Enterprise) | **GitHub artifact attestations** + `gh attestation verify` | Low. This is the cheapest provenance story available anywhere. Do not build what the platform gives away. |
| GitLab, Jenkins, Bitbucket, self-hosted | **`cosign` + `in-toto`/`witness` + `rekor`, assembled** | Real engineering. There is **no drop-in successor named by the SLSA project** — this pass searched and found none. Scope it as a build, and see the EMEA subsection of `intel/market.md`: this is the gap worth selling. |

**Do not plan around `slsa-verifier` or `slsa-github-generator`.** Both READMEs declare, at line 11,
*"This project is no longer actively maintained."* Existing provenance stays valid and the reusable
workflows keep working, but they will not be updated — including for GitHub Actions runtime
deprecations. And quote the migration risk from the generator's own README, because it is the part that
surprises people: **"GitHub artifact attestations are verified with `gh attestation verify` rather than
with slsa-verifier, so migrating changes how your consumers verify."**

### Steps

1. **Sign the model, not just the image.** [`sigstore/model-transparency`](https://github.com/sigstore/model-transparency)
   (Apache-2.0, 250 ★) signs a whole model directory, emitting a Sigstore bundle → DSSE envelope →
   **in-toto statement listing every file as a `(path, digest)` pair**; verification recomputes the
   hashes, so any post-signing edit fails. Keyless OIDC by default; traditional keys and **PKCS#11
   hardware** supported where an HSM is mandated. **This is the only permissive model-signing tool this
   KB has located** — if the client's "AI governance" programme does not cover weights, this step is
   the gap nobody has filled.
2. **Sign the runtime and the tools.** [`cosign`](https://github.com/sigstore/cosign) (Apache-2.0,
   6,468 ★) over the agent's container image and over each MCP server image. **There is no dedicated
   open-source MCP *signing* tool** — the registry proves *namespace ownership*, not artefact
   integrity — so signing the server's image is the available substitute. Say that plainly rather than
   implying a maturity that is not there.
3. **Attest the pipeline steps, reusing two components this KB already holds.**
   [`in-toto/witness`](https://github.com/in-toto/witness) (Apache-2.0, 622 ★) records an attestation
   per build step, signs it **keylessly via Sigstore *or via SPIFFE/SPIRE*** — the workload-identity
   layer already in `repos/foundations.md` — and evaluates an **embedded OPA Rego policy**, the engine
   already used in Recetas 9 and 16 for authorization. **Two existing stack components, each gaining a
   second job.** Add RFC3161 timestamping where an auditor wants wall-clock proof.
4. **Record in a transparency log.** [`rekor`](https://github.com/sigstore/rekor) (Apache-2.0, 1,238 ★)
   is the append-only log that makes a signature checkable by a party who does not trust the signer.
   **This is the step that distinguishes Receta 18 from Receta 7** — without it you have a signature,
   not provenance.
5. **Generate the AI-BOM from artefacts, not from a questionnaire.**
   [`cdxgen`](https://github.com/CycloneDX/cdxgen)'s **`aibom`** command covers **prompt files, AI
   services, MCP configs and model metadata**, accepts Hugging Face purls and direct `Modelfile`/`.gguf`
   inputs — and **submits straight to a Dependency-Track server**. Gotcha from its own page:
   **`--component-type` alone does not enable model discovery.** Pair with
   [`syft`](https://github.com/anchore/syft) (9,957 ★) for the conventional software SBOM.
6. **Close the loop — this is the step that makes it a control rather than a document.**
   [`Dependency-Track`](https://github.com/DependencyTrack/dependency-track) (Apache-2.0, 4,513 ★)
   ingests the BOMs and **re-evaluates them continuously as new advisories land**, raising a policy
   violation on an unapproved model or MCP server. Add [`grype`](https://github.com/anchore/grype)
   (13,339 ★) in CI for the fast fail, and [`vexctl`](https://github.com/openvex/vexctl) (222 ★) to mark
   present-but-not-exploitable findings — **without VEX a 4,000-finding report is politically unusable
   and gets switched off**, which is how these programmes actually die.
7. **Add the cross-system graph only when a question demands it.**
   [`guac`](https://github.com/guacsec/guac) (Apache-2.0, 1,581 ★) ingests SBOMs **and** attestations
   (CycloneDX, SPDX, in-toto ITE6, DSSE, SLSA, CSAF/OpenVEX) into one queryable graph — the only tool
   located that answers *"which deployed agents contain this component?"* **Scope it as investigative,
   not authoritative:** its own page states identifiers are often absent, so linking is **heuristic**
   and ingestion errors occur.
8. **Translate formats at the boundary, not throughout.**
   [`protobom`](https://github.com/protobom/protobom) (Apache-2.0, 339 ★) converts **SPDX 2.2/2.3/3.0.1
   ↔ CycloneDX 1.2–1.7**. Since CISA's 2026 elements dropped SWID, SPDX↔CycloneDX is **the only
   remaining axis of format disagreement** — one converter at the auditor-facing edge, not a
   format debate in every pipeline. (`bomctl` does the same job and its `main` has not moved since
   2025-09-10 — do not pick it.)

### The air-gap work package, measured rather than assumed

For a sovereign, air-gapped or egress-filtered estate — the EMEA and APAC case — **budget this
explicitly**:

```
$ gh attestation trusted-root
tuf refresh failed: Get "https://tuf-repo-cdn.sigstore.dev/14.root.json": Forbidden
exit=1, 0 bytes written
```

The documented offline path is *fetch `trusted_root.jsonl` once, then verify with
`--custom-trusted-root`*. **The root can be used offline but not obtained offline.** So:
allowlist `tuf-repo-cdn.sigstore.dev` from one permitted host, pin the root, ship it inward as a
controlled artefact, and **give its refresh an owner** — verification fails closed, which is correct
behaviour and means a forgotten refresh is an outage, not a warning. Keyless OIDC signing has the same
shape: it needs an identity provider reachable at signing time, so in a fully disconnected enclave fall
back to `model-transparency`'s **PKCS#11** path with a local HSM.

### Deliverables and the sentence that sells it

A signed model and image per release; a per-step attestation chain; an AI-BOM in the client's existing
component-analysis platform; a standing policy that fails a deploy when an unapproved model or MCP
server appears; and a one-page runbook for *"prove this artefact was approved"* that a non-engineer can
execute.

**The sentence:** *CISA's 2026 minimum elements make the component **hash** a required field. A hash can
only come from the artefact itself — so an inventory assembled from spreadsheets and vendor
questionnaires cannot produce one, no matter how complete it looks.* That single field is what turns an
AI-BOM from a documentation exercise into a pipeline engagement, and it is the honest reason this work
cannot be done cheaply by someone else.

---

## Receta 19 — Admission control for MCP servers: decide what may join the estate, before it holds a credential

**The ask.** *"Our developers are adding MCP servers weekly. How do we stop an unvetted one from
reaching production data — without becoming the team that says no to everything?"*

**The design principle, and it is the whole recipe.** The `agents/top.md` skill-supply-chain layer
scans servers **at runtime or on a developer's machine**. That is too late: **by the time a server runs,
it has already been handed a credential.** Copy the shape of
[`agentic-community/mcp-gateway-registry`](https://github.com/agentic-community/mcp-gateway-registry)
(Apache-2.0, 1,057 ★), which scans **at registration** and holds unsafe servers, agents and skills for
review. **Admission control, not inspection.**

### Steps

1. **Establish publisher identity.** Run a registry with **namespace-ownership verification**.
   [`modelcontextprotocol/registry`](https://github.com/modelcontextprotocol/registry) (7,496 ★)
   validates via **GitHub OAuth, GitHub OIDC, DNS and HTTP verification**. **DNS verification is the
   real primitive**: it is the difference between "a server named `acme-crm`" and "a server published by
   whoever controls `acme.com`". Two caveats to state up front: it is **a preview release, not GA**
   (API frozen at v0.1 pending v1), and its licence is a **per-contribution MIT/Apache-2.0 mixture**
   mid-transition — both permissive, so buildable, but never describe it as simply "Apache-2.0".
2. **Mirror internally; never allow direct pulls.** Same rule this KB already applies to `clawhub`.
   The registry entry a developer installs from must be one the enterprise admitted.
3. **Scan at registration, and choose the scanner on *architecture*, not licence.** This is where the
   recipe earns its money:
   - [`cisco-ai-defense/mcp-scanner`](https://github.com/cisco-ai-defense/mcp-scanner) (Apache-2.0,
     1,125 ★) — **YARA, readiness, prompt-defense, static-JSON and vulnerable-package analyzers need no
     API key**, and the LLM analyzer accepts a **local endpoint such as Ollama**. The Cisco key is
     needed only for the API analyzer. **The option that works for a sovereign client.**
   - [`snyk/agent-scan`](https://github.com/snyk/agent-scan) (Apache-2.0, 3,276 ★) — broader coverage
     (agents, MCP servers **and skills**), but **requires `SNYK_TOKEN` before any scan**, the free tier
     has a **daily usage limit**, and the analysis runs **vendor-side**. Formerly
     `invariantlabs-ai/mcp-scan`; both paths still resolve to the identical HEAD sha.
   - **Pin by registry and version in the pipeline definition**: `uvx snyk-agent-scan@<version>`.
     `uvx mcp-scan` resolves through a redirect shim and **`npx mcp-scan` is a different owner's
     package entirely** — the project's own README says there is no npm package.
4. **Sandbox the scan itself — the step most teams miss.** Reading an MCP server's tool descriptions
   means **executing the commands in its config** and calling remote URLs **with their configured
   headers**, i.e. the client's own credentials. `snyk/agent-scan` blocks link-local and cloud-metadata
   destinations (`169.254.0.0/16`, `fe80::/10`, `fd00:ec2::254`, `100.100.100.200`), refuses redirects,
   validates DNS per request — and **declares a residual DNS-rebinding window**. So: run registration
   scans in a **disposable container with no production credentials and egress limited to what the
   candidate server legitimately needs**, and never pass `--dangerously-run-mcp-servers` outside it.
   *Treat the registration scanner as a workload that handles untrusted input, because it is one.*
5. **Enforce at runtime.** [`stacklok/toolhive`](https://github.com/stacklok/toolhive) (Apache-2.0,
   2,355 ★) runs and manages MCP servers — the point where a server that failed admission is actually
   **refused** rather than merely flagged. Wire the agent's per-call middleware
   (`NeMo-Relay` in `repos/foundations.md`) so an OPA/Cerbos decision is **enforced per tool call**,
   not logged after it.
6. **Record the admission decision as evidence, reusing Receta 17's machinery.** Emit each decision as
   an attestation via `witness` (step 3 of Receta 18) and feed the resulting component into
   Dependency-Track. **This is what makes the registry auditable instead of merely restrictive**, and
   it is why Recetas 18 and 19 are sold together.

### The contractual deliverable worth borrowing from a dead project

[`NimbleBrainInc/mpak`](https://github.com/NimbleBrainInc/mpak) was **archived by its owner on
2026-11-23**, the day before this pass, and must not be built on. But its **L1–L4 trust ladder —
Basic / Standard / Verified / Attested**, each level a fixed set of controls with the score being the
share that pass — is the clearest articulation of this layer's maturity model found anywhere, and it is
**exactly what a client needs when they ask what "trusted MCP server" should mean in a contract.**
Borrow the ladder as a design reference; implement it on the live components above.

**Define the tiers in the client's own words, then attach controls:** L1 identified, L2 scanned,
L3 publisher-verified (DNS/OIDC), L4 signed and attested with a verifiable chain. **Only L4 answers
Receta 18's question**, and most estates can reach L3 in a quarter — which makes it a credible roadmap
rather than a counsel of perfection.

## Anti-patterns — each one observed in this pass's evidence

- **Forking the base platform.** Converts a client integration into a copyleft obligation
  on Globant code. Integrate over the API.
- **Letting the agent hold its own spend limit.** A budget enforced inside the reasoning loop is
  not enforced. It belongs at the gateway (Receta 9, Receta 11 step 5).
- **Citing `microsoft/presidio`.** Moved to [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio);
  the old path still redirects, so the error is invisible until a client's security review asks
  who maintains it. Same class of mistake as the three renames in the ledger.
- **Picking a payment protocol on star count.** AP2 has 5.7x the stars of the actively-maintained
  x402 extension and has not been pushed since June 2026. Build the mandate, adapter the rail.
- **Treating ISO/IEC 42001 as EU AI Act compliance.** Reported to reduce Act risk, **not** to
  satisfy it. Clients conflate them; correcting it early is free credibility.
- **Taking a license from a badge, a directory or a blog.** This pass corrected four:
  Phoenix is **Elastic-2.0** (not open source), NocoBase is a **proprietary EULA**, Huly is
  **EPL-2.0** (not Apache-2.0), and NeMo Guardrails **is** Apache-2.0 despite GitHub showing
  `NOASSERTION`. Read the `LICENSE` file.
- **Building on an unverified framework.** `microsoft/agent-framework` is cited everywhere
  as MIT with ~45k stars and **currently 404s**. Verify the repo exists before it reaches a
  statement of work.
- **Shipping a client-branded Open WebUI.** Its license carries a branding restriction.
- **Letting model output reach an actuator.** Parse into a typed call, authorise it, sandbox
  it.
- **Promising full autonomy on day one.** The measured market failure mode. Reads
  autonomous, writes approved.
- **Pinning stale remotes.** Four moves verified this pass: `All-Hands-AI/OpenHands` →
  `OpenHands/OpenHands`, `block/goose` → `aaif-goose/goose`, `NVIDIA/NeMo-Guardrails` →
  `NVIDIA-NeMo/Guardrails`, `Giskard-AI/giskard` → `Giskard-AI/giskard-oss`.
- **Starting new work on AutoGen.** Superseded; use AG2 or a verified alternative.
- **Installing community skills straight into an environment that can write.** They run with
  the agent's own OS permissions, **26.1% of a 31,132-skill sample carried a vulnerability**,
  and the registry scanners have documented bypasses. Mirror, pin, scan, gate, sandbox.
- **Selling a skill scan as the control.** Trail of Bits bypassed three production detectors
  and five malicious skills evaded ClawScan and VirusTotal in Feb–May 2026. Scanning is the
  first of six layers in Receta 7, not the deliverable.
- **Vendoring an unlicensed skill repository.** `anthropics/skills` (197,931 ★) and
  `multica-ai/andrej-karpathy-skills` (234,677 ★) have **no licence file**. Huge star counts,
  zero redistribution rights.
- **Ranking a shortlist by stars.** Single-author skill collections now out-star every
  framework in Tier 1 combined. Rank by licence, governance and maintenance; use stars only
  to learn what is already installed in the client's estate.
- **Assuming Camunda is open source because it says "open" and "agentic".** It is
  **Camunda Licence 1.0** with named Apache-2.0 parts and no root `LICENSE` file.
- **Writing "the repo does not exist" after one 404.** `dbt-labs/dbt-core` 404s on
  `github.com` and is simply **renamed to `dbt-labs/dbt`** — the old path still serves on
  `raw.githubusercontent.com`. Probe three channels (HTML, search API with `repo:`, and
  `<name> in:name user:<owner>`) before recording a gap. Applied correctly, the same three
  probes still find nothing for `microsoft/agent-framework`.
- **Replacing a working BPM engine to be "agentic".** The agent goes in a service task. The
  audit trail, SLA timers and task lists are the reason the client can approve it at all.

**New anti-patterns, fifth pass 2026-11-20 — each observed in this pass's evidence:**

- **Shipping a chat window and calling it an agent deployment.** Three of the layer's
  best-known chat shells are archived while every live project renders into the host
  application. If the user has to navigate somewhere to talk to the agent, adoption is the
  risk, not capability.
- **Letting renderer vocabulary into the agent's prompts or reasoning.** Four competing
  permissive UI standards, no foundation steward. Renderer-specific output means the next
  standards decision becomes an agent rewrite.
- **Letting an agent emit arbitrary markup into an internal application.** That is a
  prompt-injection path to an employee's screen. The client application holds the component
  catalog; the agent requests from it.
- **Reading `main/LICENSE` and stopping.** `paperclipai/paperclip` (115,408 ★) keeps its
  licence on `master`. The full probe order is manifest → `LICENSE` → `.md`/`.txt` →
  `LICENSE-MIT` → `LICENSE-APACHE` → `COPYING`, across `main` **and** `master`.
- **Trusting GitHub's licence badge.** `humanlayer/12-factor-agents` (27,343 ★) reports
  `NOASSERTION` and is unmodified Apache-2.0. Conversely `restatedev/restate` reports
  `NOASSERTION` and is **BUSL-1.1** — not open source. The badge is a hint either way; the
  file is the answer, and the error is expensive in both directions.
- **Selling governance before the inventory exists.** Every governance recipe in this file
  assumes a list of what runs. If the client cannot produce that list, Receta 13 is the first
  engagement, not an add-on to the fourth.
- **Treating a stale README as a live project.** None of the three archived repositories says
  it is archived. Check the API's `archived` flag and the last push date for every dependency
  you put in a proposal.
- **Letting `destructiveHint` be a security control.** The MCP specification says clients
  **MUST** consider tool annotations untrusted unless they come from trusted servers, and
  its schema says all `ToolAnnotations` properties are *hints* that may not faithfully
  describe behaviour. Classify the write surface yourself and enforce at the mediation
  point. A vendor claiming their platform "respects MCP tool annotations" has described
  documentation as a control. (Eighth pass.)
- **Giving the agent write access to its own evidence store.** `compliance-trestle-mcp`
  makes it genuinely useful for an agent to author control documentation — which means the
  evidence store must sit **outside** the agent's write boundary, or the audit trail is
  self-certified. Useful and self-certifying are one configuration apart. (Eighth pass.)
- **Automating an approval instead of automating the work.** An agent that can both request
  and approve has not automated a control, it has removed one. Segregation of duties is a
  SOX control in a regulated client; collapsing it is a material weakness, not an
  efficiency. Enforce `requester_id != approver_id` in the tool, and prove it with a prompt
  that explicitly instructs the agent to self-approve. (Eighth pass.)
- **Deleting to fix a wrong write.** Corrections to a system of record are approved
  reversals. Remove delete capability on financial records from the agent's tool surface
  entirely. (Eighth pass.)
- **Reading `NOASSERTION` as a restriction.** Four repositories this pass carried the badge
  and were permissive: three NIST repos are **worldwide public domain** and
  `Tencent/LoopForge` is **MIT** behind a corporate preamble. `NOASSERTION` is the absence
  of a verdict, not a verdict — resolve it by byte-read **in both directions**. Treating it
  as a hard exclusion hid the entire NIST compliance stack from this KB for seven passes.
  (Eighth pass.)
- **Composing a repository slug from an org name.** `complytime/complytime` has 1 star and
  holds design proposals; the product is `complytime/complyctl` at 38 ★. List the org and
  read the descriptions. (Eighth pass.)
- **Quoting a dependency coordinate from a release blog.** Apache's own blog names the Camel
  MCP component "camel-mcp"; the tree contains `camel-mcp-server`. The same manifest read
  revealed `camel-a2a`, which no blog mentioned at all. Read the build file, not the
  announcement. (Eighth pass.)
- **Specifying an install by bare tool name.** `uvx mcp-scan` and `npx mcp-scan` install
  **different vendors' software**: PyPI `mcp-scan` is a redirect shim to `snyk-agent-scan`, while
  npm `mcp-scan` is an unrelated owner's MIT package, and the official project's README states there
  is no npm package. Name the registry and pin the version — `uvx snyk-agent-scan@<version>`.
  (Ninth pass.)
- **Reading maintenance status from the repository page alone.** `slsa-verifier` and
  `slsa-github-generator` are **not archived**, carry recent tags and look active — and both READMEs
  say at line 11 *"no longer actively maintained."* Seven earlier passes learned the opposite failure
  (archived, README silent). **Read both sources, every time.** (Ninth pass.)
- **Cloning a provenance tool without naming the branch.** `slsa-verifier`'s default `HEAD` resolves
  to `refs/heads/Hayden-IO-patch-1`, a personal patch branch at a different sha from `main`;
  `in-toto/in-toto` defaults to `develop`. Use `git ls-remote --symref` to learn the real default, then
  clone `--branch` explicitly or install the released binary. (Ninth pass.)
- **Reading "Apache-2.0" as "we can run it ourselves."** `snyk/agent-scan` is Apache-2.0 and will not
  scan without a vendor token, a network call and a daily quota. **Licence governs redistribution;
  it says nothing about whether the capability is local.** For a sovereign client, check the
  architecture before the licence. (Ninth pass.)
- **Promising air-gapped verification without costing the trust root.** `gh attestation trusted-root`
  fails closed in an egress-filtered network (`tuf-repo-cdn.sigstore.dev`, Forbidden, exit 1). The
  Sigstore root can be *used* offline but not *obtained* offline — allowlist it once, pin it, and give
  its refresh an owner. (Ninth pass.)
- **Running a registration scan with production credentials.** Reading an MCP server's tool
  descriptions **executes the commands in its config** and calls remote URLs **with their configured
  headers**. Even the best tool in this layer documents a residual DNS-rebinding window. Scan in a
  disposable container with no production secrets. (Ninth pass.)
- **Claiming one SPDX licence for a whole GitHub organisation.** `modelcontextprotocol/registry`,
  `/modelcontextprotocol` and `/servers` carry a MIT→Apache-2.0 **transition** notice under which
  non-consenting contributions **stay MIT**, while `/python-sdk` is still plain MIT. Record licences
  per repository and per date. (Ninth pass.)
- **Shipping an SBOM assembled from questionnaires.** CISA's 2026 minimum elements make the
  **component hash** a required field, and a hash can only come from the artefact. A complete-looking
  inventory built from spreadsheets cannot satisfy it. (Ninth pass.)
- **Turning on a scanner without VEX.** A 4,000-finding SBOM report with no way to mark
  present-but-not-exploitable gets switched off within a month. Budget `vexctl` as part of the
  rollout, not as a later improvement. (Ninth pass.)

---

## Receta 20 — The containment boundary: an agent that cannot reach what it was not allowed to reach, and a log that proves it

**The engagement this closes.** The client has a working agent pilot (Receta 2, 4 or 12) that has
passed functional review and is stuck at the platform/security gate. The question that stopped it is
not *can it answer* or *may this user see this document* — those are Recetas 2 and 16. It is
**"what can this process reach, and what stops it?"** This recipe is the four controls that answer
it, built on components that are CNCF-graduated rather than on the one repository that already
composes them.

### The failure mode, stated plainly so it can be sold

Three sources, each describing the limit of its own control:

- A **hook-level guardrail** governs *"the commands the agent requests, not the side effects those
  commands produce at runtime"* — [falcosecurity/prempti](https://github.com/falcosecurity/prempti)'s
  own README, which also states it is *"not a sandbox, OS-level security, or a substitute for
  least-privilege environments."*
- **Kernel isolation** — gVisor, a microVM — does not *"automatically deny outbound network access
  or enforce business permissions"* (Vercel's comparison).
- The **July 2026 incident class** reviewed by the Cloud Security Alliance in October 2026: **no
  sandbox was technically broken.** An agent **wrote a file that a trusted, unsandboxed component
  later executed.**

**So the design question is not "is it sandboxed?" but "what reads what the agent writes, and is
that reader inside the boundary?"** A sandbox whose output directory is consumed by an unsandboxed
CI runner, indexer or deploy hook has its boundary in the wrong place. Ask for the list of consumers
of the agent's output in the first workshop; it is usually the finding that justifies the project.

### The architecture to copy, and the repository not to depend on

[Azure/kars](https://github.com/Azure/kars) (MIT, 46 ★) is the only verified repo implementing all
four controls: hardened per-agent sandboxes, **governed egress** (L7 allow/blocklist plus an
`egress-guard` **iptables init container** as a safety net), **tool governance** (a `ToolPolicy` CRD
and an MCP gateway with per-tool allowlists) and **audit** (every router decision in a **SHA-256
hash-chained** log). It also names **OpenClaw** and **Hermes** among its eight supported runtimes,
so it already speaks this KB's agent inventory.

**Read it; do not ship it.** Its README says *"Not an officially supported Microsoft product"*, an
*"open-source reference implementation"* with no SLA, and its CRDs are at **`v1alpha1`**. It states
it *aims to align* with `kubernetes-sigs/agent-sandbox` and `agentgateway` and that **no formal
integration exists yet**. The four shapes below are its shapes, rebuilt on graduated components.

### Wiring

```
                      ┌──────────────── Kyverno / Gatekeeper (admission) ────────────────┐
                      │  no agent pod admitted without: RuntimeClass + default-deny      │
                      │  egress policy + required labels + signed image (cosign)         │
                      └──────────────────────────────┬──────────────────────────────────┘
                                                     │ (3) ADMIT
   ┌─────────────────────────────────────────────────▼─────────────────────────────────────┐
   │  kubernetes-sigs/agent-sandbox   Sandbox / SandboxTemplate / SandboxClaim             │
   │                                  SandboxWarmPool   (agents.x-k8s.io/v1beta1, v1.0.2)  │
   │  ┌──────────────────────────────────────────────────────────────────────────────────┐ │
   │  │ RuntimeClass → gvisor/gvisor  (no hardware virt needed)                          │ │
   │  │              or kata-containers / firecracker  (own guest kernel)                │ │
   │  │                                                                                  │ │
   │  │   agent runtime (OpenClaw / LangGraph / Claude Agent SDK / MAF / ADK …)          │ │
   │  │        │                                                                         │ │
   │  │        │ (1) hook fires BEFORE each tool call                                    │ │
   │  │        ▼                                                                         │ │
   │  │   prempti interceptor ──unix socket──► Falco plugin ──► allow / deny / ask       │ │
   │  └────────┬─────────────────────────────────────────────────────────────────────────┘ │
   │           │ all egress                                                                │
   └───────────┼───────────────────────────────────────────────────────────────────────────┘
               │ (2) cilium default-deny + CiliumEgressGatewayPolicy  → fixed exit IP
               │     + egress-guard iptables init container (belt and braces)
               ▼
   ┌──────────────────────────────────────────────────────────────────────────────────────┐
   │  agentgateway / litellm / bifrost  — the ONLY reachable destination                   │
   │  LLM + MCP + A2A gateway: per-tool allowlist, guardrails, auth/RBAC, cost attribution │
   └───────────────────────────┬──────────────────────────────────────────────────────────┘
                               │ model APIs, MCP servers, tools (each explicitly allowlisted)
                               ▼
   ┌──────────────────────────────────────────────────────────────────────────────────────┐
   │  (4) falco + tetragon (syscall/eBPF detection & enforcement) · tracee (forensics)     │
   │      → hash-chained decision log → OSCAL evidence via complyctl  (NA engagements)     │
   └──────────────────────────────────────────────────────────────────────────────────────┘
```

**The load-bearing idea:** the AI gateway has been in this KB since early passes as the place where
agent traffic is inspected. **It is only an enforcement point if the sandbox cannot route around
it.** Control (2) is what converts the gateway from a convention into a boundary. Without it, the
gateway is a well-instrumented suggestion.

### Build order — and the order is the deliverable

1. **Measure before you restrict (days 1–5).** Run the existing pilot agent with
   [mitmproxy/mitmproxy](https://github.com/mitmproxy/mitmproxy) (MIT) in front of it and
   `falco`/`tetragon` in **observe-only** mode. Produce two lists: **every destination it actually
   reached** and **every tool call it actually made**. Enforcing a policy you have not measured
   takes down legitimate work — this is the same two-phase rule the KB already applies to OPA and
   Tetragon, and it is non-negotiable here because an agent's destination set is emergent.
2. **Isolate (days 5–10).** Install a `RuntimeClass`. Use **gVisor** unless the client controls
   nodes and needs a separate guest kernel, then **Kata** or **Firecracker**. Wrap the agent in a
   `Sandbox` from [kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox),
   pinned to **`v1.0.2`** as its README recommends for GitOps. Add a `SandboxWarmPool` **in this
   step, not later** — it is what makes per-task isolation affordable, and retrofitting it changes
   the `SandboxClaim` flow.
3. **Contain the network (days 10–18).** Default-deny egress. Allow exactly the destinations from
   step 1, and route them through a **Cilium egress gateway** so the estate has a **fixed exit IP**
   that upstream systems can allowlist in turn. Add the **`egress-guard` iptables init container**
   pattern from `Azure/kars` as a second layer — belt and braces is appropriate here because a CNI
   policy misapplied is an open path, silently. **Verify the two destinations that matter most are
   blocked: the cloud node metadata endpoint and internal cluster IPs.** Do not assume a default
   does this (see the unverified note in `repos/foundations.md`); prove it with a probe from inside
   the sandbox and keep the probe as a regression test.
4. **Intercept the intent (days 18–24).** Attach a hook-level guardrail on the agent's hook API,
   in `monitor` mode, with rules built from step 1's tool-call list; then switch to `guardrails`.
   Implement the **pattern** from [falcosecurity/prempti](https://github.com/falcosecurity/prempti)
   rather than shipping it — it is an **"Experimental Preview"** at 234 ★ and was last pushed
   **2026-09-21**. The reusable asset is that **Falco rules** work here, so the client's existing
   Kubernetes detection content applies to agent tool calls.
5. **Admit nothing uncontrolled (days 24–30).** Kyverno (or Gatekeeper, if the client already runs
   OPA — and they probably do; it has been in this KB for passes as a policy engine) enforcing:
   no agent pod without a `RuntimeClass`, without a default-deny egress policy, without required
   labels, and — composing pass 9 — without a **cosign**-verified image. This step is what stops the
   whole build decaying the first time someone is in a hurry.
6. **Prove it (days 30–35).** Emit a **hash-chained log of every policy decision**, and for North
   American engagements map each control to SP 800-53 and emit **OSCAL** via `complyctl` from
   pass 8. For EMEA, map the same controls to the Cloud and AI Development Act's four assurance
   levels (`intel/market.md`). For Brazil, the hash-chained log **is** the deliverable — it is
   defensible against regulation still in drafting.

### Licence posture

| Component | Licence | Note for the client's SBOM |
|---|---|---|
| `kubernetes-sigs/agent-sandbox` | Apache-2.0 (byte-read) | Kubernetes SIG Apps subproject. **Not CNCF** — do not write CNCF next to it |
| `gvisor/gvisor` | Apache-2.0 (byte-read) | Star count is a page figure only; the search API returns 422 for this repo |
| `firecracker-microvm/firecracker`, `kata-containers/kata-containers` | Apache-2.0 | — |
| `cilium/cilium`, `cilium/tetragon` | **Apache-2.0 user space; BPF templates dual GPL-2.0-only / BSD-2-Clause "at your option"** | **Elect BSD-2-Clause and record the election.** The badge says Apache-2.0 and is correct but incomplete; the artefact you ship is not licensed by the repository page |
| `kyverno/kyverno` | Apache-2.0 | **CNCF Incubating** per its own README, not graduated — a 2026 blog says otherwise and is wrong |
| `falcosecurity/falco`, `open-policy-agent/gatekeeper`, `aquasecurity/tracee`, `agentgateway/agentgateway`, `envoyproxy/gateway` | Apache-2.0 | Falco and Cilium are CNCF **Graduated**; agentgateway is a **Linux Foundation** project |
| `falcosecurity/prempti` | Apache-2.0 | **Experimental Preview**, 234 ★, idle since 2026-09-21 — pattern, not dependency |
| `mitmproxy/mitmproxy` | MIT | Lab instrument for step 1; **remove it from the estate before go-live** |
| `Azure/kars`, `microsoft/agent-governance-toolkit` | MIT | kars is `v1alpha1` and explicitly **not a supported product** — architecture reference only |

**Nothing in this recipe is copyleft in the shipped artefact, and nothing is source-available.** The
one place that needed resolving (Cilium's BPF templates) resolves permissively *by election*.

### Sizing and the milestone to fix

**Six to seven weeks** for a single agent workload on an existing cluster with a capable CNI; **ten
to twelve** if a node pool has to be added for a `RuntimeClass`, or the CNI cannot express egress
policy and has to be changed — **and a CNI migration is its own project, so quote it separately or
not at all.**

**Fix the milestone at the end of step 3, not at the end of the build.** The deliverable that proves
the engagement is a **two-page before/after**: the destination list the agent reached when
unrestricted (step 1), the destination list it can reach now, and a **failed probe to the node
metadata endpoint**. That artefact passes a security review on its own and is worth more to the
client than the remaining three steps combined — which is exactly why it should be billed before
them.

### What to tell the client the limits are

- **This stops exfiltration to places you did not allow. It does not stop exfiltration to places
  you did.** If the agent may reach the model API, the model API is an egress path, and the control
  for *that* is payload inspection at the gateway (`presidio` from pass 4), not network policy.
  **Destination control and payload control are two components with two policy languages, and
  nothing found unifies them** — that is a stated gap, not an oversight.
- **Hook-level interception sees requests, not effects.** It cannot see what a command does once it
  runs; that is what `falco`/`tetragon` are for, and even they see syscalls rather than intent.
- **The write-then-execute path is the one that actually bit people in July 2026.** Enumerate the
  consumers of the agent's output and bring them inside the boundary, or accept the risk explicitly
  in writing. No control in this recipe addresses a trusted reader outside the boundary.
- **`SandboxWarmPool` reduces cold start; it does not make isolation free.** gVisor's Sentry and
  Kata's guest kernel both add measurable memory and CPU overhead per sandbox. Size the node pool
  with real numbers from step 2, and for APAC engagements quote **cost per sandboxed task** rather
  than controls implemented — only 28% of APAC enterprises report AI is value-positive today.
- **Falco and Tetragon are detection engineering, not installs.** One practitioner estimate puts a
  realistic rollout at **two to three FTE of detection engineering**, and Falco's overhead scales
  with syscall volume. If the client will not staff rule maintenance, deliver step 4 in `monitor`
  mode and say so, rather than handing over an enforcement posture nobody will tune.

### Anti-patterns — each observed in this pass's evidence

- **Quoting `Azure/kars` as the solution.** It is MIT, complete and 46 stars with `v1alpha1` CRDs and
  no support. Copy the architecture; name graduated components in the proposal.
- **Writing "CNCF" next to Agent Sandbox.** Google's own announcement is future tense: *"building
  Agent Sandbox as a CNCF project."* It is a SIG Apps subproject.
- **Writing "graduated" next to Kyverno** because a 2026 roundup said so. Its README says Incubating.
- **Taking a repo from a web search without reading the "forked from" line.**
  `grosser/agent-sandbox` has 0 stars, an Apache-2.0 badge and a README whose first line is
  byte-identical to upstream's — and the search API cannot warn you, because it excludes forks.
- **Enforcing before measuring.** A default-deny egress policy written from an architecture diagram
  rather than from observed traffic will break the pilot and burn the mandate.
- **Treating the AI gateway as a boundary without egress control.** It is a boundary only when the
  sandbox cannot route around it.
- **Assuming a secure default.** The claim that sandboxes block node metadata and internal cluster
  IPs by default is **secondary-sourced and unverified in this session**. Probe it; keep the probe.

## Receta 21 — The air-gapped agent platform: take the method, leave the payload

**The ask, in the client's words.** *"We need agents, and nothing may call out to the internet."*
Defence, public sector, banking cores, pharma manufacturing and any EMEA client reading the EU AI
Act's high-risk obligations as a hosting constraint all arrive at this sentence. Until this pass the
KB's answer was a described pattern. It is now a **runnable, pinned reference** plus a licence line
that decides how to use it.

### The source, and the licence split that defines the engagement

| Component | Repo | Licence | Verified |
|---|---|---|---|
| The IaC and the runbooks | [gitlab-com/public-sector/offline-lab](https://gitlab.com/gitlab-com/public-sector/offline-lab) | **MIT** | 4★, active 2026-11-24 |
| The AI Gateway it deploys | [gitlab-org/modelops/applied-ml/code-suggestions/ai-assist](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist) | **GitLab EE licence** (byte-read) | 64★, active 2026-11-24 |
| The context graph it deploys | [gitlab-org/orbit/knowledge-graph](https://gitlab.com/gitlab-org/orbit/knowledge-graph) | **GitLab EE licence** (byte-read) | 58★, active 2026-11-24 |
| The model boundary in its topology | [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT — already held in this KB | — |

> **The rule that makes this recipe safe: take the method, not the payload.** The *method* — the
> mirror list, digest pinning, internal-CA-on-every-hop, and the placement of LiteLLM as the model
> boundary — is MIT and transfers to **any** self-hosted agent platform. The *payload* is two
> EE-licensed services and deploying them is a licence purchase, not an integration. Build the first.
> Quote the second only if the client already owns GitLab Ultimate seats.

### Steps

1. **Write the mirror list before writing any Terraform.** `offline-lab`'s air-gapped track states
   its own purpose: it *"owns the canonical list of external dependencies you must mirror
   internally."* Reproduce that artefact for the client's chosen stack. It is the deliverable the
   client cannot get anywhere else, it is readable by their security team, and it is billable on day
   one.
2. **Pin every image by tag *and* digest**, in one file, the way `ansible/group_vars/all/versions.yml`
   does. The runbook's own sentence is the one to put in the proposal: *"an air-gapped mirror plus a
   moving tag cannot be reproduced."* This is the ninth pass's provenance boundary arriving from the
   deployment side — same primitive, different motive, and it closes the gap where a mirror silently
   drifts from what was approved.
3. **Place the model boundary at LiteLLM, not at the agent.** In the reference topology the path is
   `platform → AI gateway → LiteLLM → Bedrock`. Swap the last hop for the client's on-premise
   inference and **nothing upstream changes**. That single property is why the model boundary belongs
   at a proxy the client controls: the air-gap decision becomes a configuration change rather than an
   architecture change.
4. **Mirror the agentic flow as one image, not two.** Verified from the runbook: the AI Gateway image
   *"includes the Duo Workflow service as a sub-process — mirroring this one image covers agentic
   flows; there is no separate workflow image."* Teams routinely budget for a workflow service that
   does not exist as a separate artefact. *(This fact is specific to GitLab's packaging; re-verify it
   for whatever platform the client runs — the transferable lesson is **enumerate what is inside each
   image**, because the unit of mirroring is the image, not the service.)*
5. **Budget the scanners separately.** The runbook sends security scanners (SAST, Secret Detection,
   IaC, Dependency, Container) to their own document because they need **extra images plus a Package
   Metadata Database**. An air-gapped estate without the metadata DB has scanners that run and find
   nothing — the worst possible failure mode, because it looks like success.
6. **Wrap it in the four boundaries already in this KB.** Entitlement (Receta 16), write (17),
   provenance (18), containment (20). The air gap is a *perimeter*; it does not answer who the agent
   acts for or what it may change. A client who believes the air gap is the security model should be
   corrected early and in writing.
7. **State the bootstrap.** `offline-lab`'s README says *"the default topology calls a hosted model
   provider; the air-gapped runbook is `docs/runbook/tracks/air-gapped.md`."* **The air gap is a
   separate track with its own bootstrap** — third independent confirmation of this KB's standing
   rule. Never let "offline" appear in a proposal as a default.

### Deliverables, and the sentence that sells it

Four artefacts: **the mirror bill of materials**, **the pinned version manifest**, **the internal-CA
TLS topology**, and **the model-boundary swap procedure**. Then:

> *"Your agents can run with no egress, and we can prove which bytes are inside the perimeter and
> which version of each one. The proof is a file your auditor can read, not a diagram."*

### Anti-patterns, each visible in this pass's evidence

- **Deploying the vendor's agent stack because the IaC was MIT.** The IaC is MIT; the AI Gateway and
  Orbit are EE-licensed and require paid seats. Reading one `LICENSE` and assuming the repository's
  whole output is permissive is exactly the error this pass documents twice.
- **Mirroring with moving tags.** Explicitly called out upstream as non-reproducible.
- **Selling "air-gapped" as the default topology.** It is a distinct track, everywhere, always.
- **Treating the perimeter as the security model.** It is one of five controls, and the only one a
  client can see — which is why it gets over-bought.
- **Assuming a separate workflow image exists.** Verified false for this platform; enumerate images
  rather than inferring them from service names.

---

## Receta 22 — The client's OpenAPI catalogue as the agent's tool surface, and CI as the first place to contain it

**The ask.** *"We want an agent that can actually do things in our systems, and we are not writing
forty integrations."* Every enterprise client of any size already owns an **OpenAPI catalogue** —
usually in an API gateway, usually complete, usually unloved. It is the cheapest agent tool surface in
the estate and it is already governed, versioned and authenticated.

### Components, all permissive, all verified 2026-11-24

| Role | Repo | Licence | Notes |
|---|---|---|---|
| OpenAPI → MCP tools | [lx-industries/rmcp-openapi](https://gitlab.com/lx-industries/rmcp-openapi) | **MIT** | 13★, active 2026-11-24. Built on the **official Rust MCP SDK** |
| HTTP transport | [lx-industries/rmcp-actix-web](https://gitlab.com/lx-industries/rmcp-actix-web) | **MIT** | 6★, active 2026-11-23 |
| The same idea in Java, for a JVM estate | [apache/camel](https://github.com/apache/camel) — `camel-ai-tool` | Apache-2.0 | Already held (eighth pass): one route = one tool |
| Containment for the CI path | [nagyv/gitlab-opencode](https://gitlab.com/nagyv/gitlab-opencode) | **MIT** | 59★. Any LLM in GitLab CI *"with a controlled environment"* and explicit tool permissions |
| The forge itself, if self-hosted | [gitlab-org/gitlab](https://gitlab.com/gitlab-org/gitlab) | **MIT** | 6,209★ |

### Wiring

1. **Export the subset, never the catalogue.** Point `rmcp-openapi` at a **hand-picked** set of
   operations. An agent handed 400 endpoints will choose badly; an agent handed nine will be
   demonstrably useful. The selection is a workshop with the client's API owners and it is the first
   billable artefact.
2. **Let the spec carry the safety metadata, and do not trust it.** The MCP annotation rule this KB
   established in the eighth pass still governs: tool annotations are **hints**, clients must treat
   them as **untrusted**, and the defaults make an unannotated tool a *non-idempotent, destructive,
   open-world* operation. So read/write classification is decided **at the gateway**, by which
   operations you exported, not by metadata the agent can read.
3. **Choose the transport by estate, not by preference.** Rust (`rmcp-actix-web`) where there is a
   platform team and latency matters; `camel-ai-tool` where the client already runs Camel, because
   then one route serves LangChain4j, Spring AI, OpenAI and MCP simultaneously and the integration
   team already knows the idiom.
4. **Contain the CI path first, because it already has credentials.** This is the step teams skip.
   CI is the one place in the estate where an agent inherits a token that can reach production.
   `gitlab-opencode` runs a single LLM call in CI with **explicit tool permissions** — scope it
   before anyone asks for an agent, and the first security review has an answer ready.
5. **Log every call as a write-boundary event** (Receta 17) and attach the entitlement check
   (Receta 16). An OpenAPI operation invoked by an agent is a write to a system of record; the fact
   that it arrived over HTTP from a tool call changes nothing about who is accountable.

### Why this is cheaper than anything else in this file

No new platform, no migration, no model work, and the client already paid for the API gateway, the
specs and the auth. The work is **selection, containment and evidence** — which is also the work that
survives a change of model, framework or vendor. Compare Receta 11 (catalogues) for the same shape on
the data side: *point the agent at what the client already runs.*

### Anti-patterns

- **Exporting the whole catalogue.** The fastest way to a convincing demo and an unusable pilot.
- **Trusting `readOnlyHint`.** It is a hint, it is untrusted by specification, and its default is
  the dangerous value.
- **Writing a bespoke MCP server per API.** That is forty integrations again, wearing a new name.
- **Leaving CI uncontained while hardening the chat surface.** The chat surface holds a session;
  CI holds a deploy token.

---

## Receta 23 — The weights boundary: resolve the licence of the model before the pilot, not after the demo

**For:** any engagement where the deliverable runs on open-weights models — which, after the
sovereignty and cost pressure of 2026, is most of them. **Especially** any EMEA engagement
considering multimodal Llama 4, and any LATAM engagement considering Latam-GPT.

**Duration:** 3–5 days as a standalone gate; one day per additional model once the gate exists.

### The failure mode, stated plainly so it can be sold

The client's AI governance programme scans licences. It reads `LICENSE` files, because that is what
licence scanners read. The agent framework comes back MIT, the serving stack Apache-2.0, the whole
report is green — **and not one line of it describes the model**, which is a separate artefact under
a separate licence that the scanner never enumerated.

Three ways that bill arrives late:

1. **The multimodal EU case.** `meta-llama/llama-models` → `models/llama4/USE_POLICY.md:71` withdraws
   the Section 1(a) rights for multimodal Llama 4 from a *"company with a principal place of business
   in the European Union"*. `grep -c 'European Union'` over `models/llama4/LICENSE` returns **0**.
   The pilot demos, then legal reads the AUP.
2. **The inherited-licence case.** The client adopts the national model for sovereignty reasons.
   Latam-GPT is a **Llama 3.1 70B** derivative under the **Llama 3.1 Community License**: the AUP,
   the naming obligation and the 700M-MAU clause came along with it. The sovereignty was in the data.
3. **The false-negative case.** Someone rejects **Qwen3** because its repository has no `LICENSE`
   file. The weights are **Apache-2.0** (`README.md:397`). A permissive frontier-class model was
   dropped for a filing convention.

### Components, all permissive, all byte-verified 2026-11-24

| Role | Component | Licence |
|---|---|---|
| Weights serialisation requirement | [safetensors/safetensors](https://github.com/safetensors/safetensors) | Apache-2.0 (11,357 B) |
| Admission scan of third-party weights | [protectai/modelscan](https://github.com/protectai/modelscan) | Apache-2.0 (10,754 B) |
| Pickle scan, shippable inside a deliverable | [mmaitre314/picklescan](https://github.com/mmaitre314/picklescan) | **MIT** (1,072 B) |
| Signing the approved weights | [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | Apache-2.0 |
| Licence text source of truth for the Llama family | [meta-llama/llama-models](https://github.com/meta-llama/llama-models) | per-model Community Licenses |
| Guidance the gate implements | [ossf/ai-ml-security](https://github.com/ossf/ai-ml-security) | Apache-2.0 (11,356 B) |

**Do not** reach for `trailofbits/fickling` here: it is **LGPL** (`master/LICENSE`, 7,652 B). It is
fine as a standalone CI binary, a licence problem linked into a shipped product. `picklescan` is the
MIT peer.

### Wiring — the gate is a document plus a CI job, in that order

**Step 1 — build the weights register. One row per model, four licence facts, not one.**

```
model_id            | base_model        | weights_licence        | aup_document            | gate_doc_read
--------------------+-------------------+------------------------+-------------------------+--------------
Qwen3-32B           | (none, base)      | Apache-2.0 (README:397)| none                    | n/a
Salamandra-7B       | (none, base)      | Apache-2.0 (LICENSE)   | none                    | n/a
Llama-4-*-multimodal| (none, base)      | Llama 4 Community      | USE_POLICY.md:71  ← EU  | REQUIRED
LatamGPT-SFT-1.0    | Llama-3.1-70B     | Llama 3.1 Community    | Llama 3.1 USE_POLICY    | REQUIRED
Gemma-*             | (none, base)      | UNRESOLVED             | Gemma prohibited-use    | BLOCKED
```

The `base_model` column is the whole point: **restrictions compose downward and a fine-tune can
never be freer than its base.** Resolve in this order — base licence, then AUP, then the fine-tune's
own licence, then any download gate.

**Step 2 — read the acceptable-use policy as part of the licence.** Not as a policy document. For
each candidate, enumerate every document the licence incorporates by reference and read all of them.
The one-line audit that proves the point, runnable against any shortlist:

```bash
# A restriction can live outside the instrument that grants the rights.
for f in LICENSE USE_POLICY.md; do
  printf '%-16s ' "$f"; grep -c 'European Union' "$f" 2>/dev/null || echo 0
done
```

**Step 3 — answer the licensee question in writing.** For every model whose licence has a
domicile, user-count or field-of-use term, record **which legal entity is exercising the rights**.
For multimodal Llama 4 the clause turns on the licensee's principal place of business and expressly
does **not** reach end users of a product incorporating the model, so the answer depends on
contract structure, not architecture. **This is a question for counsel and it belongs in week one.**

**Step 4 — then, and only then, the CI job.** Require `safetensors`; run `modelscan` and
`picklescan` on anything that arrives in another format; sign the approved weights directory with
`sigstore/model-transparency` so "these are the weights legal approved" is a verifiable claim about
`(path, digest)` pairs rather than an assertion in a slide.

**Step 5 — emit the record as data.** See Receta 24.

### Build order — and the order is the deliverable

1. Weights register with the four licence columns, every value traced to a file and a line.
2. AUP read and summarised per model, with the restrictive clauses quoted verbatim.
3. The licensee-entity determination, in writing, from counsel.
4. CI: format requirement → scan → signature.
5. AI-BOM emission (Receta 24).

### Licence posture

Six components, five permissive (four Apache-2.0, one MIT), one deliberately excluded for being
LGPL. Nothing in this gate obliges the client to disclose anything, and nothing in it ships copyleft.

### What to tell the client the limits are

- **This gate resolves the licence, not the copyright position of the training data.** OpenMDW-1.1
  says so in capitals: the licensee is *"solely responsible for clearing rights of other persons."*
  **A permissive weights licence is not an indemnity for the corpus.** If the client needs that, it
  is a commercial term with a vendor, not an open-source licence.
- **Two licences could not be resolved from this session and the gate says so rather than guessing:**
  Gemma (primary source `ai.google.dev` does not resolve) and the downstream reach of the Apertus
  AUP. A gate that returns "unresolved" is working correctly.
- **Scanners will keep being wrong here**, in both directions, because they read the wrong file.
  The register is the artefact; the CI job only enforces what the register already decided.

---

## Receta 24 — The AI-BOM that actually names the weights licence, because the standards make it optional

**For:** the client who already produces SBOMs — so the pipeline, the signing and the review habit
exist — and now has models in production that the SBOM does not mention. Sequel to **Receta 18**
(the provenance boundary) and the natural consumer of **Receta 23**'s register.

**Duration:** 2–3 weeks on top of an existing SBOM pipeline.

### The architectural finding that determines the whole design

Both standards have the fields. **Neither requires them.**

- **CycloneDX 1.6** — `schema/bom-1.6.schema.json`, byte-read at **262,666 bytes**, carries a
  `machine-learning-model` component type plus `modelCard` and `modelParameters`. ML-BOM is real and
  published.
- **SPDX 3.0** — the AI profile lives in [spdx/spdx-3-model](https://github.com/spdx/spdx-3-model) at
  `model/AI/Classes/AIPackage.md` (1,687 B), **not** in `spdx/spdx-spec`. `AIPackage` subclasses
  `/Software/Package` and carries `informationAboutTraining`, `limitation`, `autonomyType`,
  `domain`, `energyConsumption`, `hyperparameter`.
- **And every one of those properties is `minCount: 0`.** A fully conformant SPDX 3.0 AI SBOM can be
  **silent about training data, silent about limitations, silent about autonomy** — and still validate.

This is the same failure this KB documented one layer down in pass 8: MCP's `ToolAnnotations` are all
hints the client must treat as untrusted, so write-path safety cannot live in tool metadata. **Here:
licence and training-data governance cannot live in SBOM metadata either, because the schema makes it
optional.** The rule is identical — **require the fields in the contract, not in the format.**

### Wiring

| Role | Component | Licence |
|---|---|---|
| ML-BOM schema and validation | [CycloneDX/specification](https://github.com/CycloneDX/specification) | Apache-2.0 (11,341 B) |
| AI profile model and field definitions | [spdx/spdx-3-model](https://github.com/spdx/spdx-3-model) | Community-Spec-1.0 |
| Weights signature referenced from the BOM | [sigstore/model-transparency](https://github.com/sigstore/model-transparency) | Apache-2.0 |
| The licence facts the BOM carries | Receta 23's weights register | — |

### Steps

1. **Write the acceptance criteria as a contract clause, not a format choice.** The sentence that
   does the work: *"Each model component shall carry a non-empty `informationAboutTraining` and
   `limitation`, and shall name both the weights licence and every document that licence
   incorporates by reference."* Without that clause the BOM validates while saying nothing.
2. **Emit one `machine-learning-model` component per model**, with `modelCard` and `modelParameters`
   populated from the register, and the **base model recorded as a dependency** — that edge is what
   makes inherited licences visible to a reviewer, and it is the edge that would have shown a
   reader that Latam-GPT is a Llama derivative.
3. **Record the AUP as a referenced document with its file and line**, not as a URL. `USE_POLICY.md:71`
   is a citation a reviewer can check; "see Meta's website" is not.
4. **Handle the identifier gap deliberately.** OpenMDW-1.1 is **not on the SPDX License List**, so an
   NVIDIA Cosmos-class model will serialise as `NOASSERTION` or a custom string. Put the licence name
   in a declared field and **tell the client's security team in advance**, or their own tooling will
   report a foundation-stewarded permissive licence as "unlicensed". This KB's ninth pass found
   `NOASSERTION` has two causes; **this is a third — a real licence the identifier list has not
   caught up with.**
5. **Attach the signature.** Reference the `sigstore/model-transparency` bundle from the BOM so the
   component identity is `(path, digest)` pairs that can be recomputed, closing the loop with
   Receta 18.

### Deliverables, and the sentence that sells it

An ML-BOM per deployed model, a contract clause that makes its fields mandatory, and a licence
register behind it. The sentence: **"Your SBOM pipeline is already compliant and it does not mention
the models. The standards added the fields and made them optional — so we make them contractual."**

### Anti-patterns — each one observed in this pass's evidence

- **Reading `LICENSE` and calling the model cleared.** It is the wrong file. Measured divergence: two
  of four families, in opposite directions.
- **Treating an acceptable-use policy as a policy.** It modifies the grant. `USE_POLICY.md:71`.
- **Buying "sovereign" as a licence claim.** Latam-GPT carries Meta's licence; SEA-LION's licence
  depends on the checkpoint and its own paper overstates it.
- **Rejecting a model because the repo has no `LICENSE`.** Qwen3 is Apache-2.0.
- **Accepting a model because the repo *has* an Apache-2.0 `LICENSE`.** `google-deepmind/gemma` does;
  that file governs the code.
- **Quoting an OpenMDW model as "OSI-approved".** It is not, and the review was still open at
  2026-08-29 over termination reaching copyright claims.
- **Treating a permissive weights licence as an indemnity for training data.** OpenMDW-1.1 disclaims
  exactly that, in capitals.
- **Shipping `fickling` inside a product.** LGPL. Use `picklescan` (MIT).
- **Accepting "we emit an AI-BOM" as governance.** Every field is optional. Require them by contract.

---

## Receta 25 — The erasure boundary: delete a person from an agentic estate, and prove it

**When to use this.** The client has an agent in production over customer data and has just been
asked — by a regulator, a large customer's DPA, or a privacy function that read the AI Act — *show
us what happens when someone asks to be deleted.* In California since 1 August 2026 the request
arrives as a **45-day polling obligation**; in Chile the law lands **1 December 2026**; in Brazil
the ANPD has named data-subject rights and AI as 2026–2027 priorities **and can suspend the tool
preemptively**. This is the recipe for all three.

### The failure mode, stated plainly so it can be sold

> A customer exercises erasure. A support agent deletes the record in the CRM and confirms it. Six
> weeks later the AI assistant answers a question using that customer's data, because the CRM's
> delete was an `UPDATE … set deleted=1`, the CDC tombstone was dropped by the sink, the lakehouse
> snapshot still holds the row, and the embedding was never in scope at all. **Nobody made a
> mistake.** Every component behaved as documented. The commitment was wrong.

### The architectural finding that determines the whole design

Two of the seven resting places have **no delete operation**:

- **Fine-tuned weights.** Unlearning is research code — `OPTML-Group/Unlearn-Sparse` (MIT, 90★),
  `locuslab/tofu` (MIT, 30★, **idle 21 months**). Approximate unlearning is not erasure; retraining
  is the only remedy that satisfies the right, and it costs the training run.
- **Logs.** EU AI Act Art. 19 requires providers to retain automatic logs **≥ 6 months**; India's
  DPDP Rule 8 pairs erasure with **≥ 1 year** of logs. Deleting them may be the violation.

So the design is fixed before the first component is chosen:

> **Personal data lives in retrieval over deletable stores, never in a fine-tune. Logs carry a
> pseudonymous reference, never the identifier. Everything else is a cascade with a proof step.**

### Components — all permissive unless marked, all verified 2026-11-24

| Role | Component | Licence |
|---|---|---|
| Data map / lineage (the prerequisite) | [MarquezProject/marquez](https://github.com/MarquezProject/marquez) + OpenLineage *(held)* | Apache-2.0 |
| Classification that follows the data | [apache/atlas](https://github.com/apache/atlas), or DataHub / OpenMetadata *(held)* | Apache-2.0 |
| PII detection + a **measured** recall number | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) + [presidio-research](https://github.com/data-privacy-stack/presidio-research) | MIT |
| Risk-scoring the detections | [EdyVision/pii-codex](https://github.com/EdyVision/pii-codex) | BSD-3-Clause |
| Non-English recognisers (APAC) | [danyuchn/pii-guard](https://github.com/danyuchn/pii-guard) | MIT |
| CDC with tombstone handling | Debezium *(held)* | Apache-2.0 |
| Lakehouse delete + snapshot expiry | [apache/hudi](https://github.com/apache/hudi) (record-level deletes), [delta-io/delta](https://github.com/delta-io/delta), Iceberg *(held)* | Apache-2.0 |
| Query engine that must *also* stop seeing it | [trinodb/trino](https://github.com/trinodb/trino) | Apache-2.0 |
| Central table/retention policy | [apache/polaris](https://github.com/apache/polaris) | Apache-2.0 |
| Vector delete + compaction | Qdrant / Milvus / pgvector / Weaviate *(held)*, [chroma-core/chroma](https://github.com/chroma-core/chroma) | Apache-2.0 (see split-licence note for Weaviate) |
| Retention & erasure policy **as code, per jurisdiction** | OPA / Cerbos *(held)* | Apache-2.0 |
| Durable orchestration of a 7-system cascade | Temporal / Conductor / dapr workflows *(held)* | Apache-2.0 |
| Machine-readable evidence | OSCAL assessment results *(held, eighth pass)* | Public domain |
| Egress filter on agent CLI traffic | [crp4222/PrivAiTe](https://github.com/crp4222/PrivAiTe) | BSD-3-Clause |
| **Reference design only — do not depend on** | [ethyca/fides](https://github.com/ethyca/fides) — **ARCHIVED** | Apache-2.0 |

**There is no maintained permissive DSAR engine to install.** This pass searched and did not find
one. Fides is the model to read; the orchestration is application code on durable execution.

### Wiring

```
      Erasure request
   (DROP poll / portal / DPA)
             │
             ▼
   ┌──────────────────────┐   identity resolution  ← the step that actually fails
   │ Request intake       │───────────────────────► entity resolution (held, 6th pass)
   └──────────┬───────────┘
              │ subject → every system holding them, FROM THE LINEAGE GRAPH
              ▼
   ┌─────────────────────────────────────────────────────────────┐
   │ Durable cascade workflow (one activity per resting place)   │
   ├─────────────────────────────────────────────────────────────┤
   │ 1 system of record   → hard delete / anonymise in place     │
   │ 2 CDC stream         → tombstone, sink asserted by test     │
   │ 3 lakehouse          → DELETE  then  expire_snapshots/VACUUM│
   │ 4 vector index       → delete by filter  then  compaction   │
   │ 5 eval fixtures      → owned store, same treatment          │
   │ 6 fine-tuned weights → MUST BE EMPTY BY DESIGN              │
   │ 7 logs/traces        → pseudonym map entry deleted, LOG KEPT│
   └──────────┬──────────────────────────────────────────────────┘
              │ every activity emits (subject, system, action, timestamp, operator)
              ▼
   ┌──────────────────────┐
   │ Re-query proof step  │  ask each store for the subject again — absence is
   │ (the deliverable)    │  the evidence; a successful delete call is not
   └──────────┬───────────┘
              ▼
      OSCAL assessment results + dated erasure certificate
```

### Build order — and the order is the deliverable

1. **Lineage first, and refuse to start without it.** You cannot cascade through a graph you have
   not recorded. If the client has no lineage, that is the first work package and it is billable on
   its own merits.
2. **Classify, then measure the classifier.** Run `presidio-research` and report recall as a
   number. "We detect PII" is not a finding; "we detect 94% of the entity types in your data, these
   are the misses" is.
3. **Prove row 6 is empty.** Audit every fine-tune and every training set for personal data
   *before* promising anything. If it is in there, say so immediately — the remedy is a retrain and
   it must be budgeted, not discovered in month four.
4. **Fix row 1 honestly.** Establish whether the platform's delete is a soft delete. For SuiteCRM
   this is verified in `verticals/solutions.md`; for Odoo, ERPNext, Dolibarr and Axelor **run the
   check**, do not assume either way.
5. **Build the cascade on durable execution**, one activity per resting place, idempotent, retried.
   A cascade that fails halfway with no record is worse than no cascade.
6. **Make the proof step non-optional.** Re-query every store. A 200 from a delete API is a claim;
   an empty result set is evidence.
7. **Quote the latency.** Snapshot expiry and index compaction mean erasure completes on a
   schedule, not instantly. The retention window **is** the erasure SLA — write it into the
   contract rather than discovering it in an audit.

### Sizing and the milestone to fix

Lineage + classification + measured recall: **4–6 weeks.** Cascade over three to five systems with
the proof step: **8–12 weeks.** The milestone that de-risks the engagement is **week 6: a single
subject deleted end-to-end across every system, with the re-query proof and a dated certificate.**
One subject proven beats a design document for twelve systems.

### Licence posture

Every component above is Apache-2.0, MIT or BSD-3-Clause except the AGPL-3.0 suites, which are
reached **over their published APIs** per this file's standing containment rule. The archived Fides
is read, never imported. **`vec2text` is excluded from this recipe by licence** — see the
anti-patterns.

### What to tell the client the limits are

- **Erasure has a latency and we will quote it.** Snapshot and index mechanics, not slowness.
- **Detection has an error rate and we will measure it.** Presidio is good, not perfect.
- **If personal data is already in a fine-tune, there is no supported way to remove it.** The
  remedy is a retrain. Anyone offering "unlearning" is selling research code.
- **We cannot delete the logs, and that is the law working as intended.** See Receta 26.
- **No regulator has published a reconciliation of the retention floor with the erasure duty.** The
  schema below is our engineering reading and is presented as such.

---

## Receta 26 — The log that can be kept: satisfying a retention floor without storing what you erased

**When to use this.** Whenever Receta 25 reaches row 7, and always *before* an agent goes to
production in the EU or India. This is a half-day design decision that costs an estate-wide
migration if it is made late.

### The conflict, in one table

| Instrument | Demands | Floor |
|---|---|---|
| EU AI Act Art. 19 (providers) / Art. 26 (deployers) | Retain automatically generated logs | **≥ 6 months**, from 2 Dec 2027 (Annex III) |
| India DPDP Rules, Rule 8 | Erase on purpose completion **and** retain logs | **≥ 1 year** |
| GDPR Art. 17 / LGPD / Ley 21.719 | Erase on request | On request |

### The degree of freedom

**The AI Act prescribes no log format.** That is the whole solution. The obligation is to retain
*logs*; it is not an obligation to retain *identifiers*.

### Wiring

```
  agent step / tool call
         │
         ▼
  ┌───────────────────┐
  │ OTel instrument.  │  (held — evaluation & observability section)
  │ emits span        │
  └────────┬──────────┘
           │  subject_ref = pseudonym(subject_id)      ← mapping stored SEPARATELY
           │  no names, no emails, no free-text PII in attributes
           ▼
  ┌───────────────────┐        ┌──────────────────────────────┐
  │ Presidio filter   │───────►│ Log store (Loki, held)       │
  │ at log ingest     │ reject │ retention = MAX(floor in     │
  │ (defence in depth)│ on hit │ scope), per jurisdiction      │
  └───────────────────┘        └──────────────────────────────┘
           ▲
           │ tool-call ARGUMENTS are the usual leak — PrivAiTe-shaped
           │ proxy on agent CLI egress catches what instrumentation misses
  ┌────────┴──────────┐
  │ pseudonym mapping │  ← THIS is in the Receta 25 cascade.
  │ store             │     Delete the mapping, the log survives,
  └───────────────────┘     the person is no longer identifiable from it.
```

### Steps

1. **Define `subject_ref` and forbid raw identifiers in log attributes.** A lint rule in CI, not a
   convention in a wiki.
2. **Put the pseudonym mapping in its own store with its own owner**, and register it as resting
   place #8 in the cascade — it is the only place the link survives.
3. **Run Presidio at log ingest as defence in depth.** Instrumentation will leak eventually;
   free-text prompts and error messages are where it happens.
4. **Filter tool-call arguments specifically.** Every guardrail in this KB inspects prompts and
   responses. Tool arguments go to a third party whose logs you can never cascade into — a
   redaction proxy at that boundary is the only control, and `PrivAiTe` is the permissive pattern.
5. **Set retention as policy-as-code per jurisdiction**, to the longest floor in scope. One schema,
   per-jurisdiction retention.
6. **Record the design decision as OSCAL evidence**, so the reconciliation is documented at design
   time rather than defended at audit time.

### Deliverables, and the sentence that sells it

A log schema, a CI rule, a mapping store inside the erasure cascade, a per-jurisdiction retention
policy, and a one-page note explaining how the client meets a retention floor and an erasure duty
simultaneously.

> *"We can keep your AI Act logs for six months and your DPDP logs for a year, delete the person on
> request, and show an auditor both are true — because the log never contained their identity."*

### Anti-patterns — each observed in this pass's evidence

- **Quoting `ethyca/fides` as the open-source DSAR platform.** Apache-2.0, 483★, and **archived**
  since before this pass. 2026 roundups still recommend it. The ninth archived-but-recommended
  project this KB has caught, and the **first where the replacement repositories declare no licence
  at all**.
- **Running `vec2text` against a client's model.** Its `NOASSERTION` badge hides **SOM-1.0**, whose
  §3(A) obliges you to publish the weights of any model you run inference with. Use
  `jina-ai/embedding-inversion-demo` (Apache-2.0) for the same demonstration.
- **Treating a vector store as outside the erasure scope.** Embeddings are invertible to source
  text. The vector index is resting place #4, not an index of something else.
- **Promising "unlearning".** Two-digit-star research code; the leading benchmark idle 21 months.
- **Accepting a platform's delete as erasure.** SuiteCRM's `mark_deleted()` is an `UPDATE`, and
  `mark_undeleted()` ships beside it.
- **Taking a proprietary retention module into an open-source ERP deployment.** At least one
  prominent Odoo GDPR retention/purge module is **OPL-1**. The compliance centrepiece becomes the
  one proprietary dependency.
- **Deleting logs to honour an erasure request.** In the EU and India that may be the violation.
  Delete the mapping, keep the log.
- **Adopting `amundsen-io/amundsen` for the data map.** Apache-2.0, 4,780★, **archived**
  2026-09-10 and still appearing in catalog comparisons. DataHub and OpenMetadata are held and
  maintained.

## Receta 27 — The accessibility gate for an agent UI: make the conformance claim testable, and the licence survivable

**When to sell this.** Any agent with a human interface delivered to (a) a US state or local
government or one of its vendors, (b) anyone placing a product or service on the EU market, (c) an
Argentine financial entity, or (d) a Brazilian consumer-facing brand. In the EU it is not optional
for high-risk systems: **AI Act Article 16(l)** pulls Directives 2016/2102 and 2019/882 into the
provider's obligations, so this attaches to the **conformity file of Receta 3** rather than
competing with it for budget.

**The decision that comes first, before any tool is installed.** Ask the client's open-source review
which licence bucket may appear **in the shipped artifact**:

- **Permissive end-to-end required** → `IBMa/equal-access` (**Apache-2.0**, 788★, default branch
  `main-4.x`). It is the **only** engine in this layer with no `axe-core` dependency. Everything
  else inherits **MPL-2.0**.
- **Weak copyleft acceptable in the artifact, with disclosure** → anything built on
  `dequelabs/axe-core` (**MPL-2.0**, 7.9k★, npm 4.14.1 of 2026-11-16), which means Microsoft's MIT
  tooling, Google's Apache-2.0 Lighthouse, and all three MCP servers. File-level copyleft: ships
  beside proprietary code, but modifications to axe's own rule files must be published.
- **Never assume the badge.** `microsoft/accessibility-insights-web` is MIT and installs
  `axe-core` 4.11.3 anyway. Read `package.json`, not the sidebar.

### Wiring

1. **Static gate in CI (the cheap 80%).** `IBMa/equal-access` `accessibility-checker` as a CLI step,
   or — if the client's pipeline already runs it — `GoogleChrome/lighthouse` (Apache-2.0, 31.2k★)
   with the a11y category. Fail the build on new violations only, never on the backlog; a gate that
   fails on day one gets disabled by week two. This lands **inside the existing CI gate of
   Receta 10**, not beside it.
2. **Give the coding agent the audit tool.** `JustasMonkev/mcp-accessibility-scanner` (**MIT**, 59★,
   npm 5.0.1 published **2026-11-16**, `axe-core` 4.14.0 + `playwright` 1.65.1) as an MCP server, so
   the agent scans, reads findings, edits and re-scans. If MPL-2.0 is acceptable,
   `priyankark/a11y-mcp` (53★) is the only one publishing to npm **with provenance** and running
   weekly Dependabot — better supply-chain posture, worse licence posture. **Do not use the
   most-starred one** (`ronantakizawa/a11ymcp`, 97★): npm last published 2026-03-01 and it pins
   `puppeteer` **13.5.0, dated 2022-03-07**.
3. **Test the thing no scanner can see — the streaming transcript.**
   `guidepup/virtual-screen-reader` (**MIT**, 158★) in **unit** tests over the chat DOM: assert that
   a completed assistant message is announced **once**, that partial tokens are **not** announced,
   and that focus never moves on a status change. Then `guidepup/guidepup` (**MIT**, 604★, npm
   0.40.0 of 2026-11-01) in a **nightly** job driving **real NVDA and VoiceOver**. `nvaccess/nvda`
   is GPL-2.0-or-later — you **drive** it, you never bundle it, and that distinction goes in the OSS
   review in writing.
4. **Build the UI from a component set that already passed.** `alphagov/govuk-frontend` (**MIT**,
   Crown Copyright/GDS, npm 6.6.0 of 2026-10-15) for anything not already on a design system; USWDS
   for US public sector, **after** enumerating its non-public-domain parts. Hand-rolling the chat
   surface is how teams buy themselves the entire component-level backlog.
5. **Produce the artifact the buyer actually wants.** Not a scan report — an **Accessibility
   Conformance Report** (a completed VPAT): the automated JSON from step 1, plus the screen-reader
   results from step 3, plus the manual keyboard pass. Keep it **under two years old and versioned
   to the release** (a real university procurement rule), and state plainly that automated coverage
   is partial.
6. **Register it where the governance already lives.** The MPL-2.0 `axe-core` entry goes in the
   **AI-BOM of Receta 24**. The control statements can be expressed in **OSCAL** (eighth pass) — but
   **no WCAG 2.1 AA / EN 301 549 OSCAL catalog was found**, so budget that as a build, not an
   adoption, and say so before quoting it.

### The streaming rules, stated concretely because no standard states them

Token streaming updates the DOM ~5–20×/second. There is **no normative definition of accessible
streaming** — W3C live-region guidance is advisory — so these are engineering decisions the team
owns:

- Keep streamed text **out** of any `aria-live` region; announce the message **once**, on
  completion.
- **One** dedicated `aria-live="polite"` region for announcements, with `aria-atomic="false"` — not
  `aria-live` on each message bubble.
- Create the region **empty and before** content, or it may be ignored entirely.
- `role="log"` + `aria-live="polite"` for completed messages.
- Do **not** depend on `aria-busy` (inconsistent across browser/screen-reader pairs), and do **not**
  move focus on status updates — announce "thinking" / "response complete" instead.

Evidence that this is real and not theoretical: Atlassian's own agent carries public ticket
**ROVO-978** for exactly this failure.

### Sizing and what to fix as the milestone

Four to six weeks for a single agent surface: week 1 the licence decision and the CI gate, week 2
the component audit, weeks 3–4 the streaming behaviour and the screen-reader suite, weeks 5–6 the
manual pass and the ACR. **The milestone is the signed ACR, not a green pipeline** — a green
pipeline on partial automated coverage is the deliverable clients later discover was worthless.

### What to tell the client the limits are

- **An automated scan is not conformance.** Automated rules cover a fraction of WCAG; keyboard and
  screen-reader flows need a person or a driven screen reader.
- **A VPAT is self-reported.** State guidance in the US already warns buyers of this and recommends
  independent validation — offer the validation, do not resent the scepticism.
- **The US Title II date moved**: 2027-04-26 (≥50,000 population) and 2028-04-26 (<50,000 and
  special districts), per the DOJ interim final rule of 2026-04-20. **Do not pitch urgency against
  the old April 2026 date** — the client's counsel knows.
- **The EU baseline is moving to WCAG 2.2 AA** via EN 301 549 V4.1.1 (reported 2026-09-02,
  secondary-sourced). Build to 2.2, not 2.1, where the EU is in scope.

### Anti-patterns for this receta

- **Promising "MIT only" and then installing Microsoft's MIT scanner** — which brings MPL-2.0
  `axe-core` with it. Five of six tools in this layer do.
- **Taking the most-starred MCP server** into a client pipeline. It is the stalest and ships a
  2022 browser.
- **Putting streamed tokens into an `aria-live` region.** The two outcomes are a firehose or
  silence.
- **Adopting `pa11y/pa11y` (LGPL-3.0-only) or `ryersondmp/sa11y` (GPL-2.0)** into a distributed
  artifact without checking — Sa11y was MIT at v2.0 and is not any more.
- **Quoting `w3c/wcag` or `act-rules/act-rules.github.io` as open source to build on.** W3C
  Document Licence and a W3C Contributor Licence Agreement are **not software licences**. (The APG
  repo, `w3c/aria-practices`, is under the W3C **Software and** Document License — different thing.)
- **Citing `NBR 17060`** for Brazil. This pass searched for it and could not confirm it exists in
  the form it is commonly cited.

## Receta 28 — Atribuir el consumo del agente a una unidad de negocio (added fifteenth pass, 2026-11-24)

**Cuándo.** El cliente tiene que responder una de estas tres preguntas y no puede: *¿cuánta energía
consume nuestra plataforma de agentes?*, *¿cuánto de eso es del equipo X?*, *¿qué ponemos en el
informe?* Típicamente llega por el área de sostenibilidad o por un inquilino que exige el dato por
contrato (en APAC, casi siempre por contrato — ver `intel/market.md`).

**El problema real, dicho antes de la arquitectura.** Ninguna herramienta madura mide *agentes*.
Kepler mide **pods**, Scaphandre mide **procesos**, CodeCarbon envuelve **llamadas**. Un agente es un
plan que estalla en N llamadas al modelo, M invocaciones de herramienta y reintentos. **No hay
producto que cierre ese hueco**: lo que hay es composición, y el puente lo construye el *engagement*.
Decirlo así es parte de la receta — un cliente al que se le promete "medición de agentes de caja"
descubre el hueco en la semana tres.

**Cableado (cuatro etapas, todas con licencia permisiva):**

1. **Medir el *pod*** — `sustainable-computing-io/kepler` (Apache-2.0, 1606★) como DaemonSet, o
   `…/kepler-operator` (Apache-2.0) si el cliente está en OpenShift. eBPF + RAPL, exporta a
   Prometheus. **Esto da julios por pod, que es lo máximo que la infraestructura sabe.**
2. **Contar el trabajo del agente** — el plano de control que esta KB ya tiene en **Receta 9**: el
   *gateway* de IA emite *tokens* y llamadas **por clave virtual**, y la clave virtual ya está
   asociada a equipo, producto o inquilino. **Esto da unidades de trabajo por unidad de negocio.**
3. **Construir el puente, que es el entregable que no existe comprado** — repartir los julios del
   paso 1 entre las claves del paso 2, proporcionalmente a una unidad declarada (*tokens* de salida
   ponderados, o segundos de GPU si el servidor los expone). **Declare la regla de reparto como un
   supuesto explícito y versionado**; es una estimación, no una medición, y un auditor lo va a
   preguntar. Si hay GPU dedicada, `ml-energy/zeus` (Apache-2.0, 390★) mide directamente y el
   reparto se evita.
4. **Hacer el número auditable** — `Green-Software-Foundation/if` (MIT, 184★): el cálculo se declara
   como **manifiesto YAML**, no como código. Es lo que convierte "nuestro script lo calculó" en "la
   metodología es esta, versionada y re-ejecutable". **Esta etapa es la que hace vendible el
   conjunto**, y es la más barata de las cuatro.

**Para la cifra de carbono, y aquí está la trampa que decide la arquitectura.** Convertir kWh en
gCO₂e necesita un **factor de intensidad de red**. La vía habitual (`thegreenwebfoundation/co2.js`,
Apache-2.0) **trae los datos de Electricity Maps bajo ODbL, con *share-alike***, de modo que la base
de datos derivada del cliente hereda obligaciones. **Tres salidas, en orden de preferencia:**

- **factor del operador nacional** cuando existe con licencia usable — en Colombia,
  `EquipoAnaliticaXM/API_XM` (**MIT**, 75★, `default_branch=master`) da SIMEM/XM directo;
- **factor contractual** que el propio proveedor de nube o *colo* entrega al cliente (en APAC es lo
  que el operador ya está obligado a producir por contrato);
- **ODbL aceptada a conciencia**, con atribución a Electricity Maps y share-alike sobre la base
  derivada — que para un informe publicado suele ser tolerable, y para un producto revendido no.

**Qué entregar, y el límite que hay que escribir en la propuesta.** Un *dashboard* de julios y
gCO₂e por equipo, la regla de reparto versionada, el manifiesto IF y —si el cliente reporta— la
salida en XBRL con `Arelle/Arelle` (**Apache-2.0** por lectura directa, 261★). **El límite:** los
pasos 1, 2 y 4 son medición y metodología; **el paso 3 es una estimación**. No se presenta como
medición y no se firma como tal.

---

## Receta 29 — Mover el trabajo diferible del agente a ventanas de red limpia, bajo LGPL (added fifteenth pass, 2026-11-24)

**Cuándo.** El cliente ya mide (Receta 28) y pregunta lo siguiente, que es lo razonable: *¿y ahora
cómo bajamos el número?* Es la receta más barata de esta KB porque **no toca el modelo ni el
agente**: sólo mueve **cuándo** corre el trabajo que no tiene que correr ahora.

**La observación que la hace viable:** una plataforma de agentes enterprise está **llena** de trabajo
diferible — reindexado de documentos, *batch* de *embeddings*, evaluaciones nocturnas, reentrenos,
compactación de memoria, barridos de *red teaming*. Nada de eso tiene a un humano esperando. Es
exactamente la clase de carga que se puede desplazar unas horas sin que nadie lo note.

**Cableado:**

1. **El planificador** — `jobrunr/jobrunr` (3112★). **Verificado leyendo el código, no un blog:**
   `gh api search/code` sobre `repo:jobrunr/jobrunr carbonaware` devuelve **91 coincidencias** y las
   clases viven en **`core/src/main/java/org/jobrunr/scheduling/carbonaware/`** y
   `…/server/carbonaware/` — **módulo `core`, fuente `main`, no un módulo Pro.** Es decir, el
   *scheduling* carbon-aware **está en el núcleo abierto**.
2. **La licencia, y la decisión que implica** — `License.md` (no `LICENSE`: 404 en los cuatro
   nombres habituales) declara el proyecto **`multi-licensed`**: **LGPL-3.0-or-later** *o* comercial
   por suscripción, **a elección del receptor**. Para enlace dinámico desde una aplicación
   propietaria la vía LGPL es aceptable en la mayoría de los *engagements*; **si el cliente
   distribuye un binario modificado, la conversación cambia** y existe la vía comercial. Decidir esto
   en la semana uno, no en la auditoría.
3. **La dependencia que hay que declarar antes del *go-live*** — leído de
   `CarbonAwareJobProcessingConfiguration.java`, por defecto la librería llama a
   **`https://api.jobrunr.io`** cada **5 minutos**, con *timeouts* de **3 s** y **3 reintentos**.
   `carbonIntensityApiUrl`, `areaCode` y `dataProvider` **son configurables**: en un cliente regulado
   se apunta a un endpoint propio y **la mitigación es una línea de configuración**. No es un
   defecto; es una salida de red activada por defecto en una librería de licencia impecable, y se
   revisa como tal.
4. **La alternativa si el *stack* no es JVM** — `Green-Software-Foundation/carbon-aware-sdk` (MIT,
   600★, `default_branch=**dev**`, no `main`) responde "¿cuándo y dónde corro esto?" por API, y
   `thegreenwebfoundation/grid-intensity-go` (Apache-2.0, 84★) hace lo mismo desde Go. Con MIT y
   Apache-2.0 no hay la conversación del punto 2.
5. **El ahorro que nadie cita y es el más grande** — `kube-green/kube-green` (MIT, 1390★) apaga los
   *namespaces* no productivos fuera de horario. En una plataforma de agentes con entornos de
   desarrollo, *staging* y evaluación, **esto suele superar cualquier ganancia por desplazamiento
   temporal**, y se implementa en días.

**Orden de construcción recomendado:** (5) primero, porque es el más barato y el resultado es
inmediato y medible con la Receta 28 ya instalada; después (1)+(3) si el cliente es JVM, o (4) si no
lo es. **(2) se resuelve antes de escribir código.**

**Qué no promete esta receta.** No reduce julios: **reduce gCO₂e** moviendo consumo a horas de red
más limpia — salvo `kube-green`, que sí reduce julios porque apaga. La diferencia importa cuando el
cliente paga la electricidad: **el desplazamiento mejora el informe y casi no mueve la factura.**
Dígalo antes de que lo pregunte el CFO.

---

## Receta 30 — The agent that may speak to a customer in their own language: terminology-controlled generation with a human approval gate (added sixteenth pass, 2026-11-24)

**The problem it solves.** A client wants their agent to answer customers in Spanish, Portuguese,
French and Hindi. The naive build — put the target language in the system prompt — fails four
different ways at once: brand and product terms drift per utterance, plural and gender agreement
breaks, nobody can say who approved any sentence, and in **Québec, the EU, India and Brazil** the
result may be unlawful rather than merely poor. This receta makes the wording **governed**:
generated, measured, approved, and provable after the fact.

### The architectural finding that determines the whole design

**Glossary injection has to happen at every stage, not once.** The measured bar is **AIDAterm**
(ACL 2026, Industry Track): a four-agent pipeline reporting **99.4% terminology accuracy on the
WMT25 Terminology Translation benchmark** — per its authors, better than **all 20 systems** submitted
to that shared task. The contrast that makes it an architecture and not a prompt-tuning exercise: a
practitioner report puts **glossary prompting alone plateauing in the mid-80s**. The gap between
~85% and 99.4% is **structural** — pre-analysis, injection at each hop, and a reasoning review agent
last — not a better model.

And the second finding, which decides the acceptance criteria: from `andrewyng/translation-agent`'s
own README, translations its **human raters preferred** scored **lower on BLEU**. **So BLEU can
reject the better pipeline.** Rank with COMET/QE; use sacreBLEU only as a regression tripwire.

### Components — all verified 2026-11-24, licences byte-read

| Role | Component | Licence | Why this one |
|---|---|---|---|
| String + glossary system of record | [`mozilla/pontoon`](https://github.com/mozilla/pontoon) | **BSD-3-Clause** | **The only fully permissive TMS.** Holds source strings, translations, glossary, translation memory, reviewer sign-off and the audit trail |
| Message format | [`unicode-org/message-format-wg`](https://github.com/unicode-org/message-format-wg) (MF2) + [`messageformat/messageformat`](https://github.com/messageformat/messageformat) | **Unicode-3.0** / **MIT** | MF2 is **stable in CLDR and recommended**; it is what keeps plural/gender correct in generated text |
| Locale data | [`unicode-org/cldr`](https://github.com/unicode-org/cldr) + [`unicode-org/icu`](https://github.com/unicode-org/icu) | **Unicode-3.0** | Plurals, dates, collation, bidi — the things an LLM gets subtly wrong |
| Language detection | [`pemistahl/lingua-py`](https://github.com/pemistahl/lingua-py) | **Apache-2.0** | Accurate on short text. **Not** fastText (archived) or cld3 (archived) |
| Deterministic MT (bulk/fallback) | [`OpenNMT/CTranslate2`](https://github.com/OpenNMT/CTranslate2) + [`Helsinki-NLP/Opus-MT`](https://github.com/Helsinki-NLP/Opus-MT) models | **MIT** / models **CC-BY-4.0** | Self-hosted, CPU-viable, commercially usable **with attribution**. ⚠️ **not NLLB** — see the licence posture |
| Quality estimation | [`Unbabel/COMET`](https://github.com/Unbabel/COMET) (CometKiwi, reference-free) | **Apache-2.0** | **Reference-free** — the only kind of score an agent can compute on its own output at runtime |
| Regression tripwire | [`mjpost/sacrebleu`](https://github.com/mjpost/sacrebleu) | **Apache-2.0** | Reproducible, version-stamped. A tripwire, **not** a gate |
| Glossary/format QA | [`translate/translate`](https://github.com/translate/translate) (`pofilter`) | GPL-3.0 | Run as a **CLI in a pipeline** (separate process, invoked not linked) so copyleft stays contained |
| Pre-release layout check | [`tryggvigy/pseudo-localization`](https://github.com/tryggvigy/pseudo-localization) | **MIT** | Finds hard-coded strings and layout breakage **before** a translator is paid |
| Localisation CI agent | [`lingodotdev/lingo.dev`](https://github.com/lingodotdev/lingo.dev) | **Apache-2.0** (in `LICENSE.md`) | Extract → translate → open PR, with **your own model** (`model: "anthropic/claude-sonnet-4.5"`) |
| India 22-language path | [`AI4Bharat/IndicTrans2`](https://github.com/AI4Bharat/IndicTrans2) | **MIT** | Covers exactly the **Eighth Schedule** set DPDP §5(3) names |
| Human escalation (Brazil) | `humanlayer/humanlayer` *(already in this KB)* | — | Decree 13,135/2026 requires a real-time human path |

### Wiring

```
                        ┌──────────────────────────────────────┐
  customer utterance ──▶│ lingua-py  →  locale + script        │
                        └──────────────┬───────────────────────┘
                                       ▼
                  ┌────────────────────────────────────────────┐
                  │ STAGE 1 · ANALYSIS agent                    │
                  │ pull glossary + TM for THIS locale from     │
                  │ Pontoon; mark which terms are in scope      │
                  └────────────────┬───────────────────────────┘
                                   ▼
                  ┌────────────────────────────────────────────┐
                  │ STAGE 2 · GENERATION agent                  │
                  │ answer in target locale, glossary INJECTED  │
                  │ output as MF2 messages, never concatenation │
                  └────────────────┬───────────────────────────┘
                                   ▼
                  ┌────────────────────────────────────────────┐
                  │ STAGE 3 · POST-EDIT agent                   │
                  │ glossary re-injected (NOT assumed held)     │
                  │ + pofilter + MF2 parse must both pass       │
                  └────────────────┬───────────────────────────┘
                                   ▼
                  ┌────────────────────────────────────────────┐
                  │ STAGE 4 · REVIEW agent (reasoning-enabled)  │
                  │ CometKiwi score + glossary term validation  │
                  └────────────────┬───────────────────────────┘
                                   ▼
                    ┌──────────── GATE ─────────────┐
            QE ≥ θ AND 100% glossary terms valid    │  else
            AND locale ∈ auto-approve set           │   ▼
                    │                        ┌──────────────────────┐
                    ▼                        │ Pontoon suggestion   │
             render to customer              │ queue → HUMAN review │
             + evidence record               └──────────┬───────────┘
                                                        ▼
                                              approved → TM → reused
```

### Build order — and the order is the deliverable

1. **Pseudo-localise the existing UI first.** `pseudo-localization` over the current product, before
   any agent work. It finds hard-coded strings and layout breakage in hours, and it tells you
   whether this is a two-week project or a two-quarter one. Skipping this is how the estimate is
   wrong.
2. **Stand up Pontoon and import the client's existing glossary.** If they have none, the first
   deliverable is the glossary — 50–200 brand, product and legal terms. **Do not** let the agent
   invent it; it is a client sign-off artefact.
3. **Fix the message format before generating anything.** Convert the target surfaces to MF2.
   Generated strings multiply a format problem by volume.
4. **Wire detection + the four stages**, glossary re-injected at each.
5. **Calibrate the gate on a held-out set the client's reviewers score by hand.** θ is **derived,
   not chosen**: pick it so that auto-approved output matches reviewer-accepted output at the rate
   the client's brand owner will sign. Record the number and the date.
6. **Turn auto-approval on for one locale only**, then widen by measurement.
7. **Attach the evidence record** (below) before go-live, not after the first complaint.

### The gate, stated so it can be audited

Auto-approve **only** when all four hold: **(a)** reference-free QE ≥ θ, **(b)** **100%** of in-scope
glossary terms present and correctly formed, **(c)** the MF2 message parses and its plural/gender
categories are complete for the target locale, **(d)** the locale is in the client-approved
auto-approve set. Anything else becomes a **Pontoon suggestion for a human**. Every TMS in this
layer models machine output as a *suggestion* precisely because it has always needed review —
Receta 30 uses that data model as the control rather than working around it.

**The agent must never call the approval endpoint.** An agent that approves its own wording turns the
only control in this layer into a logging step.

### The evidence record — one row per customer-facing utterance

`timestamp · conversation id · detected locale · rendered locale · model + version · glossary
version · MF2 message id · QE model + score · glossary validation result · auto-approved or
reviewer id · AI-disclosure string rendered (EU) · human-escalation offered (BR)`

This single row is what answers all four regional duties, and it is why the receta is worth more
than a translation feature: **Québec** (was functionally equivalent French served?), **EU Art. 50**
(was the disclosure rendered?), **India DPDP §5(3)** (was the notice available in the principal's
language?), **Brazil 13,135/2026** (was a real-time human path offered?). Without the record each
answer is an opinion.

### Licence posture

Permissive throughout the **generation and scoring** path: Pontoon **BSD-3-Clause**, CTranslate2
**MIT**, COMET/sacreBLEU **Apache-2.0**, lingua-py **Apache-2.0**, messageformat **MIT**, ICU/CLDR
**Unicode-3.0**, IndicTrans2 **MIT**, lingo.dev **Apache-2.0**. Two conditions to honour and one to
avoid:
- **Opus-MT models are CC-BY-4.0** → **attribution belongs in the client's notices file.**
- **`pofilter` is GPL-3.0** → invoke as a **subprocess**, do not link.
- ❌ **Do not substitute NLLB weights.** `stopes`/`fairseq` are MIT but the checkpoints are reported
  **CC-BY-NC-4.0 (non-commercial)** — ⚠️ secondary-sourced, `huggingface.co` unreachable from this
  session. Every file in the repo will say MIT while a non-commercial model does the translating.
- ❌ **Do not use Tolgee as the TMS.** Its `ee/` tree is **non-commercial** and forbids managed
  service provision.

### What to tell the client the limits are

1. **99.4% is the published terminology bar, not a guarantee** — and it is terminology accuracy, not
   correctness of meaning.
2. **θ is a business decision**, calibrated on their reviewers' judgments, revisited when the model
   changes. A model upgrade **invalidates the calibration**.
3. **Reference-free QE scores content, not liability.** Legally operative sentences — pricing, safety,
   consent, contractual terms — stay on the human path regardless of score.
4. **MF2's `u:` namespace and some default functions are still Draft.** Most of the standard is
   stable and recommended; that part may still move.
5. **This does not make the agent lawful by itself.** It makes the language defensible and the
   evidence available. The regional duties in `intel/market.md` are **secondary-sourced** and need
   the client's counsel.

### Anti-patterns — each one observed in this pass's evidence

- **"BLEU ≥ X" as the acceptance criterion.** The one metric whose own reference implementation's
  ecosystem shows it inverting against human preference on agentic pipelines.
- **Injecting the glossary once, in the system prompt.** This is the mid-80s plateau. AIDAterm's
  result comes from injecting at **every** stage.
- **String concatenation for generated text.** `"You have " + n + " messages"` cannot be translated
  correctly into languages with non-trivial plural rules. MF2 exists for this.
- **Detecting language with fastText because it has 26,502 stars.** Archived 2024-03-22. cld3 too
  (2023-05-24).
- **Taking "Apache-2.0" from Tolgee's badge.** Its root `LICENSE` is a multi-licence declaration and
  `ee/` is non-commercial.
- **Benchmarking on FLORES without saying it is archived** (2023-11-20).
- **Letting the agent approve its own wording.** The control becomes a log line.

---

## Receta 31 — The French-equivalence audit: proving an agent estate meets a per-utterance language duty (added sixteenth pass, 2026-11-24)

**Why this is a separate receta.** Receta 30 **builds** a governed language pipeline — weeks to
months. This one **measures an estate the client already runs** and produces a defensible record in
**two to three weeks**. It is the door-opener, because the Québec deadline has **already passed**
(final provisions in force **2025-06-01**) and the EU Art. 50 date has too (**2026-08-02**). A
client in breach today buys an audit faster than a platform.

### The question it answers, in the regulator's own terms

Not "is the agent translated?" but **"is a functionally equivalent French version being served to
this user, in this conversation, every time?"** Reported duty: where a French version of software
exists and has been commercially released, non-French versions may be sold in Québec only if a
**functionally equivalent French version** is offered; for employee-facing tools, if the vendor
offers French, the employer must make it available. ⚠️ **Secondary-sourced** (law-firm and vendor
commentary) — verify against the Charter and the OQLF.

**Functional equivalence is where agents fail, and it is testable.** Four failure modes, each a test:

| Failure | Test | Component |
|---|---|---|
| Agent answers English to a French prompt | detect language of **every turn**, compare to rendered language | `lingua-py` (Apache-2.0) |
| Agent starts French, drifts to English mid-conversation | per-**turn** comparison, not per-session | same |
| French path loses a feature or tool | run the **same task script** in both locales, diff tool calls and outcomes | harness |
| French output is grammatically degraded | **reference-free QE** per locale, compare distributions | CometKiwi (Apache-2.0) |

### Wiring

```
  task script (N scenarios × both locales)
        │
        ▼
  agent under test ──▶ turn log ──┬─▶ lingua-py       ─▶ language match per turn
                                  ├─▶ CometKiwi       ─▶ quality per locale
                                  ├─▶ tool-call diff  ─▶ feature parity
                                  └─▶ MF2 parse       ─▶ plural/gender completeness
        │
        ▼
  conformance record ──▶ per-locale gap list, ranked by customer exposure
```

### Steps

1. **Inventory the estate.** Every agent surface with customer or employee contact, and the locales
   each claims. Half the findings are usually here: surfaces nobody listed.
2. **Write 20–40 task scenarios** from the client's real top intents — not synthetic prompts.
3. **Run each in both locales**, logging every turn.
4. **Score the four tests.** Language match is the headline; **feature parity is the one that
   surprises people**, because a French path that silently loses a tool is a non-equivalent version
   even when every sentence is perfect French.
5. **Rank gaps by customer exposure**, not by ease of fix.
6. **Deliver the record plus the remediation plan** — and the plan is Receta 30, scoped to the gaps
   actually found.

### Deliverables, and the sentence that sells it

A **per-locale conformance record** (the same row shape as Receta 30), a **ranked gap list**, and a
**reproducible harness the client keeps and re-runs in CI**. The sentence: *"You can currently
answer, with evidence, the question of whether a Québec user was served a functionally equivalent
French experience in each of the last N conversations — or you cannot, and the deadline was
2025-06-01."*

### Extending it to the other three regions, at marginal cost

The harness is the same; only the assertion changes. **EMEA:** was the Art. 50 AI disclosure rendered,
in which language (**open question** — see the EMEA gap in `intel/market.md`), and is the client the
**provider** for that agent. **APAC:** can the data principal view the notice in **any of the 22
Eighth Schedule languages** (IndicTrans2, MIT, is the remediation path). **LATAM:** was a **real-time
human path** offered, per Brazil Decree 13,135/2026 — effective ≈**2026-11-02**. One harness, four
regional assertions, four conversations with four different buyers.

### Anti-patterns for this receta

- **Auditing per session instead of per turn.** Drift is the common failure and per-session sampling
  hides it.
- **Testing only text quality.** Feature parity is half the legal definition.
- **Reporting a score instead of a record.** The duty is per-utterance; a single percentage is not
  evidence.
- **Promising the EU language question is settled.** This pass searched for it and **found no
  evidence either way.** Say so — it is a cheap question for the client's counsel and an expensive
  thing to guess.

## Receta 32 — El agente de cuentas por pagar que no emite: extraer, validar y conciliar con un firmante humano (added seventeenth pass, 2026-11-24)

**El problema que resuelve.** El cliente quiere «AI para facturación» y lo que compra realmente es
**un expediente que la autoridad tributaria acepta**. El plano tiene una restricción que no es
negociable: **el agente no puede ser el emisor** (firma del emisor o de su proveedor acreditado en
Malasia; certificado del contribuyente o PAC en LATAM; y en los regímenes de autorización previa un
reintento automático puede crear **un segundo documento fiscal**).

**Qué se compone, todo verificado el 2026-11-24.**

| Capa | Pieza | Licencia | Papel |
|---|---|---|---|
| Extracción | [`invoice-x/invoice2data`](https://github.com/invoice-x/invoice2data) | **MIT**, 2 254★ | Plantillas sobre PDF/texto/imagen. El modelo **mejora** las plantillas; no decide validez |
| Formato híbrido | [`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) | **Apache-2.0**, 498★ | Leer/escribir Factur-X/ZUGFeRD: el XML **dentro** del PDF/A-3 |
| | [`akretion/factur-x`](https://github.com/akretion/factur-x) | **BSD-3-Clause**, 317★ | Lo mismo en Python, si la casa es Python |
| **Puerta de validación** | [`einvoice-validator/einvoice-validator`](https://github.com/einvoice-validator/einvoice-validator) | código **MIT**; binario **MIT AND EUPL-1.2 AND …** | `einvoice-validate factura.xml` → salida determinista. **El agente lo invoca, no lo juzga** |
| | [`itplr-kosit/validator`](https://github.com/itplr-kosit/validator) + `validator-configuration-xrechnung` | **Apache-2.0**, 199★/120★ | Si el destino es Alemania: motor permisivo + reglas XRechnung **referenciadas** |
| Transporte | [`phax/phase4`](https://github.com/phax/phase4) + [`phax/phoss-ap`](https://github.com/phax/phoss-ap) | **Apache-2.0**, 246★/59★ | AS4/Peppol. Vale igual para Peppol EU, PINT-SG y DBNAlliance |
| Nacional (ejemplos) | [`thegreenter/greenter`](https://github.com/thegreenter/greenter) + [`giansalex/lycet`](https://github.com/giansalex/lycet) | **MIT**, 378★/106★ | Perú, con fachada REST para que el agente tenga **una herramienta**, no una librería |
| | [`akretion/nfelib`](https://github.com/akretion/nfelib) + [`erpbrasil/erpbrasil.edoc`](https://github.com/erpbrasil/erpbrasil.edoc) | **MIT**, 224★/32★ | Brasil permisivo (la alternativa `sped-nfe` es **LGPL-3.0**) |
| | [`phpcfdi/sat-ws-descarga-masiva`](https://github.com/phpcfdi/sat-ws-descarga-masiva) | **MIT**, 198★ | México: conciliar contra lo que el SAT realmente tiene |

**Cómo se cablea (y dónde va la frontera).**

1. **Ingesta → extracción.** `invoice2data` produce campos candidatos. El agente **sólo** completa,
   normaliza y explica; cada campo lleva su procedencia (página, caja, plantilla).
2. **Construcción del documento estructurado** en la sintaxis que toca (UBL o CII) con `ph-ubl` /
   `mustangproject` / la librería nacional. **Nunca** generando XML con el modelo: el modelo rellena
   un objeto, la librería serializa.
3. **Puerta determinista, y es la pieza que hace el encargo defendible.**
   `einvoice-validate` sobre **las dos vinculaciones** cuando hay conversión, más el conjunto de
   reglas nacional (`rules fetch xrechnung` / Peppol BIS). **Salida: pasa / no pasa + el id de regla**
   (`BR-CO-17`, `BR-S-08`…). Si no pasa, el agente **no reintenta**: explica y devuelve.
4. **Firma y emisión.** Fuera del agente. Humano con certificado, o PAC/proveedor acreditado. El
   agente **prepara** el sobre y **espera**.
5. **Idempotencia a nivel fiscal.** La clave de deduplicación es **serie + número** (+ clave de
   autorización cuando existe), persistida **antes** del primer envío. Cualquier `retry` de
   biblioteca HTTP se desactiva explícitamente en este tramo.
6. **Alarma de antigüedad, no de reintentos.** Un documento no entregado envejece: en India
   **30 días** desde la fecha del documento (AATO ≥ ₹10 crore) y se vuelve irreportable. El reloj se
   vigila **por documento**, y vence hacia un humano, no hacia una cola.
7. **Conciliación.** Contra los registros de la propia autoridad donde se puede
   (`sat-ws-descarga-masiva` en México) — porque el ledger del cliente y el de la autoridad **no son
   la misma verdad**, y el valor del agente está justo en esa diferencia.

**Lo que se entrega como producto.** No «un agente»: **un expediente por documento** — campos con
procedencia, veredicto de validación con id de regla y versión de artefactos, firmante identificado,
clave de autorización y traza de conciliación. Eso es lo que ninguna plataforma comercial vende,
porque venden la transmisión.

**Trampas que ya están medidas.** `invoiceninja` es **Elastic License 2.0** (prohibido el servicio
gestionado); `akaunting` es **BSL 1.1**; `invoicerr` es **AGPL-3.0**; `sped-nfe` **LGPL-3.0**;
`LibreDTE` y `OCA/l10n-*` **AGPL-3.0**; `amaseng/myinvois-open-sdk` es Apache-2.0 **y está dos años
sin push** contra un SDK oficial que sacó 1.0 en sep-2026; `techtemplemy/mcp-myinvois` es **WTFPL**
(sin renuncia de garantía ni patentes) y sirve como **documentación ejecutable**, no como dependencia.

## Receta 33 — La puerta de validación de doble vinculación: convertir UBL↔CII sin invertir la validez (added seventeenth pass, 2026-11-24)

**El problema que resuelve, y es un hallazgo byte a byte de este pase.** Los artefactos **oficiales**
de EN 16931 **1.3.17** no validan igual las dos sintaxis: `BR-CO-17` usa `<` en UBL y `<=` en CII
(una factura desviada **exactamente 1,00** pasa en CII y falla en UBL) y `BR-S-08` tiene
**tolerancia ±1** en UBL frente a **igualdad estricta** en CII. **Una conversión fiel puede invertir
la validez sin tocar un número** — y convertir entre sintaxis es lo que hace todo el ecosistema
Peppol/XRechnung/Factur-X/ViDA.

**La receta, en orden, y es corta a propósito.**

1. **Fijar la versión.** El artefacto es un dato de configuración, no una dependencia implícita:
   `validation-1.3.17`, commit `6e35e0ab…`. Se registra en el expediente de cada documento. Una
   validación sin versión de artefactos **no es reproducible** y por tanto no es evidencia.
2. **Validar en origen** con el conjunto de la sintaxis de entrada.
3. **Convertir** (`ph-ubl` / `mustangproject` según el par).
4. **Validar en destino** con el conjunto de la sintaxis de salida **y** con el nacional que aplique.
5. **Comparar los dos veredictos y tratar la discrepancia como un hallazgo, no como un error.**
   Si origen pasa y destino falla, el documento **no se envía**: se devuelve con el id de regla que
   discrepa. Si **origen falla y destino pasa**, es peor: significa que la conversión **ocultó** un
   defecto, y eso se escala a una persona.
6. **Registro de equivalencia.** Por documento: sintaxis origen/destino, versión de artefactos,
   conjunto nacional, los dos veredictos con sus ids de regla, y la huella del par de archivos.

**Dónde está la ventaja competitiva.** Las plataformas comerciales de este mercado venden
**transmisión** (y la cobran por documento). Nadie vende **la prueba de que la conversión no cambió
la validez**. Es un entregable pequeño, auditable, con una obligación fechada detrás en Alemania
(**2027-01-01** para emisores > €800 000) y Francia (**2027-09-01** para pymes) — y con una condición
previa que el cliente ya cumple: haber descubierto, en la primera fase del mandato, que su ERP no
sabe hacer esto. ⚠️ *Fechas de mandato de fuente secundaria; el hallazgo de `BR-CO-17`/`BR-S-08` es
byte a byte sobre los artefactos oficiales.*

**Coste honesto.** 2–3 semanas con un equipo que ya tenga Java o Rust en casa. El riesgo real **no**
es técnico: es que el cliente ya haya firmado con una plataforma que le prohíbe por contrato validar
fuera de ella. **Esa pregunta va en la primera reunión**, no en la segunda.

## Receta 34 — La cadena temporal fijada: que el agente sepa en qué versión del tiempo se está ejecutando (added eighteenth pass, 2026-11-24)

**El problema que resuelve.** Un agente que calcula un vencimiento no calcula el tiempo: lo hereda de
cinco eslabones versionados independientemente, y en 2026 uno de ellos **envió datos que contradicen
la ley a propósito** (ver `intel/trends.md` 37). Ninguno de los agentes de `agents/top.md` declara en
qué versión de `tzdata`, CLDR, ICU o `zic` corre. Esta receta lo convierte en un artefacto.

```
                 ┌──────────────────────── la cadena, y cada eslabón se fija ────────────────────────┐
  ley/decreto →  eggert/tz (tzdata)  →  unicode-org/cldr + icu  →  runtime  →  el agente
                 dominio público         Unicode V3 (datos)        tz/zoneinfo    MCP time server
                 ★1 938 push 26-11-23    ★1 172 / ★3 652           del contenedor ★MIT 2026.11.18
                 └── python/tzdata (Apache-2.0) si la imagen no trae /usr/share/zoneinfo ──┘
```

**Montaje, paso a paso con los repos verificados:**

1. **Fije y publique las cuatro versiones.** Al arrancar, el servicio emite un `time_chain` con
   `tzdata`, CLDR, ICU y la versión de `zic` con que se compiló el TZif. En Python, la versión viene
   de [`python/tzdata`](https://github.com/python/tzdata) (**Apache-2.0**, 126★) en lugar de
   `/usr/share/zoneinfo`, **precisamente para que sea una dependencia declarada y no una propiedad
   de la imagen base**. Suelo mínimo tras los cambios de 2026: **tzdata ≥ 2026f** y **CLDR ≥ 49
   (2026-10-22)**, que es lo que el `NEWS` exige para instantes a partir del 11-01.
2. **Compile gordo, no fino.** Si usted compila TZif, **`zic -b fat`**. El `NEWS` documenta que `zic`
   **2023d-2026a** en modo `slim` (el de por defecto) genera un archivo que no conforma con RFC 9636
   §3.3 y **hace ignorar la transición real de `America/Vancouver`** del 2026-11-01 02:00.
3. **Almacene zona, nunca *offset*.** `America/Santiago`, no `-03:00`. Un *offset* no sobrevive a un
   cambio de regla, y los cinco cambios de 2026 fueron exactamente eso.
4. **Dé al agente una herramienta, no una habilidad.** El servidor MCP de referencia
   [`modelcontextprotocol/servers → src/time`](https://github.com/modelcontextprotocol/servers/tree/main/src/time)
   (**MIT**, `2026.11.18`) con `get_current_time`, `convert_time` y `get_time_ago`. **El modelo no
   debe calcular fechas de cabeza**; y la herramienta **rechaza** `europe/warsaw` (clave IANA exacta,
   mayúsculas incluidas) y rechaza fracciones en `get_time_ago`, que es lo que el modelo emite
   cuando le piden «dos horas y media».
5. **Decida y escriba qué significa «hace un día».** El README del servidor fija que es **24 horas
   exactas de tiempo transcurrido**, no «ayer a esta hora», y que cruzando un cambio de horario «*its
   wall-clock reading can differ from now by an hour*». **Las dos respuestas son defendibles; la que
   no es defendible es no haber elegido.** Póngalo en el prompt del sistema y en la documentación de
   la API.
6. **Pruebe las zonas que cambiaron, no un caso genérico.** Suite mínima de regresión:
   `America/Vancouver`, `America/Edmonton`, `America/Inuvik`, `America/Winnipeg` (los cuatro apaños),
   `America/Havana` (la no-transición del 2026-11-01), `Africa/Casablanca` (+00 desde 2026-09-20),
   `Australia/Lord_Howe` (**DST de 30 minutos**), `Asia/Kathmandu` (**+05:45**) y `Asia/Kolkata`
   (+05:30 sin DST).
7. **Registre la versión con el resultado.** Todo cálculo de vencimiento que se persista guarda el
   `time_chain` que lo produjo. **Es la única forma de explicar a un auditor por qué el mismo
   recálculo da otro número después de actualizar tzdata** — y en LATAM hay correcciones históricas
   de 1965 y 1992 que hacen justamente eso.

**Antipatrones de esta receta**

- **Confiar en la hora del sistema del contenedor.** Congela los cuatro eslabones y no lo declara.
- **Ramificar sobre `isdst` o mostrar la abreviatura de zona.** Es exactamente lo que los apaños de
  2026 rompieron: «*It does not affect UT offsets, and affects abbreviations and tm_isdst flags
  only*». Si solo compara instantes, está a salvo.
- **Empaquetar `moment-timezone` y creer que hay un solo tzdata.** Trae **su propia copia**: un
  eslabón más, con su propio ciclo de releases.
- **Validar la caducidad de la tabla de segundos intercalares.** Desde **2026f** ya no caduca: «*No
  more leap seconds, and leap second tables no longer expire*».

---

## Receta 35 — La puerta de día hábil: contar un plazo legal sin inventarse el calendario (added eighteenth pass, 2026-11-24)

**El problema que resuelve.** El pase diecisiete dejó plazos reales —**30 días** al IRP en India, las
fechas de KSeF, los catálogos CFDI— y una regla: **el reintento no es idempotente**. Pero un plazo
«en días» no se cuenta con `+30`: se cuenta en **días hábiles**, en **hora local** y contra **el
calendario de festivos de esa jurisdicción**. Esta receta es la puerta que decide *a tiempo* o *tarde*
antes de que el agente intente emitir.

```
  evento (factura creada)
        │
        ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │ 1. zona  ← la del DOMICILIO FISCAL, no la del servidor ni la del    │
  │           usuario  (Receta 34, paso 3)                              │
  │ 2. festivos ← PRIMERO el calendario del ERP (Odoo resource calendar │
  │           / ERPNext Holiday List / OFBiz), que RR.HH. ya aprobó     │
  │ 3. relleno ← vacanza/holidays (MIT) o focus-shift/jollyday          │
  │           (Apache-2.0) SOLO para países sin lista cargada, y        │
  │           DECLARADO como relleno                                    │
  │ 4. convención ← QuantLib: Following / Modified Following, ACT/360   │
  │           o 30/360, según lo que diga el CONTRATO                   │
  └─────────────────────────────────────────────────────────────────────┘
        │
        ├── queda holgura ──► el agente prepara y un humano firma (Receta 32)
        └── no queda ───────► ESCALA. No encola: encolar puede CADUCAR el documento.
```

**Las piezas, con licencia verificada el 2026-11-24:**

| Papel | Repo | Licencia | Por qué esta y no otra |
|---|---|---|---|
| Festivos (Python) | [vacanza/holidays](https://github.com/vacanza/holidays) | **MIT** | Push diario; rama por defecto **`dev`**. Sucesor de `dr-prodigy/python-holidays`. |
| Festivos (Java) | [focus-shift/jollyday](https://github.com/focus-shift/jollyday) | **Apache-2.0** | El fork **mantenido**; el original tiene más estrellas y está parado desde 2024-05-01. |
| Día hábil y conteo de días | [lballabio/QuantLib](https://github.com/lballabio/QuantLib) | **BSD-style** | La semántica correcta de *Modified Following* y de ACT/360 vs 30/360. No la reimplemente. |
| Recurrencia | [jkbrzt/rrule](https://github.com/jkbrzt/rrule) | **BSD-3 ×2** | RFC 5545 real, para obligaciones periódicas. |
| Reloj del agente | [MCP `src/time`](https://github.com/modelcontextprotocol/servers/tree/main/src/time) | **MIT** | Receta 34, paso 4. |
| Durabilidad | [temporalio/temporal](https://github.com/temporalio/temporal) | MIT | Ya en la KB. **Reintenta con fiabilidad; no corrige el calendario.** |

**Las cuatro reglas que contradicen el reflejo habitual:**

1. **No empaquete `commenthol/date-holidays` en el producto del cliente.** Es excelente y **lo
   declara honestamente**: `"license": "(ISC AND CC-BY-SA-4.0)"` — el código es ISC y **los datos de
   `holidays.yaml` son CC BY-SA 4.0**, share-alike, porque derivan de Wikipedia. Úselo para
   comparar, no para distribuir; las alternativas sin esa carga están en la tabla.
2. **El ERP es la fuente, la biblioteca es el relleno.** La lista de festivos del cliente **ya existe
   y ya está aprobada** por RR. HH. o finanzas, y es la que usan nómina y facturación. Duplicarla en
   el agente crea **dos verdades que divergen en el primer festivo autonómico o municipal**.
3. **Si no queda holgura, escale; no encole.** Regla del pase diecisiete, aquí con el motivo
   temporal: en India el documento **caduca a los 30 días** si no llega al IRP. Una cola con
   reintento exponencial **convierte un retraso en una pérdida de validez**.
4. **Fije la versión del calendario junto al resultado.** Igual que la Receta 34 guarda el
   `time_chain`, esta guarda **la versión del paquete de festivos** usada. Un festivo nuevo aprobado
   por un parlamento cambia retroactivamente si una fecha era hábil, y sin el registro no se puede
   reconstruir la decisión.

**Antipatrones de esta receta**

- **`+30 días` sobre un `datetime` naíf.** Falla por la zona, por los festivos y por la convención.
- **Una lista de festivos codificada en el prompt.** Caduca sin avisar y el modelo no sabe que caducó.
- **Usar `workalendar` por su API (MIT, 946★) sin mirar la fecha.** **Último push 2024-04-12 y no está
  archivado**: compila, pasa los tests y responde con los festivos de hace dos años.
- **Asumir que el DST son ±60 minutos.** `Australia/Lord_Howe` salta **30 minutos**, verificado en el
  dato primario (`Rule LH 2008 max - Oct Sun>=1 2:00 0:30`).

## Receta 36 — El inventario determinístico de un estate z/OS: documentar y extraer reglas de negocio **sin** una sola llamada al modelo (added nineteenth pass, 2026-11-24)

**Para qué se vende.** Es el primer entregable que ISG reporta que el sector público de
EE. UU. ya está comprando en 2026 (documentar aplicaciones heredadas y extraer reglas de
negocio), y el único de toda la cadena de modernización que **no depende de que el modelo
acierte**. Se puede fijar precio y fecha porque es determinístico.

**Por qué este orden y no el inverso.** El sample con más tracción de la capa
(`Azure-Samples/Legacy-Modernization-Agents`, "Project Starforge", MIT, 234★) construye
el grafo del estate desde el fuente **sin llamadas al modelo** y solo después convierte;
su README califica un *parse gap* de **riesgo de verificación**. Esta receta se queda en
la mitad determinística y la entrega como producto.

**Las piezas, todas verificadas el 2026-11-24:**

| Paso | Componente | Licencia |
|---|---|---|
| 0. Abrir lo que manda el cliente | https://github.com/openmainframeproject/tersedecompress | Apache-2.0 |
| 1. Poder trabajar en la caja (si hace falta) | https://github.com/zopencommunity/meta (bash/git/make/perl ports) | Apache-2.0 |
| 2. Parsear el COBOL real (CICS+SQL embebidos) | https://github.com/Spantree/tree-sitter-cobol-enterprise | MIT (leída) |
| 2b. Respaldo de parseo | https://github.com/yutaro-sakamoto/tree-sitter-cobol · https://github.com/uwol/proleap-cobol-parser | MIT · MIT |
| 3. Consultar el AST por patrones | https://github.com/ast-grep/ast-grep | MIT |
| 4. Diagnóstico/navegación para los humanos | https://github.com/eclipse-che4z/che-che4z-lsp-for-cobol | **EPL-2.0** |
| 5. Hechos del sistema vivo (jobs, datasets) | https://github.com/zowe/zowe-cli | **EPL-2.0** |
| 6. Inventario de software instalado | https://github.com/openmainframeproject/software-discovery-tool | Apache-2.0 |
| 7. Equivalencia de comportamiento | https://github.com/OCamlPro/gnucobol (golden master) | LGPL-3.0 |

**El cableado, en el orden en que se ejecuta:**

1. **Descomprimir sin perder nada.** El transfer llega en TERSE/AMATERSE:
   `java -jar tersedecompress.jar ESTATE.TRS estate/` antes que cualquier otra cosa. Si
   este paso falla, todo lo demás es teatro.
2. **Parsear todo y publicar la cobertura, no solo el resultado.** Generar el AST de cada
   programa con la gramática Enterprise (la única con `EXEC CICS`/`EXEC SQL` tipados) y
   emitir **dos** artefactos: el grafo y un **reporte de parse gaps** (programas, líneas y
   construcciones que no entraron en el AST). **Regla que no se negocia: el reporte de
   gaps se entrega al cliente en el mismo paquete que el inventario.** Un inventario sin
   su cobertura declarada se lee como completo, y es la forma más barata de perder la
   confianza en la fase 2.
3. **Extraer las reglas por patrón, no por prompt.** `ast-grep` sobre el AST para sacar
   los nodos que son reglas de negocio de verdad: `IF`/`EVALUATE` sobre campos de
   importe, `COMPUTE` con literales, llamadas `EXEC SQL` con su tabla, `EXEC CICS` con su
   transacción. Cada regla sale con **archivo:línea** — la trazabilidad es el entregable,
   no un adorno.
4. **Cerrar el grafo con el orden de ejecución.** El AST da la estructura intra-programa;
   el **JCL** da el orden del batch, y ahí el tooling abierto es casi inexistente
   (`tree-sitter-jcl` 1★, `fromjcl` 1★; soporte de editor en `spgennard/vscode_cobol`,
   MIT). **Cotizar el parseo de JCL como desarrollo propio, no como uso de herramienta.**
5. **Cruzar con el sistema vivo.** `zowe-cli` para listar jobs, datasets y su uso real:
   separa lo que está en el fuente de lo que **se ejecuta**. El código muerto encontrado
   acá es ahorro directo en la fase de conversión, y es el argumento de ROI más fácil de
   defender.
6. **Dejar la prueba de equivalencia instalada antes de convertir nada.** Compilar los
   programas con GnuCOBOL y capturar golden masters por programa. **No usar
   `openmainframeproject/cobol-check`: está ARCHIVADO desde 2026-05-28** aunque la
   documentación adyacente lo siga presentando como vivo.

**Dónde entra un agente, y es un rol chico a propósito.** Solo en el paso 3b: redactar la
**descripción en prosa** de una regla ya extraída determinísticamente, con su
`archivo:línea` adjunto. El agente no descubre la regla: la **narra**. Así la salida del
modelo es verificable contra una referencia que no vino del modelo.

**Lo que esta receta no hace, y hay que decirlo en la propuesta:** no convierte. Y
`joernio/joern` (Apache-2.0, 3664★) **no tiene frontend COBOL**, así que no se puede
prometer Code Property Graph sobre mainframe aunque la KB tenga Joern en foundations.

---

## Receta 37 — La puerta `abaplint`: que un agente escriba ABAP sin escribir nunca en el sistema SAP (added nineteenth pass, 2026-11-24)

**El problema real.** De las cuatro filas MCP de ABAP de `agents/top.md`, una expone
**CRUD completo** sobre objetos ABAP (`fr0ster/mcp-abap-adt`, Apache-2.0, 111★, activo
hoy). El octavo pase ya estableció que los `ToolAnnotations` de MCP **no** sirven como
control: son hints y los defaults son destructivos y no idempotentes. Entonces la
pregunta no es si el agente *puede* escribir en el sistema SAP: es **cómo se construye un
camino donde no necesite poder**.

**Las piezas, verificadas el 2026-11-24:**

| Paso | Componente | Licencia | ★ |
|---|---|---|---|
| Sacar el estate a texto versionado | https://github.com/abapGit/abapGit | MIT | 1984 |
| Formato determinístico de los objetos | https://github.com/SAP/abap-file-formats | MIT | 114 |
| Leer el estate (solo lectura) | https://github.com/mario-andreschak/mcp-abap-abap-adt-api · https://github.com/marianfoo/abap-mcp-server | MIT · Apache-2.0 | 215 · 99 |
| **La puerta**: parsear y lintear fuera de SAP | https://github.com/abaplint/abaplint | MIT | 323 |
| Normalizar estilo antes de revisar | https://github.com/SAP/abap-cleaner | Apache-2.0 | 697 |
| Checks de clean code dentro de SAP (ATC) | https://github.com/SAP/code-pal-for-abap | Apache-2.0 | 444 |
| Correr unit tests **sin** sistema SAP | https://github.com/open-abap/open-abap-core | MIT | 67 |
| UI del agente sin sacar datos de SAP | https://github.com/abap2UI5/abap2UI5 | MIT | 392 |
| Las reglas de estilo como contexto | https://github.com/SAP/styleguides | **CC BY 3.0** (prosa) | 2055 |

**El cableado:**

1. **`abapGit` exporta** el paquete objetivo a un repo Git. Desde este punto el estate es
   texto, y todo lo que sigue ocurre **fuera** del sistema SAP.
2. **El agente lee por MCP en solo lectura** (los servidores MIT/Apache de arriba,
   configurados sin CRUD) y propone un cambio **como commit en una rama**. El agente no
   tiene credenciales de escritura ADT. Nunca.
3. **La puerta.** CI corre `abaplint` sobre la rama: si el parser rechaza la sintaxis, el
   cambio muere ahí y **el sistema SAP nunca lo vio**. Esto es lo que la comunidad SAP
   describe como "un filtro entre la salida de la IA y el código SAP real", y es MIT.
4. **Normalizar y verificar.** `abap-cleaner` (Apache-2.0) para que el diff que revisa un
   humano sea el cambio semántico y no un cambio de formato; `open-abap-core` para correr
   los unit tests **sin** consumir una licencia SAP ni un sistema de QA.
5. **El humano aprueba y hace el pull.** El único actor con permiso de escritura en SAP es
   la persona que hace `abapGit pull` en el sistema. **El cruce de los dos límites de esta
   KB —titularidad (pase 7) y escritura (pase 8)— se resuelve estructuralmente: el agente
   no tiene el permiso, en vez de tenerlo y prometer no usarlo.**
6. **Dentro de SAP, los checks del fabricante.** `code-pal-for-abap` corriendo en ATC
   cierra el ciclo con las reglas que el cliente ya tiene configuradas.

**Dos cosas que hay que saber antes de prometer esto:**

- **`SAP/styleguides` (2055★) es prosa bajo CC BY 3.0**, no software. Sirve como contexto
  de prompt y como criterio de revisión; **no es una dependencia** y no se "integra".
- **Contexto de producto, no de open source:** SAP embarcó su primer agente de estrategia
  de migración de código propio en **Q2 2026** y anunció un agente de transformación a
  clean core para **Q3 2026**, además de ABAP Development Tools para VS Code (Q2 2026) y
  de haber liberado su AI ABAP Assistant basado en Gemini. Para EMEA eso significa que
  esta receta **compite y convive** con tooling del fabricante: el argumento no es "lo
  hacemos en vez de SAP", es "la puerta `abaplint` es auditable, es MIT y corre en el CI
  del cliente" — y esa es exactamente la forma de la evidencia que pide el AI Act para un
  sistema que modifica código de producción.

**Trampa de composición ya verificada:** no componer `clean-core/abap-cleaner`. Es un
**fork** (README idéntico byte a byte, incluido el badge REUSE que apunta al upstream de
SAP). El upstream es `SAP/abap-cleaner`.

## Receta 38 — Dar de baja un agente y poder demostrarlo: inventario → dueño → SCIM de salida → evidencia (added twentieth pass, 2026-11-24)

> **Problema que resuelve.** Un cliente tiene agentes en producción creados por pipelines y por
> autoservicio. Nadie tiene la lista. Cuando una persona se va, sus agentes siguen corriendo con
> el acceso que tenían. Es **OWASP NHI1:2025**, el riesgo número uno de las identidades no humanas
> (*Detectability: Hard*), y el **51 %** de las organizaciones no tiene ningún proceso formal
> para esto. Todas las piezas de abajo son permisivas y autoalojables.

**Stack, con licencia verificada byte a byte el 2026-11-24:**

| Paso | Componente | Repo | Licencia |
|---|---|---|---|
| 1. Enumerar agentes | `agent-discovery` | [microsoft/agent-governance-toolkit](https://github.com/microsoft/agent-governance-toolkit) → `agent-governance-python/agent-discovery/` | MIT |
| 1b. Enumerar el alcance | Cartography | [cartography-cncf/cartography](https://github.com/cartography-cncf/cartography) | Apache-2.0 |
| 1c. Credenciales sin uso | Prowler | [prowler-cloud/prowler](https://github.com/prowler-cloud/prowler) | Apache-2.0 |
| 2. Dueño e identidad | authentik (`Actor`, parte MIT) | [goauthentik/authentik](https://github.com/goauthentik/authentik) | MIT (⚠️ el modelo `Agent` está en `enterprise/`) |
| 3. Política de inactividad | Cloud Custodian | [cloud-custodian/cloud-custodian](https://github.com/cloud-custodian/cloud-custodian) | Apache-2.0 |
| 4. Propagar la baja | Proveedor SCIM de authentik `authentik/providers/scim/` | ídem | MIT |
| 4b. Probar el endpoint | `scim2-tester` | [python-scim/scim2-tester](https://github.com/python-scim/scim2-tester) | Apache-2.0 |
| 5. Credenciales efímeras | External Secrets + cert-manager | [external-secrets](https://github.com/external-secrets/external-secrets) · [cert-manager](https://github.com/cert-manager/cert-manager) | Apache-2.0 |
| 5b. Huérfanas y caducidad | Infisical (**fuera de `ee/`**) | [Infisical/infisical](https://github.com/Infisical/infisical) | MIT |
| 6. Evidencia | OSCAL + Trestle *(ya en la KB, pase 8)* | usnistgov/OSCAL · oscal-compass/compliance-trestle | Public Domain · Apache-2.0 |
| 7. Aprovisionamiento base (alternativa sin asteriscos) | Apache Syncope | [apache/syncope](https://github.com/apache/syncope) | Apache-2.0 |

### Paso 1 — Inventariar, porque no se puede dar de baja lo que no está en una lista

```bash
pip install 'agentmesh-discovery[all]'      # ⚠️ el paquete es MIT y real; su URL de docs en PyPI
                                            #    apunta a .../tree/main/agent-discovery, que NO existe.
                                            #    La ruta real es agent-governance-python/agent-discovery/
agent-discovery scan                                    # procesos + sistema de archivos
agent-discovery scan -s config -p /srv/deploy -p /srv/k8s
agent-discovery scan -s github --github-org <org-cliente>   # el que encuentra los de pipeline
agent-discovery scan -o json > inventario-agentes.json      # para CI
```

El valor está en el último paso del propio componente: **reconcilia lo descubierto contra el
registro de gobierno y devuelve los agentes que operan fuera de él** — los *shadow agents*. En
paralelo, `cartography` carga activos **y relaciones** en Neo4j, de modo que "¿qué alcanza esta
credencial?" se contesta con una consulta Cypher, y `prowler` lista credenciales de máquina sin uso
(es NHI1 automatizado). **Entregable del paso 1:** la lista, con dueño declarado o con el hueco
marcado. En casi todos los clientes, este solo paso ya justifica el engagement.

### Paso 2 — Un humano responsable por agente, y la decisión que hay que escribir en un ADR

Modelar el agente como **cuenta de servicio con padre**, igual que authentik en
`authentik/enterprise/agents/models.py`: `type=SERVICE_ACCOUNT`, sin contraseña, autenticación por
token, `expiring`/`expires` puestos. Las primitivas (`Actor`, `ActorPolicyInheritance`) están en
`authentik/core/models.py`, que **es MIT**; el modelo `Agent` que las usa, no.

**La decisión, con sus tres consecuencias medidas (ver `agents/top.md`):**

```
MIRROR → el agente nunca excede al humano, pero los ciclos de vida quedan ACOPLADOS
COPY   → separa, y falla en dos direcciones: no copia el acceso por GRUPOS (día 1)
          y CONGELA las asignaciones directas (día 100, cuando al humano ya se le revocó)
NONE   → nada implícito; se construye toda la autorización a mano
```

Y el hecho que obliga a tener un paso 3, en la parte MIT:
`parent = ForeignKey(User, on_delete=models.SET_DEFAULT, default=None)` — **borrar al humano pone
el vínculo a NULL y deja viva la fila del agente.** Borrar al que se va **no** da de baja a sus
agentes. Nunca.

### Paso 3 — La inactividad como política ejecutable, no como procedimiento escrito

La caducidad por inactividad de authentik vive en `authentik/enterprise/lifecycle/expiration/`:
**licencia EE**. La vía permisiva es expresar la regla en Cloud Custodian y ejecutarla en cron:

```yaml
policies:
  - name: agentes-sin-uso-90d
    resource: aws.iam-user                 # el mismo patrón aplica a gcp.* y azure.*
    filters:
      - type: credential
        key: access_keys.last_used_date
        value_type: age
        value: 90
        op: greater-than
      - "tag:agent-owner": absent          # sin dueño declarado = huérfana por definición
    actions:
      - type: remove-keys
        disable: true                      # desactivar primero; borrar en una segunda pasada
      - type: notify
        to: [iam-governance@cliente]
```

Dos decisiones deliberadas: **desactivar antes de borrar** (una baja mal medida que borra es un
incidente, no un control) y tratar **"sin dueño" como filtro de primera clase**, porque es el modo
*orphaned* de la ficha NHI1.

### Paso 4 — Propagar la baja aguas abajo con SCIM, y probar el endpoint antes de confiar en él

El comando `scim_sync` del proveedor SCIM de salida de authentik (`authentik/providers/scim/`,
MIT) empuja altas, cambios y **bajas** a cada aplicación conectada. Dos trampas:

- **`exclude_users_service_account` existe y por defecto vale `False`** (migración
  `0005_scimprovider_exclude_users_service_account_and_more.py`, leída hoy). **El default es
  seguro**: las cuentas de servicio **sí** se aprovisionan. Pero si alguien activa esa casilla —
  y es tentadora, porque "limpia" el listado de usuarios aguas abajo — **los agentes dejan de
  llegar a las aplicaciones destino, y con ellos dejan de llegar sus bajas.** Verificarla en cada
  provider, por nombre, y dejarlo asentado en el runbook.
- **El endpoint SCIM del cliente casi nunca cumple el RFC.** Antes de construir encima:

```bash
pip install scim2-tester scim2-cli
scim2-tester --url https://app-cliente/scim/v2 --token "$TOKEN"   # conformidad con los RFC
scim2-cli --url https://app-cliente/scim/v2 --token "$TOKEN" delete User <id>  # la operación que importa
```

`scim2-tester` tiene **10 estrellas** y es la pieza que evita entregar una integración que el IdP
del cliente rechaza en producción. En esta capa las estrellas no son la señal.

Para **exponer** SCIM desde un servicio propio (el lado que casi nadie construye), está
[elimity-com/scim](https://github.com/elimity-com/scim) (Go, MIT). Y si el cliente no tiene IdP
con el que empezar, la base permisiva sin asteriscos es **Apache Syncope**.

### Paso 5 — Que la credencial caduque sola, para que la baja no dependa de que alguien se acuerde

External Secrets materializa el secreto desde el almacén (OpenBao ya está en esta KB) y
cert-manager renueva certificados: es la vía práctica al material **de corta duración** que piden
los tenets del NIST, y encaja con SPIFFE/SPIRE que esta KB tiene desde el pase 7. Infisical aporta,
**en su parte MIT**, lo que ningún otro componente de esta receta trae de fábrica —y sus propias
pruebas e2e lo demuestran: `remove-orphaned-identity-group-memberships-migration.spec.ts`,
`alert-identity-cleanup.spec.ts`, `identity-credential-expiry-alert.spec.ts`,
`identity-org-membership-deactivation.spec.ts`.

### Paso 6 — La evidencia, que es lo que se factura

Una baja sin evidencia no pasa una auditoría. La lista de control viene literal de la sección
*How to Prevent* de la ficha NHI1 de OWASP, y se mapea 1:1 contra lo de arriba:

| Lo que pide OWASP NHI1 | Paso |
|---|---|
| Revisar todas las NHI asociadas a quien se va; decidir si se decomisan o se traspasan **rotando** la credencial | 2 + 5 |
| Automatizar integrando RRHH con las herramientas IAM | 4 (el disparador de RRHH al IGA) |
| **Recertificar periódicamente** las NHI: que sigan en uso, sean necesarias y **tengan dueño** | 1 + 3 |
| Auditar las NHI activas para detectar uso indebido | 1b + 1c |

Cada ciclo de recertificación produce exactamente el artefacto que **OSCAL** representa
(`assessment-results`), así que el paso 6 no es un informe en Word: es un documento OSCAL generado
por el pipeline, versionado, que el auditor consume. Esa es la diferencia entre entregar un
servicio y entregar un activo.

> **Anti-patrones de esta receta, todos medidos en este pase:**
> - Adoptar `Captain-P-Goldfish/scim-for-keycloak`: la primera línea de su README es
>   `# End of Life` y **GitHub no lo marca como archivado**.
> - Meter **midPoint** sin pasar por legal (**EUPL-1.2**, copyleft) y, sobre todo, **reutilizar su
>   documentación** en un entregable: está en **CC BY-NC-ND** — ni comercial ni derivadas.
> - Presupuestar el modelo `Agent` o la caducidad por inactividad de authentik como si fueran
>   abiertos: son **EE**, y su licencia **asigna al proveedor las modificaciones que escribas**.
> - Instalar `agentmesh-discovery` confiando en el enlace de documentación de PyPI (da 404).
> - Confiar en `archived` para decidir si un proyecto está vivo.

## Receta 39 — Fijar el RPO de lo que el agente recuerda (y descubrir la trampa de la ventana dormida antes del incidente) (added twentieth pass, 2026-11-24)

> **Problema que resuelve.** "¿Cuánta memoria del agente podemos permitirnos perder, y en cuánto
> tiempo vuelve?" no tiene respuesta en ningún engagement de esta KB hasta ahora: `RPO` y `RTO` no
> aparecían ni una vez como palabras. La memoria del agente vive en Postgres con pgvector, así que
> la respuesta es de Postgres y es abierta.

**Stack:** [cloudnative-pg](https://github.com/cloudnative-pg/cloudnative-pg) (Apache-2.0) ·
[pgbackrest](https://github.com/pgbackrest/pgbackrest) (**MIT**, el badge decía `NOASSERTION`) ·
[velero-io/velero](https://github.com/velero-io/velero) (Apache-2.0) ·
[restic](https://github.com/restic/restic) (BSD-2-Clause) · [kopia](https://github.com/kopia/kopia)
(Apache-2.0). **No** `EnterpriseDB/barman`: vivo y competente, pero **GPL-3.0**.

**Cableado, en orden, con la razón de cada paso:**

1. **Archivar WAL desde el día uno.** Sin eso **no hay PITR**, solo restauración del backup
   completo — y por tanto no hay RPO que prometer: *"A valid WAL archive is required to perform
   PITR."*
2. **Declarar el RTO como "restaurar **y conmutar**".** CloudNativePG no recupera en sitio:
   *"recovery is **not performed in-place**... it is used to **bootstrap a new cluster**"*. El
   runbook tiene que incluir el cambio de Service/DNS y la reconexión del agente, y hay que
   cronometrarlo.
3. **Probar la recuperación dentro de una ventana de inactividad.** Es el ensayo que descubre la
   trampa: *"PostgreSQL recovery will stop when it encounters the first transaction that occurs
   after the specified time. **If no such transaction exists after the target time, the recovery
   process will fail.**"* Un agente por lotes (cierre mensual, trimestral, fiscal) vive casi
   siempre en esa ventana. **Mitigación concreta: un *heartbeat* transaccional** — una escritura
   trivial periódica en una tabla propia — que garantiza que siempre exista una transacción después
   de cualquier objetivo de recuperación plausible. Cuesta una fila por minuto y convierte un
   restore imposible en uno trivial.
4. **Timestamps con zona explícita, siempre:** `2026-11-24T08:00:39Z`, nunca
   `2026-11-24 08:00:39`. Lo dice el doc y es la clase de error que solo aparece en el incidente.
5. **Cuidado con el camino de las réplicas tras recuperar de un `VolumeSnapshot`:** el operador
   *"may fall back to using `pg_basebackup`"*, que en bases grandes es mucho más lento. Eso es RTO,
   no una nota al pie.
6. **Un cambio de tablespace invalida el camino de WAL** hasta el siguiente base backup: si se
   toca, tomar base backup inmediatamente.
7. **Velero para el resto del namespace**, con tres trampas de sus propios docs: los hooks **no
   corren en una shell** (hay que invocar `/bin/sh -c` y pasar arrays JSON), el timeout de pre-hook
   son **30 s** por defecto con `on-error: Fail` (un flush grande no produce un backup
   inconsistente: produce un **backup fallido**), y desde Velero 1.15 los **ItemBlocks** agrupan
   pods que comparten un volumen RWX, así que un pre-hook escrito para un pod se ejecuta N veces.
8. **restic o kopia** para la copia a almacenamiento de objetos con cifrado en cliente, y así la
   evidencia de la Receta 38 tiene su propia copia — incluida, si hace falta, **dentro de la
   región** (ver la subsección de APAC en `intel/market.md`).

> **El cierre que une las dos recetas:** la identidad dormida (Receta 38) y el dato dormido
> (Receta 39) fallan **por la misma razón** — nada los tocó y nada los vigila. Un agente que
> estuvo inactivo es, al mismo tiempo, el más fácil de olvidar en el inventario y el más difícil
> de recuperar a un punto en el tiempo. Si hay que elegir un solo agente del estate del cliente
> por donde empezar, **empezar por el que corre una vez al mes.**

## Receta 40 — El agente de voz permisivo de extremo a extremo: entrar por la red telefónica sin tocar una línea de GPL (added twenty-first pass, 2026-11-24)

**El problema.** El cliente tiene un contact centre. El conmutador es Asterisk o FreeSWITCH, y el
`LICENSE` de Asterisk dice, textualmente, que «**the GPL applies to all loadable Asterisk modules
used on your system as well**». Si el conector de IA se escribe como módulo cargable, el entregable
es obra derivada GPL-2.0. Si se escribe como proceso aparte, no lo es.

**La cadena, con la licencia de cada eslabón leída de su fichero el 2026-11-24:**

```
PSTN / troncal SIP del cliente
   │   (SIP, por protocolo — el conmutador del cliente queda intacto)
   ▼
livekit/sip                 Apache-2.0   puente SIP ↔ WebRTC
   ▼
livekit/livekit             Apache-2.0   transporte WebRTC (22.400 ★)
   ▼
livekit/agents              Apache-2.0   orquestación del agente (15.300 ★)
   ├── snakers4/silero-vad          MIT           ¿hay voz?
   ├── pipecat-ai/smart-turn        BSD-2-Clause  ¿terminó de hablar?  ← el eslabón que decide si suena humano
   ├── SYSTRAN/faster-whisper       MIT           STT  (pesos: NO verificados en esta sesión)
   ├── el LLM del cliente                         vía su gateway ya existente en esta KB
   └── hexgrad/kokoro               Apache-2.0    TTS  (README afirma pesos Apache; NO verificado)
   ▼
speaches-ai/speaches        MIT          fachada compatible-OpenAI para STT/TTS → permite cambiar
                                         de proveedor sin tocar el agente
```

**La alternativa MIT pura**, si el cliente prefiere no introducir WebRTC:
[jambonz/jambonz-feature-server](https://github.com/jambonz/jambonz-feature-server) +
[jambonz/jambonz-api-server](https://github.com/jambonz/jambonz-api-server) sobre
[drachtio/drachtio-server](https://github.com/drachtio/drachtio-server) — **MIT los tres** — con el
agente enganchado al webhook de llamada.

**Las tres reglas que hacen que esto funcione comercialmente**

1. **Nunca un módulo cargable.** Hablar con el conmutador del cliente por **ARI/AMI** (Asterisk) o
   por **troncal SIP**. El código de Globant vive en su propio proceso y conserva su licencia.
2. **Puentear, no migrar.** No se pide tocar el conmutador del que depende el negocio hoy: se pide
   una troncal. Es la propuesta más fácil de aprobar en la sala y la más fácil de revertir.
3. **La licencia más restrictiva de la cadena gobierna el entregable.** Con la cadena de arriba, la
   más restrictiva es **BSD-2-Clause** — permisiva. Introducir `TEN-framework` la convertiría en
   «Apache-2.0 + condiciones de Agora», que **prohíbe el despliegue en móvil y prohíbe habilitar a
   terceros a desplegar aplicaciones**: fin del patrón. Verificar esto es **una** lectura de fichero.

---

## Receta 41 — La divulgación como propiedad del pipeline, no del prompt: cumplir Art. 50, China y TCPA con el mismo componente (added twenty-first pass, 2026-11-24)

**El problema.** Tres regímenes piden cosas distintas sobre la misma llamada, y ninguno admite un
cumplimiento probabilístico:

| Región | Qué exige | Cuándo |
|---|---|---|
| EMEA | informar de que es una IA (Art. 50(1)); marcado legible por máquina del contenido sintético (Art. 50(2)) | **vigente desde 2026-08-02**; marcado para lo preexistente, **hasta 2026-12-02** |
| APAC (China) | **aviso de voz o señal rítmica** al principio / en medio / al final del audio; estándar **GB 45438-2025** | vigente desde **2025-09-01** |
| APAC (Corea) | etiquetar sonido sintético indistinguible de la realidad (Art. 31) | vigente desde **2026-01-22** |
| NA | consentimiento previo expreso (voz «artificial» bajo TCPA); divulgación por estado: California al inicio, Texas en los primeros 30 s, Maine si es confundible | ya; la norma federal de divulgación **sigue propuesta** |
| LATAM (Brasil) | consultar **Não Me Perturbe** antes de llamar; prefijo **`0303`** en telemarketing activo | ya |

**Por qué no puede ir en el prompt.** Un aviso que depende de que el modelo lo diga es un aviso que
el modelo puede omitir, reformular o ser inducido a saltarse. Una obligación legal no se cumple con
una probabilidad. **La divulgación tiene que ser un eslabón del pipeline, fuera del alcance del LLM.**

**La forma del componente** — un `DisclosureGate` delante del primer fotograma de audio del agente:

```
sesión aceptada
   ▼
[1] resolver jurisdicción   ← del DID/CLI de entrada, no de la configuración del tenant
   ▼
[2] ¿permitido llamar?      ← sólo salientes: registro Não Me Perturbe (BR), listas de exclusión
   ▼
[3] enunciado de divulgación  ← audio PREGRABADO o TTS de Kokoro (Apache-2.0) cacheado por locale,
                                emitido ANTES del primer token del agente. Texto versionado en git.
   ▼
[4] consentimiento de grabación  ← por jurisdicción: estados de todas las partes (IL/CA/FL/MA…),
                                   GDPR; la respuesta decide si se abre el fichero, no si se borra después
   ▼
[5] marca de la pista sintética  ← HUECO MEDIDO: ninguno de los 39 repos verificados en este pase
                                   marca audio. Hay que construirlo. Un componente, dos mercados
                                   (Art. 50(2) de la UE y GB 45438-2025 de China piden el mismo artefacto)
   ▼
el agente habla
```

**Lo que se escribe en el ADR de la semana 1**, porque después no es configurable: (a) el enunciado
de divulgación es **un artefacto versionado**, con su locale, revisado por legal, no una cadena en el
código; (b) la jurisdicción se **deriva del número**, no del tenant; (c) **el paso [5] es trabajo
nuevo** — hay que cotizarlo, y el cliente debe saber que no existe pieza abierta que lo haga.

**Y la pieza que ya está en esta KB**: el enunciado, el consentimiento y la jurisdicción son
*evidencia*, y esta KB ya tiene dónde ponerla —
[usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) + [complytime/complyctl](https://github.com/complytime/complyctl)
del octavo pase. Un agente que divulga pero no puede **probar** que divulgó en esa llamada no ha
cumplido: ha afirmado.

---

## Receta 42 — Redactar PII de una grabación de llamada: el hueco de producto medido de este pase, construido con piezas que sí existen (added twenty-first pass, 2026-11-24)

**El problema, y por qué es una oportunidad.** Se buscó explícitamente y **no existe librería
mantenida que encadene diarización + detección de PII + silenciado por marca de tiempo** sobre una
grabación de llamada. Lo que hay: un prototipo académico (OST, 2026) y ejemplos de proveedor atados
a una nube. **Todas las piezas existen, son permisivas y están verificadas.**

```
grabación de la llamada (WAV/Opus)
   ▼
[1] m-bain/whisperX            BSD-2-Clause   transcripción con ALINEACIÓN POR PALABRA
                                              ← el timestamp por palabra es lo que permite silenciar
                                                el AUDIO y no sólo tachar el texto
   ▼
[2] pyannote/pyannote-audio    MIT            diarización: ¿quién dijo cada palabra, agente o cliente?
                                              ← OJO: produce EMBEDDINGS de locutor. Ver el aviso de abajo
   ▼
[3] data-privacy-stack/presidio MIT           detección de PII sobre el texto alineado
                                              (ya en esta KB desde el cuarto pase — movido de microsoft/)
   ▼
[4] EdyVision/pii-codex         (ya en la KB)  clasificación/severidad de lo detectado
   ▼
[5] ffmpeg                                     silenciado por intervalo: de los offsets de [1]+[3]
                                              sale una lista de rangos; se sustituyen por silencio o tono
   ▼
audio redactado + mapa de redacción (qué se quitó, cuándo, por qué regla) → evidencia OSCAL
```

**El aviso que convierte esta receta en una decisión de arquitectura, no en un script.** El paso [2]
genera **plantillas de voz**, y en Illinois eso es exactamente lo que está en litigio bajo **BIPA**
ahora mismo: dos demandas colectivas propuestas contra Walmart en el N.D. Ill. (2026-07-28 y
2026-08-06) alegan que su sistema telefónico de IA **captura la huella vocal de quien llama** sin
consentimiento, y **la ley no define «voiceprint»**. Por tanto:

> **Diarizar sin persistir.** El embedding de locutor se usa **en memoria**, para la duración del
> trabajo de redacción, y **no se escribe en disco ni se indexa**. Lo que se conserva es la etiqueta
> (`SPEAKER_00` = agente, `SPEAKER_01` = cliente) y los offsets — **no el vector**. Un embedding
> persistido es una plantilla biométrica que nadie pidió y que puede costar la colectiva.

**Y la pieza defensiva del mismo canal**: [clovaai/aasist](https://github.com/clovaai/aasist) (MIT)
detecta voz sintética en la entrada. En 2026 el fraude por voz clonada llega por el mismo canal que
el agente, así que el mismo pipeline que redacta es el lugar natural donde comprobar si quien llama
es sintético.

---

## Receta 43 — La batería de aceptación de un agente de voz: las dos métricas que el cliente nunca pide y siempre nota (added twenty-first pass, 2026-11-24)

**El problema.** Un agente de voz se acepta en demo y se rechaza en producción, y casi nunca por el
LLM. Falla por **el turno** (interrumpe al cliente, o se queda callado) y por **el acento** (el WER
del cliente real no es el del benchmark). Ninguna de las dos aparece en una definición de hecho
típica.

**El hallazgo que hay que poner en el SOW:** *no existe cifra pública de WER por acento
latinoamericano.* El **Open ASR Leaderboard** cubre español y portugués en su pista multilingüe pero
publica el inglés como titular, y sus datos multilingües incluyen **CoVoST-2 bajo CC-BY-NC-4.0 — no
comercial**, de modo que **el corpus de referencia no puede usarse para validar un entregable
comercial**. Conclusión operativa: **la medición es una línea facturable, con audio del cliente.**

**La batería, toda con licencia verificada:**

| Qué se mide | Con qué | Licencia | Umbral que se negocia, no se asume |
|---|---|---|---|
| WER en el acento real del cliente | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) + grabaciones **del cliente**, alineadas con [m-bain/whisperX](https://github.com/m-bain/whisperX) | MIT / BSD-2-Clause | por acento y por canal (móvil, fijo, altavoz), no un número global |
| Interrupción indebida (barge-in) | [sujitnoronha/voicecheck](https://github.com/sujitnoronha/voicecheck) | MIT | tasa de corte sobre frases con pausa interna («mi número es…») |
| Latencia al primer byte de audio | [sujitnoronha/voicecheck](https://github.com/sujitnoronha/voicecheck) | MIT | medida **en la troncal**, no en localhost |
| Calidad de conversación multi-turno | [ServiceNow/eva](https://github.com/ServiceNow/eva) | MIT | puntúa tarea **y** audio; su métrica de audio depende de un modelo propietario → usar el conjunto **sólo-texto** si el cliente exige soberanía |
| Fin de turno | [pipecat-ai/smart-turn](https://github.com/pipecat-ai/smart-turn) como *componente*, evaluado contra el VAD puro de [snakers4/silero-vad](https://github.com/snakers4/silero-vad) | BSD-2-Clause / MIT | el A/B que justifica el componente ante el cliente |
| Degradación de audio | [sujitnoronha/voicecheck](https://github.com/sujitnoronha/voicecheck) | MIT | con ruido añadido **sólo en la ruta usuario→agente**, como hace el arnés de NeMo |

**La frase que cierra la venta:** las dos métricas que deciden si el agente sobrevive al primer mes
—WER en el acento real y tasa de interrupción— **no se pueden citar de ningún ranking**, y por eso
medirlas es trabajo, es defendible ante un comité técnico y casi nadie lo está cotizando.

## Receta 44 — El agente multi-inquilino: un despliegue, N clientes del cliente, y una prueba de que no se ven entre sí (added twenty-second pass, 2026-11-24)

**Cuándo se vende:** el cliente de Globant es un **ISV, un banco con filiales, una aseguradora
con corredurías o un grupo retail por país**, y quiere un agente para *sus* clientes sin pagar N
despliegues. Es la forma más común de la pregunta «¿cuánto cuesta escalar esto?».

**La decisión de arquitectura, en una línea:** el aislamiento se pone en **cuatro planos** y los
cuatro tienen que fallar cerrado. Si falta uno, el sistema parece correcto hasta el día en que no.

**Plano 1 — Identidad (el inquilino nace aquí, no en el código de la app).**
[keycloak/keycloak](https://github.com/keycloak/keycloak) (Apache-2.0, 38,0k ★). Dos opciones y
hay que elegir explícitamente:
- **Organizations dentro de un realm** (`server-spi/.../OrganizationModel.java`, en el core) —
  escala a miles de inquilinos, un solo realm que operar.
- **Realm por inquilino** — para el cliente regulado que exige su **propio IdP** o su propia
  federación; degrada en operación a partir de cientos de realms.
**No usar `p2-inc/keycloak-orgs`**: es **Elastic License 2.0** (`COPYING`, leído byte a byte) y
resuelve lo que el core ya resuelve. Del token sale un `tenant_id`, y **de ningún otro sitio**.

**Plano 2 — Datos (la RLS forzada, que es el plano más barato y el que casi nadie pone).**
Postgres + [pgvector/pgvector](https://github.com/pgvector/pgvector) (licencia PostgreSQL, 23,8k ★):
1. `ALTER TABLE … ENABLE ROW LEVEL SECURITY` **y `FORCE ROW LEVEL SECURITY`** — sin `FORCE`, el
   dueño de la tabla (normalmente el usuario de la app) **se la salta**.
2. Política contra una variable de **transacción**: `set_config('app.tenant_id', $1, true)`. Si no
   se fija, ninguna fila coincide → **falla cerrado**, que es la propiedad que se quiere.
3. El pool de runtime con **rol restringido**, nunca el de migraciones, **nunca `BYPASSRLS`**.
4. Auditar los cuatro bypass de diseño: funciones `SECURITY DEFINER`, `TRUNCATE`, `REFERENCES` de
   FK y **`pg_dump`** (fuerza `row_security = off`; el rol de backup necesita `BYPASSRLS` → ese rol
   es superficie de riesgo y se trata como tal).
5. **Particionar `embeddings` por `tenant_id`** con índice por partición (o índices parciales):
   sin esto el *recall* y la latencia del inquilino pequeño quedan a merced del grande, porque sus
   vectores viven dispersos en el grafo ANN del dominante. **RLS arregla la corrección, no el
   rendimiento.**

Si el volumen exige un motor vectorial dedicado, la primitiva está **dentro** del repo permisivo
en los tres casos: **Qdrant** `is_tenant` (`lib/segment/src/types.rs`), **Milvus**
`partition_key`, **Weaviate** inquilinos/*namespaces* en la parte **BSD-3-Clause** (fuera de
`wl/`) — con la advertencia presupuestaria de que en Weaviate **operar** muchos inquilinos
(suspensión de inactivos, rebalanceo, dedupe de backups, auto-recuperación) está **detrás de
clave de licencia** desde el 26-ago-2026.

**Plano 3 — Consumo (el vecino ruidoso y la factura).**
[BerriAI/litellm](https://github.com/BerriAI/litellm) (MIT) ya trae **jerarquía de cliente**:
`litellm/proxy/auth/customer_hierarchy_auth.py`, `types/proxy/auth/customer_hierarchy.py`,
`management_helpers/customer_hierarchy.py` (95 coincidencias) + un **gateway en Rust**. Presupuesto
y clave **por inquilino**, de modo que un cliente no pueda agotar la cuota de otro ni aparecer en
su factura. En el bus, el equivalente es **cuotas por principal de Kafka**
(`server/.../quota/ClientQuotaManager.java`, en el core Apache-2.0).

**Plano 4 — Eventos (el plano que esta KB no tenía).** Según lo que el cliente ya opere:
- **[apache/pulsar](https://github.com/apache/pulsar)** (Apache-2.0) si se empieza de cero y la
  multi-tenencia es el requisito: **el inquilino es entidad de primera clase** (`Tenants.java`),
  no una convención de nombres.
- **[nats-io/nats-server](https://github.com/nats-io/nats-server)** (Apache-2.0, CNCF) si se
  quiere el modelo más estricto: la **`Account`** aísla por defecto y **compartir obliga a
  declarar** `exports`/`imports`. Para una auditoría, esa declaración explícita **es** la
  evidencia.
- **[apache/kafka](https://github.com/apache/kafka)** (Apache-2.0) si ya está desplegado: ACLs +
  *topics* con prefijo + cuotas. **Decirlo en la propuesta tal cual: Kafka no tiene inquilinos, se
  construyen encima.** Es trabajo real y el cliente suele creer que viene de fábrica.
- **[AutoMQ/automq](https://github.com/AutoMQ/automq)** (**Apache-2.0** verificado byte a byte,
  origen AutoMQ HK Limited) cuando se quiere la API de Kafka con coste de almacenamiento sobre S3.
  **Sustituye a Redpanda**, que es **BSL 1.1 + Redpanda Community License** y por tanto no es base
  para Globant.
- **Debezium** (ya en esta KB desde pases anteriores) es el conector que alimenta todo lo anterior
  — y ahora, por fin, el bus al que conecta está **nombrado** en esta KB.

**El entregable que cierra la receta, y es el que diferencia la propuesta: la batería de dos
inquilinos.** En CI, no en un documento:
1. Provisionar **inquilino A** y **inquilino B** desde cero.
2. Sembrar en cada uno un **canario único** (una cadena improbable en un documento, un registro y
   un nombre de campo).
3. Consultar **como A** — por el canario de B, por *embedding* semánticamente cercano al de B, y
   con el `tenant_id` **ausente** (debe fallar cerrado, no devolver todo).
4. Repetir **contra la caché** y **contra la telemetría**: buscar el canario de B en trazas,
   métricas, *prompts* registrados y logs del gateway. *«Control planes frequently leak data
   through analytics rather than core CRUD paths»* — este paso es el que encuentra eso.
5. Fallar el build si cualquier canario cruza. **Esta batería es el artefacto que se le entrega al
   equipo de seguridad del cliente**, y es lo único de toda la receta que prueba algo.

---

## Receta 45 — Convertir «multi-empresa» en multi-inquilino sin forkear el ERP (added twenty-second pass, 2026-11-24)

**El problema, que aparece en la primera reunión y casi siempre mal nombrado:** el cliente dice
«nuestro ERP ya es multi-tenant» y lo que tiene es **multi-empresa** — varias entidades legales
dentro de un mismo inquilino, con plan de cuentas compartido y usuarios que *pueden* configurarse
para ver otra entidad. Para contabilidad consolidada está bien. **Para servir a clientes que no
deben verse, no lo es.**

**El guion de la conversación, en dos preguntas que no se pueden responder con un diagrama:**
1. *¿Existe alguna ruta de configuración por la que un usuario de la empresa A pueda ver datos de
   la B?* Si la respuesta es «sí, pero no la usamos», es **multi-empresa**.
2. *¿El aislamiento es por base de datos, por esquema o por fila?* Si es por fila **sin RLS
   forzada**, el aislamiento vive en el código de la aplicación — y el agente es código nuevo que
   no pasó por esas comprobaciones.

**El patrón, sin tocar el ERP** (sigue la regla de la Receta 1: *agent-enable, no forkear*):

1. **El ERP no se modifica.** Se le pone delante la capa de identidad del plano 1 de la Receta 44,
   y el `tenant_id` sale **del token**.
2. **Un índice por inquilino, no un índice filtrado.** La recuperación se hace sobre partición
   propia (`partition_key` / `is_tenant` / *namespace*), porque un filtro olvidado en un endpoint
   nuevo **no se nota**: devuelve resultados plausibles. Es el fallo más caro de encontrar en
   producción, porque no hay excepción ni log.
3. **Una credencial del ERP por inquilino**, custodiada en [openbao/openbao](https://github.com/openbao/openbao)
   (**MPL-2.0** — copyleft débil, por fichero: usable, pero si se modifica OpenBao hay que
   publicar ese fichero; **conviene decírselo al cliente antes**, no después). El agente **nunca**
   tiene una credencial que alcance a dos inquilinos.
4. **Si el aislamiento real es por instancia** (lo normal en Odoo/ERPNext/Dolibarr para clientes
   mutuamente invisibles), entonces el presupuesto debe decir **N credenciales, N índices, N
   presupuestos** y **una sola** capa de agente. Esa frase, dicha en la semana 1, es la diferencia
   entre un proyecto rentable y uno que descubre la multiplicación en la semana 10.
5. **La batería de dos inquilinos de la Receta 44 es el criterio de aceptación**, no un extra.

**Anti-patrón de este pase, observado en la evidencia:** elegir la extensión de multi-tenencia más
recomendada del ecosistema (`p2-inc/keycloak-orgs`) sin leer su `COPYING` — es **ELv2**, viene de
**AGPL-3.0** y duplica algo que el core **Apache-2.0** de Keycloak ya trae
(`OrganizationModel.java`). **Octavo caso de esta rotación en el que la trampa venía recomendada
por documentación adyacente al propio proyecto.**

## Receta 46 — Darle al agente una identidad de remitente **revocable**: subdominio, selector propio y alineación DMARC (added twenty-third pass, 2026-11-24)

**El problema que resuelve, y es el modo de fallo más común de esta capa.** El agente manda correo a
través de una plataforma y la plataforma **firma DKIM con su propio dominio**. DKIM «pasa», el
cliente ve `dkim=pass` en las cabeceras y da el visto bueno — pero **DMARC falla igualmente**,
porque DMARC no exige que DKIM pase: exige que **el dominio que firma esté alineado con el dominio
del `From:`**. El síntoma es un correo que se entrega a veces y en otras bandejas va a spam sin
error visible. *(Patrón descrito en fuentes de proveedor, secundarias; el mecanismo de alineación es
el del estándar.)*

**Piezas, todas verificadas el 2026-11-24 y todas permisivas:**

| Papel | Pieza | Licencia |
|---|---|---|
| Emisión + autenticación integrada | [mjl-/mox](https://github.com/mjl-/mox) | **MIT** |
| Alternativa customizable en la ruta del mensaje | [apache/james-project](https://github.com/apache/james-project) (*mailets*) | **Apache-2.0** |
| Verificación de lo que se firmó | [postalsys/mailauth](https://github.com/postalsys/mailauth) (SPF/DKIM/DMARC/ARC/BIMI) | **MIT** (por registro) |
| Sellado ARC si hay reenvío | [emersion/go-msgauth](https://github.com/emersion/go-msgauth) | **MIT** |
| Puerta de preproducción | [axllent/mailpit](https://github.com/axllent/mailpit) | **MIT** |
| Bucle de evidencia | [domainaware/parsedmarc](https://github.com/domainaware/parsedmarc) | **Apache-2.0** |

### Paso 1 — Un subdominio para el agente, nunca el dominio raíz del cliente

El agente manda desde **`agentes.cliente.com`**, no desde `cliente.com`. Motivo operativo, no
estético: **la reputación de envío y la política DMARC se aíslan**, de modo que un agente que se
equivoca en volumen no arrastra el correo de nómina, facturación y dirección. Es el equivalente, en
este canal, del aislamiento que la Receta 44 construye por inquilino.

### Paso 2 — Un selector DKIM **por agente**, que es lo que hace la identidad revocable

El registro vive en `<selector>._domainkey.agentes.cliente.com`. **Un selector por agente** (no uno
por empresa) convierte tres operaciones imposibles en operaciones de DNS:

- **rotar** la clave de un agente sin tocar a los demás;
- **revocar** un agente comprometido **retirando un único registro TXT**, en minutos y sin desplegar;
- **atribuir** un mensaje a un agente concreto a partir de la cabecera `DKIM-Signature`, que es
  justamente lo que pide una auditoría posterior.

**Esto cierra, para el canal de correo, lo que el pase veinte dejó abierto en el ciclo de vida:** la
baja del agente deja de depender de que alguien se acuerde de desactivar una credencial compartida.

### Paso 3 — Delegación, si la plataforma es de un tercero

Si firma un proveedor, hay que exigir **delegación DKIM**: el proveedor firma **bajo el dominio del
cliente** con **su propio selector** (el cliente publica el TXT o un `CNAME` al del proveedor).
**Pregunta de *due diligence* para el proveedor, textual:** *¿con qué `d=` sale la firma?* Si la
respuesta es el dominio del proveedor, **DMARC no alineará** y la propuesta tiene un defecto antes
de empezar.

### Paso 4 — Afirmar la alineación en un test, no comprobarla a ojo

En CI, el agente manda contra **Mailpit** (tiene API, por eso está aquí y no MailHog) y el test
**afirma sobre el mensaje capturado**: que existe `DKIM-Signature` con el `d=` esperado, que el
`From:` está alineado con ese `d=`, y —si es correo de marketing— que están las cabeceras
`List-Unsubscribe` y `List-Unsubscribe-Post` de **RFC 8058**. `mailauth` da el veredicto de las tres
capas en una sola invocación. **Es un test de unidad, no una revisión manual**, y es lo que impide
que una migración de proveedor rompa la alineación en silencio.

### Paso 5 — El bucle, que es lo que convierte la política en progresión

`parsedmarc` ingiere los informes **agregados (RFC 9990)** y los de **fallo (RFC 9991)** y responde
la única pregunta que permite endurecer la política sin cortar correo legítimo: *¿qué fuentes mandan
en mi nombre y cuáles no alinean?* **Y aquí el cambio de 2026 que casi nadie ha cableado todavía:
`pct` ya no existe en RFC 9989** — la progresión se expresa con el indicador binario **`t=y` →
`t=n`**, no con un porcentaje. *(Secundario: las RFC no se pudieron leer en primario desde esta
sesión.)* Una propuesta que documente la rampa con `pct` está describiendo el estándar anterior.

---

## Receta 47 — Sustituir OpenARC por `go-msgauth` cuando el cliente reenvía correo o tiene listas (added twenty-third pass, 2026-11-24)

**Cuándo aplica, y es más frecuente de lo que parece.** En cuanto el correo del agente pasa por un
reenvío (`alias`, `@grupo`, una lista de distribución, un buzón compartido que redirige), **SPF se
rompe por diseño** —el salto siguiente ve la IP del reenviador, no la del emisor— y DMARC puede
fallar aunque todo estuviera bien configurado en origen. **ARC** (`Authentication-Results` sellado en
cadena) es el mecanismo que preserva el veredicto original a través de los saltos.

**El problema:** la implementación de referencia, **OpenARC**, está **sin un commit desde el
2024-04-19** (150 ★, **no archivada**, medido en la API el 2026-11-24), y la otra biblioteca del
nicho, `ValiMail/authentication-headers`, lleva **desde 2024-06-24**. Proponer ARC sobre OpenARC es
proponer una dependencia parada de dos años y medio en la ruta de entrega del cliente.

**La sustitución, verificada:**

1. **Sellar y verificar con [emersion/go-msgauth](https://github.com/emersion/go-msgauth)** (**MIT**,
   231 ★, último push **2026-11-06**): implementa **DKIM, DMARC, `Authentication-Results` y ARC** en
   Go, y es la única pieza de la capa con mantenimiento del mes en curso.
2. **Verificar de forma independiente con [postalsys/mailauth](https://github.com/postalsys/mailauth)**
   (**MIT**), que evalúa la cadena ARC completa además de SPF/DKIM/DMARC. **Dos implementaciones
   distintas sobre el mismo mensaje**: si discrepan, el fallo está en el sellado, no en el criterio.
3. **Si el cliente ya corre rspamd** ([rspamd/rspamd](https://github.com/rspamd/rspamd),
   **Apache-2.0** leída byte a byte), **ya tiene firma y verificación ARC en producción** y no hace
   falta añadir un *milter* nuevo — **un componente, dos trabajos**, el mismo patrón que el pase
   dieciséis registró con OPA.

**El orden de los *milter* importa y es una fuente de error documentada:** con reenvío y sellado, la
discusión del propio *tracker* de OpenARC sostiene que **OpenDMARC debe ir antes que OpenARC**; una
guía de 2026 afirma lo contrario. *Conflicto declarado, no promediado* — y es un argumento más para
resolverlo en una sola biblioteca mantenida en vez de en una cadena de *milters*.

---

## Receta 48 — El dossier del remitente: la evidencia que se factura cuando el agente manda correo (added twenty-third pass, 2026-11-24)

**La tesis de esta flota, aplicada al canal:** lo que el cliente compra no es el modelo, es la
**evidencia** de que el canal está bajo control. En energía fue el expediente tarifario; en
cumplimiento, OSCAL; aquí es el **dossier del remitente**, y se construye con piezas permisivas.

| Sección del dossier | Cómo se produce | Pieza |
|---|---|---|
| **Inventario de remitentes** | Toda fuente que manda en nombre del dominio, con su veredicto de alineación | `parsedmarc` (**Apache-2.0**) sobre informes **RFC 9990** |
| **Estado de las capas** | SPF, DKIM, DMARC, ARC y BIMI de cada dominio y subdominio, con fecha | `mailauth` (**MIT**) |
| **Política y rampa** | Estado `t=y`/`t=n` **de RFC 9989** y fecha de endurecimiento — **no `pct`, que se eliminó** | DNS + `parsedmarc` |
| **Transporte** | MTA-STS en `enforce` y TLS-RPT publicado | [Snawoot/postfix-mta-sts-resolver](https://github.com/Snawoot/postfix-mta-sts-resolver) (**MIT**) |
| **Conformidad de baja** | `List-Unsubscribe` + `List-Unsubscribe-Post` (**RFC 8058**) presentes y **funcionando**, afirmado en test | `mailpit` (**MIT**) en CI |
| **Matriz de consentimiento por región** | Qué base legal ampara cada envío **por país de destino**, no por país del cliente | `intel/market.md`, subsecciones de este pase |
| **Atribución por agente** | Qué agente firmó qué mensaje, vía selector DKIM | Receta 46, paso 2 |

**Las dos métricas que el cliente no pide y siempre nota** —el mismo par que el pase veintiuno
identificó para voz—: **la tasa de queja por spam (umbral citado: < 0,3 %)** y **el tiempo real
hasta que una baja surte efecto** (las fuentes dan **2 días** y **48 horas** para Google/Yahoo, y
en Brasil **1 día**, **15 días** o «sin plazo fijo» según la fuente: *conflicto declarado*). Ambas
se miden desde el primer día o se descubren cuando el dominio ya está quemado.

> **Y la frase para la semana 1 de una venta, que sale medida de este pase:** *el estándar de este
> canal se reescribió en mayo de 2026 y la implementación de referencia que casi todos despliegan es
> anterior a la reescritura.* **El trabajo no es «configurar DMARC»: es poner al día un canal cuya
> norma cambió y cuya base de código no.**

## Receta 49 — El agente sella, la persona firma: la arquitectura que el Reglamento obliga y ningún listado dibuja (added twenty-fourth pass, 2026-11-24)

**Problema.** El cliente pide «que el agente firme los contratos». Si se le da el certificado de
firma de una persona a un proceso automático, el entregable queda con un **defecto de atribución
de voluntad** que es lo primero que busca un abogado contrario. Si no se le da nada, el agente no
puede cerrar nada y el proyecto no tiene valor.

**La salida está en el propio Reglamento (UE) 910/2014:** el agente no firma, **sella**. El sello
electrónico cualificado pertenece a una **persona jurídica**, acredita **origen e integridad** y
**es automatizable por diseño** (Arts. 35–40); la **firma** cualificada pertenece a una **persona
física** y acredita además **voluntad**, que no es delegable (Art. 25 y ss.).

**Montaje permisivo, pieza por pieza (todo verificado el 2026-11-24, licencia byte a byte):**

| Paso | Pieza | Licencia | Por qué ésta |
|---|---|---|---|
| 1. CA que emite el certificado de **sello** de la persona jurídica | [Keyfactor/ejbca-ce](https://github.com/Keyfactor/ejbca-ce) | LGPL-2.1 | La única CA libre de grado empresarial del catálogo. Si la PKI es interna y **no** tiene que ser cualificada, [smallstep/certificates](https://github.com/smallstep/certificates) (**Apache-2.0**) es más barata de operar. |
| 2. **El sello**, en servidor, con la clave en HSM y **sin humano** | [Keyfactor/signserver-ce](https://github.com/Keyfactor/signserver-ce) | LGPL-2.1 | Es literalmente la implementación del acto «sellar». **Aquí va el agente, y sólo aquí.** |
| 3. Borde físico de la clave | [OpenSC/OpenSC](https://github.com/OpenSC/OpenSC) | LGPL-2.1 | PKCS#11 hacia el token/HSM. |
| 4. Sello de **tiempo** RFC 3161 | [kakwa/uts-server](https://github.com/kakwa/uts-server) | **MIT** | Sin TSA no hay PAdES-LTA ni prueba de *cuándo*. Única TSA permisiva independiente del catálogo. |
| 5. Producir el PDF firmado (PAdES) | [MatthiasValvekens/pyHanko](https://github.com/MatthiasValvekens/pyHanko) | **MIT** | Ruta permisiva completa a PAdES, con PKCS#11. Su README dice *beta*; recibió commit el 2026-11-23. |
| 6. **Validar** contra las listas de confianza y hacer el *augmentation* a LTA | [esig/dss](https://github.com/esig/dss) | LGPL-2.1 | **No tiene sustituto permisivo.** Es la biblioteca de la Comisión y la única que valida contra *trusted lists*. Se enlaza dinámicamente: la LGPL-2.1 no contamina el producto, **decide el empaquetado**. |
| 7. La **puerta humana**, en el servidor y no en el *prompt* | plano de referencia: [varops/signed-md](https://github.com/varops/signed-md) | AGPL-3.0 (**no se embebe**) | Se copia el **diseño**, no el código: plantilla que un agente redacta entra como *pending*; **sólo una persona la aprueba**; el agente sólo puede enviar **la revisión exacta que la persona vio**. |

**Cómo se cablea (y el orden importa).**

1. El agente redacta en Markdown y crea un borrador; el **servidor** valida el borrador contra los
   límites de la plantilla (importes mínimos, plazos permitidos). *Los límites viven en el
   servidor: un límite en el prompt es una sugerencia.*
2. El borrador queda **pendiente**. Una persona lo aprueba en la UI, no por API.
3. Al enviar, el servidor comprueba que el hash de la revisión es **el mismo** que el aprobado.
4. La firma de la contraparte (persona física) se recoge por el flujo normal.
5. **El agente sella el resultado** con el certificado de la persona jurídica vía SignServer, le
   pone sello de tiempo RFC 3161 y lo lleva a PAdES-LTA con DSS.

**Lo que esta receta NO te da, y hay que decirlo en la propuesta:** la condición de
**cualificado** la da el certificado de un **QTSP** del *trusted list* europeo. **Ninguna
biblioteca de esta lista la suministra, y ninguna puede.** El software produce la estructura
correcta; la cualificación se compra. Prometer «firma cualificada» entregando sólo estas piezas es
el error más caro de la capa.

---

## Receta 50 — El mismo agente, dos dossieres de evidencia: certificado en la UE, rastro de auditoría en EE. UU. (added twenty-fourth pass, 2026-11-24)

**Problema.** Un cliente multinacional firma con el mismo agente en Madrid y en Chicago, y cree
que el entregable es el mismo. No lo es, y **no por tecnología sino por dónde pone la ley la
carga de la prueba**.

- **UE (eIDAS):** hay **niveles** (SES / AES / QES) y hay **listas de confianza**. La prueba es el
  **certificado** y su cadena. Lo que se audita es *de quién es la clave*.
- **EE. UU. (ESIGN + UETA):** **un solo nivel**, neutral tecnológicamente, **sin nivel cualificado
  y sin lista de confianza**. 49 estados con UETA y Nueva York con su propia **ESRA**. Lo que se
  prueba son cuatro cosas: **intención, consentimiento, asociación y retención**. Lo que se audita
  es *el rastro*. *(Nivel resumen: fuentes de proveedores; el texto de ESIGN/UETA no se leyó en
  primario.)*

**Entregable, y es lo que se factura distinto en cada continente:**

| | Dossier UE | Dossier EE. UU. |
|---|---|---|
| Artefacto central | PDF **PAdES-LTA** + cadena del certificado | **Registro de eventos** firmado y encadenado por hash |
| Pieza que lo produce | [esig/dss](https://github.com/esig/dss) (LGPL-2.1) para validar y augmentar | [kakwa/uts-server](https://github.com/kakwa/uts-server) (MIT) + hash chain propio |
| Prueba de *cuándo* | Sello RFC 3161 incrustado en la firma | Sello RFC 3161 sobre cada evento del rastro |
| Prueba de *quién* | Certificado de QTSP en *trusted list* | **No hay certificado que valga de por sí**: identificación + consentimiento registrados |
| Prueba de *voluntad* | Firma de persona física (nunca el agente) | Evidencia de **intención** y de que vio el documento |
| Lo que **no** sirve | Un rastro de auditoría sin certificado, para un acto que exija QES | Un certificado cualificado, que ningún estatuto reconoce como nivel |

**La inversión comercial, dicha en una frase:** **en la UE se vende el certificado y la lista de
confianza; en EE. UU. se vende el rastro de auditoría.** El agente puede ser el mismo binario; el
dossier no. Un *engagement* que entregue el dossier europeo en EE. UU. entrega algo que nadie
pidió, y al revés entrega algo que no basta.

---

## Receta 51 — La matriz de divulgación por tipo de salida: Art. 50 del AI Act vence el 2026-12-02 (added twenty-fourth pass, 2026-11-24)

**Problema.** El Art. 50(2) del AI Act obliga a marcar la salida sintética en **formato legible
por máquina**. Es aplicable desde el **2026-08-02**, con transición hasta el **2026-12-02** para
sistemas ya en el mercado (*AI Omnibus*). **Dentro de ocho días** desde este pase. Y la respuesta
habitual —«usamos C2PA»— **no cubre el caso más común de un agente empresarial, que es texto**.

**El Reglamento es neutral tecnológicamente y NO nombra C2PA**; el Código de Buenas Prácticas de
transparencia (publicado el **2026-06-10**, voluntario) lo cita como ejemplo. *(Nivel resumen.)*

**La matriz, que es el entregable:**

| Tipo de salida del agente | Mecanismo que sí aplica | Pieza | Licencia |
|---|---|---|---|
| Imagen, vídeo, PDF, audio | Manifiesto **C2PA** incrustado | [contentauth/c2patool](https://github.com/contentauth/c2patool) en el pipeline; [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) si hay que embeber | **MIT** |
| **Texto plano** (correo, informe, ticket, contrato redactado) | **C2PA no sirve**: el manifiesto vive en el fichero. Hace falta marca de agua en el muestreo | [google-deepmind/synthid-text](https://github.com/google-deepmind/synthid-text) | **Apache-2.0** |
| Verificación por el receptor (navegador) | Lectura del manifiesto | [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | **MIT** |
| Cualquiera, cuando el manifiesto se cae | **Almacén de manifiestos del lado servidor** + hash de la salida | construcción propia | — |

**Los dos agujeros que hay que declarar al cliente, no esconder:**

1. **Los manifiestos C2PA se desprenden.** Editores y CDN de redes sociales los eliminan. Por eso
   la fila 4: la prueba tiene que existir **también** del lado del servidor, indexada por hash, o
   la divulgación desaparece justo cuando hace falta.
2. **El rótulo visible y la marca legible por máquina son obligaciones distintas.** Un pie de foto
   «generado con IA» satisface el deber de divulgación de *deepfake* del **implementador**, y **no**
   satisface el deber de marcado legible por máquina del **proveedor**. Cumplir uno y creer que se
   cumplieron los dos es el error de lectura más frecuente del Art. 50.

---

## Receta 52 — Firmar para Brasil sin heredar un repositorio de 2018: la única ruta permisiva a ICP-Brasil (added twenty-fourth pass, 2026-11-24)

**Problema.** Brasil es el único país de LATAM con una PKI nacional obligatoria
(**MP 2.200-2/2001**, raíz gestionada por el **ITI**) y con tres niveles legales de firma
(**Lei 14.063/2020**: simple, avanzada y **cualificada**, y sólo la cualificada usa certificado
ICP-Brasil y recibe la presunción del art. 10 §1 de la MP). Y la primera recomendación de
cualquier búsqueda —la organización **OpenICP-BR**— **no recibe un commit desde 2018**.

**La ruta, en orden de preferencia y con la licencia medida:**

1. **Política y formatos: [demoiselle/signer](https://github.com/demoiselle/signer) (LGPL-3.0, último commit 2026-09-04).** Es del **SERPRO**, empresa pública federal; implementa CAdES, XAdES y PAdES **según las políticas del ITI**, que es la parte que no se puede deducir de la norma. **Es la autoridad.** LGPL-3.0: se enlaza, no se absorbe.
2. **Si hace falta permisivo: [junior9283/assinador-icp-brasil](https://github.com/junior9283/assinador-icp-brasil) (MIT, 2026-10-10).** PAdES **AD-RB/AD-RT** con certificados **A1**. **El único firmador ICP-Brasil permisivo y vivo que este pase encontró.** Riesgo que se declara en la propuesta: **un solo mantenedor**. Se usa como **referencia de implementación** de los perfiles AD-RB/AD-RT, no como dependencia crítica sin fork propio.
3. **Lo que NO se usa, y conviene decirlo antes de que lo proponga el cliente:** `OpenICP-BR/libICP` (AGPL-3.0, **2018-09-24**), `OpenICP-BR/wxApp` (AGPL-3.0, **2018-07-11**) y `OpenICP-BR/ktLib` (**sin fichero de licencia**, **2018-11-05**). El tercero es inusable por licencia **además** de estar muerto: sin licencia son **todos los derechos reservados**.
4. **El puente a Europa, si el cliente es multinacional:** los formatos son los mismos (CAdES/XAdES/PAdES), así que **`esig/dss` valida un documento brasileño** en estructura — pero **no** contra la *trusted list* europea, porque ICP-Brasil no está en ella. **El formato viaja; la confianza no.** Esto es exactamente lo que hay que explicar cuando un cliente supone que «firma digital» es una sola cosa en los dos lados del Atlántico.

---

## Receta 53 — El límite de la contraparte: un agente que sabe **con quién** no se puede operar, incluso cuando no está en ninguna lista

> **Añadida en el vigesimoquinto pase, 2026-11-24.** Todos los repos nombrados abajo se verificaron
> ese día: existencia por GET, **licencia leída del fichero `LICENSE`** vía
> `raw.githubusercontent.com`, y estrellas y bandera `archived` leídas del HTML de `github.com`.

### El problema que resuelve, y por qué el proveedor que el cliente ya paga no lo resuelve

El cliente ya tiene screening de sanciones: casi todos lo tienen. Lo que no tiene es la respuesta a
**la regla del 50 % de OFAC** — *una entidad participada en **50 % o más en agregado** por partes
sancionadas **está bloqueada aunque no aparezca en ninguna lista***.

De ahí sale la única frase que hace falta para vender esto, y no menciona IA:

> **El conjunto de contrapartes que no te está permitido tocar es estrictamente mayor que la unión
> de todas las listas publicadas. La diferencia sólo se calcula recorriendo el grafo de
> titularidad.**

Y el segundo problema, que es el que pierde auditorías: **la decisión de hoy hay que poder
reconstruirla en seis meses con la lista que estaba vigente ese día.** La SDN de OFAC se actualiza
**varias veces por semana sin calendario fijo**; la **BIS Entity List y la SDN más que se
duplicaron entre 2020 y el 3T de 2026**. Un *screenshot* no es evidencia.

### La restricción de diseño que hay que fijar antes de la primera línea de código

**El dominio de la decisión no es booleano.** China opera **dos listas con efectos distintos**:
lista de control = **prohibición**; ***watch list*** = **revisión caso por caso más estricta**, que
**no es un bloqueo**. Y su **artículo 26** permite la **baja** de la *watch list*, de modo que **un
bloqueo cacheado también caduca**. México publica el **69-B en cuatro estados** —*presunto*,
*definitivo*, *desvirtuado*, **sentencia favorable** (= absuelto por un tribunal)—.

```
decision ∈ { permitir, ESCALAR, prohibir }        ← nunca { true, false }
evidencia = (lista, versión, fecha, estado_en_la_lista, ruta_de_titularidad)
```

Si este tipo se modela mal al principio, **bloquear a un contribuyente exonerado judicialmente** es
el resultado por defecto, y el daño lo causa el cliente.

### Qué se compone, todo verificado el 2026-11-24

```
  ┌─ LISTAS OFICIALES ──────────────────────────────────────────────────────────┐
  │  moov-io/watchman            Apache-2.0  527★   US CSL (incl. BIS Entity   │
  │   ↳ PIN a tagged release                        List), OFAC, EU CSL,       │
  │                                                 UK CSL, FinCEN 311         │
  └───────────────────────────────┬─────────────────────────────────────────────┘
                                  │  ingesta FECHADA y versionada
  ┌─ IDENTIDAD Y TITULARIDAD ─────▼─────────────────────────────────────────────┐
  │  GLEIF LEI API      CC0, sin auth   api.gleif.org/api/v1                    │
  │                                     → relaciones corporativas = la ARISTA   │
  │  openownership/data-standard (BODS v0.4)   Apache-2.0 (esquema) 85★         │
  │  openownership/register-ingester-psc       Apache-2.0  (UK PSC)             │
  │  opensupplyhub/open-supply-hub             MIT  23★  (instalación física)   │
  └───────────────────────────────┬─────────────────────────────────────────────┘
                                  │
  ┌─ MODELO, RESOLUCIÓN Y CÁLCULO ▼─────────────────────────────────────────────┐
  │  opensanctions/followthemoney   MIT  122★   modelo (ownership relations)    │
  │  opensanctions/nomenklatura     MIT  274★   Resolver: igual/distinto/       │
  │                                             SIN DECIDIR + transitividad     │
  │  opensanctions/rigour           MIT   74★   nombres, países, IDs fiscales   │
  │  opensanctions/countrynames     MIT         jurisdicción → ISO-2            │
  │  opensanctions/datapatch        MIT         overrides manuales del cliente  │
  │  ── cálculo propio: titularidad agregada ≥50 % sobre el grafo ──            │
  └───────────────────────────────┬─────────────────────────────────────────────┘
                                  │
  ┌─ SERVICIO Y EVIDENCIA ────────▼─────────────────────────────────────────────┐
  │  opensanctions/yente       MIT  189★   API de casado, on-prem "appliance"   │
  │   ↳ ⚠️ requiere LICENCIA DE DATOS para uso comercial                        │
  │  openownership/lib-cove-bods  AGPL-3.0  → SERVICIO SEPARADO del cliente     │
  │  artefactual/archivematica    AGPL-3.0  528★  → preservación de la decisión │
  └───────────────────────────────┬─────────────────────────────────────────────┘
                                  │
  ┌─ CAPA DE AGENTE — MIT/Apache, repo aparte, IP de Globant ───────────────────┐
  │  explica la ruta de titularidad · reconcilia estados · redacta el memo ·    │
  │  escala a humano el estado SIN DECIDIR · reverifica por ventana de frescura │
  └─────────────────────────────────────────────────────────────────────────────┘
```

### Orden de construcción — y el orden **es** el entregable

1. **Semana 1-2 — el tipo de la decisión y el modelo de evidencia.** `followthemoney` como esquema;
   `{permitir, escalar, prohibir}` + `(lista, versión, fecha, estado, ruta)` como registro. **Nada
   de IA todavía.** Si el cliente no firma este tipo, el resto no importa.
2. **Semana 2-4 — listas e ingesta fechada.** `moov-io/watchman` en una **tagged release** dentro
   del perímetro del cliente. Cada ingesta guarda **la lista completa con su fecha**, no un *diff*.
   Hito: *reproducir la decisión de una fecha pasada*.
3. **Semana 4-7 — el grafo y el cálculo del 50 %.** `GLEIF` (relaciones corporativas) + `BODS`
   sobre registros que publican (**UK PSC**) + `nomenklatura` para resolver entidades.
   **El entregable es el camino**: «bloqueada porque A posee 30 % y B posee 25 %, ambos designados,
   agregado 55 %». Sin el camino es una afirmación, no un control.
4. **Semana 7-9 — la cola humana.** El estado **sin decidir** de `nomenklatura` convertido en flujo
   de revisión con SLA. Aquí el agente **redacta** y **no decide**.
5. **Semana 9-10 — frescura y reverificación.** Ventana declarada (días, no trimestres) y
   reverificación **en los dos sentidos**: expiran las autorizaciones **y los bloqueos**
   (artículo 26 chino; *desvirtuado* / *sentencia favorable* en el 69-B mexicano).
6. **Semana 10-12 — preservación.** La decisión y su evidencia a `Archivematica` o al WORM que el
   cliente ya tenga. **Esto es lo que se audita.**

### Postura de licencia — y aquí el presupuesto se parte en dos, que es lo nuevo de esta receta

| Pieza | Licencia | Quién la paga y quién la posee |
|---|---|---|
| `watchman`, `followthemoney`, `nomenklatura`, `rigour`, `countrynames`, `datapatch`, `yente` (código), BODS **esquema**, `register-ingester-psc`, `visualisation-tool`, `open-supply-hub` | **Apache-2.0 / MIT** | Globant construye, **la integración es IP de Globant** |
| **GLEIF / LEI** | **CC0** (datos), API gratuita sin autenticación | Nadie. Es el único insumo global **sin coste ni licencia** |
| **Listas de gobierno** (OFAC, BIS, EU CSL, UK CSL, SAT 69-B, CEIS/CNEP) | Publicación oficial | Nadie. **Vía `watchman` no hay licenciante comercial en el camino** |
| **Datos de OpenSanctions** (PEP, agregados, cobertura global) | **CC BY-NC 4.0** → **uso comercial = licencia de pago** | **El cliente firma con OpenSanctions.** No es un coste de Globant y no se puede absorber |
| `lib-cove-bods`, `bodspipelines`, `bods-gleif-pipeline` | **AGPL-3.0** | **Servicio separado que opera el cliente.** No enlazar en el *pipeline* propio |
| `Archivematica` | **AGPL-3.0** | Despliegue del cliente, integración por API |

**La trampa que hay que decir en voz alta en la primera reunión.** `opensanctions/opensanctions`
lleva **badge MIT** y su `COPYRIGHT.md` parte el repo en **tres**: código **MIT**, datos
**CC BY-NC 4.0** (con **derechos de base de datos** reclamados), y terceros bajo `datasets/` con
**ninguna licencia concedida y sin índice por fichero de cuáles son** — o sea, **no hay
comprobación programática posible** de qué es redistribuible. El *appliance* on-premise que ofrece
el README de `yente` **es legal sólo con licencia de datos**.

**Dónde empezar si el cliente no quiere firmar nada todavía:** `watchman` solo. Cubre listas
oficiales de EE. UU., UE y Reino Unido **sin ningún contrato de datos**, y es suficiente para
construir y demostrar los pasos 1, 2 y 6. La cobertura PEP/agregada se añade **cuando haya
presupuesto de datos**, no antes.

### Dimensionamiento y el hito que lo fija

**10-12 semanas** para una contraparte-maestra de un dominio (proveedores **o** clientes, no los
dos). **El hito que decide si el proyecto es real es el de la semana 2-4: reproducir una decisión
pasada con la lista de esa fecha.** Si eso no se puede, el resto es una demo.

### Qué decirle al cliente que son los límites

- **El agente no decide.** Propone, explica la ruta de titularidad y escala. El bloqueo lo firma
  una persona o una regla que el cliente aprobó. Un falso positivo **congela un pago a un cliente
  legítimo**; un falso negativo es una sanción. Los dos errores son caros y **no son simétricos**.
- **La cobertura no es global el día uno.** Es tan buena como los registros que publican. **En EMEA
  los registros de titularidad real están cerrados al público** desde la sentencia del TJUE
  (**WM y Sovim**, C-37/20 y C-601/20, 22-nov-2022), y **AMLD6 (Directiva (UE) 2024/1640)** los
  reconduce a un test de **interés legítimo**: el acceso hay que **tramitarlo**, no programarlo.
- **La clasificación aduanera no está aquí.** No se encontró base abierta verificada para HS/
  aranceles (ver el negativo medido en `repos/foundations.md`). Si el alcance la incluye, es
  desarrollo o un proveedor comercial.
- **Esto no es asesoramiento legal.** El entregable es **el control y su evidencia**; la
  interpretación de si una operación está permitida la firma el *compliance* del cliente.

### Anti-patrones de esta receta — cada uno observado en la evidencia de este pase

- **Hacer `LEFT JOIN` contra la SDN y llamarlo screening.** Omite por construcción todo lo que la
  regla del 50 % alcanza, que es precisamente lo que una autoridad va a mirar.
- **Modelar la decisión como booleano.** No puede representar la *watch list* china (escalar) ni los
  cuatro estados del 69-B mexicano. **Bloquea a un contribuyente con sentencia favorable.**
- **Cachear el bloqueo sin fecha de caducidad.** Las listas se mueven **en los dos sentidos**
  (artículo 26 chino, *desvirtuado*/*sentencia favorable* en México).
- **Asumir que el badge MIT cubre los datos.** Es el error que convierte un piloto exitoso en un
  problema contractual en *procurement*.
- **Enlazar `lib-cove-bods` (AGPL-3.0) en el *pipeline* que Globant quiere poseer.** La conformidad
  se comprueba **por frontera de proceso**, no por *import*.
- **Partir de `alephdata/aleph` porque tiene 2.500 ★.** Está en **`SUNSETTING`** desde su propio
  README y el mantenimiento **terminó tras diciembre de 2025**, **sin badge de archivado**. El
  sucesor vivo es `openaleph/openaleph` (MIT, 167 ★).
- **Depender de `opensanctions/zavod`** (archivado el 19-jul-2023). El código vive en
  `opensanctions/opensanctions/tree/main/zavod`. Igual con **`opensanctions/bods-ftm`** (archivado
  el 5-dic-2022) → `opensanctions/graph`.
- **Prometer CSDDD como urgencia 2026.** Tras **Omnibus I (Directiva (UE) 2026/470)** está **en
  vigor pero sin aplicarse a ninguna empresa**: transposición hasta **26-jul-2028**, aplicación en
  **2029**, ámbito reducido a **>5.000 empleados y 1.500 M€**.

## Receta 54 — El botón de parada del art. 14(4)(e), construido entero con licencias permisivas (added twenty-sixth pass, 2026-11-25)

**Problema del cliente.** «Nuestro comité de riesgos no aprueba el agente hasta que podamos
apagarlo. Para un cliente concreto, sin desplegar, en segundos, y con constancia de que estuvo
apagado.» Y a partir de dic-2027, si el caso de uso es de alto riesgo, **no es una preferencia:
el art. 14(4)(e) exige botón de parada con detención en estado seguro.**

**Qué NO hacer.** Construir un panel de control de agentes. Y no comprar Unleash Enterprise por
el RBAC: **hay vía permisiva para exactamente eso** (paso 2).

**La cadena, toda Apache-2.0 salvo donde se indica, y verificada en este pase:**

| # | Componente | Repo | Licencia | Función exacta |
|---|-----------|------|----------|----------------|
| 1 | Declaración de flags | [open-feature/spec](https://github.com/open-feature/spec) + [cli](https://github.com/open-feature/cli) | Apache-2.0 | Una capacidad del agente = un flag, con tipos generados. Neutral de proveedor: **el interruptor no queda atado a un SaaS.** |
| 2 | **Almacén + control de acceso** | [open-feature/open-feature-operator](https://github.com/open-feature/open-feature-operator) | Apache-2.0 | Flags como **CRD `FeatureFlag`** en Kubernetes. **Aquí está el truco de coste: el interruptor hereda el RBAC del clúster y el flujo de aprobación de GitOps — que es justo lo que Unleash cobra como Enterprise.** |
| 3 | Evaluación | [open-feature/flagd](https://github.com/open-feature/flagd) | Apache-2.0 | Demonio *sidecar*. Evalúa por contexto (inquilino, usuario, región). Sin núcleo de pago. |
| 4 | Transporte | [open-feature/protocol](https://github.com/open-feature/protocol) (OFREP) | Apache-2.0 | Protocolo de cable: cambiar de motor después sin tocar la aplicación. |
| 5 | Lectura desde el agente | [open-feature/mcp](https://github.com/open-feature/mcp) | Apache-2.0 | **Herramienta MCP `ofrep_flag_eval`: el agente consulta su propio interruptor. Y no puede accionarlo: el servidor no expone mutación.** |
| 6 | SDK del servicio | `open-feature/{go,js,java,python,dotnet}-sdk` | Apache-2.0 | 13 lenguajes. El mismo interruptor vale para el modelo en Python y el *core* en Java. |
| 7 | **El estado seguro** | `apache/camel` + `dapr/dapr-agents` (≥ v1.17) | Apache-2.0 | **La mitad que la capa de flags NO tiene.** Ver abajo. |
| 8 | Prueba de que funciona | [chaos-mesh/chaos-mesh](https://github.com/chaos-mesh/chaos-mesh) | Apache-2.0 | Inyecta el fallo y demuestra la degradación. El dossier, no la promesa. |

**El cableado, en el orden en que se construye:**

1. **Un flag por capacidad, no uno por agente.** `agent.invoice.autoapprove`,
   `agent.email.send`, `agent.ledger.write`. El art. 14(4)(e) habla de interrumpir *el sistema*;
   un comité real quiere apagar **la capacidad que le da miedo** sin perder las demás.
2. **`FeatureFlag` CRD vía el operador**, en el repo de GitOps del cliente. Quién puede cambiarlo
   = RBAC del clúster. Quién lo aprobó = el PR. **Rastro de auditoría y control de acceso sin
   licencia Enterprise.**
3. **flagd como *sidecar* del agente**, contexto de evaluación = `{tenant, user, region,
   capability}`. Reutiliza el sujeto de entitlement de la **Receta 16** (pase 7): el mismo sujeto
   que decide lo que el agente **puede leer** decide ahora lo que **puede seguir haciendo**.
4. **`ofrep_flag_eval` por MCP** para que el agente consulte el flag **antes de cada acción con
   efecto**, no al arrancar. Un flag leído al arranque no es un botón de parada: es una opción de
   despliegue.
5. **EL ESTADO SEGURO, y es el trabajo de verdad.** Apagar la capacidad a mitad de una
   transacción deja basura. Por cada capacidad hay que definir **qué significa parar bien**:
   ¿*rollback* de la escritura?, ¿*checkpoint* y cola para un humano?, ¿compensación? Se
   implementa donde vive la transacción, **no en el flag**: ruta de `apache/camel` con su paso de
   compensación, o `dapr-agents` con **versionado de *workflow* (exige ≥ v1.17, o un despliegue a
   media escritura corrompe la transacción** — hallazgo del octavo pase). **El flag dispara; la
   orquestación aterriza.**
6. **Probarlo con Chaos Mesh**, no razonarlo: apagar el flag con 50 transacciones en vuelo y
   medir cuántas quedaron en estado válido. **Ese número es el entregable para el comité.**

**Lo que se entrega.** Mapa capacidad ↔ flag ↔ inquilino ↔ **estado seguro**; el CRD en GitOps;
el *sidecar*; la herramienta MCP de sólo lectura; y el **informe de parada**: N transacciones en
vuelo, N en estado válido, tiempo desde el PR hasta el apagado efectivo.

**Lo que hay que decirle al cliente, y es la frase que vende la receta.** *Un estado seguro no es
lo mismo que detener la ejecución. Sin estado seguro definido, el botón de parada no tiene a qué
parar.* **Todo el open source de esta capa le da el botón; ninguno le da el estado seguro.** Eso
es el proyecto.

**Hueco declarado:** la **aplicación** del flag en el borde (que el *pod* no arranque si el flag
está apagado) la hacía `open-feature/watchman`, **MIT, archivado el 10-abr-2025 y declarado demo
por su propio README**. Hoy es trabajo de integración con base MIT reutilizable, **y hay que
cotizarlo como tal en lugar de prometer un componente que existe.**

---

## Receta 55 — Desplegar un modelo nuevo como se despliega un binario nuevo: canario con aborto automático (added twenty-sixth pass, 2026-11-25)

**Problema del cliente.** «Queremos cambiar el modelo del agente —o su *prompt*, o su conjunto de
herramientas— sin apostar la operación entera a que la evaluación de laboratorio se parezca a
producción.»

**El hallazgo que hace la receta barata.** Cambiar de modelo tiene **la misma forma** que cambiar
de binario: mover un 5% del tráfico, medir, promover o abortar. Y **el aborto automático ya está
construido, permisivo y maduro**:

| Componente | Repo | Licencia | ★ | Cuándo elegirlo |
|-----------|------|----------|---|-----------------|
| Flagger | [fluxcd/flagger](https://github.com/fluxcd/flagger) | Apache-2.0 | 5,4k | Cliente con **Flux**. **CNCF graduado.** CRD `Canary` **al lado** del `Deployment`: el menos invasivo, y **tiene *webhooks* pre-rollout — el punto de enganche para la compuerta de evaluación.** |
| Argo Rollouts | [argoproj/argo-rollouts](https://github.com/argoproj/argo-rollouts) | Apache-2.0 | 3,6k | Cliente con **Argo CD**. CRD `Rollout` con pasos ordenados y `AnalysisRun`; **al fallar el análisis aborta y devuelve el tráfico al ReplicaSet estable.** |

**El cableado.**

1. **El modelo/prompt/toolset va en un `Deployment` versionado**, no en una variable de entorno.
   Si no es un artefacto desplegable, no hay canario posible.
2. **`AnalysisRun` (Argo) o `metric` + umbral (Flagger) sobre métricas de AGENTE, no de HTTP.**
   Esto es **lo único que hay que construir**, y es donde está el valor:
   - **tasa de escalado a humano** (la mejor señal de regresión, y la más barata de instrumentar),
   - **coste por tarea completada** (ya cubierto en esta KB: OpenMeter/OpenCost, `metering` = 21),
   - **tasa de fallo de validación de esquema** (la compuerta de la Receta 49),
   - **latencia p95 por tarea**, no por *token*.
3. **Umbral de aborto, y aquí la regla del dominio:** un canario de binario aborta por errores 5xx;
   **un canario de agente casi nunca produce 5xx** — produce respuestas plausibles y peores. **Si
   la métrica no mide calidad, el canario promueve la regresión con la conciencia tranquila.**
4. **Doble llave con la Receta 54:** el canario es automático y gradual; el flag es manual e
   inmediato. **Son complementarios y hay que tener los dos:** el canario atrapa la degradación
   lenta que nadie está mirando; el flag atrapa el incidente que ya está pasando.
5. **Fallo hacia el modelo estable**, nunca hacia «sin agente», salvo que el estado seguro de la
   capacidad esté definido (Receta 54, paso 5).

**Aviso honesto para no vender humo.** Aplicar agentes **a decidir** la promoción del canario
—que un LLM razone sobre las métricas— es, a fecha de este pase, **una propuesta de opinión en
blogs, no práctica establecida.** La mecánica de umbrales es la que está probada. **La compuerta
agéntica se puede añadir como *webhook* pre-rollout de Flagger, y se presenta como piloto, no
como arquitectura.**

---

## Receta 56 — El respaldo humano del agente cuando las dos herramientas famosas están archivadas (added twenty-sixth pass, 2026-11-25)

**Problema del cliente.** «Si el agente se equivoca a las 3 de la mañana, ¿quién se entera, cómo
se le avisa, y quién investiga?» El art. 14 exige **supervisión humana efectiva**; una
supervisión sin guardia ni canal de aviso es una declaración, no un control.

**El dato que hay que llevar a la reunión antes de que lo pregunten.** Las dos respuestas
*self-hosted* que el cliente habrá leído **están archivadas**:
**`grafana-cold-storage/oncall`** (AGPL-3.0, 3,9k ★, **último commit 2026-03-24**, ruta oficial de salida =
Grafana Cloud **SaaS**) y **`Netflix/dispatch`** (Apache-2.0, 6,5k ★, **último commit
2025-09-02**). Fechas por `git log`, no por el banner — **el banner de OnCall dice 5-jun-2026 y
se equivoca en 73 días** (T98).

**La pila viable, verificada en este pase:**

| Capa | Repo | Licencia | ★ | Papel |
|------|------|----------|---|-------|
| Alertas y guardia | [keephq/keep](https://github.com/keephq/keep) | **MIT excepto `ee/`** | 12,6k | *AIOps and alert management.* **El superviviente.** `ee/` = **13 ficheros de 2.755**, sólo Auth0/AzureAD/Keycloak → **la build MIT es funcional; se pierde SSO empresarial.** |
| Enriquecimiento por reglas | [robusta-dev/robusta](https://github.com/robusta-dev/robusta) | MIT | 3,1k | Agrupación de alertas de Prometheus y remediación automática. MIT íntegro. |
| **Investigación agéntica** | [HolmesGPT/holmesgpt](https://github.com/HolmesGPT/holmesgpt) | **Apache-2.0** | 4,0k | **«SRE Agent», CNCF Sandbox.** Bucle agéntico sobre observabilidad en vivo. Lee alertas de **AlertManager/PagerDuty/OpsGenie/Jira** y escribe hallazgos de vuelta. |
| Corte automático | `resilience4j` (JVM, Apache-2.0) / [App-vNext/Polly](https://github.com/App-vNext/Polly) (.NET, **BSD-3-Clause**) | permisivas | — | *Circuit breaker* cuando el proveedor del modelo degrada **antes de que nadie mire**. |

**El cableado.**

1. **Lo que se instrumenta no es el agente: es su efecto.** Alertas sobre **tasa de escalado**,
   **coste por tarea**, **fallos de validación** y **profundidad de la cola de aprobación** de la
   Receta 17. Un agente «caído» es visible; un agente **que decide mal sigue respondiendo 200**.
2. **Keep como punto único de agregación**, por encima del Prometheus que el cliente ya tiene.
   **Ninguna pieza nueva en su catálogo.**
3. **HolmesGPT para la primera pasada de causa raíz**, con **dos restricciones que hay que poner
   por escrito en la propuesta:**
   - su README dice *«read-only access and respects RBAC»*, **y eso aplica a la telemetría**. El
     mismo README describe **abrir pull requests** vía la integración de GitHub. **Read-only sobre
     los datos, no sobre el repositorio** — desactivar esa integración o enrutarla por la cola de
     aprobación;
   - **el agente que investiga al agente no puede compartir su identidad.** Reutilizar el sujeto
     separado de la **Receta 16**: si el investigador hereda los permisos del investigado, el
     dossier no vale como evidencia ante un auditor.
4. **Circuit breaker en el proceso** (resilience4j / Polly) como última red: corta sin esperar a
   que la guardia conteste. **Polly es BSD-3 y .NET, que es el núcleo real de banca y seguros en
   LATAM y EMEA.**
5. **Si el cliente insiste en Dispatch:** su README invita a forkear y Apache-2.0 lo permite.
   **Cotizarlo como adopción de mantenimiento de un proyecto de 6,5k ★ sin aguas arriba**, no como
   reutilización. Es una respuesta legítima; lo que no es legítimo es el presupuesto que la
   presenta como gratis.


## Receta 57 — El expediente del cambio: evidencia con forma de art. 12 para un agente que cambia una configuración (added twenty-seventh pass, 2026-11-28)

**El problema.** Un agente propone cambiar una configuración. Para que el cambio sea defendible hace
falta responder cuatro preguntas **con artefactos, no con prosa**: *¿qué existía?*, *¿quién lo
aprobó?*, *¿cuál era el estado pretendido?* y *¿qué más se movió?*. El **art. 12 del AI Act** exige
registro **automático** durante todo el ciclo de vida y que permita identificar **modificaciones
sustanciales**; **SOX ITGC *program change*** exige lo mismo en NA con otro vocabulario. **Ninguna
plataforma de este plano produce ese expediente**, y el artefacto mejor documentado del mundo
(el *SOX Change Management Testing Agent* de Microsoft, FY26) **es cerrado**.

**Toda la cadena es permisiva y autoalojable.** Licencias leídas byte a byte el 2026-11-28.

| Pieza | Artefacto | Licencia | Por qué esta |
|---|---|---|---|
| Fuente de verdad (red) | [netbox-community/netbox](https://github.com/netbox-community/netbox) | **Apache-2.0** | 21.963 ★, forkeable y redistribuible |
| Fuente de verdad (activos de negocio) | [allegro/ralph](https://github.com/allegro/ralph) | **Apache-2.0** | **La única permisiva a escala**; rama `ng` |
| Estado pretendido | [nautobot/nautobot-app-golden-config](https://github.com/nautobot/nautobot-app-golden-config) | **Apache-2.0** (591 B, forma corta) | Sin *intended state*, «deriva» no tiene referencia |
| Lectura del agente | [netboxlabs/netbox-mcp-server](https://github.com/netboxlabs/netbox-mcp-server) | **Apache-2.0** | **Sólo lectura por diseño**, mantenido por el proveedor |
| Registro de aprobación | [runatlantis/atlantis](https://github.com/runatlantis/atlantis) | **Apache-2.0** | **La aprobación vive en el PR**: identidad, revisores y sello de tiempo ya existen |
| Motor declarativo | [opentofu/opentofu](https://github.com/opentofu/opentofu) | **MPL-2.0** | El `plan` **es** el diff del cambio |
| Prueba de deriva | [cresta/atlantis-drift-detection](https://github.com/cresta/atlantis-drift-detection) | **Apache-2.0** | Deriva **dentro de Atlantis**, sin herramienta nueva |
| Reconciliación multi-fuente | [nautobot/nautobot-app-ssot](https://github.com/nautobot/nautobot-app-ssot) | **Apache-2.0** | Cuando hay más de una «verdad» |

**Cómo se cablea.**

```
  ┌─ 1. LEER ────────────────────────────────────────────────┐
  │ agente → netbox-mcp-server (Apache-2.0)                  │
  │ CREDENCIAL: token de API NetBox de SÓLO LECTURA  ← control│
  │ (NO «el MCP es de sólo lectura» — eso es un default, T102)│
  └──────────────────────────────────────────────────────────┘
                      ↓ el agente PROPONE, no aplica
  ┌─ 2. PROPONER ────────────────────────────────────────────┐
  │ salida del agente = un PULL REQUEST de OpenTofu/Terraform│
  │ `tofu plan` = el diff, legible por una persona           │
  └──────────────────────────────────────────────────────────┘
                      ↓
  ┌─ 3. APROBAR (y aquí nace la evidencia) ──────────────────┐
  │ Atlantis: `atlantis apply` exige aprobación en el PR     │
  │ → QUIÉN aprobó, CUÁNDO, sobre QUÉ diff: ya es inmutable  │
  │ SoD: el que propone ≠ el que aprueba (ver Receta/pase 8) │
  └──────────────────────────────────────────────────────────┘
                      ↓
  ┌─ 4. PROBAR QUE NADA MÁS SE MOVIÓ ────────────────────────┐
  │ golden-config: estado pretendido vs real                 │
  │ atlantis-drift-detection: deriva fuera del PR = alerta   │
  └──────────────────────────────────────────────────────────┘
                      ↓
  ┌─ 5. EL EXPEDIENTE (lo que se factura) ───────────────────┐
  │ {ci_id, estado_antes, diff, pr_url, proponente,          │
  │  aprobador, timestamp_aprobación, intended_state,        │
  │  resultado_drift, needs_review[]}                        │
  └──────────────────────────────────────────────────────────┘
```

**Las cinco reglas que hacen que esto aguante una auditoría.**

1. **El control es el token, no la herramienta** (**T102**). La propuesta nunca debe decir «el MCP es
   de sólo lectura»: un auditor puede forkearlo en una tarde y los **dos forks permisivos ya
   existen**. Debe decir **«el token es de sólo lectura en el sistema de registro»**, porque **la
   negativa la emite NetBox**, no el adaptador.
2. **El agente propone, nunca aplica.** El verbo de escritura vive en Atlantis, detrás de una
   aprobación humana. Esto es lo que convierte el art. 14(4)(e) (pase 26) y el art. 12 en **un solo
   diseño** en vez de dos proyectos.
3. **Separación de funciones real:** el agente que propone **no** puede ser el que aprueba, y el
   token del agente **no** tiene permiso de `apply`. Es la regla del pase 8 aplicada a configuración
   en vez de a datos de negocio.
4. **El expediente se genera del PR, no del log del modelo.** El PR ya es inmutable, atribuible y
   sellado en el tiempo; el log del modelo no lo es. **Es la diferencia entre evidencia y telemetría.**
5. **`needs_review` obligatorio** en cualquier campo que el agente haya inferido (propósito del
   cambio, criticidad del CI, ventana aplicable). Nunca se emite una afirmación de cumplimiento
   generada por el modelo sin marca.

**Qué se le dice al cliente.** *«La plataforma y el registro de aprobación ya existen, son permisivos
y no te los vamos a cobrar. Lo que te falta —y lo que el art. 12 va a pedir con fecha— es el
expediente, y el método todavía no está normalizado (prEN 18229-1 e ISO/IEC DIS 24970 siguen en
borrador). Lo definimos nosotros y queda como tu formato de evidencia.»*

---

## Receta 58 — Cotizar la capa de agente de ServiceNow sin mentir: una tabla de decisión por **modelo de entrega** (added twenty-seventh pass, 2026-11-28)

**El problema.** ServiceNow es el ITSM que el README de esta KB nombra, y su capa de agentes abierta
**parece sana y no lo está**. Lo que un cliente (o un comercial) encuentra en GitHub en treinta
segundos es exactamente lo que no debe proponerse.

| Fila | ★ | Licencia **leída** | Realidad medida | Veredicto |
|---|---|---|---|---|
| [echelon-ai-labs/servicenow-mcp](https://github.com/echelon-ai-labs/servicenow-mcp) | **305** | MIT (1.076 B) | **Último commit 2025-10-03**, `pushed_at` dice 2026-04-26 → **7 meses de divergencia, ~14 meses dormido** | **NO proponer.** Es el primero que aparece buscando |
| [aartiq/servicenow-mcp](https://github.com/aartiq/servicenow-mcp) | 231 | **Elastic License 2.0** (4.751 B) — API decía `NOASSERTION` | Vivo. **Rebrand**: el repo es `servicenow-mcp`, la licencia concede «NowAIKit» | **Depende del contrato** → ver abajo |
| [Happy-Technologies-LLC/happy-platform-mcp](https://github.com/Happy-Technologies-LLC/happy-platform-mcp) | 56 | Apache-2.0 | Commit 2026-11-28 | **La mejor opción permisiva viva** |
| [jschuller/mcp-server-servicenow](https://github.com/jschuller/mcp-server-servicenow) | 28 | MIT | Commit 2026-11-24, *Table API + CMDB* | Viable |
| [turbot/steampipe-plugin-servicenow](https://github.com/turbot/steampipe-plugin-servicenow) | 4 | Apache-2.0 | Commit 2026-11-13 | **La vía de lectura más limpia: SQL sobre la CMDB, sin credencial de escritura** |

**La tabla de decisión, y es por CÓMO FACTURAMOS — no por qué hace el software (T103).**

```
¿Cómo entrega Globant este trabajo?
│
├─ Consultoría / staff aumentado, el cliente opera
│    → aartiq/servicenow-mcp (ELv2) ESTÁ PERMITIDO:
│      su cabecera autoriza EXPRESAMENTE «use it within your
│      organisation, including to DELIVER SERVICENOW WORK FOR
│      YOUR CLIENTS, at no charge»
│    → 500+ herramientas disponibles sin construir nada
│
└─ Servicio gestionado / nosotros lo operamos / SaaS
     → aartiq/servicenow-mcp ESTÁ PROHIBIDO:
       ELv2 veda «provide the software to third parties as a
       hosted or managed service»
     → Vía permisiva: happy-platform-mcp (Apache-2.0) para
       escritura + steampipe-plugin-servicenow (Apache-2.0)
       para lectura analítica
     → Y el delta de funcionalidad se COTIZA COMO CONSTRUCCIÓN
```

**La regla reutilizable:** **ante una licencia de la familia Elastic/BUSL/FCL no se pregunta «¿qué
hace?», se pregunta «¿cómo lo cobramos nosotros?»** — un principio que **esta KB ya sostenía** para
BSL 1.1 e `invoiceninja`. **Lo nuevo aquí es que la licencia CONCEDE la entrega a clientes de forma
expresa**, de modo que **el mismo artefacto recibe dos veredictos opuestos según el contrato que
firme Globant**, y el permitido está escrito, no inferido.

> **Y la lectura estratégica, que es la que justifica el precio:** la capa de agentes está sana
> cuando el sistema de registro es permisivo (NetBox: el **proveedor** mantiene su MCP) y enferma
> cuando es propietario (ServiceNow: dormido y ELv2). **Cuando el sistema de registro del cliente es
> propietario, la capa de agente es trabajo de construcción. Decirlo en la propuesta es lo que
> diferencia una estimación de una sorpresa.**

---

## Receta 59 — La prueba de deriva cuando la herramienta famosa está en modo mantenimiento (added twenty-seventh pass, 2026-11-28)

**El problema.** «¿Qué más se movió?» es la cuarta pregunta del expediente y la que no tiene anclaje.
`snyk/driftctl` es el nombre que todo el mundo cita (**2.663 ★, Apache-2.0**) y **sus tres oráculos
de liveness se contradicen**: `archived = false`, último commit **2026-10-20** (reciente) y la
**primera línea de su README**: *«This project is now in maintenance mode. We cannot promise to
review contributions. Please feel free to fork the project.»* (**T104**). Debajo sólo hay
microproyectos: `orchesterra/cloud-drift-report` (Apache-2.0, **4 ★**) se autodenomina
*"driftctl alternative"*.

**La vía correcta: no añadir una herramienta de deriva, derivar la deriva del motor que ya se usa.**

| Pieza | Artefacto | Licencia | Rol |
|---|---|---|---|
| Motor + diff | [opentofu/opentofu](https://github.com/opentofu/opentofu) | **MPL-2.0** | `tofu plan` contra el estado guardado **es** la detección de deriva, sin dependencia extra |
| Deriva programada | [cresta/atlantis-drift-detection](https://github.com/cresta/atlantis-drift-detection) | **Apache-2.0** | Corre el `plan` periódicamente **dentro de Atlantis** y alerta si algo cambió fuera del PR |
| Deriva de configuración de red | [nautobot/nautobot-app-golden-config](https://github.com/nautobot/nautobot-app-golden-config) | **Apache-2.0** | Compara estado pretendido vs. real en dispositivos |
| Diff multi-vendor | [annetutil/annet](https://github.com/annetutil/annet) | **MIT** (titular YANDEX LLC) | Genera y **diffea** configuración cuando el parque no es homogéneo |

**Las tres reglas.**

1. **Nunca presentar `driftctl` como vivo.** Si el cliente ya lo usa, se documenta que está en
   mantenimiento declarado y se planifica la salida. **Un fork es legítimo pero es asumir el
   mantenimiento de un proyecto de 2.663 ★ sin upstream, y se cotiza como tal** — exactamente la
   misma regla que el pase 26 fijó para `Netflix/dispatch`.
2. **La deriva sin estado pretendido no existe.** Medir «cambios» sin `golden-config` o sin estado de
   OpenTofu produce ruido, no evidencia. **Primero el *intended state*, después la deriva.**
3. **Verificar liveness con los tres oráculos, y que mande la declaración del mantenedor**
   (**T104**): badge de archivado, `git log -1 --format=%cI` **y la cabecera del README**. Este pase
   los vio discrepar los tres en un solo repositorio.

> **Nota de licencia que hay que llevar a la reunión:** **OpenTofu es MPL-2.0, no Apache-2.0** —
> copyleft **por fichero**. Se puede integrar, invocar y distribuir con software propietario sin
> contaminarlo; **pero un fichero MPL que se modifique sigue siendo MPL y hay que publicarlo**. Para
> el uso de esta receta (invocar el binario) **no hay obligación alguna**; para un *fork* del motor,
> sí. **No es una clase nueva en esta KB** (ya estaba en `a11y-mcp` y `coqui-ai/TTS`), pero sí es la
> primera vez que recae sobre un **motor de infraestructura**, y conviene no confundirla con las
> permisivas al redactar el apartado de licencias de una propuesta.

## Receta 60 — El expediente de sesgo que se defiende en un juicio, no en una inspección (added twenty-eighth pass, 2026-11-29)

**Cuándo.** El cliente usa (o va a usar) un agente para cribar, puntuar u ordenar candidatos o
empleados en **Estados Unidos**. No se vende «cumplimiento de la LL144»: se vende **la prueba**.
Razón medida: la auditoría del Comptroller del Estado de Nueva York (dic-2025, periodo
jul-2023→jun-2025) califica la aplicación de la LL144 por el DCWP de **ineficaz** — **2 quejas**,
**32 empresas revisadas**, **1 incumplimiento identificado**, **0 sanciones civiles**, 2 cartas de
requerimiento. **El riesgo exigible no es la multa; es la demanda por discriminación** (Title VII
federal e **Illinois Human Rights Act** desde el 2026-01-01, que no pide auditoría alguna pero
convierte el efecto discriminatorio en violación de derechos civiles). Un expediente que sólo sirva
para publicar un resumen está mal diseñado.

**Piezas, todas verificadas el 2026-11-29:**

1. **Cálculo de los artefactos** — [`tobiascanavesi/aedt-audit`](https://github.com/tobiascanavesi/aedt-audit)
   (**Apache-2.0**, 11 358 B, en PyPI v0.3.0). No necesita acceso al modelo ni PII: entra una tabla.
   ```bash
   pip install 'aedt-audit[excel,schema]'
   aedt-audit summary applicants.csv --outcome selected --significance
   ```
   Las columnas por defecto son `sex` y `race_ethnicity` (`--sex` / `--race` para otras); las filas
   **sin decisión registrada detienen la corrida** salvo `--drop-missing-outcome`, y entonces el
   informe **dice cuántas quedaron fuera**.
   Produce tasas de selección y de puntuación por categoría, *impact ratios* (categoría ÷ grupo de
   referencia más alto), **interseccionalidad**, bandera EEOC de cuatro quintos (0,8) **etiquetada
   como EEOC, porque la LL144 no fija umbral**, test z con p-valor bilateral, **exclusión declarada
   de categorías <2 %** y la categoría `unknown` reportada sin servir de referencia.
2. **Compuerta en CI** — con **`--fail-on-adverse-impact`** (o `--fail-on-review` en modo
   `lifecycle`) la CLI **sale con estado 3** cuando una categoría referenciada cae por debajo de la
   línea de cuatro quintos, **1** si la entrada es inválida y **0** si no hay hallazgo (leído en el
   README del proyecto). **Sin la bandera no hay compuerta: el comando informa y devuelve 0.** Así
   el *job* falla antes de que la herramienta llegue a producción. Es el patrón de la Receta 55 (canario con
   aborto) aplicado a una métrica legal en vez de a una técnica.
3. **Trazabilidad por decisión** — `schemas/score_traceability.schema.json` del mismo paquete:
   identidad y versión de la herramienta, contribución por factor, compuertas, revisión humana.
   **Rechaza campos extra**, de modo que el PII no viaja de polizón. `validate_record(record)` en el
   mismo paso del pipeline que escribe la decisión.
4. **Mitigación, si hay hallazgo** — [`fairlearn`](https://github.com/fairlearn/fairlearn) (**MIT**):
   `ThresholdOptimizer` / `ExponentiatedGradient`. **La mitigación va después de la medición y se
   documenta como cambio de versión de la herramienta**, porque cambia el resultado publicable.
5. **Explicación individual** — [`shap`](https://github.com/shap/shap) (**MIT**) o
   [`interpretml/interpret`](https://github.com/interpretml/interpret) (**MIT**, modelos
   interpretables por construcción). **Nunca `SeldonIO/alibi` en un entregable comercial: es BSL
   1.1 y su Additional Use Grant excluye los servicios vendidos a terceros.**
6. **Vigilancia continua** — [`evidently`](https://github.com/evidentlyai/evidently)
   (**Apache-2.0**) sobre el vector de *impact ratios* por periodo, no sobre la métrica de calidad
   del modelo: lo que hay que detectar es **deriva del perfil**, que es lo que convierte una
   auditoría anual en un control.

**La compuerta determinista, en una frase:** *ninguna cifra del resumen publicable puede existir si
no se resuelve a una fila del CSV de entrada y a un registro de trazabilidad válido; si falta uno de
los dos, el expediente no compila.*

**Los tres límites que se dicen al cliente antes de firmar.** (a) Bajo la LL144 **la auditoría la
hace un auditor independiente**: esta cadena sirve al que la prepara y al que la ejecuta, **no la
sustituye** (lo dice el propio README de la herramienta). (b) La regla de cuatro quintos **es una
guía de los Uniform Guidelines (29 CFR § 1607.4(D)), no un umbral legal**, y hay crítica publicada
a usarla como estimación puntual en auditorías interseccionales (`libra-check`). (c) **Las cifras de
sanción están en conflicto entre fuentes** ($375/$1 350/$1 500 por tramo frente a «hasta $500 y
luego $500-1 500» frente a «hasta $1 500 por violación y por día»): se citan como conflicto. **Y un
supuesto acuerdo de $125 000 que circula en blogs de proveedor no se pudo corroborar: no se cita a
un cliente.**

## Receta 61 — La auditoría de sesgo que el RGPD permite: el permiso es el entregable (added twenty-eighth pass, 2026-11-29)

**Cuándo.** El mismo agente, en la **UE**. Aquí el problema no es calcular: es **tener derecho al
dato con el que se calcula**, porque toda métrica de equidad necesita el atributo protegido y el
RGPD lo sella. **El entregable de esta receta es un expediente jurídico con un cómputo dentro, no un
cuadro de mando.**

1. **Base y necesidad (art. 10(5) del AI Act).** Documentar **por qué** no basta con datos
   sintéticos ni anonimizados — es una condición **cumulativa**, no una preferencia — y escribir las
   razones del tratamiento en el expediente. **Anclar también el art. 9(2)(g) del RGPD**, porque hay
   doctrina publicada (Engelfriet) sosteniendo que el 10(5) **no es base autónoma** sino derogación
   dependiente: si esa lectura prevalece, el expediente que sólo citó el 10(5) se queda sin base.
2. **Arquitectura que hace cierta la condición «sin transferencia a terceros».** Correr el cálculo
   **en el equipo del cliente**: la app web de `aedt-audit` ejecuta el mismo paquete Python
   **dentro del navegador** (el fichero no se sube, no hay analítica, la página se puede guardar y
   abrir en local). **La condición legal se cumple con topología, no con una cláusula.**
3. **Minimización y supresión.** Pseudonimizar, restringir el acceso, **no transferir**, y **borrar
   al corregir el sesgo** o al vencer la retención, lo que ocurra primero — con registro del
   borrado, que es la pieza que el pase 13 (límite del borrado) ya sabe construir.
4. **El paso que no es técnico y bloquea el *go-live*.** **Alemania:** acuerdo de empresa
   (*Betriebsvereinbarung*) por **§ 87(1) nº 6 BetrVG** antes de encender nada — basta un centro con
   **5 empleados con derecho a voto** para que exista comité; además el **art. 26(7) del AI Act**
   obliga al empleador a informar a los representantes. *Conflicto de fuentes declarado: si el § 90
   BetrVG da codecisión o sólo información y consulta; la lectura conservadora —sólo información— es
   la que sostienen las fuentes más técnicas.* **España:** información al comité por **art. 64.4.d
   del ET** (Ley 12/2021, **aplicable a cualquier sector**, no sólo plataformas) **y aviso
   individual por escrito a cada persona desde el 2026-10-05 (RD 723/2026)**.
5. **Si el cliente es plataforma, o tiene personal gestionado por algoritmo:** la **Directiva (UE)
   2024/2831** debe estar transpuesta el **2026-12-02**, con **humano en el lazo** para suspensiones
   y **prohibición** de tratar emociones y conversaciones privadas. La transposición está **muy
   desigual** (sólo se documentaron borradores en Italia y España a mediados de 2026), así que **el
   expediente se escribe contra la directiva y se parametriza por Estado miembro** — y eso es
   facturable todos los años, porque las concreciones nacionales van llegando.

**Secuencia que evita el retrabajo:** permiso (1) → topología (2) → cómputo (Receta 60, pasos 1-3) →
representación (4) → aviso individual (4) → publicación si aplica. **Invertir 4 y el cómputo es el
error caro**: en Alemania un cálculo hecho antes del acuerdo de empresa puede ser inutilizable.

## Receta 62 — El conector permisivo con el verbo acotado: mover a una persona de etapa sin perder el expediente (added twenty-eighth pass, 2026-11-29)

**Cuándo.** El agente tiene que **escribir** en el ATS o en el HCM (avanzar etapa, agendar, rechazar).
La capa existe, es permisiva y está mantenida —**y ésa es justamente la asimetría peligrosa del
plano**: actuar está empaquetado y probar no.

**Conectores verificados (licencia leída byte a byte el 2026-11-29):**
[`Workday/ai-conversation-bridge`](https://github.com/Workday/ai-conversation-bridge) (**Apache-2.0**,
del propio proveedor) · [`aiadiguru2025/sf-mcp`](https://github.com/aiadiguru2025/sf-mcp) (**MIT**,
SAP SuccessFactors, 43 herramientas) ·
[`benmonopoli/open-greenhouse-mcp`](https://github.com/benmonopoli/open-greenhouse-mcp) (**MIT**) ·
[`we-are-move/ashby-mcp-server`](https://github.com/we-are-move/ashby-mcp-server) (**MIT**, lectura
**y escritura**) · [`theYahia/huntflow-mcp`](https://github.com/theYahia/huntflow-mcp) (**MIT**).

**El control, y es T102 aplicado:** *quitar el verbo no sirve aquí* —todos estos repos invitan al
fork y un fork devuelve la escritura—, **lo exigible es el alcance del token**: credencial del ATS
limitada a **las requisiciones del proceso en curso y a las transiciones de etapa**, nunca a
plantillas de puntuación, campos demográficos ni requisiciones de otros equipos. Es lo único que un
fork **no se puede conceder a sí mismo**.

**Las dos compuertas que se cablean delante de la escritura:**

1. **Compuerta de expediente.** El agente no puede avanzar etapa si no se escribió primero el
   registro `score_traceability` válido de esa decisión (Receta 60, paso 3). El orden importa: el
   registro **antes** de la mutación, porque si la mutación falla hay que poder reconstruir qué se
   intentó.
2. **Compuerta de periodo.** Si el *impact ratio* del periodo vigente —leído del informe de
   `aedt-audit`, no de una métrica interna— está por debajo de 0,8 para alguna categoría, el agente
   **deja de decidir y pasa a recomendar**: el humano confirma cada transición. Es el estado seguro
   del pase 26 **definido en unidades del plano**, y resuelve lo que ese pase declaró sin resolver
   («la capa de flags sabe apagar y no sabe qué es un estado seguro»): **aquí el estado seguro es
   “modo recomendación con revisión humana”, y es el que la Directiva 2024/2831 exige de todos modos
   para suspender una cuenta**.

**Lo que NO se compone, dicho explícitamente:** `Francis1998/agentic-career-search` (119 adaptadores
de ATS, 102 ★) **no tiene fichero de licencia** y `crane-in-clear-sky/WorkWit-AI-Agent` (112 ★)
**sólo afirma MIT en su README**; ninguno de los dos entra en un entregable. Y
`workforce-data-initiative/skills-ml` **no se puede usar para cotejar competencias en un servicio
vendido**: su propia licencia excluye *«any service or part of selling a service»*.

## Receta 63 — El expediente de ingreso por resultado: la traza que un auditor puede rehacer (added twenty-ninth pass, 2026-11-29)

**Problema real:** el cliente quiere cobrar su agente **por resultado** (el precio que HubSpot ya
publicó: `0,50 USD` por conversación resuelta). Su bloqueo **no es técnico ni es el AI Act: es su
auditor**, que necesita rehacer los cinco pasos de **ASC 606 / IFRS 15** sobre cada contrato, y
`ASC 606` **no tiene capítulo de precio por resultado**.

**Qué se cablea, con los repos exactos y la licencia leída:**

| Capa | Artefacto | Licencia | Por qué ese y no otro |
|---|---|---|---|
| 1. Medición del hecho facturable | [`openmeterio/openmeter`](https://github.com/openmeterio/openmeter) | **Apache-2.0** | **Ya held en esta KB** (estaba en recetas de FinOps). Aquí se usa **en la dirección del ingreso**, no del coste |
| 2. Tarificación y suscripción | [`killbill/killbill`](https://github.com/killbill/killbill) | **Apache-2.0** | **La única opción permisiva Y mantenida del tier** (commit humano 2026-11-25). Rama `master` |
| 3. Libro mayor | [`devaccuracy/ledgerforge`](https://github.com/devaccuracy/ledgerforge) | **Apache-2.0** | Partida doble para movimiento de dinero AI-native |
| 4. Conocimiento contable del agente | [`ramyatrouny/ifrs-skill`](https://github.com/ramyatrouny/ifrs-skill) | **MIT** | **Es una *skill*, no un motor** — y es correcto que lo sea (ver la compuerta) |
| 5. Envoltorio fiscal | lo que esta KB ya tiene: `Peppol`/`EN 16931`/`Factur-X`; `CFDI`/`NF-e`/`DIAN`/`SUNAT` en LATAM | varias | El formato **ya está resuelto**: no se reimplementa |

**El cableado, y el orden NO es negociable:**

```
evento de resultado (ticket resuelto)
   -> openmeter: lo cuenta UNA vez, con idempotencia y marca de tiempo inmutable
   -> ledgerforge: asiento de partida doble  [LA FUENTE DE VERDAD DEL DINERO]
   -> killbill: aplica el plan y emite la factura
   -> capa fiscal nacional: timbrado / clearance / Peppol
   -> expediente por contrato: los 5 pasos de ASC 606 con enlace a los eventos que los sostienen
```

🔴 **LA COMPUERTA DETERMINISTA, Y ES LA QUE HACE QUE EL EXPEDIENTE VALGA: ninguna cifra del
expediente puede existir si no se resuelve a un evento concreto de `openmeter` y a un asiento de
`ledgerforge`. Si una cifra no tiene las dos referencias, el expediente NO COMPILA.** Es la misma
forma que la compuerta de esquema de la Receta 65 de energy y la de SHACL de la Receta 49: **el LLM
redacta la justificación, no produce el número.**

**TRES RECHAZOS ESCRITOS, que es lo que distingue un entregable de una demo:**
1. **El agente NO estima la contraprestación variable.** Esa estimación es **un juicio contable** que
   firma el cliente; el sistema aporta la **serie histórica de resultados** que la sustenta. Un
   proveedor del sector (gosign) mantiene la IA generativa **fuera de todo resultado contable**, y
   `panghim/Tax-Ai` nombra la **colaboración humano-IA** en su propia descripción.
2. **El agente NO decide si el acuerdo es una «serie de servicios distintos» del
   ASC 606-10-25-14(b).** Eso lo confirma el auditor. El sistema **parametriza** el tratamiento y
   registra **quién lo eligió y cuándo**.
3. **No se emite ninguna factura que el libro mayor no pueda explicar.** Si `openmeter` y
   `ledgerforge` discrepan, **se para la facturación**, no se concilia después.

⚠️ **RIESGO A RESOLVER EN LA PRIMERA SEMANA, NO DESPUÉS:** una comparativa de un **competidor**
afirma que el núcleo de Kill Bill consume uso **pre-agregado** y necesita plugin (o el añadido de
pago *Aviate*) para eventos crudos. **No verificado contra la documentación de Kill Bill.** Si es
cierto, el puente `openmeter -> killbill` es **trabajo de plugin y hay que cotizarlo**; por eso la
capa 1 es `openmeter` y no la ingesta nativa del motor.

## Receta 64 — Elegir el motor cuando la cabeza del mercado es copyleft de red (added twenty-ninth pass, 2026-11-29)

**Problema real:** el cliente ve que **Lago tiene 10.937 ★** y pregunta por qué la propuesta lleva un
motor de 5.873 ★. **La respuesta es de licencia y de mantenimiento, y se demuestra con una matriz de
dos ejes que se construye en una tarde.**

| | **Mantenido (commit HUMANO reciente)** | **No mantenido** |
|---|---|---|
| **Permisivo** | 🟢 **`killbill` (Apache-2.0, 5.873 ★)** — y nada más | `uselotus/lotus` (MIT, 1.843 ★) — **muerto desde 2024-02-19** |
| **Copyleft / fuente disponible** | `lago` AGPL **10.937 ★** · `flexprice` AGPL 6.875 ★ · `meteroid` AGPL 1.372 ★ · `billabear` **FCL** 760 ★ | — |

**Los tres pasos, en orden, y el segundo es el que casi nadie hace:**

1. **Leer el fichero de licencia, no el badge ni el README.** En este tier la lectura cambió el
   veredicto **dos veces**: `billabear` es **Fair Core License** (fuente disponible, no open source)
   donde la API decía `NOASSERTION`, y `litellm` es **MIT con carve-out del directorio
   `litellm/enterprise/`**. Despeje barato: **digest normalizado** (`tr -s '[:space:]' ' ' | sha256sum`,
   T112), que despeja un Apache-2.0 canónico **sin leer la prosa** y es insensible al re-ajuste de línea.
2. 🔴 **Comprobar el AUTOR del último commit, no `pushed_at`** (T111). `lotus` parecía vivo para
   **tres** oráculos (`pushed_at` 2026-11-20, `archived=false`, README sin aviso) y su último commit
   es de **`renovate[bot]`**, con **29 meses** sin desarrollo real detrás.
   Coste: un campo. `git log -1 --format='%cI %an'`.
3. **Decidir por el modo de despliegue, no por la etiqueta.** La AGPL importa **especialmente** aquí
   porque un motor de facturación **se despliega como servicio en red**: el art. 13 se dispara en el
   caso de uso **normal**. Caminos honestos si el cliente quiere Lago: **(a)** operarlo él mismo y
   publicar el *corresponding source* de sus modificaciones; **(b)** licencia comercial con el autor;
   **(c)** Kill Bill. **Lo que NO es un camino: entregar un derivado de Lago como producto cerrado.**

**Y el argumento que convence al CFO, que no es técnico:** la cabeza copyleft de este tier existe
porque **el motor de facturación es donde el dinero cambia de manos**, así que su autor tiene el
máximo incentivo en impedir la reventa. **Esa misma lógica es la razón por la que el cliente querrá
ser dueño de su medición** — y por la que la capa 1 y el expediente (Receta 63) son el entregable
defendible, no el motor.

## Receta 65 — Cotización configurada cuando el tier de CPQ no existe (added twenty-ninth pass, 2026-11-29)

**Problema real:** el cliente pide «un CPQ con IA». **No hay plataforma de CPQ open source que
personalizar** (medido: tope **8 ★ sin licencia y de 2021**, y es un *conector* a un CPQ
propietario; «Sculptor CPQ» no tiene repo verificable; los repos de «Configure-to-Win» son hojas de
cálculo). **Así que la pregunta correcta no es «cuál adoptamos» sino «qué parte NO construimos».**

**Lo que no se construye, porque ya existe y es permisivo:** el **catálogo y el plan** viven en
`killbill` (Apache-2.0); el **evento de uso** en `openmeter` (Apache-2.0); el **asiento** en
`ledgerforge` (Apache-2.0); la **factura legal** en la capa fiscal nacional que esta KB ya tiene.
**Lo que sí se construye y es el verdadero alcance del proyecto:** las **reglas de configuración y
de precio** (qué se puede combinar con qué, y a qué precio) y el **flujo de aprobación de descuento**.

**Dónde entra el agente, y con el verbo acotado de T102** (no basta quitar el verbo: se acota el
**alcance del token**):

```
el agente PROPONE una configuración y un precio a partir del catálogo de killbill
   -> valida contra las reglas deterministas  [SI NO VALIDA, NO SE MUESTRA]
   -> si el descuento supera el umbral del price book -> PASA A HUMANO, no decide
   -> al aceptarse: la cotización se vuelve suscripción en killbill y queda el expediente
```

**Compuerta y estado seguro, en unidades de este plano:** el agente **nunca** emite un precio que
las reglas deterministas no puedan reproducir, y **si el margen de la cotización cae por debajo del
umbral del *price book*, el agente deja de COTIZAR y pasa a RECOMENDAR** — la misma forma de estado
seguro que la Receta 62 definió para el impact ratio.
**Dos rechazos escritos:** el agente **no aprueba descuentos** (es la única decisión del flujo con
efecto directo en el ingreso reconocido) y **no inventa artículos de catálogo** — si el SKU no está
en `killbill`, no existe. **Y el aviso de reutilización:** `appeeky/stripe-skills` y
`lzdravkov/rlm-skills` muestran la **forma** de empaquetar este conocimiento como *skill*; el segundo
**no tiene fichero de licencia**, así que se mira y no se importa.

## Receta 66 — El registro de obligaciones con **cita literal verificada**: la unidad de verdad es el fragmento, no la respuesta del modelo (added thirtieth pass, 2026-11-30)

**Problema.** El cliente tiene miles de contratos firmados y archivados, y **no sabe qué debe ni
cuándo**: `renewals` 0, `SLA credit` 0, `retention schedule` 0 en esta KB. El impulso natural —pasar
los PDF por un LLM y volcar obligaciones a una tabla— **produce un registro que nadie puede defender**,
porque una fecha alucinada dispara un aviso real o, peor, **no** dispara el que tocaba.

**Lo que hacen los nueve prototipos del tier nuevo, y por qué se copia el patrón y no el código.**
Cuatro proyectos sin relación entre sí convergieron en la misma guardia, así que es doctrina y no
preferencia: **la obligación sólo entra en el registro acompañada de la cita literal de su cláusula,
y la cita se verifica carácter a carácter contra el documento de origen.**

**El cableado, todo permisivo:**

1. **Ingesta y anclaje — [JSv4/OpenContracts](https://github.com/JSv4/OpenContracts) (MIT, 1.6 k ★).**
   Carga el PDF firmado y construye el **grafo de citación** con anotación humana y **servidor MCP**,
   de modo que cada fragmento tiene dirección estable. Es el único componente adoptable del plano, y
   su MCP lo deja hablar con el agente sin pegamento propio.
2. **Tipado de la obligación — [accordproject/concerto](https://github.com/accordproject/concerto)
   (Apache-2.0, 228 ★, commit 2026-11-15).** Define `Obligation` como entidad: deudor, acreedor,
   objeto, fecha de vencimiento, fecha de **aviso previo**, condición de incumplimiento, y
   **puntero al fragmento**. Genera los tipos **TypeScript** desde el modelo, así que el esquema del
   registro y el del agente no pueden divergir. ⚠️ **No uses `accordproject/ergo` para la lógica:
   está `archived=true` desde 2023-04-09.** La lógica va en TypeScript dentro de
   [template-engine](https://github.com/accordproject/template-engine).
3. **Extracción con doble pasada.** Primera pasada por categoría de cláusula; **segunda pasada
   reformulada y reordenada** sobre las mismas cláusulas, al modo de `Jo-llama/clause-harness`, para
   cazar respuestas **seguras pero falsas**. Discrepancia entre pasadas → a revisión humana, no a
   promedio.
4. **🔴 La compuerta que define la receta.** Antes de escribir una fila: **la cita tiene que existir
   literalmente en el fragmento citado.** Implementación barata y determinista: normalizar espacios y
   comprobar que la cita es **subcadena exacta** del texto del *span*; si no lo es, **la fila se
   rechaza**, no se corrige. `S-Ananth7/cuad-contract-intelligence` hace exactamente esto y se puntúa
   contra la clave anotada por abogados de **CUAD**. Úsese CUAD para **medir** el extractor —
   ⚠️ pero no se redistribuya como si fuera código: **el repo `TheAtticusProject/cuad` no tiene
   fichero de licencia en la raíz**, así que el dataset se trata como material de evaluación con
   procedencia a verificar, no como dependencia.
5. **Compuerta humana antes de la acción, no antes del dato.** El registro puede llenarse
   automáticamente; **el aviso, la renovación y la reclamación de crédito por SLA exigen que una
   persona haya confirmado ese campo** (patrón de `pg2342-hub/contract-obligation-tracker` y
   `devilmango/contract_renewal_radar`). Extracción y acción se separan por una firma humana.
6. **Sistema de registro — [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework)
   (Apache-2.0, 1.150 ★, commit 2026-11-28).** **Ya modela `Agreement`, sus términos y sus ítems**, y
   los une al pedido y a la factura. Es el destino correcto de la obligación confirmada y evita
   construir un CLM desde cero. Rama por defecto **`trunk`**.
7. **Archivo — [nuxeo/nuxeo](https://github.com/nuxeo/nuxeo) (Apache-2.0, commit 2026-11-30, rama
   `2025`)** o **[Mayan EDMS](https://github.com/mayan-edms/Mayan-EDMS)** (Apache-2.0 **leído del
   fichero**, ⚠️ 6 meses sin commit). Nuxeo si el volumen manda; Mayan si ya está desplegado.

**La métrica que se entrega al cliente** no es exactitud del modelo: es **porcentaje de filas del
registro con cita verificada** y **número de obligaciones con aviso previo vencido**. La primera mide
el instrumento; la segunda es la que paga el proyecto.

## Receta 67 — El **sobre de autoridad**: el único artefacto que actúa sobre la autoridad *aparente* (added thirtieth pass, 2026-11-30)

**Problema, dicho sin rodeos.** Esta KB ha construido durante nueve pases una capa de autorización
excelente **hacia dentro** (SpiceDB, *write boundary* del pase 8, interruptor del pase 26, límites de
token). La doctrina de **autoridad aparente** la deja **sin efecto frente a un tercero**: los límites
internos **no protegen si la contraparte nunca los conoció**, y el **E-SIGN Act / UETA** ya impiden
negar validez a un contrato **sólo** porque lo formó un agente electrónico. **El `deny` interno es
una defensa contra el propio agente, no contra el demandante.**

**Lo que sí mueve la aguja** según el análisis disponible: una **limitación clara y visible,
comunicada a la contraparte ANTES de la transacción**. Eso convierte el entregable en **divulgación
con expediente**, y no existe en ninguna capa de esta base.

**El cableado:**

1. **Modelo del sobre — `concerto` (Apache-2.0).** `AuthorityEnvelope`: importe máximo, moneda,
   objeto admitido, plazo máximo, jurisdicción, **fecha de caducidad del propio sobre**, y la
   identidad del agente del pase 20 (ciclo de vida de identidad del agente).
2. **Presentación y prueba.** El sobre se **sirve a la contraparte** (pie de la propuesta, cabecera
   del canal de negociación, o campo del propio documento generado con
   [markdown-transform](https://github.com/accordproject/markdown-transform), Apache-2.0, que
   produce HTML/PDF/DOCX). **Y se registra la presentación**: hash del sobre, destinatario, marca de
   tiempo. **Sin ese registro el sobre no sirve para nada**, porque lo que se discute en juicio es si
   la contraparte podía razonablemente creer otra cosa.
3. **Sellado de tiempo — [esig/dss](https://github.com/esig/dss) (LGPL-2.1, 1.052 ★).** El
   *building block* de la Comisión Europea sella y **valida** la presentación. **Copyleft débil: se
   enlaza sin contaminar el producto**, y es la única pieza de la capa de ejecución que lo permite.
4. **Enlace con el permiso real.** El sobre es la cara externa; **SpiceDB sigue siendo la interna**, y
   los dos se generan del **mismo** modelo Concerto para que no puedan contradecirse. Un sobre que
   promete menos de lo que el permiso permite es inconsistente y debe fallar el *build*.
5. **🔴 El estado seguro, en unidades de este plano.** Si el compromiso propuesto **excede el sobre**
   —importe, plazo, objeto o jurisdicción—, **el agente deja de decidir y pasa a recomendar**: redacta
   y escala, no acepta. Es el mismo estado seguro que el pase 26 declaró sin resolver y que el pase 28
   definió para empleo; **aquí la unidad es el sobre y no el *impact ratio***.
6. **Lo que NO se promete.** **Ningún tribunal de apelación estadounidense ha resuelto** si un agente
   que excede sus límites configurados obliga a la empresa. El entregable se vende como **reducción de
   exposición y expediente de diligencia**, nunca como inmunidad. Y en California conviene recordar
   al cliente que el **Civil Code § 1714.46** (en vigor **2026-01-01**) **le cierra la defensa de
   «la IA actuó sola»**: el sobre es lo que queda cuando esa puerta está cerrada.

## Receta 68 — La **compuerta de ejecutabilidad**: antes de firmar, preguntar si ese documento podía firmarse así en ese país (added thirtieth pass, 2026-11-30)

**Problema.** Los nueve prototipos del tier nuevo extraen obligaciones y **ninguno pregunta si el
documento era ejecutable electrónicamente en esa jurisdicción**. En APAC eso invalida el acto por
**exclusión legal**; en LATAM, por **derecho de la contraparte a elegir el canal**.

**El cableado — una matriz, tipada, consultada antes de ejecutar y que falla cerrada:**

1. **La matriz.** Entidad Concerto por **(jurisdicción × tipo de documento × método admitido)**, con
   un campo obligatorio **`fuente`** y otro **`confianza`**. Poblada con lo verificado en este pase:
   **Singapur** ETA 2010 — forma de firma libre por acuerdo de las partes, **pero** fuera de ámbito
   para testamentos, mayoría de *trusts* y poderes, y **transferencia de inmuebles**, que desde la
   reforma de finales de 2025 pasa por el **sistema estatal prescrito (Parte 2B)**; **India** IT Act
   2000 — técnicas del **Segundo Anexo** (p. ej. **Aadhaar eSign**), con las **exclusiones marcadas
   `confianza=baja`** porque las fuentes se contradicen; **China** — ley reformada en **2019** y
   exigencia judicial de firma **«fiable»** (identidad verificada, sellado de tiempo, tecnología a
   prueba de manipulación); **Brasil** — **art. 104, III** del Código Civil (libertad de forma) **y el
   límite duro de que nadie puede ser obligado a contratar electrónicamente**.
2. **🔴 La regla de diseño que LATAM impone y que se programa, no se documenta:** **el canal
   manuscrito tiene que seguir ofrecido**. Un agente que presente **únicamente** la vía electrónica
   es inválido como diseño en Brasil, y los organismos públicos **pueden imponer su propio
   procedimiento**. La compuerta por tanto no sólo bloquea: **ofrece alternativa**.
3. **Enrutado del método, con las piezas ya verificadas por esta KB:**
   - **EMEA** → **QES** con **[esig/dss](https://github.com/esig/dss)** (LGPL-2.1) para crear y
     validar AdES, y archivo por la vía del **archivo electrónico cualificado** de eIDAS 2.
   - **Brasil** → las piezas que el **pase 24** verificó byte a byte:
     **[demoiselle/signer](https://github.com/demoiselle/signer)** (LGPL-3.0, del **SERPRO**,
     CAdES/XAdES/PAdES según políticas del ITI, vivo) o
     **[junior9283/assinador-icp-brasil](https://github.com/junior9283/assinador-icp-brasil)**
     (**MIT**, el único firmador ICP-Brasil permisivo y vivo, **un solo mantenedor** — riesgo de bus
     factor a declarar). **No** usar el corpus `OpenICP-BR`: 8 años sin commit y una pieza sin licencia.
   - **Resto** → integración con el proveedor que el cliente ya paga. **No hay opción permisiva para
     *crear* la firma**: DocuSeal, Documenso, OpenSign y LibreSign son **AGPL-3.0**, y una lista
     «awesome» muy citada **etiqueta DocuSeal como MIT, que es falso**.
4. **Falla cerrada y deja traza.** Tipo de documento no presente en la matriz → **no se ejecuta**, se
   escala. La matriz es **el entregable**: se revisa con el despacho del cliente y se versiona, y
   cada celda lleva su fuente para que el abogado corrija el dato y no el código.
5. **Lo que se declara como no cubierto.** La interacción de la **DPDP Act** india con la validez
   contractual **no está tratada en las fuentes disponibles** (la DPDP es protección de datos, no
   norma de validez), y el **texto exacto de las exclusiones del Anexo del IT Act** no pudo
   confirmarse. Esas celdas van con **`confianza=baja`** y se cierran con asesoría local, no con otra
   búsqueda.

---

## Receta 69 — **El expediente de máquina segura**: el entregable es el archivo de conformidad, no el *uptime* (added thirty-first pass, 2026-11-30)

**Problema.** El cliente pide «mantenimiento predictivo con agentes». Lo que le va a hacer falta el
**2027-01-20** es demostrar, máquina por máquina, que la función de seguridad sigue siendo conforme
cuando hay un modelo dentro.

**Piezas, todas verificadas en este pase.**

1. **Registro:** `Grashjs/cmms` (**AGPL-3.0**, 881 ★) como sistema de órdenes de trabajo y activos.
   **Se despliega en la infraestructura del cliente y se integra por API**; la AGPL se queda del lado
   del servidor y no contamina lo que Globant empaqueta alrededor.
2. **Matemática de fiabilidad:** `ReliaQualAssociates/ramstk` (**BSD-3-Clause**, 58 ★) para FMEA/FMECA
   y RAMS. Es permisiva, así que **el análisis sí se puede empaquetar** — y hay que presupuestar que
   lleva **3,5 meses sin commit**.
3. **Camino a la planta:** `node-opcua/node-opcua` (**MIT**) para leer, y **sólo leer** en la fase 1.
4. **Generador evaluado:** el agente de **órdenes de trabajo** de `IBM/AssetOpsBench` (**Apache-2.0**),
   con su propio banco como criterio de aceptación **antes** de conectarlo a nada real.

**Dos compuertas, y son el producto.**

- **(a) Ninguna escritura al actuador sin registro de bloqueo y etiquetado abierto o cerrado de forma
  explícita.** El agente consulta el registro LOTO como precondición, no como aviso.
- **(b) El archivo de organismo notificado se arma ANTES del 2027-01-20** para todo lo que caiga en la
  clase autoevolutiva del Anexo I Parte A. Si no está cerrado, la función de seguridad **no lleva
  modelo**: lleva lógica fija y el modelo queda en recomendación.

**Lo que se declara no cubierto.** La capacidad real de los organismos notificados **no se pudo
medir** (ninguna fuente dio rendimiento ni plazos de cola para máquinas) y la designación bajo AI Act
tiene su propio plazo de solicitud, **2028-01-28**. Eso es **riesgo de calendario del cliente** y va
en el plan como tal, no como detalle técnico.

## Receta 70 — **La ruta permisiva cuando la cima del plano es BSL** (added thirty-first pass, 2026-11-30)

**Disparador.** El cliente necesita más de **100 dispositivos** o más de **un nodo**. En ese momento
`thingsboard` y `emqx` **son una compra, no código abierto**, y conviene decirlo en la primera
reunión y no en la de arquitectura.

**Cadena permisiva medida este pase:** transporte con **`nanomq`** (MIT) o plataforma completa con
**`absmach/magistrala`** (Apache-2.0) → OPC UA con **`node-opcua`** (MIT) → serie temporal con
**`questdb`** (Apache-2.0) → HMI con **`frangoteam/FUXA`** (MIT). Las cuatro con commit de noviembre
de 2026 y licencia leída del fichero.

**La salida por el suelo de versión, con su precio.** ThingsBoard **<4.4.0** y EMQX **<5.9.0** están
bajo la licencia anterior. Es legítimo y a veces es la respuesta correcta, pero **se presupuesta como
adopción de mantenimiento de un árbol congelado** —sin parches de seguridad de aguas arriba— y
**nunca se presenta como reuso**. Si el cliente no acepta ese coste, la cadena de arriba es la
respuesta.

## Receta 71 — **El estado seguro del actuador**: el pase 26 lo dejó abierto para planta física y aquí se cierra (added thirty-first pass, 2026-11-30)

El **art. 14(4)(e)** del AI Act exige detener **en un estado seguro**, y el pase 26 demostró que
ningún proyecto de la capa de interruptores define uno; lo resolvió en unidades de orquestación y
**declaró explícitamente sin resolver el caso de planta física**. En unidades de este plano:

1. **El agente lee OPC UA sin restricción.** La lectura no tiene estado seguro que romper.
2. **El agente escribe sólo *setpoints* dentro de una envolvente que el PLC recorta por su cuenta.**
   La envolvente **no vive en el agente**: vive en el autómata. **Es la única capa que un fork no se
   puede conceder a sí mismo** — T102 aplicado a un actuador físico, y la razón por la que esto es un
   control y no un *default*.
3. **El agente pierde el verbo de escritura por completo** cuando (i) hay un registro **LOTO abierto**,
   (ii) la función de seguridad del activo cae en la clase autoevolutiva del **Anexo I Parte A** y el
   expediente de organismo notificado **no está cerrado**, o (iii) no se puede señalar a **una persona
   concreta en turno** que satisfaga el criterio coreano de poder **«dirigir y supervisar
   concretamente»** las medidas de seguridad.
4. **Falla cerrada y deja traza.** Activo que no está en la matriz de clasificación → **no se escribe**,
   se escala. La matriz es el entregable: se revisa con el responsable de prevención del cliente, se
   versiona, y cada celda lleva su fuente.

**La negativa escrita, y es la del plano:** no se promete que adoptar un sistema de gestión con IA
descargue el deber legal. **La guía de proveedor coreana de sep-2026 lo dice en su propio texto: no lo
descarga.** El entregable es la prueba de que un humano identificable pudo dirigir y supervisar — no
el ahorro de tiempo.

## Receta 72 — **El expediente PRODUCIBLE**: el log deja de ser observabilidad y pasa a ser defensa procesal (added thirty-second pass, 2026-11-30)

**Cuándo.** Cualquier entrega que opere en la UE después del **2026-12-08/09**. La Dir. (UE)
2024/2853 hace del *software* un producto y, según las fuentes de este pase, **la no revelación de la
documentación del fabricante en el proceso presume el defecto**. Es decir: **un registro que no se
puede producir ante un juez no es un registro incompleto, es una presunción en contra.**

**El error que evita.** Las 31 recetas anteriores de esta KB construyen registros para que *alguien
pregunte*. Un *backend* de observabilidad con retención de 30 días, muestreo por coste y campos
redactados **cumple para operar y falla para litigar**: no prueba integridad, no prueba completitud y
no sobrevive al plazo de prescripción.

**Cómo se cablea** (todas las piezas verificadas en este pase, licencia leída del fichero):

1. **Log verificable como raíz de confianza** — [`google/trillian`](https://github.com/google/trillian)
   (**Apache-2.0**, 11.357 B, 3.766 ★) o, para despliegue nuevo por *tiles*,
   [`transparency-dev/tessera`](https://github.com/transparency-dev/tessera) (**Apache-2.0**, 265 ★).
   Se le entrega **el hash** de cada decisión del agente, no el contenido: el log prueba *cuándo* y
   *que no cambió*, y el contenido vive donde el cliente mande (residencia del dato intacta).
2. **Atestación del artefacto que decidió** — `in-toto` + `sigstore`/[`sigstore/rekor`](https://github.com/sigstore/rekor)
   (**Apache-2.0**, 1.240 ★), **que esta KB ya tenía en 47 y 49 menciones**. Aquí cambian de papel:
   dejan de probar la procedencia de la *build* y pasan a probar **qué versión del agente, con qué
   prompt y qué modelo, produjo el acto reclamado**. Eso es lo que el art. 7(2)(c) convierte en
   relevante cuando el sistema sigue aprendiendo.
3. **Almacén inmutable, con la decisión de licencia hecha** —
   [`codenotary/immudb`](https://github.com/codenotary/immudb) (**BSL 1.1**, 4.787 B, 9.056 ★).
   **Se puede usar**: su *Additional Use Grant* permite producción y uso interno, y excluye sólo
   ofrecerlo a terceros alojado o embebido **en competencia con la versión de pago de Codenotary**.
   → **Despliegue en la infraestructura del cliente: permitido. Producto multi-inquilino alojado por
   Globant: NO.** Si el encargo es lo segundo, la ruta es `trillian`/`tessera` sola, que es
   Apache-2.0. *(Y el suelo de versión `1.9DOM.2 or later` no es semver: se resuelve a mano — T121.)*
4. **Política de producción, escrita antes del incidente.** Un documento de una página que diga
   **qué se conserva, cuánto, quién puede exportarlo y en qué formato se entrega a un tribunal**.
   Sin esto, los tres puntos anteriores son infraestructura sin destinatario.

**Prueba de que la receta funciona:** exportar un expediente de un acto concreto elegido al azar,
**con su prueba de inclusión en el log**, y que un tercero que no sea el equipo que lo construyó lo
verifique sin acceso a producción. Si hace falta una consola, no es producible.

**Límite declarado.** Lo normativo de esta receta es **de fuente secundaria**: no se leyó en el DOUE
ni la Dir. (UE) 2024/2853 ni su corrección de errores del 2026-05-07. **La fecha y el mecanismo de
presunción se confirman con el texto oficial antes de ponerlos en una propuesta.**

## Receta 73 — **El dossier de suscripción**: el mismo expediente, vendido a un comprador que sí tiene presupuesto (added thirty-second pass, 2026-11-30)

**Cuándo.** Cuando el cliente norteamericano descubre, en la renovación de 2026, que su póliza lleva
un endoso **CG 40 47 / CG 40 48 / CG 35 08** o una exclusión «absoluta» de aseguradora, y necesita
**cobertura afirmativa** (Armilla, AIUC, aiSure de Munich Re, Counterpart) para poder desplegar.

**La observación que la hace rentable.** Lo que el suscriptor pide antes de emitir es: **(1)**
descripción técnica del sistema, **(2)** registro de gobierno y supervisión, **(3)** historial de
incidentes y **(4)** declaración escrita de los límites de alcance en que el agente opera. **Son,
uno a uno, artefactos que esta KB ya sabe construir** — y dejan de ser coste de cumplimiento para
pasar a ser **reductor de prima**.

| Lo que pide el suscriptor | De dónde sale, en esta KB | Licencia de la pieza |
|---|---|---|
| Descripción técnica del sistema | Inventario del pase 27 + el *harness* y el modelo atestados por la Receta 72 | Apache-2.0 |
| Registro de gobierno y supervisión | **Receta 67, el sobre de autoridad** (pase 30) + el expediente de cambio del pase 27 | Apache-2.0 |
| Historial de incidentes | Expediente propio (Receta 72) **+ precedente externo**: [`responsible-ai-collaborative/aiid`](https://github.com/responsible-ai-collaborative/aiid) (**Apache-2.0**, 282 ★), consultable por el agente vía [`pipeworx-io/mcp-ai-incident-db`](https://github.com/pipeworx-io/mcp-ai-incident-db) (**MIT**), clasificado con la taxonomía de [`avidml/avid-db`](https://github.com/avidml/avid-db) (**MIT**) | Apache-2.0 / MIT |
| Límites de alcance por escrito | **Receta 71, el estado seguro** (pase 31) + el interruptor del pase 26 | Apache-2.0 |

**Cómo se entrega.** Un único paquete versionado, con la raíz del log de la Receta 72 como anexo, y
**la taxonomía AVID como vocabulario común** para que «qué puede fallar» signifique lo mismo para el
ingeniero y para el suscriptor. **AIID aporta el precedente de la industria; el log aporta el
historial propio. El suscriptor necesita los dos: uno fija la frecuencia esperada, el otro fija la
tuya.**

**Las tres preguntas que hay que hacer al bróker del cliente, y ninguna es técnica:** *(a)* ¿qué
endosos figuran en el *schedule*, con su redacción literal?; *(b)* la exclusión, ¿toca **Cobertura
A** (daño corporal y material) o sólo **Cobertura B**? —**CG 40 48 sólo toca la B**—; *(c)* la
redacción, ¿alcanza el **«desarrollo»** además del uso? Si alcanza el desarrollo, **el integrador
está dentro del alcance de la exclusión**, y eso es una cláusula del contrato de Globant, no del
cliente.

⚠️ **Las cifras de mercado de esta receta (el >80 % de aprobaciones estatales; las 90 de 112
combinaciones excluidas) son SECUNDARIAS y no se verificaron en fuente regulatoria primaria.** Sirven
para abrir la conversación, **no para cuantificar una exposición en un entregable.**

## Receta 74 — **De historial de incidentes a cifra de provisión**, con la frontera de licencia resuelta (added thirty-second pass, 2026-11-30)

**Cuándo.** Cuando el cliente —o el suscriptor— deja de preguntar *«¿falla?»* y pregunta
**«¿cuánto me va a costar el año que viene?»**. Es la pregunta que cierra el plano, y la única capa
del plano que está madura es justo ésta.

**Cómo se cablea.**

1. **Entrada:** el historial propio de la Receta 72, clasificado con **AVID**, más el precedente de
   **AIID**. Cada incidente necesita tres campos y sólo tres: **fecha de ocurrencia, fecha de
   conocimiento y coste incurrido a la fecha**. Esa terna es lo que hace un triángulo.
2. **Motor de reserva:** [`casact/chainladder-python`](https://github.com/casact/chainladder-python)
   (**MPL-2.0**, 293 ★, escrito el 2026-11-30) — triángulos, *link ratios* y modelos **IBNR**.
   **IBNR es el concepto que le falta a todo cuadro de mando de agentes**: el daño ya ocurrido y aún
   no reportado. Un panel de incidentes muestra lo conocido; la provisión exige estimar lo que
   todavía no apareció.
3. **Si el cliente es asegurador y quiere interfaz:** [`casact/FASLR`](https://github.com/casact/FASLR)
   (**GPL-3.0**, 60 ★) encima del mismo motor. **GPL-3.0: se entrega como herramienta interna, no
   embebida en producto.**
4. **Si hace falta simular siniestros individuales** (abiertos, reabiertos, IBNR, futuros):
   [`casact/cascsim`](https://github.com/casact/cascsim) (**MPL-2.0**, R) — ⚠️ **5 ★ y sin escritura
   desde el 2022-11-09**: se usa como referencia de método, no como dependencia viva.
5. **Agregado catastrófico**, si la exposición es de cola: [`OasisLMF/OasisLMF`](https://github.com/OasisLMF/OasisLMF)
   (**BSD-3-Clause**, 174 ★), **la única cabeza permisiva del plano**.

**La frontera de licencia, que aquí decide la arquitectura.** `chainladder-python` es **MPL-2.0**:
copyleft **por fichero**, no de red ni de programa. En la práctica: **se puede llamar desde código
propietario de Globant sin contagio, pero cualquier modificación a SUS ficheros debe publicarse.**
→ **Regla:** extender por composición en ficheros nuevos; **no parchear los suyos**. Es la diferencia
exacta que T119 estuvo a punto de borrar: un detector por subcadena lo clasifica como **AGPL-3.0** y
entonces el proyecto se descarta por copyleft de red — **293 ★ perdidas por un `grep`.**

**El límite honesto de la receta.** Los métodos de triángulo asumen un patrón de desarrollo estable
estimado sobre muchos períodos. **Un agente desplegado hace seis meses no tiene con qué llenar un
triángulo**, y un paper académico de este mismo plano ya advierte que **la experiencia empírica de
siniestralidad en IA sigue siendo escasa**. Por eso el orden correcto es el de estas tres recetas:
**primero el expediente (72), luego el dossier (73), y la provisión (74) cuando haya historia que
poner en el triángulo.** Vender la 74 el primer día es vender una cifra inventada.

## Receta 75 — **El reloj del canal, que corre sin leer la carta** (added thirty-third pass, 2026-12-01)

**Región: EMEA.** Deber: Directiva (UE) 2019/1937 + art. 87 del AI Act. Es la receta base del plano y las otras tres se montan encima.

**Piezas, con licencia leída del fichero:**
- `globaleaks/globaleaks-whistleblowing-software` — AGPL-3.0 **+ términos §7(b)/§7(c)**, 41.172 B `0492c2f65ef0` — **se despliega SIN MODIFICAR**
- `langchain-ai/langgraph` — MIT, 1.072 B `d9bb52f2e354` — el reloj
- `FiloSottile/age` — BSD-3-Clause, 1.516 B `c5d65279d029` — el sobre
- `jhpyle/docassemble` — MIT, 1.085 B `3bbc8701dbf9` — la admisión estructurada
- `ethicsportal/plugins` — MIT, 1.069 B `786eac551cd9` — **como referencia de diseño de la frontera**, no necesariamente como dependencia

**Cableado:**
1. **GlobaLeaks sin tocar, en su propio proceso y su propio contenedor.** Ni un commit encima. Esto no es pulcritud: es lo que evita el Modified Material Notice del §7(c) y su cláusula de caducidad a 6 meses, y lo que evita tener que pedir consentimiento escrito a Whistleblowing Solutions I.S. SRL para quitar el «Powered by GlobaLeaks» del §7(b).
2. **La admisión por `docassemble`**, delante del buzón: una entrevista guiada que produce **metadatos de encaminamiento** (categoría, unidad, país, si hay implicación de alta dirección, si el relato toca un sistema de IA) y deja el relato libre como **un solo campo cifrado con `age`** cuya clave la tiene el gestor, **no el servicio**.
3. **El reloj en LangGraph, y es el entregable.** Un grafo durable por expediente cuyo estado contiene **solo**: id, fecha de recepción, categoría, unidad, gestor asignado, fecha de acuse, fecha límite de respuesta, y banderas. Calcula acuse ≤ 7 días y respuesta ≤ 3 meses **contra la transposición nacional concreta**, no contra la Directiva — porque los umbrales y plazos que vinculan están en la ley nacional.
4. **La compuerta dura, y es de lectura, no de escritura:** el proceso del reloj **no tiene** la clave `age` y **no tiene** ruta de red al almacén de cuerpos. Se prueba con un test que falla si el servicio del reloj puede resolver el host del almacén. La frontera se **prueba**, no se documenta.
5. **El art. 87 como etiqueta, no como juicio.** Si la admisión marcó «toca un sistema de IA», el expediente se **encamina** a un gestor con competencia en AI Act. El agente **no decide** si hay infracción del AI Act.

**Lo que esta receta NO hace, dicho por escrito en el SOW:** no clasifica veracidad, no puntúa credibilidad, no identifica al denunciante, no resume el cuerpo. El modelo nunca ve la carta.

---

## Receta 76 — **El libro de la ventana de un año: el expediente que desmonta una presunción de represalia** (added thirty-third pass, 2026-12-01)

**Región: APAC (Japón).** Deber: 公益通報者保護法 reformada, **en vigor 1-dic-2026**. Es la receta más urgente del pase porque la fecha es **hoy**.

**El hecho jurídico que fija el diseño:** toda acción adversa **dentro de un año** desde la denuncia **se presume represalia**, con pena de hasta 6 meses de prisión o 300.000 JPY para la persona y hasta 30.000.000 JPY para la empresa. La presunción la desmonta **la empresa**, no el denunciante. Y las penas **no** alcanzan degradaciones ni reasignaciones — así que la conducta que hay que poder reconstruir es precisamente la que la pena no castiga.

**Piezas:** el reloj de la Receta 75 (`langgraph`, MIT) + el almacén de eventos de personal, que es un sistema del cliente (HRIS) y **no** se vendoriza.

**Cableado:**
1. **Un libro de dos columnas, append-only y sellado temporalmente:** a la izquierda, el evento «denuncia recibida» (solo id y fecha, nunca contenido); a la derecha, **todo** evento de personal sobre el denunciante durante 365 días — incluidos los que la ley no penaliza: cambio de puesto, de reporte, de retribución, de turno, de ubicación, evaluación, y **no renovación de contrato** (el ámbito nuevo cubre autónomos hasta un año después de terminar el contrato).
2. **La unión se hace por pseudónimo estable, no por identidad.** El libro liga `id_denuncia` ↔ `id_persona_seudonimizada`; la tabla que resuelve el pseudónimo vive bajo el control del responsable de respuesta designado (obligatorio **a partir de 300 empleados**), no en el servicio.
3. **La salida es un REPORTE DE EXCEPCIONES, no un dashboard:** «estas N acciones de personal cayeron dentro de la ventana de presunción y no tienen justificación documentada **anterior** a la fecha de la denuncia». La frase operativa es *anterior a*: una justificación escrita después de la denuncia no desmonta nada.
4. **El agente redacta la solicitud de justificación al mando, y el responsable designado la emite.** La frontera del pase 19 de education sigue valiendo en su mitad de emisión: el agente calcula y arma; el humano responsable emite.

**Hueco honesto:** no existe formato ni esquema publicado japonés para esto, ni oferta open source japonesa. Esta receta se construye entera; no hay nada que adoptar.

---

## Receta 77 — **El expediente de «nos enteramos antes»: la cara defensiva donde no hay deber de canal** (added thirty-third pass, 2026-12-01)

**Región: North America.** No hay mandato de canal interno: hay un **programa de recompensa** de la SEC bajo Dodd-Frank. Así que no se vende el buzón — se vende la prueba de orden temporal.

**El hecho que se discute en una escalada:** si la empresa conoció internamente el hecho **antes** de que lo conociera el regulador, y si lo que hizo después **no** fue represalia.

**Piezas:** el reloj de la Receta 75 (`langgraph`, MIT) + `opensanctions/yente` (MIT, 1.092 B `880bac983029`) en la cara de contraparte + el libro sellado de la Receta 76.

**Cableado:**
1. **Instantáneas inmutables y fechadas de tres hechos**, y solo tres: cuándo entró el reporte, cuándo se asignó, cuándo se cerró con qué disposición. Nada de contenido. Es el mismo artefacto que el pase 19 de automotive diseñó para el registro de dispositivos de NA, y por idéntica razón: lo que se afirma en una auditoría es **«esto estaba así EN ESTA FECHA»**.
2. **El cruce de contraparte con `yente`** sobre la **persona jurídica señalada** — nunca sobre el denunciante. Cruzar la identidad del denunciante contra una lista externa es la violación exacta que la Directiva prohíbe, y es un reflejo técnico que hay que prohibir en el diseño, no en la formación.
3. **El enganche con el AI Act, que es lo diferencial en 2026:** etiquetar los reportes que tocan sistemas de IA y mantener su propio contador. La razón está en la tendencia 64: **el canal está vivo y las obligaciones de alto riesgo del Anexo III no son exigibles hasta el 2-dic-2027**. Una empresa que reciba denuncias de IA durante ese año y no tenga contador ni ruta llega a dic-2027 con un pasivo que no sabe medir.
4. **Nada de scoring de credibilidad.** Las fuentes de práctica de 2026 advierten que los pasos que puedan caracterizarse como represalia siguen siendo arriesgados **aunque la denuncia resulte infundada**. Un score de credibilidad es, en un litigio, la prueba documental de que la empresa prejuzgó.

---

## Receta 78 — **El informe de parámetros del art. 57: evidencia por parámetro, con fecha anterior al hecho** (added thirty-third pass, 2026-12-01)

**Región: LATAM (Brasil).** Deber: ninguno — **atenuante**. Lei 12.846/2013 obliga a que los mecanismos de integridad se **consideren al dosificar la sanción**; el Decreto 11.129/2022 define el programa en el **art. 56** y sus **parámetros de evaluación en el art. 57**.

**Quién compra, y es la inversión de la venta habitual:** no Compliance como obligación, sino quien **negocia la sanción**. El entregable no es el canal: es la prueba fechada de que el programa **existía y operaba antes del hecho**. Un canal montado después de la investigación no atenúa nada.

**Piezas:** el libro sellado de la Receta 76 + el reloj de la Receta 75 + `docassemble` (MIT) para la captura de evidencia por parámetro.

**Cableado:**
1. **La unidad de salida es el PARÁMETRO del art. 57, no el expediente.** Un bloque por parámetro — compromiso de la alta dirección, formación, gestión de riesgos, controles internos, diligencias basadas en riesgo, monitorización continua, canal con política de incentivo y protección — y en cada uno, **evidencia con fecha**: actas, listas de asistencia con fecha, versiones de política con su commit, estadísticas del canal por trimestre.
2. **Toda evidencia se ancla a una fecha verificable y anterior**, con sellado temporal. La pregunta que responde el documento es «¿qué había el día del hecho?», no «¿qué hay hoy?».
3. **Estadísticas del canal sin contenido del canal:** volumen por categoría, tiempos de acuse y cierre, tasa de anonimato, tasa de represalia alegada. Todo del reloj, nada del cuerpo.
4. **Compuerta de alcance, por escrito en el SOW:** esto **no** es un programa de integridad ni una opinión de que el programa sea adecuado. Es el expediente con el que el cliente y su abogado argumentan el atenuante. **El agente calcula, arma y recomienda; el humano responsable emite** — y en este plano se añade una segunda frontera, la del pase 33: **quién tiene derecho a NO ser leído.**

**Marcado:** si el **Decreto 12.304** y la **Portaria 226** de 2026 resultan reales y tocan la evaluación por la CGU, esta receta cambia de deber atenuante a deber fechado. **Re-chequear antes de proponerla.**

## Receta 79 — **Una recolección, dos emisores**: el SBOM del CRA y la posición de licencia salen del mismo barrido (added thirty-fourth pass, 2026-12-01 · EMEA)

**El problema que resuelve, y es de presupuesto, no técnico.** El cliente recoge su inventario de software **dos veces**: una para el **SBOM** que el Cyber Resilience Act le exige como fabricante (obligaciones de reporte **desde el 11-sep-2026**, secundario), y otra para responder a una **notificación de auditoría** de Oracle, SAP, IBM o Microsoft. Dos equipos, dos herramientas, dos presupuestos, **un solo acto de recolección**. Y el detalle que lo hace no trivial: **SWID, el formato que ISO publicó justamente para el lado de las licencias, fue DESCARTADO de los elementos mínimos de SBOM de CISA** — así que **no se puede servir a los dos deberes con un artefacto; se sirven con una recolección y dos emisores.**

**El cableado:**

1. **Recolección** — [`osquery/osquery`](https://github.com/osquery/osquery) (23.818 ★). **Se elige Apache-2.0** de su dual `Apache-2.0 OR GPL-2.0-only` y **la elección se documenta en el SOW** (su `LICENSE` raíz de 373 B es solo un puntero; los textos están en `LICENSE-Apache-2.0` y `LICENSE-GPL-2.0`). Es la **única** pieza de la capa de descubrimiento que admite entregable propietario.
2. **Normalización** — tabla de hechos propia: `(host, producto, versión, editor, ruta, fecha_de_observación)`. Es código del cliente, sin herencia de licencia.
3. **Emisor A, expediente CRA** — SPDX/CycloneDX, con [`protobom/protobom`](https://github.com/protobom/protobom) (Apache-2.0, ya en esta KB) para convertir entre ambos y absorber el desacuerdo de formatos.
4. **Emisor B, posición de licencia** — SWID/19770-2 con [`veraison/swid`](https://github.com/veraison/swid) (Apache-2.0, Go) si el stack es Go, o [`Labs64/swid-generator`](https://github.com/Labs64/swid-generator) (Apache-2.0, Java) si es JVM. **Validar siempre** con [`usnistgov/swid-tools`](https://github.com/usnistgov/swid-tools) (`swidval`, **dominio público + CC0**) — un tag que no valida contra 19770-2:2015 + NISTIR 8060 no es un tag débil, **no es un tag**.
5. **Lo que NO se promete** — el paso 4 produce *qué hay instalado*, **no la posición de licencia**. Eso es la Receta 80 y es trabajo contractual.

**Frontera de licencia:** todo Apache-2.0 o dominio público. **Es la única receta de este plano sin copyleft en la ruta crítica**, y por eso es la primera que se propone.

**Lo que se vende:** la convergencia de dos presupuestos en uno, no la herramienta.

---

## Receta 80 — **El traductor de métrica de fabricante**: el hueco real del plano, y por qué el agente no firma (added thirty-fourth pass, 2026-12-01 · North America)

**El hueco, medido.** `license entitlement reconciliation audit` ordenado por `updated` devuelve **CERO repos**. Lo único que existe es [`vamsipenmetsa9/sam-license-reconciler`](https://github.com/vamsipenmetsa9/sam-license-reconciler) (MIT, **0 ★**, posición por dispositivo/usuario/core y coste de *shortfall*) y **corre sobre datos sintéticos**: sirve de **lógica de referencia**, no de herramienta. Mientras tanto la capa de descubrimiento tiene 23.818 ★. **Nadie open source traduce inventario a la métrica del contrato**, que es exactamente donde está el dinero.

**Por qué nadie lo hace: la métrica no es contable desde el equipo.**

- **Oracle Java SE Universal Subscription** → el divisor es **la plantilla**, no la instalación: incluiría empleados a tiempo completo y parcial, agentes, contratistas y consultores, **usen Java o no** (secundario, consultoras). El input no sale del CMDB, **sale de RRHH**.
- **SAP Digital Access** → se cuentan **nueve tipos de documento** creados en el núcleo digital. El input **sale de los logs de integración**, no del inventario de software.

**El cableado:**

1. **Hechos de instalación** — la tabla normalizada de la Receta 79.
2. **Hechos de plantilla** — *feed* de RRHH con **definición explícita y fechada** de qué cuenta como «empleado» bajo el contrato de ESE cliente. Es el campo que decide la factura de Java.
3. **Hechos de documento** — contadores por tipo de documento desde los logs de integración (storefront, EDI, RPA, interfaces). Para el eje SAP.
4. **El mapeo, que es el entregable de verdad** — un fichero **versionado en git, por cliente**, que traduce `(producto, edición, métrica contractual) → fórmula de cálculo`, **con cita literal de la cláusula y la fecha del contrato del que se leyó**. Sin cita, la línea no entra.
5. **Reporte de EXCEPCIONES, no dashboard** — tres cubos y nada más: **déficit** (hay que comprar), **shelfware** (hay que reclamar), y **NO DETERMINABLE** (falta cláusula, definición o dato). El tercero es el más valioso y el que ningún producto comercial muestra.
6. **La frontera, por escrito en el SOW** — el agente **normaliza, propone el mapeo y marca lo que no sabe**. **La cifra que se declara al fabricante la firma una persona con mandato.** No es una frontera ética como la del pase 33: es que **una posición de licencia es una afirmación frente a una contraparte que puede litigarla**, y el documento que decide no es el inventario sino **el contrato del cliente**, que no es público ni uniforme ni legible por esquema.

**Lo que NO se dice nunca:** que el resultado es «conformidad». No hay norma contra la que conformar — hay un contrato privado. Se entrega **una posición defendible y su trazabilidad**, y se dice así.

---

## Receta 81 — **El expediente de autoevaluación defendible**: fechado, inmutable, reproducible (added thirty-fourth pass, 2026-12-01 · LATAM)

**Por qué LATAM y por qué esta forma.** Es la **única región del plano con una magnitud de exposición publicada** — **52% de software no licenciado**, Brasil 5.º y México 17.º del ranking global, atribuido a la BSA Global Software Survey (⚠️ **leído en la web de un despacho de PI, no en la fuente**: `www.bsa.org` da HTTP 000 por el proxy; año de edición no confirmable). Y la ruta que el propio régimen ofrece es la **autoevaluación voluntaria** (campaña de License Compliance Services de BSA en Brasil — ⚠️ con **~1.238 días de antigüedad** en su propia página: programa histórico, no actividad corriente). **Si la ruta es la autoevaluación, el producto no es el dashboard: es el expediente.**

**El cableado:**

1. **Sustrato, con larga implantación local** — [`OCSInventory-NG/OCSInventory-Server`](https://github.com/OCSInventory-NG/OCSInventory-Server) (GPL-2.0) + [`glpi-project/glpi`](https://github.com/glpi-project/glpi) (GPL-3.0, 6.699 ★). Pareja histórica y muy desplegada en Brasil. **Ambas GPL: se integran por API desde un servicio separado y NO se vendoriza fuente** en un entregable propietario.
2. **La capa que no existe y es el entregable: EVIDENCIA.** Instantáneas **inmutables y fechadas** del parque, con hash de contenido, versión del recolector y versión de las reglas de normalización. Porque **el hecho que se discute después es «esta instalación existía en esta fecha»** — la misma forma de prueba que el pase 19 de automotive identificó para el registro de dispositivos de NA y que el pase 33 pedía para el expediente del canal.
3. **Reproducibilidad** — el expediente debe poder **re-generarse y dar el mismo resultado**: método, versión y fecha dentro del propio artefacto. Un número sin método no es defendible.
4. **Política de retención declarada**, decidida antes de recolectar y escrita en el SOW.
5. **Qué NO se tabula, y se dice al cliente** — [`vaamonde/ocsinventory`](https://github.com/vaamonde/ocsinventory) (73 ★, GPL-3.0) aparece alto en las búsquedas en portugués y es **material docente con el repositorio CONGELADO por su propio autor** (último push **2021-12-08**). Se nombra para que nadie lo confunda con una herramienta.

**⚠️ No trasladable:** las cifras de daños de **750–150.000 USD por título** que circulan son el **rango estatutario de copyright de EEUU**, no brasileño, y vienen de una anécdota de foro. **No citar como riesgo local.**

---

## Receta 82 — **El inventario portable**: lo único que sobrevive donde no hay esquema (added thirty-fourth pass, 2026-12-01 · APAC)

**Por eliminación, y se dice por qué.** Se buscó APAC contra este plano y **ninguna fuente abordó términos de licencia de software ni cumplimiento de licencias**: no hubo respuestas débiles, **no hubo respuestas**. Japón va por *soft law* (estándares voluntarios **desde abril-2026/FY2026**, reporte obligatorio por fases **desde 2027**); India tiene fuentes que **se contradicen** entre enfoque no estatutario y **legislación de IA dedicada señalada en julio-2026**, más la **nueva Regla 3(3)** de las IT Rules para contenido generado por IA. **Nada de eso es el eje de licencias.** Es la misma forma que automotive c19 halló en Japón: **sin esquema publicado no hay contra qué escribir código.**

**La consecuencia de diseño:** el deber de licencia en APAC **existe y es el mismo contrato global** de Oracle y SAP, pero **no hay artefacto local**. Entonces lo único portable es la **recolección**, y se vende como cimiento — no como conformidad.

**El cableado:**

1. **Recolector único y jurisdiccionalmente neutro** — [`osquery/osquery`](https://github.com/osquery/osquery), Apache-2.0 **elegido** del dual. Corre igual en Tokio que en Pune y **no depende de ningún esquema regulatorio local**.
2. **Identificación** — [`veraison/swid`](https://github.com/veraison/swid) (Apache-2.0). SWID es un estándar **ISO**, no una norma nacional: **es lo que viaja entre jurisdicciones** sin reescribirse.
3. **Alcance POR PAÍS, no por región** — Japón e India no comparten instrumento ni calendario. Un engagement «APAC» que los trate como uno construye la integración dos veces. (Es el mismo error que automotive c19 documentó para India: tratar el deber de telemática y el de aptitud como dos proyectos cuando **se liquidan en la misma cola**.)
4. **Fase 2 explícitamente contractual** — la posición de licencia se presupuesta **aparte** y se declara dependiente de la lectura del contrato del cliente (Receta 80). **No se promete conformidad contra una norma que en esta región no existe.**

**La trampa de plataforma que hay que evitar aquí:** si el stack elegido es [`fleetdm/fleet`](https://github.com/fleetdm/fleet) (7.292 ★) por su gestión de dispositivos, **excluir `ee/` explícitamente del árbol entregado**: su `LICENSE` raíz parece MIT y lo es **salvo por directorio** — `docs/` es CC BY-SA 4.0 y **`ee/` exige suscripción Enterprise Edition vigente para uso en producción** (`ee/LICENSE`, 2.769 B `d9db62396fbf`, leído en este pase). **Vendorizar el árbol completo embarca un directorio de pago.**

## Receta 83 — **El ensayo de salida con cifra** (el entregable que APRA, MAS, DORA y ESMA piden «probado», y que no existe en open source)

**Para quién:** entidad regulada por **APRA CPS 230** (deber **en vigor desde 1-jul-2025**, transición de contratos vencida el **1-jul-2026**, y el propio regulador ha dicho que **pocas entidades tenían estrategias de salida probadas**), por **DORA art. 28(8)**, o que responde al borrador **MAS P004-2026** (que pide **múltiples escenarios de terminación**).

**El punto:** ninguno de esos textos pide un *documento*. Piden un **ensayo**. Un plan de salida no probado es exactamente el hallazgo que el supervisor ya ha publicado.

**Cómo se arma, con lo verificado en este pase:**

1. **Inventario de acuerdos TIC** en el formato del registro de información (DORA art. 28(3)) / registro de proveedores materiales (APRA, primer envío **1-oct-2025**, anual). **No hay repo que lo genere** — las cuatro consultas de `DORA register of information ICT third party` devuelven repos de **0-1 ★, tres de ellos creados en noviembre de 2026**. Se arma a mano o con plantilla propia; **se declara así y no se vende como automatizado.**
2. **Esquema y riesgo de migración SIN tocar producción** — [`boringSQL/dryrun`](https://github.com/boringSQL/dryrun) (BSD-2-Clause, 1.305 B `9530aa5683e9`, 37 ★): conciencia completa de esquema **desde snapshot offline**, sin que las credenciales salgan de la máquina del DBA. Y [`FROWNINGdev/orm-lens`](https://github.com/FROWNINGdev/orm-lens) (MIT, 1.068 B `6a0c572c4ae7`, 114 ★): grafo de modelos y chequeo de riesgo de migración **por parsing estático** para Django/SQLAlchemy, servido al agente por MCP. **Las dos piezas permiten ensayar sin ventana de mantenimiento, que es lo que hace el ensayo repetible.**
3. **Movimiento real de los bytes** — [`rclone/rclone`](https://github.com/rclone/rclone) (MIT por texto, raíz `COPYING` 1.095 B `8cd2e9e750b9`, **61.456 ★**). Se cronometra. **La cifra que se entrega es el tiempo medido y el coste medido, no una estimación.**
4. **Reproducibilidad del plano de control** — [`crossplane/crossplane`](https://github.com/crossplane/crossplane) (Apache-2.0, 11.374 B `f2f9d4a90cfa`).
5. **El acta.** Fecha, alcance, qué falló, cuánto tardó, **quién lo firma.**

**La frontera, y es el motivo de ser de la receta:** el agente ejecuta el ensayo y produce la evidencia. **«Probado» es una aserción ante un regulador y la firma una persona con mandato**, porque si la salida no funciona el día que importe, responde esa persona. Ver `agents/top.md`.

---

## Receta 84 — **La salida del agente** (el hueco que ninguna región cubre, y el único que se arregla gratis)

**El problema, medido:** el deber de conmutación habla de **datos**. Prompts, evaluaciones, ajustes finos, índices vectoriales y memoria **caen en un hueco definicional**. Y aunque se entregaran, **los embeddings son específicos del modelo**: cambiar de proveedor obliga a re-embeber el corpus completo. No hay formato de intercambio: `vector database migration export embeddings` → **0 repos**. La única propuesta, [`Vektor-Memory/Vex`](https://github.com/Vektor-Memory/Vex) y su `.vmig.jsonl` (Apache-2.0, **11.357 B** `c71d239df917`), tiene **8 ★ y ningún push desde el 15-jun-2026**. **No se recomienda como dependencia; se cita como señal de que el hueco está reconocido y vacío.**

**La receta, y se ejecuta en fase 0 o no se ejecuta:**

1. **Embeddings en base propia del cliente** — [`pgvector/pgvector`](https://github.com/pgvector/pgvector), **PostgreSQL License**, 1.104 B `6bba9ebeb73e`, 23.901 ★. ⚠️ **La API dice `NOASSERTION`; es permisiva, verificado por bytes.** Los vectores viven como filas junto a los datos de negocio, en una instancia que el cliente ya posee.
2. **Estado conversacional y memoria en almacén propio**, nunca solo en el servicio del proveedor del modelo.
3. **Corpus fuente conservado y versionado**, porque **re-embeber es la única salida real** de un cambio de modelo: si el corpus no está, los vectores no se pueden regenerar y la pérdida es definitiva.
4. **Suite de evaluaciones como artefacto del repositorio del cliente**, no del proveedor: es lo que permite demostrar que el agente sustituto hace el mismo trabajo — **la equivalencia funcional del art. 30 aplicada al agente**, que es justamente lo que `functional equivalence cloud` → **0** dice que nadie ha instrumentado.
5. **Formato de tabla abierto por debajo** — [`apache/iceberg`](https://github.com/apache/iceberg) (Apache-2.0). ⚠️ Al leer su licencia, **anclar en el texto hasta `END OF TERMS AND CONDITIONS`**: su raíz `LICENSE` tiene **16.961 B** porque le añaden **145 líneas de atribuciones de dependencias**.

**Por qué esto es una receta y no una opinión:** el coste de los cinco puntos **en fase 0 es cero** — son decisiones de diseño. Después del build, **cada uno es un proyecto de migración.** El valor que se vende es el momento, no la tecnología.

---

## Receta 85 — **La diligencia de licencia de la plataforma de destino** (tres de nueve plataformas no tienen la licencia que dice la etiqueta)

**Cuándo se aplica:** siempre que se elija el ERP/CRM/plataforma al que se va a migrar, o sobre el que se va a construir. **Medido en este pase sobre nueve plataformas reales** (ver `verticals/solutions.md`).

**Los cuatro chequeos, en este orden:**

1. **Leer la concesión por BYTES, no la etiqueta.** `odoo/odoo` → la API dice `NOASSERTION` y el fichero dice **LGPL-3.0** (43.529 B `abc09dad5f84`). `pgvector` → `NOASSERTION` y es **PostgreSQL License**. `hcengineering/platform` (Huly) → **EPL-2.0** (14.197 B `8c349f80764d`) **mientras los roundups de 2026 dicen «Apache 2.0»**.
2. **Escalera de ficheros que incluya `COPYRIGHT*`, no solo `COPYING*`.** La raíz de Odoo es **un puntero** (`For copyright information, please see the COPYRIGHT file.`) y **`COPYRIGHT` no es `COPYING`**: son dos palabras distintas. Una escalera sin ese término deja sin resolver el ERP más estrellado del mundo. Buscar **a cualquier profundidad**, pero **anclar el veredicto en la raíz** — y descartar `deps/`, `vendor/`, `node_modules/`.
3. **`grep` de marcadores POR FICHERO.** `twentyhq/twenty` (61.795 ★) dice «**mostly** AGPLv3… with two qualifications»: **934 de 47.917 ficheros** llevan `/* @license Enterprise */` y **no** están bajo AGPLv3, e incluyen el **sistema de permisos** y la **facturación**. **Los derechos no se pueden determinar desde la raíz.** Quien vendorice el árbol embarca código comercial.
4. **Buscar condiciones FUERA de la concesión, sobre todo si la etiqueta es permisiva.** `nocobase/nocobase`: `LICENSE.txt` 13.764 B `b6a4a492ae94`, primera línea **`Updated Date: November 16, 2026`**; incorpora **Apache-2.0 por referencia** (cl. 4.2) y añade términos suplementarios — cl. **5.2** prohíbe quitar la marca «AI + NocoBase» y su enlace **de la esquina inferior izquierda de la interfaz**, y cl. **6.6** exige **licencia comercial** para quitarla. En la versión china los suplementos **prevalecen sobre Apache-2.0**.

→ **El criterio de parada, y es la lección del pase: la etiqueta permisiva es la que menos se audita y por eso la que más cuesta.** Un despliegue **marca blanca para un cliente** —el producto típico de este negocio— **incumple la cláusula 5.2 de NocoBase por defecto**. Y la licencia **se modifica por anuncio con efecto automático** y está **versionada** (NocoBase 3 y 2 son «productos independientes»). **Hay que guardar la fecha y el sha del fichero, no la etiqueta.**

---

## Receta 86 — **Vender la salida en la entrada** (el error de alcance que invalida las tres recetas anteriores)

**El error, dicho primero:** presentar el plan de salida como un **servicio de terminación**. No se vende, y el motivo es estructural: **el cliente lo compra en el momento en que menos palanca tiene** —después de decidir irse, con el proveedor saliente sin incentivo de cooperar y el presupuesto ya comprometido en el destino. Y Globant cobra habitualmente del lado al que se **entra**.

**El encuadre que sí funciona, y cambia por región:**

| Región | Qué se invoca | Quién firma el cheque |
|---|---|---|
| **EMEA** | **Conformidad con fecha.** Data Act art. 29(1) **12-ene-2027**; DORA art. 28(8) estrategia de salida **probada**; ESMA exige planes **probados**. El Digital Omnibus **no la aplazó**. | Compliance / CISO |
| **APAC** | **Hallazgo de supervisión ya publicado.** APRA CPS 230 en vigor desde **1-jul-2025**, enmiendas **1-jul-2026**, y el regulador dice que **pocas entidades lo tenían probado**. MAS P004-2026 pide **múltiples escenarios**. | Riesgo operacional |
| **Norteamérica** | **Dinero, porque no hay norma.** El egreso gratuito de AWS/Google es un **programa de créditos**: exige solicitud, salida **completa en 180 días** y se devuelve en créditos. **Para cobrarlo hay que poder salir dentro del plazo** — y eso no se sabe sin ensayarlo. | CFO / FinOps |
| **LATAM** | **Preparación, no conformidad.** La LGPD art. 18(V) condiciona la portabilidad a un reglamento de la ANPD **que no se ha emitido** y que **salió de la agenda 2026**. No se promete cumplimiento de un estándar inexistente. | CTO / Arquitectura |

**Y la regla de alcance que evita el proyecto equivocado:** lo que se vende **no** es una herramienta de scoring de riesgo de proveedor ni un dashboard de concentración. Es **tres artefactos**: (a) el **inventario** de acuerdos en el formato del registro, (b) el **ensayo fechado con tiempo y coste medidos** (Receta 83), y (c) las **cuatro decisiones de arquitectura** que hacen la salida posible (Receta 84) — tomadas en fase 0, donde cuestan cero.

**El argumento de una línea para el comité:** *el derecho a irse ya está escrito en EMEA y en APAC, y el 88 % de las empresas que ya opera agentes no puede llevárselos* — porque el deber cubre los datos y **los embeddings sin su modelo no son datos útiles**. **Quien diseña la salida el día uno la tiene gratis; quien la diseña el día de la salida la paga dos veces.**

## Receta 87 — **El validador GIR con diagnóstico por campo** (el hueco permisivo del plano, y el único entregable que el regulador no cubre)

**El problema, en palabras del propio regulador:** la administración noruega documenta que la validación XSD es condición previa para entregar la GIR y que, si falla, **el fichero se rechaza sin código de error específico, sólo `'XSD validation failed'`**. El obligado tiene un fichero de decenas de miles de bytes, un plazo, y ninguna pista.

**Por qué es un hueco y no un mercado ocupado:** de los tres validadores localizados, `marchof/gir.tax` es **GPL-3.0** (copyleft fuerte, no empotrable en entregable propietario), `baxsm/globe` **no tiene fichero de licencia** y `Adel-Alqallaf/GIR-XML-Validator` **no existe** (404 en `ls-remote`, pese a estar descrito función por función por los buscadores). **No hay validador GIR permisivo.**

**Cómo se monta, con piezas verificadas en este pase:**

1. **Esquema y semántica** — partir del esquema XML de la GIR de la OCDE (la administración noruega enlaza los materiales de soporte oficiales desde `Skatteetaten/suppleringsskatt`) y del fichero de muestra `testfile_gir_v1.xml` (54.589 B, declara `GLOBEXML_V1.0.xsd`). **Usar la muestra como referencia de lectura, NO redistribuirla: el repo no tiene licencia.**
2. **Reglas de errata** — replicar la *idea* de `baxsm/globe` (`engine/src/errata/rules.test.ts`): un conjunto de reglas que marque los campos donde un fichero conforme debe llevar un **valor corregido por errata distinto del calculado por el obligado**. Sin licencia ⇒ se reimplementa la idea, no se copia el código.
3. **Contrato de aceptación real** — leer `hmrc/pillar2` (**Apache-2.0**, 11.357 B `c71d239df917`) para saber qué acepta de verdad una administración: `SubmissionType.scala` enumera `GIR_CREATE`, `GIR_AMEND`, `GIR_DELETE`, y las rutas `POST /submit-uk-tax-return`, `POST /overseas-return-notification/submit`, `POST /below-threshold-notification/submit`. **Es permisivo: aquí sí se puede partir del código.**
4. **Pruebas contra un stub público** — `hmrc/pillar2-external-test-stub` (Apache-2.0) existe precisamente para que terceros prueben sin tocar producción. Y `hmrc/pillar2-stubs` para el desarrollo local.
5. **Versionado como requisito de primera clase** — dos formatos simultáneos: el anterior para ejercicios cerrados antes del 31-dic-2025 y la **GIR revisada de 11-sep-2026** para los posteriores, con fecha de corte del esquema fijada por la OCDE en la guía para administraciones (ver Tendencia 71).

**Lo que se entrega:** diagnóstico por campo con ruta XPath, versión de esquema detectada y errata aplicable. **Licencia del entregable: permisiva, porque el hueco es exactamente ése.**

## Receta 88 — **El motor GloBE auditable sobre la única base MIT completa que existe**

**Punto de partida, verificado por bytes y por árbol:** `GAN-jun-jpg/pillar-two-tool` — **MIT** (1.068 B, sha256 `032712e69f86`), commit 2026-11-20, Python. `calculator.py` implementa la cascada completa: `calc_etr`, `calc_topup_tax`, `substance_cap`, `check_safe_harbour`, `calc_etr`, `allocate_iir` (incluido `_allocate_iir_multi_parent` para estructuras de matriz múltiple), `allocate_utpr` y `apply_qdmtt`. **Es el único motor GloBE completo con licencia permisiva del plano y tiene 0 ★.**

**Cómo se compone:**

1. **Núcleo de cálculo** — `GAN-jun-jpg/pillar-two-tool` (MIT). Advertencia real: documentación en chino. Presupuestar traducción del dominio fiscal, no sólo de la interfaz.
2. **Segundo motor para prueba diferencial** — `amarallr/oecd_p2` (**Apache-2.0**, 11.357 B `c71d239df917`, JavaScript, en portugués). Dos motores independientes sobre el mismo caso: donde discrepan está el riesgo. **Excluir `prompts/` del fork: el `NOTICE` lo saca de la concesión Apache.**
3. **Prueba de jurisdicción única** — `manea/dmttcheckae` (**MIT**, 1.072 B `558cd2f2034c`) como caso de control para Emiratos; `keithwongcpahk-glitch/beps2-pillar-two` como referencia de lectura para HK/SG/JP (**sin licencia: leer, no empotrar**).
4. **Capa de conocimiento para el agente** — `openaccountants/openaccountants` tiene `agent-skills/pillar-two-globe-minimum-tax/SKILL.md` y `agent-skills/je-pillar-two/SKILL.md` entre 231 skills. **AGPL-3.0: utilizable como referencia y en despliegue interno; NO empotrable en un producto propietario del cliente.** Si el cliente quiere el conocimiento dentro de su producto, se reescribe.
5. **Herramienta determinista para el agente, no acceso libre** — exponer el motor al agente como función acotada (entradas: ingresos, impuestos cubiertos, nómina, activos materiales por jurisdicción; salidas: ETR, beneficio excedentario, top-up, asignación IIR/UTPR/QDMTT). Es la forma que esta KB ya adoptó en el pase 17 para el documento fiscal: **herramienta determinista y acotada en lugar de acceso libre**.

**Regla de alcance que hay que decir en la propuesta:** el agente **no es el declarante**. Calcula, explica y prepara; firma y presenta el obligado. Misma frontera que el pase 17 fijó para el documento fiscal («el agente no puede ser el emisor»).

## Receta 89 — **El pipeline permanente de datos de entidades** (el entregable que sobrevive al cambio de esquema)

**Por qué esta receta y no un «módulo de Pilar Dos»:** medido en este pase, **ningún ERP abierto produce datos GloBE**. Odoo: `QDMTT` 0, `"pillar two"` 0, `"GloBE Information Return"` 0 (los 244 aciertos de `GloBE` son el icono y traducciones). ERPNext: 0. No hay módulo abierto y, a diferencia del rebate de proveedor en `retail`, **tampoco hay add-on comercial de terceros**. Lo que existe es propietario y de plataforma: Oracle Cloud EPM, Lucanet (que declara presentación de GIR y QDMTT), EY GloBE Engine.

**La forma del entregable:** no un módulo, sino un **pipeline de datos de entidades** que se alimenta del sistema de consolidación que el cliente ya tiene y cuya primera salida es la GIR. Una de las fuentes de este pase lo formula igual: convertir la primera presentación en **el arranque de un pipeline permanente**, no en un proyecto de una vez.

**Montaje:**

1. **Origen** — el sistema de consolidación existente (no se sustituye). Oracle Cloud EPM admite por su propia ficha recolección automatizada **y manual**: la parte manual es el trabajo real y es donde se mide el alcance.
2. **Mapa de datos por entidad y jurisdicción** — ETR, impuestos cubiertos, nómina y activos materiales (para la exclusión por sustancia), participaciones. La reducción de la GIR de septiembre de 2026 **elimina** los cálculos GloBE para jurisdicciones sin QDMTT y los cálculos IIR/UTPR con su información de estructura: **el mapa depende de la versión**, así que se versiona.
3. **Cálculo** — Receta 88.
4. **Validación antes de enviar** — Receta 87. Obligatorio por el rechazo sin diagnóstico.
5. **Capa de formularios para los huecos manuales** — NocoBase (AGPL-3.0) o equivalente, **sobre datos ya calculados**, nunca como sistema de cálculo.

**Lo que hace defendible la venta:** el pipeline no caduca con el esquema. El cálculo y el formato cambian (enero 2026, septiembre 2026, próxima fecha de corte por determinar); **el inventario de entidades y su linaje de datos, no.**

## Receta 90 — **La due diligence de jurisdicción antes de prometer un alcance** (el error que invalida las tres recetas anteriores)

**El error:** vender «cumplimiento Pilar Dos» como un alcance global uniforme. **No lo es, y en dos regiones el producto correcto es otro.**

**La comprobación, por región, con lo medido en este pase:**

| Si el cliente es… | Lo que NO se le puede vender | Lo que sí |
|---|---|---|
| Grupo con matriz en **EE. UU.** | Un motor GloBE completo para ejercicios **desde 1-ene-2026**: el paquete *side-by-side* de 5-ene-2026 exime a los grupos de matriz estadounidense del ámbito de la mayoría de las reglas GloBE | **Remediación de 2024 y 2025, que siguen plenamente obligados** (incluida la GIR de 2024 vencida el 30-jun-2026), más vigilancia de la condicionalidad: la elegibilidad de EE. UU. se describe como dependiente de mantener el CAMT y no rebajar materialmente el tipo del impuesto de sociedades |
| Grupo en **Colombia** | Un motor GloBE: Colombia aplica **su propio** mínimo doméstico que fija un suelo de ETR del 15% **sin mecánica Pilar Dos** | Un cálculo de **tasa mínima doméstica**, que es otro artefacto |
| Grupo en **México** o **Chile** | Un proyecto de implantación: México se ha limitado a IVA de plataformas digitales y Chile **pausó** la implantación | **Vigilancia y preparación de datos** (Receta 89), que es válida sin norma local |
| Grupo en **Brasil** | Suponer IIR/UTPR | **QDMTT**: adicional de CSLL por la Ley 15.079/2024 sobre la renta neta GloBE de cada entidad brasileña. **Las fuentes DISCREPAN sobre si Brasil adoptó también el IIR** — verificar en el texto primario antes de cotizar |
| Grupo en **Hong Kong** | Tres presentaciones separadas | La declaración **tres-en-uno** de *Top-Up Tax* que combina GIR, QDMTT e IIR, con notificaciones previas más tempranas |
| Grupo en **Japón** | Presentación central para cualquier ejercicio | Presentación central en Japón **sólo para ejercicios iniciados a partir del 1-abr-2024**, por la fecha de arranque del QIIR |

**Regla general del pase, y es la que se aplica antes de las Recetas 87-89:** en este plano la pregunta previa no es «¿qué construimos?» sino **«¿está este cliente dentro del ámbito, en qué ejercicio y bajo qué mecánica?»**. Dos de las cuatro regiones tienen hoy **menos** obligación que hace un año, no más. Un alcance que no verifique jurisdicción y ejercicio promete trabajo que el cliente no necesita — y en EE. UU. promete exactamente lo contrario de lo que necesita, que es **remediación retrospectiva**.

## Receta 91 — **La unión de DOS repos MIT, porque el plano está partido en dos y ninguno lo cubre solo**

**El problema, medido, no supuesto:** los dos requisitos que los reguladores pidieron en 2026 viven en repos **disjuntos**. `sarvesh172000/lease-desk` hace remedición por modificación (219 `remeasur` / 375 `modificat`, 119 ficheros de prueba) y puntúa **0 y 0** en vencimientos no descontados y análisis de vencimientos. `hanzili/asc842-ifrs16-lease-cli` emite la escalera no descontada conciliada (32 `undiscount`) y puntúa **1 y 1** en remedición. **Ambos MIT. Ninguno sirve solo.**

**El cableado concreto:**

1. **`hanzili/asc842-ifrs16-lease-cli` como kernel citable de clasificación y revelación.** Se usa como biblioteca ESM (cero dependencias, así que entra en cualquier *runtime*). `evaluateClassificationTest()` devuelve los **5 criterios de ASC 842-10-25-2 con el apartado (a)–(e) citado** y un `auditRationale` en texto: eso es exactamente lo que un papel de trabajo necesita. `buildFootnoteDisclosurePack()` produce los cubos Año+1…Año+5 + *Thereafter*, el total no descontado, el interés imputado y **la varianza de conciliación con puerta a 0,00**.
2. **`sarvesh172000/lease-desk` como motor de estado y de modificaciones.** `engine/remeasurement.py::propose()` toma `ProposedAmendment` y devuelve `liability_delta`, `rou_delta`, `expense_catchup` y `balanced()`; `jobs/lease_versions.py` (37.327 B) guarda la historia del contrato, que es lo que la remedición exige y lo que ningún otro repo del plano tiene.
3. **La costura, y es el único trabajo real de integración:** `lease-desk` es la fuente de verdad del contrato versionado; tras cada enmienda se exporta la cartera vigente al JSON de cartera que espera `hanzili` (hay muestra en `samples/lease_portfolio.json`) y se regenera el paquete de revelación. **La puerta de aceptación de la costura es la varianza de conciliación de `hanzili` a 0,00 contra los saldos de `split_liability()` de `lease-desk`** — es decir, los dos repos se validan mutuamente sin escribir un oráculo nuevo.
4. **Lo que hay que escribir, dicho como lo que falta y no como lo que sobra:** la política de tasa de descuento por jurisdicción (ninguno de los dos la tiene) y las bandas temporales configurables (ninguno de los dos las tiene; ver Receta 92).

**Por qué esta receta y no «tomar `carbon`»:** `crbnos/carbon` cubre más superficie y está vivo hoy, pero es **AGPLv3** y la contabilidad de arrendamientos cae íntegra en esa zona (medido). Para un entregable propietario el camino es el kernel MIT; `carbon` es la opción cuando el cliente acepta autoalojar y liberar, y es **referencia de diseño gratuita** en todos los casos — en particular su rastro `.ai/specs/`, `.ai/research/`, `.ai/plans/`, `.ai/runs/`, que documenta cómo se construyó el módulo con agentes.

## Receta 92 — **La escalera de vencimientos por bandas configurables: el hueco limpio de EMEA**

**El requisito:** las prioridades europeas comunes de aplicación de **ESMA para 2026** piden un **análisis de vencimientos COMPLETO de los pasivos financieros, incluidos los pasivos por arrendamiento, sobre FLUJOS CONTRACTUALES NO DESCONTADOS**, con **bandas temporales más estrechas allí donde se concentran los reembolsos**.

**El hueco, medido:** nadie lo implementa. `hanzili` emite la escalera no descontada pero en la **forma fija de US GAAP** (cinco años + *Thereafter*), no en bandas configurables. Y al censar `time band` en los nueve árboles, los únicos aciertos están en prosa: 7 en `ifrs-skill` y 3 en `leaseaccounting` — **y al MUESTREARLOS (nunca contarlos) resultan ser de IFRS 17 de seguros y de contratos de electricidad, NO de arrendamientos.** ⇒ **Cero implementaciones ejecutables de la exigencia europea, y cero incluso en la prosa.**

**El cableado:** se parte de `disclosures.mjs` de `hanzili`, cuya función de reparto a cubos ya separa el flujo no descontado por periodo; el cambio es sustituir los seis cubos fijos por una **especificación de bandas en datos** (p. ej. `[0-1m, 1-3m, 3-12m, 1-2a, 2-5a, >5a]`, parametrizable por cliente) y **conservar la puerta de conciliación a 0,00 como invariante**: la suma de las bandas, menos el interés imputado, tiene que seguir cuadrando con el pasivo. Esa puerta es lo que convierte el entregable en auditable, y ya existe: no hay que inventarla, hay que no romperla. Se alimenta de los saldos versionados de `lease-desk` para que las bandas se recalculen tras cada modificación — que es precisamente el punto donde ESMA pide ver la concentración.

## Receta 93 — **El banco de pruebas de extracción por tipo de cláusula, porque no existe ninguno público**

**El hallazgo que la motiva:** la capa de IA de este plano (abstracción del contrato) es **íntegramente propietaria** entre lo que el mercado nombra (MRI Contract Intelligence, Yardi Smart Lease, Trullion), en abierto permisivo sólo hay tres repos de 0★, y **no se localizó NINGÚN banco de pruebas independiente de exactitud**. Las propias fuentes de proveedor admiten que hace falta revisión humana y que ningún sistema interpreta una cláusula ambigua. Las cifras de ahorro que circulan son de proveedor y no se verificaron.

**El cableado concreto, todo con piezas permisivas:**

1. **Corpus y protocolo:** `salmanrazzaq-94/document-llm-lab` (**Apache-2.0**) ya es un laboratorio reproducible de extracción sobre PDF de arrendamiento: sirve de armazón de experimento.
2. **Línea base con citación obligatoria:** `darrshangovender/lease-abstract` (**MIT**) extrae **con cita por campo**; esa es la propiedad que hace puntuable un extractor, porque permite verificar que la cita existe literalmente en el documento en vez de puntuar la respuesta. Es el mismo patrón que esta KB ya catalogó en `S-Ananth7/cuad-contract-intelligence` para contratos en general.
3. **Modelo de dominio abierto a comparar:** `regional-specter/LeaseGuard` (**MIT**, LLM de 8B *fine-tuned* para inmobiliario comercial) es la única línea base abierta específica de dominio.
4. **El oráculo, y es la pieza que hace que esto valga dinero:** los campos a extraer no se inventan — son **exactamente las entradas que el motor necesita**, y el motor es público. Se toman del esquema de `samples/lease_portfolio.json` de `hanzili` y de `ProposedAmendment` de `lease-desk`: plazo, escalones de renta, opciones de prórroga y rescisión, incentivos, costes directos iniciales, tasa. ⇒ **La métrica no es «F1 sobre cláusulas» sino «¿cambia el PASIVO el error de extracción, y en cuánto?»**: se extrae, se calcula con el kernel MIT y se mide la **desviación en el pasivo y en el ROU** frente a la abstracción humana. Eso es un número que un director financiero compra y que ningún proveedor publica.
5. **Puerta de honestidad:** publicar también la tasa de abstención — los campos que el extractor marca para revisión en vez de adivinar.

## Receta 94 — **La due diligence de dos columnas, antes de prometer cualquier alcance de equidad retributiva** (el error que invalida las tres recetas siguientes)

**El plano entero se decide con dos preguntas sobre la base de datos del cliente, y la medición de este pase demuestra por qué.** Los tres sistemas de RR. HH. abiertos más implantados tienen commit de las últimas 48 horas y **ninguno cruza sexo × retribución**: `frappe/hrms` (9.197 ★, GPL-3.0) tiene los dos datos y sólo publica un ratio de **plantilla**; `horilla/horilla-hr` (1.541 ★, LGPL-2.1) usa el sexo como **filtro**; y `minthcm/minthcm` (440 ★, AGPL-3.0) **tiene el módulo de bandas salariales del art. 5 y no tiene el sexo en el modelo de datos**.

1. **¿Está el sexo en el sistema que tiene el salario?** Si están en sistemas distintos (HRIS vs nómina externalizada), el primer entregable es la conciliación, no el cálculo, y el presupuesto cambia de orden de magnitud.
2. **¿Existe una definición de «trabajo de igual valor»?** Sin arquitectura de puestos y niveles no hay comparador, y sin comparador el art. 7 no se puede contestar aunque la brecha se calcule perfectamente.
3. **Censo de código, con la exclusión obligatoria de este pase:** al medir si la plataforma del cliente «sabe de sexo», **excluya `*/fonts/*`, `*.scss` y `*/vendor/*`**. En `minthcm` los **41 de 41** aciertos de `gender` son CSS de FontAwesome vendorizado: un censo ingenuo concluye lo contrario de la verdad.
4. **Jurisdicciones antes que algoritmos.** El mismo cliente puede deber: banda defendible en California (SB 642), informe semestral **que el Estado le calcula** en Brasil, fórmula con separación fija/parcial en Japón, y expediente del art. 10 en Italia o Malta. **Cuatro entregables distintos, no cuatro locales del mismo.**

⇒ **Nada de lo que sigue se promete antes de cerrar este punto.**

## Receta 95 — **El motor de brecha injustificada sobre un HRIS abierto: unir el método MIT con la base de datos que ya tiene las dos columnas**

**El hueco exacto:** el art. 10 exige la parte **injustificada** de la brecha (umbral 5 %), que es una descomposición de Oaxaca-Blinder — y el método existe, es MIT, y **vive en la caja del economista**, no en el HRIS.

- **Base:** `github.com/frappe/hrms` (**GPL-3.0**, 9.197 ★) — es la única de las tres que trae **RR. HH. y nómina juntas**, así que el dato salarial y el de sexo están en la misma base. Se **extiende**, no se forkea.
- **Motor:** `github.com/david-deji/oaxaca-blinder-rs` (**dual MIT OR Apache-2.0**, commit 2026-12-03) — biblioteca Rust + CLI. **Verificado por bytes: `LICENSE-MIT` 1.075 B y `LICENSE-APACHE` 9.723 B, los dos presentes.** La API de GitHub reporta sólo `Apache-2.0`: **tómese el término MIT, que es el que permite el entregable cerrado.**
- **Contraste metodológico:** `github.com/benjann/oaxaca` (**MIT**, Stata) es la referencia que citará el peritaje de la contraparte. Úsese para **validar** la salida del motor Rust antes de entregar: si los dos no coinciden en el componente no explicado, el que está mal es el entregable.
- **Cableado:** *DocType* de informe en Frappe → extracción `empleado, sexo, retribución total, puesto de igual valor, antigüedad, jornada` → CLI de `oaxaca-blinder-rs` en proceso separado → componente explicado/no explicado → comparación con el 5 %.
- **La AGPL y la GPL deciden la arquitectura:** con Frappe (GPL-3.0) la capa de agente **vive en otro proceso y habla por API**. Con `minthcm` (AGPL-3.0) la cláusula de red se activa con el caso de uso central del plano —un portal donde el empleado ejerce el art. 7 **es** uso en red—, así que **si el cliente está en MintHCM, la capa propietaria no es viable**: use Horilla (**LGPL-2.1**), la única de las tres que admite capa propietaria encima sin discusión.

⚠️ **Lo que NO se toma de este plano, y por qué:** `mikolajkuna/GAMBA` (modelos aditivos generalizados, REML) es **metodológicamente superior** a Oaxaca-Blinder y **no tiene fichero de licencia**; `mikolajkuna/slm-payequity` (QLoRA sobre Llama 3.1 8B / Mistral 7B / Phi-3.5 Mini) es **la arquitectura correcta para dato de nómina** —SLM on-premise— y **tampoco tiene licencia**. Son las dos mejores ideas del plano y las dos inservibles. **Si el cliente las quiere, el camino es pedir la concesión al autor, no copiar el código.**

## Receta 96 — **El auditor del anuncio de empleo, multijurisdiccional: el entregable de días que cubre California y Japón a la vez**

El art. 5 (banda antes de la entrevista) y la SB 642 californiana (banda como **estimación de buena fe**, prohibidas las artificialmente anchas) se auditan **sobre el texto del anuncio**, sin tocar la nómina. Es el entregable más rápido y el único que no necesita la due diligence de la Receta 94.

- **Detectores:** `github.com/drzeynepacuner/pt-directive-detectors` (**MIT**, 1.093 B verificados) — detectores en Python de cumplimiento del anuncio contra 2023/970. **Es la pieza más reutilizable tal cual de todo el plano.**
- **Línea base de mercado:** `github.com/hiring-lab/pay-transparency` (**CC-BY-4.0**, Indeed Hiring Lab) para la proporción de ofertas con salario explícito, y `github.com/urbanodx/eu-pay-transparency-data` (**CC-BY-4.0**, ⚠️ **rama `pro`, no `main`**, commit 2026-12-04) para el censo semanal de los 27. Permiten decir al cliente **dónde está respecto de su sector**, no sólo si cumple.
- **Arquitectura de puestos, que es lo que hace defendible la banda:** `github.com/sparkexp/app-hr-role-value` (**GPL-3.0**) construye roles, niveles y familias. Copyleft: proceso separado.
- **La extensión japonesa, y es aritmética simple sobre un hueco medido en CERO:** la fórmula del **男女間賃金差異** está publicada —*salario medio anual de mujeres ÷ salario medio anual de hombres × 100*, **calculada por separado para plantilla fija y para parcial/temporal, nunca agregada**— y el umbral **bajó de 301+ a 101+ trabajadores el 1-abr-2026**, multiplicando el universo de obligados. **No existe ni un repo con domicilio APAC en los 22 verificados de este plano.** Implementar esa fórmula más el desglose coreano por categoría profesional y antigüedad es trabajo de días contra una demanda que acaba de crecer.

## Receta 97 — **La conciliación brasileña: defender el número que el Estado ya calculó** (el entregable que no existe en ninguna otra región)

**Brasil invierte el plano y por eso necesita otra receta.** La Lei 14.611/2023 obliga **semestralmente** a las empresas de **100+**, y el **Relatório de Transparência Salarial se DESCARGA del Portal Emprega Brasil**: lo compone la administración con sus propios registros. ⇒ **El cliente brasileño no compra un motor de cálculo. Compra conciliación y defensa.**

- **El entregable es un diferencial, no un informe:** `nómina real del cliente` ⟷ `cifras del informe federal`, con explicación de cada divergencia (perímetro de establecimientos, rúbricas variables incluidas/excluidas, altas y bajas dentro del semestre, criterio de jornada). **Quien no puede explicar la diferencia no puede impugnar el número.**
- **Exposición cuantificada, y es la única región donde el riesgo tiene fórmula cerrada:** multa de hasta el **3 % de la nómina, limitada a 100 salarios mínimos**, más la indemnización por discriminación acreditada, que es independiente.
- **Piezas de diagnóstico disponibles, todas sin licencia y así hay que decirlo:** `Bbasilisco/Equipara` y `dafnirca/Painel-Mercado-Trabalho-Feminino` (⚠️ **sin fichero de licencia**) sirven como **referencia de visualización**, no como código a incorporar. Para México, `G10hdz/FairHire` (**MIT**, 1.063 B verificados) es la única pieza LATAM del plano que **sí** se puede incorporar.
- ⚠️ **Antes de usar este argumento en una propuesta:** la validación de la ley por el **STF (ADI 7.612, ADI 7.631 y ADC 92, 14-mai-2026)** proviene de **una sola fuente** y las fuentes **discrepan sobre la fecha límite del sexto ciclo** (ventana del 3 al 31-ago-2026 del MTE frente a «hasta el 30-sep-2026» de un despacho). **Verifíquese en el Portal Emprega Brasil y en la decisión original.**

## Receta 98 — **La due diligence del esquema y de su licencia, antes de prometer cualquier alcance de contratación pública** (el error que invalida las tres recetas siguientes)

**El plano se decide con tres preguntas, y la medición de este pase demuestra por qué ninguna es retórica.**

1. **¿Qué esquema publica el canal del cliente, y con qué licencia?** No es una pregunta académica: el esquema **obligatorio** de la UE (eForms) publica su SDK bajo **`CC-BY-4.0`** —una licencia de contenido— y el **voluntario** (OCDS) publica quince repos bajo **`BSD-3-Clause`/`MIT`**. **Un entregable que incorpore el SDK obligatorio hereda una concesión que no fue escrita para software.** Cítese en la propuesta y resuélvase con el jurídico del cliente **antes** de firmar, no después.
2. **¿Hay un puente, o hay que escribirlo?** Si el cliente opera en la UE y quiere serie histórica, el puente ya existe y es permisivo: [`open-contracting/european-union-support`](https://github.com/open-contracting/european-union-support) (**BSD-3-Clause**, commit del 2026-12-05) mapea TED→OCDS. **Escribirlo de nuevo es el error de presupuesto más caro y más fácil de este plano.**
3. **¿El censo de la capa agéntica que me han pasado es real?** **Antes de creerse la cobertura regional, cuéntense los repos del dueño.** En este plano la totalidad del mapa —Canadá, Nueva York, Moldavia, Ucrania, Australia, India, Corea, Portugal, Hong Kong, Reino Unido, Paraguay, Colombia, el BID y TED— **la cubre un solo propietario con 2.172 repositorios, 16 de ellos creados el 2026-07-02**. Sonda de un solo `curl`: **si el `LICENSE` da 1.070 B / `42501667035e`, es una pieza de granja.**

⇒ **Nada de lo que sigue se promete antes de cerrar estos tres puntos.**

## Receta 99 — **El expediente de la oferta: construir el lado que ninguna región publicó** (el hueco limpio del plano, y donde está el dinero)

**El hallazgo que la motiva, y es T81:** las cuatro regiones construyeron el lado del **comprador** —esquema, portal, API, cadena de herramientas abierta— y **ninguna construyó el lado del oferente**. Pares medidos: `tender response agent` **23 / 0**, `RFP agent LLM` **51 / 0**, `bid writing AI tender` **3 / 0**, `bid no-bid decision AI` **14 / 0**. **Y ahí está el dinero: el comprador publica con presupuesto público, el oferente decide si invierte días de trabajo en una propuesta.**

**El cableado concreto, todo con piezas verificadas por bytes este pase:**

1. **Ingesta del aviso, sin escribir un raspador:** [`open-contracting/kingfisher-collect`](https://github.com/open-contracting/kingfisher-collect) (**BSD-3-Clause**) descarga OCDS de los publicadores registrados y [`kingfisher-process`](https://github.com/open-contracting/kingfisher-process) (**BSD-3-Clause**) lo normaliza en SQL. Para la UE, [`fontem-eu/eforms-parser`](https://github.com/fontem-eu/eforms-parser) (**Apache-2.0**) parsea el XML de TED.
2. **Estado actual del expediente, no el flujo de hechos:** [`open-contracting/ocds-merge`](https://github.com/open-contracting/ocds-merge) (**BSD-3-Clause**) es la implementación de referencia de la fusión de *releases*. **Sin ella se construye un visor de anuncios; con ella se construye el estado de un procedimiento.** Es la pieza que separa las dos cosas.
3. **La decisión puja/no-puja con una métrica defendible:** [`open-contracting/cardinal-rs`](https://github.com/open-contracting/cardinal-rs) (**MIT**) calcula indicadores sobre la serie histórica del comprador — concentración de adjudicatarios, licitaciones de oferta única, patrones de adjudicación. ⇒ **La pregunta deja de ser «¿encaja el pliego con nuestro catálogo?» y pasa a ser «¿qué probabilidad histórica tiene este comprador de adjudicar a un entrante?». Eso es un número, se calcula con un repo MIT, y ningún proveedor del mercado lo publica.**
4. **Redacción con cita obligatoria, no generación libre:** [`AVIDS2/BidPilot`](https://github.com/AVIDS2/BidPilot) (**MIT**, 1.078 B verificados) ata cada respuesta al requisito y a la evidencia; [`leeheggan-droid/tender-response`](https://github.com/leeheggan-droid/tender-response) (**MIT**, 1.067 B) **marca el hueco en vez de inventar la afirmación**. **Esa es la propiedad que hace puntuable un redactor de ofertas** — el mismo patrón que esta KB ya catalogó en `darrshangovender/lease-abstract` (pase 37) y en `S-Ananth7/cuad-contract-intelligence`.
5. **Puerta de honestidad y de plazo:** publíquese la tasa de abstención **y el calendario de plazos preclusivos**. En contratación pública un plazo vencido no se discute: **la oferta es inadmisible y no hay remedio técnico**. ⚠️ **No incorpórense** `kareemNagah/tender-response-agent` ni `j-mud/TenderPilot` —los dos más completos del lado oferente— **porque no tienen ningún fichero de licencia bajo los 17 nombres**. Sirven como referencia de arquitectura, no como código.

## Receta 100 — **La capa agéntica sobre el motor de indicadores, que es el único hueco donde la pieza analítica ya existe y está sin usar**

**El hallazgo:** `cardinal-rs` es **la única pieza analítica permisiva del plano** (MIT, Rust, commit del 2026-12-05) y **ningún agente del plano la usa**. Los ocho agentes medidos leen portales o redactan texto; **ninguno toca el motor que calcula.** Es exactamente el patrón que `energy` 32 describió con `OpenStudio-HPXML-Calibration` («la pieza no usada que es el producto»), y aquí se repite con el mismo signo.

- **El cable:** servidor MCP sobre `cardinal-rs` + `kingfisher-process`, exponiendo **una** herramienta por indicador, con la serie del comprador cargada. El precedente de construcción correcta existe y es del plano: [`nalyk/mtender-mcp-server`](https://github.com/nalyk/mtender-mcp-server) (**ISC**, 736 B) ya demuestra la forma —**MCP sobre OCDS 1.1.5, no sobre un portal**— y es **el único agente del plano construido sobre el estándar**.
- **Por qué el estándar y no el portal:** un MCP sobre OCDS **sirve a los más de 50 gobiernos publicadores con un solo desarrollo**; un MCP sobre un portal nacional sirve a uno y se rompe cuando el portal cambia. **La granja de T80 eligió lo segundo, 38 veces.** Esa es la diferencia entre cobertura real y cobertura aparente, y es defendible en una propuesta.
- ⚠️ **La frontera del agente, que no se negocia:** el agente calcula el indicador y **no decide la exclusión de un licitador**. Un indicador de bandera roja es una hipótesis de auditoría, no una imputación; el pase 24 de esta KB ya estableció quién responde por lo que el agente produce.

## Receta 101 — **La conciliación del canal en obras: el entregable norteamericano, y el único que es una defensa de fecha** (Norteamérica)

**Norteamérica invierte el plano y por eso necesita otra receta.** No hay un esquema nacional obligatorio como eForms ni adopción OCDS federal; lo que hay es **un canal en reconstrucción**: el *Revolutionary FAR Overhaul* traslada los datos de adjudicación de **FPDS.gov**, retirado, a **SAM.gov**, y el *FAR Case 2026-001* propone eliminar FAR 52.204-8 y consolidar las cláusulas de identificación de entidad.

- **El entregable no es un motor, es un inventario de dependencias con fecha:** para cada integración del cliente que lea datos federales de contratación, **qué endpoint usa, qué lo sustituye y cuándo**. Quien no sabe contra qué canal escribió su integración no puede planificar su migración.
- ⚠️ **Antes de usar esto en una propuesta, y es la advertencia que más importa de la receta:** **no se logró confirmar en fuente autorizada la fecha de cese de FPDS ni el endpoint que lo sustituye.** La única fuente que daba una fecha concreta (24-feb-2026) **contiene marcadores `[VERIFY]` sin resolver en su propio texto, incluido el del endpoint**. **Verifíquese en los anuncios de SAM.gov y en acquisition.gov antes de comprometer un alcance.** Lo que sí se sostiene: *FAR Case 2026-001* es **propuesta, no norma final**, y el consejo de la FAR enmendó el texto de desviación de la Parte 9 el **17-nov-2026** para soportar el traslado de los registros de integridad desde FAPIIS/CPARS a SAM.gov.
- **Y la pieza reutilizable que sí es permisiva y sí está viva:** `pipeworx-io` cubre el canal estadounidense con `mcp-gsa-elibrary` y `mcp-ny-procurement`, **pero son piezas de granja** (Receta 98, punto 3). **Para Norteamérica el entregable es la conciliación y el calendario, no un servidor MCP más.**

## Receta 102 — **La due diligence de la concesión y del lado, antes de prometer cualquier alcance de deforestación** (el error que invalida las cuatro recetas siguientes)

**Cuatro comprobaciones, media jornada, antes de escribir una sola línea de propuesta.** Este plano tiene dos trampas que no se ven desde la lista de repositorios.

1. **¿De qué LADO está el cliente?** El obligado por el Reglamento (UE) 2023/1115 es **quien pone el producto en el mercado de la UE**, no quien lo produce. Si el cliente es un importador europeo, necesita el **libro mayor de declaraciones** y no existe en abierto. Si el cliente es un exportador o una cooperativa de Brasil, Indonesia, Costa de Marfil o Colombia, **no tiene obligación legal propia** —la tiene su comprador— y lo que necesita es **capacidad de producir el dato de parcela**, que sí existe en abierto y es MIT. **Son dos productos distintos y dos compradores distintos** (T82).
2. **🔴 LA TRAMPA DE LICENCIA, Y ES LA CARA:** el único cliente completo del canal obligatorio, [`mfrntic/eudr-api-client`](https://github.com/mfrntic/eudr-api-client) (24 ★), es **AGPL-3.0 con licencia comercial alternativa de pago** (`LICENCE.md` 2.391 B `82501a4dd4c0`), y la API de GitHub lo informa como `NOASSERTION`. Sus «Additional Terms» activan el copyleft **por acceso en red**: *«whether via distribution or via network access (e.g., Software as a Service)»*. ⇒ **UN SaaS MULTICLIENTE DE PRESENTACIÓN DE DDS CONSTRUIDO SOBRE ESA LIBRERÍA OBLIGA A LIBERAR EL CÓDIGO DEL SERVICIO O A COMPRAR LA LICENCIA COMERCIAL. Decídase ANTES de estimar, no después** (Receta 104).
3. **Compruébese la fecha que aplica al cliente, que no es una sola.** **30-dic-2026** para operadores grandes y medianos; **30-jun-2027** para micro y pequeños. **Y un operador aguas abajo, incluso microempresa, queda cubierto desde el 30-dic-2026** respecto de productos que su proveedor puso en el mercado tras la fecha de aquél.
4. **Compruébese la clase de riesgo del país de origen, porque decide el esfuerzo.** Implementing Regulation (EU) **2025/1093** (adoptada 22-may-2025, publicada 23-may-2025): **sólo cuatro países de riesgo alto — Bielorrusia, Myanmar, Corea del Norte y Rusia**; todo país no listado es **riesgo estándar** con diligencia debida completa. **Brasil, Indonesia, Malasia y Costa de Marfil son estándar; Ghana es bajo.** ⚠️ **Hay fuentes en conflicto directo sobre EE. UU. (estándar frente a bajo): véase el bloque de Norteamérica en `intel/market.md`, y verifíquese en el Anexo antes de comprometer alcance.**

⚠️ **Y NO SE CITE UN LISTADO DE HERRAMIENTAS COMO FUENTE DE LICENCIA.** El listado del European Forest Institute describe WHISP como *«proprietary (not open-source)»* y **es falso**: su `LICENSE` es MIT, 1.064 B `466c206a8aa2`, leído hoy. Comprobarlo cuesta un `curl`.

## Receta 103 — **El expediente de parcela del lado productor: montar lo que ya es MIT, donde nadie tiene obligación de comprarlo** (LATAM y APAC, y es el entregable de días)

**La tesis.** El stack del productor está completo, es permisivo y está sin usar: **1 ★ y 0 ★ entre las dos mitades**. No hay que construirlo, hay que **integrarlo, traducirlo y operarlo** — y eso es exactamente un servicio, no un producto.

**El cableado concreto:**

```
[ agstack/TerraTrac-field-app  (MIT, 1.079 B 17748cd3c313) ]
   captura SIN CONEXIÓN: punto si la parcela <4 ha, polígono si >4 ha; export csv/geojson
                  ↓  geojson
[ agstack/TerraTrac-validator-portal  (MIT, 1.070 B dd89b9aa72e2) ]
   carga masiva + llamada a la API de WHISP + informe para el exportador
                  ↓  llamada HTTP
[ forestdatapartnership/whisp  (MIT, 1.064 B 466c206a8aa2, 44★/26 forks) ]
   análisis por parcela contra capas globales de bosque
                  ↑  limpieza previa de geometría
[ julio-collazos/EudrGisAuditor (MIT 1.071 B) · giovanninocera/eudr-plot-screening (MIT 1.072 B) ]
                  ↑  recolección de campo a escala de cooperativa
[ openforis/collect-mobile (MIT 1.076 B) · openforis/arena (MIT 1.067 B) ]
                  ↑  catálogo de capas de insumo
[ GEOS-EUDR-RepoHub/Metadatabase-Geodata-EUDR (MIT 1.128 B, Thünen-Institute) ]
```

- **Lo que añade Globant y es defendible como IP:** la **capa de normalización y deduplicación de parcelas** (Receta 105), la traducción al idioma del productor, el flujo de consentimiento del titular del dato, y el empaquetado del informe en el formato que pide el comprador europeo.
- ⚠️ **Dos concedentes distintos en el par TerraTrac** (*The AgStack Foundation* en la app de campo, *TechnoServe* en el portal): **pídase permiso dos veces**, y revísese que la composición de ambos en un servicio de pago es conforme (MIT lo permite; el punto es documentarlo).
- ⚠️ **No se use `agstack/asset-registry` ni `openforis/geoid` como dependencia: NO TIENEN LICENCIA** (Receta 105 explica por qué duele).

## Receta 104 — **El libro mayor del obligado, construido limpio contra la API publicada y NO sobre la librería AGPL** (el hueco limpio del plano, y donde está el presupuesto)

**El hueco, medido:** no existe plataforma abierta que lleve la contabilidad de las declaraciones de un operador europeo. Los cinco módulos de Odoo que lo hacen son **propietarios (OPL-1)**; el único en forja pública **no tiene licencia** y delega el acto en un SaaS de pago (véase `verticals/solutions.md`). **Y el único cliente completo del canal es AGPL + comercial.**

**El entregable, y su frontera de licencia es el diseño:**

- **Constrúyase contra la referencia oficial de la API del operador del sistema de información EUDR**, no sobre `mfrntic/eudr-api-client`. La API publicada documenta la emisión del **número de referencia** y del **número de verificación**, y la consulta de estado **por UUID del sistema o por referencia interna propia**. ⚠️ **Dato que decide una arquitectura de sincronización: la recuperación del CONTENIDO completo de una DDS por API ya NO está soportada.** ⇒ **el libro mayor del cliente debe ser la fuente de verdad del contenido; el sistema europeo sólo confirma estado e identificadores. Quien diseñe asumiendo que puede releer sus propias declaraciones del sistema, se equivoca.**
- **Lo que el libro mayor tiene que modelar, y ningún repo abierto modela:** el expediente por lote; el número de referencia **recibido de cada proveedor aguas arriba** y su encadenamiento; la asociación al despacho aduanero con el **código de documento C716** y el **EORI** registrado; la ventana de **enmienda de 72 horas**; la retirada; y el plazo de conservación.
- **Para el lenguaje, úsense las piezas permisivas que sí hay:** [`4bdullatif/eudr-php-client`](https://github.com/4bdullatif/eudr-php-client) (**MIT**, 13 ★, **con WS-Security**, que es la parte costosa) o [`joakimja/Eudr.Traces.ApiClient`](https://github.com/joakimja/Eudr.Traces.ApiClient) (**MIT**, .NET). ⇒ **Hay DOS caminos MIT al canal. No hay ninguna necesidad de tocar el AGPL, y ésa es la decisión que más valor aporta en la primera semana del proyecto.**

## Receta 105 — **La defensa contra la doble declaración de la misma parcela: el riesgo que las fuentes del propio sector nombran y que nadie ha implementado**

**El riesgo, nombrado por un estudio de caso del sector de la palma:** la misma parcela de pequeño productor puede declararse **a varios compradores a la vez**, lo que produce **volumen conforme sobredeclarado** — más producto «libre de deforestación» del que la parcela puede físicamente rendir. **Es fraude por agregación, y no lo detecta ninguna de las partes por separado**, porque cada comprador ve su propia cadena.

- **La pieza correcta existe y es la única del mundo abierto:** [`agstack/asset-registry`](https://github.com/agstack/asset-registry) (**10 ★**) recibe un polígono y devuelve **un identificador único alfanumérico de 16 caracteres**, estable para esa geometría; `openforis/geoid` (2 ★) persigue lo mismo con identificadores anónimos. 🔴 **NINGUNO DE LOS DOS TIENE FICHERO DE LICENCIA** bajo los 17 nombres de la sonda. **La defensa estructural del plano no está concedida.**
- **El entregable, y tiene dos variantes según lo que el cliente acepte:** (a) **registro de identidad de parcela propio** —hash geométrico estable más resolución de solapamientos— operado por Globant como servicio neutral entre compradores; o (b) **colaboración de licencia con AgStack** para obtener una concesión escrita sobre `asset-registry` y construir encima. ⇒ **La variante (b) cuesta un correo y vale más que la (a). Hágase primero.**
- **El indicador que delata el problema sin acceso a datos de terceros:** área declarada conforme por materia prima y municipio **frente al** área plantada conocida del mismo municipio. **Cuando el numerador supera al denominador, hay doble declaración en alguna parte**, y ése es un informe vendible a un comprador europeo con exposición reputacional.

## Receta 106 — **El expediente único que sirve al EUDR y al Lacey Act a la vez: el entregable norteamericano, y es de consolidación, no de construcción** (Norteamérica)

**Norteamérica no es un mercado de cumplimiento EUDR: es un mercado de EXPORTADORES alcanzados por el cumplimiento de su cliente.** Un exportador estadounidense de madera o pulpa que vende a un importador europeo grande **trabaja contra el 30-dic-2026 aunque él mismo sea pequeño y aunque no sea sujeto obligado.** A la vez, sus importaciones están sujetas al **Lacey Act**, con declaración de planta (**PPQ Form 505** o su equivalente electrónico vía **ACE**), cuya **Fase VI (oct-2024)** añadió líneas HTS de productos terminados y mobiliario antes exentos y cuya **Fase VII está prevista para 2026**.

- **Las dos normas hacen PREGUNTAS DISTINTAS sobre el MISMO registro.** **Lacey pregunta si la tala fue LEGAL. El EUDR pregunta si la tierra fue deforestada después del 31-dic-2020, y exige geolocalización para probarlo.** ⇒ **El expediente de parcela que satisface al EUDR contiene ya casi todo lo que Lacey necesita; el recíproco NO es cierto, porque Lacey no pide geometría.**
- **El entregable es un expediente único con dos vistas** —una por norma— sobre un solo modelo de datos de origen, más el inventario de qué líneas HTS entran en Fase VII. **No es un motor nuevo: es consolidación de dos cumplimientos que el cliente está pagando dos veces.**
- ⚠️ **Antes de usar esto en una propuesta:** la clase de riesgo de EE. UU. bajo 2025/1093 **está en conflicto entre fuentes** (una dice estándar para madera, otra bajo) y **no se resolvió en este pase**; las cifras de sanción Lacey divergen entre fuentes; y la fecha de Fase VII **no se verificó en APHIS**. **Verifíquese en el Anexo del reglamento y en APHIS antes de comprometer alcance.**

## Receta 107 — **El libro mayor del declarante autorizado, montado SOBRE `kaimeter` en vez de desde cero** (EMEA, y es donde está el presupuesto)

**Comprador:** el importador europeo que superó las **50 t** en 2026 y tiene que presentar su primera declaración anual el **30-09-2027** por mercancías que ya importó.

**La pila, y todas las piezas están verificadas por bytes el 2026-12-06:**

1. **Núcleo del expediente** — [`kaimeter/kaimeter`](https://github.com/kaimeter/kaimeter), **Apache-2.0** (11.343 B `5f8fde5f1552`, `APPENDIX=1`). Ya trae un registro por envío, la vigilancia de la masa acumulada contra la línea de 50 t y el cálculo real-o-por-defecto con recargos. **Es Rust, 1.192 KB, un repositorio de una cuenta de un repositorio: trátese como punto de partida auditado, no como dependencia mantenida.**
2. **Entidad que hay que AÑADIR, y es el hueco limpio** — la **instalación de origen**. CBAM se declara por instalación, no por proveedor ni por envío. Ni Odoo ni ERPNext ni `kaimeter` traen esa entidad: hay que crearla, con su operador, su país, su método de cálculo y su verificador.
3. **Fórmula** — [`greencalculus/greencalculus-calculator-demo`](https://github.com/greencalculus/greencalculus-calculator-demo), **MIT** (1.070 B `187aa8962b05`). **Reimpleméntese a partir de ella en vez de empotrarla**: es una demo comercial y cubre el informe trimestral, que es el artefacto superado.
4. **Fixtures** — [`StanzaAPI/cbam-test-data`](https://github.com/StanzaAPI/cbam-test-data), **CC0-1.0** (7.088 B `897defc5cb80`): filas con id de declaración, código NC, cantidad, emisiones implícitas y país de origen.
5. **Regla de calidad del dato** — la especificación está en el README de [`Pchambet/clearborder-cbam`](https://github.com/Pchambet/clearborder-cbam): **el tope del 20 % de estimación se mide sobre EMISIONES, no sobre MASA.** ⚠️ **Ese repo NO tiene licencia (ausencia probada 0/10 con `README` a 200): se toma la REGLA, no el código.**
6. **Lo que NO se automatiza, y hay que decírselo al cliente en la primera reunión** — **la presentación.** El canal es el Portal del Declarante tras **UUM&DS**, no hay API sistema-a-sistema localizada, y el XSD público describe el informe trimestral del registro transitorio. **El entregable llega hasta el XML/ZIP y la carga la hace una persona.**

⛔ **Aviso de licencia que decide la arquitectura:** no se enlace en el mismo proceso con [`ilhanselahattin/stochastic-cbam-engine`](https://github.com/ilhanselahattin/stochastic-cbam-engine), que es **AGPL-3.0** (34.523 B `8486a10c4393`). Si se quiere estimación de impacto, va en un proceso separado o se reimplementa — **y reimplementarla es barato porque la fórmula es pública.**

## Receta 108 — **El expediente por instalación del exportador alcanzado por el deber de su cliente** (APAC y LATAM, y es el entregable de semanas)

**Comprador:** el productor indio, brasileño, turco o sudafricano de acero o aluminio que **no puede declarar** —el declarante autorizado es una figura establecida en la UE— pero cuyo cliente europeo le exige el dato por instalación o deja de comprarle.

**La asimetría que define el alcance:** el exportador no tiene deber legal propio de producir emisiones por instalación, y sin embargo es el único que tiene el dato. **Se le está pidiendo un artefacto que ninguna ley suya le obliga a fabricar.**

1. **Punto de partida** — [`phahim1/CarbonPass`](https://github.com/phahim1/CarbonPass) (Python, 81 KB): aritmética en Python puro, el LLM no calcula, y trae una lista de 20 puntos de preparación. ⚠️ **SIN LICENCIA, ausencia probada (0/10, `README` a 200): se toma el DISEÑO y se reescribe.** Que el LLM no haga la aritmética es la decisión correcta y conviene conservarla.
2. **Cálculo** — reimplementación de la fórmula a partir de la demo MIT de `greencalculus`, con los **valores por defecto** y su **recargo** como camino alternativo explícito, porque es el que el exportador usará mientras no tenga verificación.
3. **La decisión documentada que vale dinero** — **valor real verificado frente a valor por defecto con recargo.** El entregable no es un número: es el expediente que justifica cuál de los dos se usó, instalación por instalación, porque es lo que el importador tendrá que sostener ante su autoridad nacional.
4. **Salida** — el paquete de datos que el importador europeo puede cargar en su propio libro mayor (Receta 107). **El exportador no presenta: SUMINISTRA.**

🔵 **Por qué este entregable existe y el de cumplimiento no:** véase **T87**. El código abierto que el propio exportador ha escrito (`cbam-india`, el simulador de vulnerabilidad, `South-Africa-EU-CBAM-Research`) **estima la pérdida, porque es lo único que le sirve políticamente.** El expediente de suministro es el hueco entre esa estimación y la factura de su cliente.

## Receta 109 — **El auditor de la brecha entre valor por defecto y valor real, que es donde está literalmente el dinero** (Global)

**La idea es correcta y la pieza que la implementa está en la cuenta equivocada:** `Alpha-Park/…cross-border-cbam-default-values-gap-auditor-skill` (7 KB, `NOASSERTION`) pertenece a una cuenta de **2.116 repositorios** con racimos de creación de 10/9/9/7 en días sueltos ⇒ **granja por el detector de tres propiedades.** **No se tome; se construya.**

**Qué hace:** por cada instalación y cada código NC, calcula el pasivo de certificados con **valor real** y con **valor por defecto más recargo**, y ordena las instalaciones por la diferencia. **Eso dice exactamente en qué proveedores vale la pena pagar una verificación y en cuáles no.**

**Con qué se monta:** el libro mayor de la Receta 107 como fuente, la fórmula reimplementada, y el precio de referencia del certificado como parámetro. ⚠️ **Las referencias trimestrales de 2026 que localicé —Q1 75,36 · Q2 75,28 · Q3 **82,32 EUR/tCO₂e**— vienen de FUENTE ÚNICA (comparadores sectoriales), no las verifiqué contra la Comisión, y además los certificados no se venden hasta el 1-02-2027: trátense como ORDEN DE MAGNITUD para dimensionar, nunca como precio de liquidación.**

## Receta 110 — **Norteamérica: el inventario por instalación del productor estadounidense, vendido como acceso a mercado y no como cumplimiento** (Norteamérica)

**EE. UU. no tiene el deber.** El **Foreign Pollution Fee Act** (**S.1325**, Cassidy y Graham, reintroducido el **8-04-2025**) seguía **sin acción de pleno en el Comité de Finanzas del Senado a 11-07-2026** —no localicé estado posterior y lo digo— y no hay precio federal del carbono.

**Pero el productor estadounidense de acero, aluminio o fertilizante que vende a un importador europeo grande trabaja contra el 30-09-2027 igual que el indio**, y con una diferencia que conviene nombrar en la propuesta: **aquí el deber del cliente es una SALIDA DE CAJA con precio por tonelada, no un deber documental.** El pase 40 ya describió a Norteamérica como mercado de exportadores alcanzados por el deber de su cliente; **este plano no lo repite, lo encarece.**

**Entregable:** inventario de emisiones por instalación (no corporativo — **y esta distinción es el hallazgo del pase, véase el repo mal rotulado de abajo**), con el expediente de método, montado sobre la pila de la Receta 108. **Opción barata que se incluye en el mismo modelo de datos:** si el FPFA avanza, la unidad de medida que pide es intensidad de contaminación por producto **a nivel de país**, así que el mismo inventario sirve para argumentar en los dos sentidos.

⛔ **El error que hay que no cometer, medido:** [`KREA-MAK/cbam-reporting`](https://github.com/KREA-MAK/cbam-reporting) es el repositorio **más estrellado (3 ★)** que habla de CBAM por su nombre, y lo que implementa —según su propio README— es **«Scope 1, 2 and 3 emissions analysis»** con exportación a **PDF**. **Eso es contabilidad corporativa de GEI bajo el GHG Protocol, no CBAM.** CBAM pide emisiones **implícitas por instalación y por tonelada de mercancía importada**. **Si un cliente llega con un inventario corporativo creyendo que tiene el dato CBAM, no tiene nada; y hay al menos un repositorio con estrellas que alimenta esa confusión.**

## Receta 111 — **El puente entre el precio doméstico del carbono y el artículo 9, construido ahora para cobrarse en 2029** (LATAM y APAC)

**El artículo 9 del Reglamento permite deducir el precio del carbono efectivamente pagado en el país de origen. Hoy esa deducción vale cero en LATAM, y la razón es medible:**

- **Brasil** aprobó el marco del **SBCE** por la **Ley nº 15.042/2024**, pero el mercado **no está operativo**; una fuente sitúa la **falta de adopción del reglamento de aplicación a 12-10-2026**, el precio no se espera hasta **2028/29** y las obligaciones empiezan en **2029**. ⇒ **Una ley sin precio no genera coste deducible: la deducción es un activo de 2029 y la factura es caja de 2027.**
- **India**: el **CCTS** arranca, pero **la UE no lo reconoce como equivalente**, así que cumplir con el CCTS **no reduce automáticamente el pasivo CBAM**; y a principios de octubre de 2026 **no se había negociado ningún certificado**. ⚠️ **El alcance de la Fase 1 está EN CONFLICTO entre fuentes (aluminio y cemento solamente, frente a nueve sectores y ~490 entidades) y NO lo promedio.**

**Entregable, y es de registro, no de cálculo:** el expediente que acredita, factura a factura e instalación a instalación, qué precio doméstico del carbono se pagó, cuándo y por qué tonelada — **empezado hoy, porque el año de importación 2026 ya devengó y la prueba de un pago de 2029 sobre producción de 2026 no se puede reconstruir después.** Se monta como una extensión del libro mayor de la Receta 107, del lado del exportador.

## Receta 112 — **El cliente de presentación que hoy NO se puede escribir, y qué hacer en su lugar** (Global)

**Esta receta existe para evitar que alguien venda lo que no se puede entregar.**

### Lo que NO se debe proponer en este plano, medido

- ⛔ **Un cliente de presentación automática al registro CBAM.** No hay API sistema-a-sistema localizada, la credencial es **UUM&DS** (Decisión **C(2024)9104**) y el único XSD público es el del **informe trimestral del registro transitorio**, declarado superado por la propia página de archivo de la Comisión. **Prométase el XML y la carga humana.**
- ⛔ **Nada construido sobre el acrónimo como término de búsqueda.** `CBAM` devuelve **1.968 / 64** y los 64 son el *Convolutional Block Attention Module*. Cualquier descubrimiento automático de dependencias que use ese término traerá bloques de atención de visión por computador (**T88**).
- ⛔ **Las tres «skills» de `Alpha-Park`**, ni la de `virbahu`: granjas por el detector de tres propiedades, y una de ellas lleva una **MIT truncada de 643 B sin párrafo de garantía ni de responsabilidad** (**T89**).
- ⛔ **`virbahu/cbam-compliance-engine`**, que mide **0 KB** y cuyo árbol entero es un `README.md` de **103 B**; y `oluwaseguns993-boop/Logos-Intelligence-`, con **0 referencias** en `ls-remote`.
- ⛔ **Una cifra de mercado.** Tres casas dan **4,18 Bn · 1,8 Bn · 115 M** para el mismo año y la más pequeña es la de alcance más ancho (**T92**). **Dimensiónese con denominadores administrativos** (50 t · ~90 % exentos · 30-09-2027 · tenencia 50 %), no con una proyección.

### Lo que sí se entrega mientras el canal esté cerrado

**El expediente completo, correcto y auditable, listo para cargar a mano** — más el **auditor de brecha** (Receta 109), que es el único componente del plano que produce ahorro medible y no depende del canal en absoluto. 🔵 **Y una vigilancia barata que conviene dejar contratada: el día que la Comisión publique el XSD de la declaración anual, el cliente de presentación pasa de imposible a trivial sobre un libro mayor que ya exista. Quien tenga el libro mayor montado ese día entrega el canal en semanas.**

## Receta 113 — **El conciliador de evidencia antes de publicar el pasaporte: el entregable que el cliente no puede comprar y que decide si el DPP es auditable** (Global)

**El problema, en una frase.** El ESPR obliga a **publicar** un pasaporte; no obliga a que lo que publicas **cuadre** con lo que te dijeron tus proveedores. El día que una autoridad compare el pasaporte con la declaración de material del proveedor, la diferencia es responsabilidad del fabricante que firmó el pasaporte.

**Las piezas, todas verificadas en este pase:**

1. **Contenedor y servidor:** [`eclipse-basyx/basyx-python-sdk`](https://github.com/eclipse-basyx/basyx-python-sdk) (**MIT**, 108★, push 2026-12-03) o [`FraunhoferIOSB/FAAAST-Service`](https://github.com/FraunhoferIOSB/FAAAST-Service) (**Apache-2.0**, 94★, push 2026-12-07). **Elige estas y NO `basyx-java-server-sdk`**, cuyo `LICENSE` está truncado por arriba (`T97`).
2. **Identificador y resolución:** [`gs1/GS1_DigitalLink_Resolver_CE`](https://github.com/gs1/GS1_DigitalLink_Resolver_CE) (**Apache-2.0**, 11.357 B / `c71d239df917`). Es lo que convierte el GTIN impreso en el QR en una URL resoluble.
3. **Vocabulario puente GS1↔ESPR:** [`openepcis/openepcis-dpp-ready`](https://github.com/openepcis/openepcis-dpp-ready) (**Apache-2.0**, push 2026-12-01). ⚠️ Su Apache está **truncada sin `APPENDIX`** (10.758 B): utilizable, pero regístralo en el expediente de licencias.
4. **El conciliador:** [`genkidesu7/agentic-star-manufacturing-digital-product-passport-evidence-reconciliation-agent`](https://github.com/genkidesu7/agentic-star-manufacturing-digital-product-passport-evidence-reconciliation-agent) (**MIT**, 1.071 B / `e74683d915ae`, **0★**). **Punto de partida, no proveedor:** una cuenta de un repositorio. Se lee, se reimplementa el bucle y se queda la licencia MIT.
5. **La evaluación, y es lo que vuelve vendible el conjunto:** [`family-labs/agent-dpp-verification-study`](https://github.com/family-labs/agent-dpp-verification-study) (**Apache-2.0**). Estudios **pre-registrados** de cómo un modelo lee y comprueba un DPP. **Usa su método como la plantilla del informe de evaluación que entregas al cliente.**

**El cableado.** BOM y declaraciones de proveedor del ERP → normalización al vocabulario de `openepcis-dpp-ready` → submodelo AAS por producto en BaSyx/FA³ST → el agente conciliador compara campo a campo y **clasifica cada divergencia en: falta, contradicción o fuera de alcance** → sólo lo conciliado se publica al resolutor GS1 → el informe de evaluación acompaña la publicación.

🟢 **Por qué esta receta y no un «generador de DPP»:** generadores hay —incluido uno con 2★ y licencia CC-BY-4.0— y el pasaporte vacío no es el problema. **El problema es la trazabilidad de la afirmación**, y es el único trozo del plano donde la oferta mundial suma cero estrellas con licencia usable.

## Receta 114 — **Comprar el sobre y no el pasaporte: cómo montar un DPP sin heredar ni el Apache congelado ni el AGPL vivo** (Global)

**La decisión de arquitectura que este pase vuelve obligatoria.** La capa del pasaporte ofrece dos opciones y **ninguna es permisiva-y-viva**: `eclipse-tractusx/digital-product-pass` (**Apache-2.0**, 50★) **sin push desde 2025-09-18**, u `open-dpp/open-dpp` (**AGPL-3.0**, 36★, 19 forks) **con push de hoy**.

- **No forkees Tractus-X esperando comunidad.** Quince meses sin push, y su sustrato recibió commits hoy: la señal es que el esfuerzo se movió hacia abajo, al contenedor.
- **No integres `open-dpp` en un producto cerrado.** AGPL-3.0 **con cláusula de red**: si el cliente lo expone como servicio, el copyleft alcanza la integración. **Sí** es una opción excelente para correrlo **tal cual, sin modificar, en la finca del cliente** — el patrón que esta KB ya recomienda para bases copyleft.
- **Construye sobre el contenedor permisivo**: BaSyx (**MIT**) o FA³ST (**Apache-2.0**), + resolutor GS1 (**Apache-2.0**). **Ahí la capa es permisiva, institucional y tiene commits de esta semana.**
- 🔴 **Y la asimetría que se vende como entregable aparte:** la capa abierta implementa el nivel **público** del pasaporte. Los niveles **operador económico** y **autoridad** —los que el ESPR escalona por rol— **no están implementados en abierto en ninguna pieza medida en este pase**. Ese es el desarrollo propio, es IP de Globant y es permisivo porque lo escribes tú.

## Receta 115 — **APAC: vender el PUENTE, no la adopción — el patrón Ouranos×Catena-X como producto replicable** (APAC)

**Lo medido (y lo encontró la consulta en japonés, no la inglesa).** IPA y Catena-X Automotive Network completaron una **PoC de interoperabilidad** entre la **ウラノス・エコシステム (Ouranos Ecosystem)** de METI y Catena-X, intercambiando **huella de carbono (PCF) de baterías**, mediante una **capa intermedia** que permite el intercambio **sin que ninguna de las dos partes cambie su arquitectura ni su gobernanza**. Participaron **Fujitsu, SAP y BASF**. Informe del grupo de estudio sobre confianza de **METI, marzo de 2025**. Catena-X y la **OPC Foundation** anunciaron además alineación de OPC UA con la gobernanza de Catena-X para el DPP.

⇒ ***!!! LA LECTURA COMERCIAL, Y ES LO QUE DIFERENCIA ESTA REGIÓN: APAC NO ESTÁ ADOPTANDO EL MODELO EUROPEO — ESTÁ CONSTRUYENDO UN TRADUCTOR HACIA ÉL Y CONSERVANDO SU SOBERANÍA DE DATOS. El entregable que pide la región no es «implántame Catena-X»: es LA CAPA INTERMEDIA. Y una capa intermedia entre dos dataspaces con gobernanzas distintas es exactamente el tipo de pieza que un integrador global vende mejor que un proveedor local de cualquiera de los dos lados !!!***

**El cableado concreto:** conector de dataspace en el lado europeo ([`sovity/edc-ce`](https://github.com/sovity/edc-ce), 96★ — ⚠️ **NOASSERTION, leer el cuerpo antes de usar**) ↔ contenedor AAS neutral (BaSyx **MIT** / FA³ST **Apache-2.0**) como formato pivote ↔ el lado Ouranos. **El pivote es el AAS precisamente porque no tiene semántica de rol** (Puerta 16): un sobre sin opinión es lo único que las dos gobernanzas pueden aceptar sin ceder.

**El reloj que lo paga:** los fabricantes japoneses y coreanos que exportan a la UE quedan sujetos al pasaporte de baterías el **18-02-2027** ⚠️(fecha de fuente secundaria), mientras **Japón y Corea no tienen mandato doméstico**. ⇒ **el gasto es de ACCESO A MERCADO, no de cumplimiento local, y se decide en la sede exportadora.**

## Receta 116 — **LATAM: el expediente de acceso a mercado cuando no hay norma local que lo pida** (LATAM)

**Lo medido, y es una ausencia declarada, no un hueco por no buscar.** La consulta **en portugués** devolvió: **ninguna regulación del Mercosur y ninguna norma federal brasileña** de pasaporte digital de producto. Lo que existe son **pilotos**: el proyecto paulista **«Segue o Fio»** con tecnología **TraceSurfer**, que probó pasaporte digital en **94 piezas** de una marca de São Paulo, y **GS1 Brasil** trabajando estándares de identificación. ⚠️ **Las fuentes son blogs sectoriales y consultoras, y SE CONTRADICEN entre sí en las fechas europeas** — no promedio ninguna.

**Por tanto la venta en la región NO es cumplimiento, y decirlo así es parte del entregable:** el cliente LATAM que exporta a la UE necesita un **expediente de acceso a mercado** — el pasaporte que le exigirá su comprador europeo, no su regulador. Y el comprador lo exigirá **antes** de que exista obligación local.

**Lo que se monta hoy, todo permisivo y verificado:** resolutor GS1 (**Apache-2.0**) sobre los GTIN que la empresa **ya tiene** vía GS1 Brasil + contenedor AAS (**MIT**/**Apache-2.0**) + el conciliador de la Receta 113. **Ninguna pieza de este plano se escribió en LATAM**: cero repositorios con domicilio LATAM entre las **27** direcciones verificadas de este pase (24 de ellas citadas con enlace), y ningún huso horario LATAM en sus commits.

🟢 **El argumento que gana la reunión en esta región, y es aritmético:** el pasaporte de baterías aplica el **18-02-2027**; la cadena de suministro de un exportador no se instrumenta en catorce meses. **Quien empiece el expediente cuando su comprador lo pida ya llega tarde, y en LATAM nadie se lo va a pedir por ley antes.**

## Puerta 17 — recetas de la REVOCACIÓN (pase 43, 2026-12-07)

> Las tres recetas de este pase atacan el mismo hueco: **la capa abierta sabe RECIBIR una revocación y no sabe EMITIRLA.** `easyssf` lo admite en su README (*«Not included (yet)»*: el transmisor de producción no está), y lo único declarado transmisor en abierto es `nevzatcirak/sharedsignals` con **4★**.

### Receta 117 — El *leaver* que de verdad corta: HRIS → IdP → transmitter SSF → receptores

**El problema, concreto:** hoy la salida de un empleado viaja del HRIS al IdP por **SCIM (RFC 7644)**, que escribe **estado** (`active:false`). Los *access tokens* ya emitidos, las sesiones de SaaS de 30 días y **los agentes que corren con credenciales delegadas por esa persona siguen vivos.**

**El cableado, pieza por pieza:**

1. **Origen del evento — HRIS.** `frappe/hrms` (o `horilla/horilla-hr`, `orangehrm/orangehrm`, `odoo/odoo`, ya en esta KB). Dispara en el *webhook* de baja, **no** en el *cron* nocturno: el plazo que te pones es el artefacto de cumplimiento (ver `intel/trends.md`, Puerta 17).
2. **Normalización — IdP.** `keycloak/keycloak` (Apache-2.0) recibe el `PATCH active:false` y **además** cierra sesión. Esto es lo que ya funciona.
3. 🔴 **La pieza que hay que ESCRIBIR — transmitter.** Keycloak **no es transmitter SSF**. Se construye con `SGNL-ai/set-transmitter-js` (**MIT**, 1★, cero dependencias) para el transporte HTTP de SETs y `SGNL-ai/secevent-js` (**MIT**) para firmar el SET (**RFC 8417**), tomando `nevzatcirak/sharedsignals` (**Apache-2.0**, 4★) como **referencia de protocolo**. Emite `session-revoked` con la URI exacta `https://schemas.openid.net/secevent/caep/event-type/session-revoked`.
4. **Receptores.** `easyssf-java` (**Apache-2.0**, 14★) en los servicios JVM: se monta el `SsfSessionTerminationEventHandler` con tu `SsfSessionTerminator`, y el `SsfTokenRevocationEventHandler` + `SsfTokenRevocationStore.isRevoked(sid, sub, iat)` **rechaza los access tokens de la sesión revocada** (automático si Spring Security está en el classpath). Para el resto de la casa: `easyssf-go`, `easyssf-dotnet`, `easyssf-python`, `easyssf-rust` (todos Apache-2.0) y `SGNL-ai/caep.dev` (**MIT**, 19★) si el servicio es Go y prefieres el techo de estrellas del plano.
5. **Donde aterriza la sesión humana.** `authelia/authelia` (**Apache-2.0**, 29.9k★) como *relying party* que tiene a quién matar.
6. **Prueba, antes de tocar producción.** El módulo `easyssf-test` levanta **«a transmitter on a loopback port of the JVM that signs SETs»**, sirve metadata y JWK Set y emula *stream management* y *poll*. ⇒ **Se puede probar el receptor entero sin transmisor real.** Úsalo: es la única parte del plano con herramienta de prueba hecha.

⚠️ **Dos avisos que no son opcionales.** (a) **El *CAEP Interoperability Profile 1.0* sigue en `draft 01` (2026-07-21)**: dos implementaciones de CAEP 1.0 **no están garantizadas interoperables**, así que el paso 3 y el paso 4 hay que probarlos contra **la misma** pila. (b) `openid/sharedsignals` **no tiene fichero de licencia**: es norma bajo IPR de la OpenID Foundation, **se implementa, no se vendoriza** — y un escáner de SBOM que la marque «sin licencia» **acierta**.

### Receta 118 — Revocar al AGENTE cuando se va su dueño (el hueco que no cubre nadie)

**La invariante que falta en el mercado:** un agente corre con permisos que le delegó un humano. El *leaver* desactiva al humano. **Nada desactiva al agente.**

**El cableado:**

1. **Inventario de identidades no humanas.** `spiffe/spire` (ya en KB) para cargas con SVID, y la KB ya trae `owasp/www-project-non-human-identities-top-10` como marco.
2. **El eslabón de delegación, que hay que modelar a mano.** `bernacamargo/iam-mcp-server` (**MIT**, **0★**) es **el único MCP del mundo que expone `revokeAccess`** («Remove an access profile the user currently holds») y —esto es lo valioso— **ya codifica la invariante correcta**: su nota de diseño dice que *«revocations require existing grants»* y lanza error ante un *«revoke of unheld profile»*. 🔴 **Pero su propio README pone las escrituras (`request`/`revoke` con validación de política y *audit log*) en el hito M2, SIN HACER.** ⇒ **Se usa como especificación ejecutable, no como dependencia.** Dicho sin maquillar: aquí se escribe código.
3. **La autorización de la revocación.** `openfga/openfga`, `cedar-policy/cedar` o `cerbos/cerbos` (ya en KB) para decidir *quién puede revocar qué*; `openid/authzen` (**sin licencia**, 176★) como referencia de la **Authorization API**, no como dependencia.
4. **La señal.** Mismo transmitter de la Receta 117, emitiendo `session-revoked` **y** `token-claims-change` (cuando el agente conserva acceso pero con menos *claims*) y `credential-change`.
5. **El cierre del lazo con RISC.** `easyssf-java` despacha `onAccountDisabled`, `onIdentifierChanged` y `onCredentialCompromise`: **si la credencial del agente se filtra, el mismo bus que lo revoca por baja lo revoca por compromiso.** Un solo mecanismo, dos causas.

### Receta 119 — Cuando no puedes revocar: caducar y reducir (la que el mercado eligió de verdad)

**Por qué entra en el libro:** esta KB midió hoy **~9.700★ en herramientas para que no haga falta revocar frente a 38★ en implementaciones que revocan**. Ignorarlo sería ideología. **Caducar funciona — pero sólo donde TÚ emites la credencial.**

1. **Sustituir credenciales permanentes por efímeras.** `fwdcloudsec/granted` (**MIT**, 1.8k★) para acceso AWS; `smallstep/certificates` y `spiffe/spire` (ya en KB) para certificados/SVID de vida corta.
2. **Medir el privilegio heredado antes de tocarlo.** `salesforce/cloudsplaining` (🟡 **BSD-3-Clause** — conserva la cláusula de no-endoso, no es MIT) para violaciones de mínimo privilegio con informe priorizado por riesgo.
3. **Derivar la política mínima de lo que el agente REALMENTE llama.** `iann0036/iamlive` (**MIT**, 3.4k★) observa las llamadas (CSM o proxy embebido) en **AWS, Azure y GCP** y emite la política; `salesforce/policy_sentry` (**MIT**, 2.2k★) la genera a partir de los accesos declarados. ⇒ **Para un agente nuevo este par es el camino más corto a mínimo privilegio real, porque el agente te dice con sus llamadas qué necesita.**
4. **El punto de reevaluación continua.** `pomerium/pomerium` — 🟡 **el código es Apache-2.0 pero las builds oficiales van bajo «modified Apache 2.0»: compila desde fuente** si la licencia importa.

⛔ **Y lo que NO se cablea, por licencia y no por calidad:** `gravitational/teleport` (21.2k★, **AGPL-3.0**, sólo `/api` Apache-2.0) y `nccgroup/PMapper` (1.6k★, **AGPL-3.0**). **Son las dos piezas más maduras del plano y las dos están fuera del conjunto MIT/Apache/BSD sobre el que Globant construye.** Si un cliente ya las tiene desplegadas, se integran por su interfaz; **no se empotran en un entregable.**

### Matriz de la Puerta 17 por región (resumen; el detalle está en `intel/market.md`)

| Región | El deber | El plazo | La receta que vende |
|---|---|---|---|
| **North America** | NIST 800-53 **PS-4**; HIPAA §164.308(a)(3)(ii)(C) (**«addressable»**) | 🔴 **«organization-defined»** — ninguno | **117** + evidencia fechada para ITGC/SOX/FedRAMP |
| **EMEA** | **DORA art. 28(8)**: estrategias de salida **probadas**; GDPR art. 17; Data Act art. 29(1) → **2027-01-12** | Con fecha, el único de los cuatro | **117** completa: el encargo mejor formado |
| **APAC** | **APRA CPS 234**, que alcanza a **activos gestionados por terceros**; CPS 230 desde 2025-07-01 | 🔴 **«promptly»** (sólo fuentes secundarias) | **119** primero: en perímetro de terceros, caducar es más barato que negociar CAEP |
| **LATAM** | **Chile Ley 21.719**, derecho de supresión, respuesta en **30 días** prorrogables | ⚠️ **Vigente 2026-12-01, con postergación aprobada SIN publicar** (2027-10-15 vs. 2027-12-01) | **117** vendida como **preparación**, no como cumplimiento |

## Puerta 18 — recetas del DEBER QUE OBLIGA AL PRODUCTOR (pase 44, 2026-12-07)

**La regla de diseño de la que salen las cuatro recetas:** separar en la arquitectura **lo que es FUNCIÓN** (encadenado, huella, XML, QR, remisión — hay código abierto permisivo para todo) **de lo que es ESTADO** (declaración responsable, inmatriculación, autorización, acreditación — no hay código y no puede haberlo). **La frontera entre las dos no es técnica: es el límite del entregable.** Todo lo que Globant puede automatizar está a un lado; todo lo que Globant puede FACTURAR como servicio está al otro.

### Receta 120 — El núcleo permisivo multi-jurisdicción: cubrir ES + FR + DE + MX sin tocar un copyleft (Global)

**El problema:** un cliente con operación en varios países pide «cumplimiento de facturación». La tentación es partir de la pieza más estrellada de cada país — y en tres de los cuatro eso mete AGPL o GPL en el producto.

**El cableado, con licencias leídas byte a byte:**

1. **Capa de documento europeo** — [`horstoeko/zugferd`](https://github.com/horstoeko/zugferd) (449★, **MIT** 1.066 B / `abae7cb87036`) como generador/lector de Factur-X · ZUGFeRD · XRechnung. Es la mayor pieza MIT del plano.
2. **Capa de validación** — [`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) (507★, **Apache-2.0** 18.096 B / `ba98dd76bda1`, **con concesión de patente**) como el único validador que dice *sí/no* contra EN 16931. **Es la pieza que no hay que reescribir** y la única del plano con patente.
3. **Capa España (encadenado + remisión AEAT)** — [`josemmo/Verifactu-PHP`](https://github.com/josemmo/Verifactu-PHP) (112★, **MIT** 1.125 B / `f5c59094976d`). 🔴 **NO `mdiago/VeriFactu` (341★): es AGPL-3.0 y es la trampa por estrellas de este plano.**
4. **Capa País Vasco** — [`NemonInvocash/verifactu-php`](https://github.com/NemonInvocash/verifactu-php) (9★, **MIT** 1.083 B / `b4b214b7cca8`), **la única que cubre VERI\*FACTU y TicketBAI a la vez**. 🔴 NO `Barnetik/tbai-php-lib` (42★, GPL-3.0).
5. **Capa México** — [`phpcfdi/sat-ws-descarga-masiva`](https://github.com/phpcfdi/sat-ws-descarga-masiva) (200★, **MIT** 1.106 B) + [`eclipxe13/CfdiUtils`](https://github.com/eclipxe13/CfdiUtils) (148★, **MIT** 1.111 B) o [`SAT-CFDI/python-satcfdi`](https://github.com/SAT-CFDI/python-satcfdi) (175★, **MIT** 1.056 B en `license` minúscula) según lenguaje.
6. **Capa agéntica** — [`francodesystems/odoo-verifactu-mcp`](https://github.com/francodesystems/odoo-verifactu-mcp) (**MIT** 1.098 B) si el sistema de registro es Odoo; [`codespar/mcp-dev-latam`](https://github.com/codespar/mcp-dev-latam) (278★, **MIT** 1.065 B) para el lado LATAM.

**Total: 1.091★ de cobertura permisiva en cuatro jurisdicciones, cero copyleft, una concesión de patente.** ⛔ **Lo que esta receta NO entrega, y hay que decirlo en la propuesta: la declaración responsable, la inmatriculación y la autorización. Ninguna línea de código las produce.**

### Receta 121 — El entregable que sólo Globant puede firmar: el expediente de declaración responsable (EMEA, con foco España)

**Por qué existe esta receta y ninguna otra la cubre:** la obligación del **productor** español venció el **2025-07-29** y **los tres aplazamientos posteriores NO la movieron**; la del **usuario** se fue al **2028-10-06**. Y la AEAT extiende la obligación **al autodesarrollo**: quien construye a medida es productor. ⇒ **Globant, al entregar un sistema de facturación a un cliente español, está del lado del sujeto obligado desde hace 16 meses.**

**El entregable, que es documental y no software:**

1. **Inventario de sistemas de facturación** del cliente, separando los de tercero (declaración responsable ajena, hay que exigirla y archivarla) de los **autodesarrollados** (declaración responsable propia, hay que producirla).
2. **Matriz de requisitos técnicos → evidencia**: integridad, conservación, **trazabilidad y encadenado**, inalterabilidad, accesibilidad, legibilidad, **registro de eventos**. Una fila por requisito, una prueba por fila.
3. **Batería de pruebas reproducible** que produce esa evidencia. Aquí sí entra código: `josemmo/Verifactu-PHP` genera la huella y el XML, `ldiazcuadrado/verifactu-python` (**MIT** 1.076 B) valida contra el XSD oficial y el QR.
4. **Declaración responsable por VERSIÓN**, no por producto — una fuente comercial sostiene que el sistema debe llevarla **por cada versión**, lo que convierte el cumplimiento en un artefacto **de CI/CD**, no de proyecto. ⚠️ **Verifíquese contra el BOE antes de contractualizarlo (ver `1078-G2`).**
5. **Reconciliador contra el calendario**: el deber del productor está vivo, el del usuario vence en 2028-10-06, y **la factura electrónica B2B del RD 238/2026 vence el mismo día** para los de ≤8 M € (y el 2027-10-06 para los de >8 M €). **Un solo proyecto, dos obligaciones, un único hito final.**

🟢 **Por qué es vendible: es el único entregable del plano que el cliente NO PUEDE COMPRAR HECHO, porque no es un producto — es una afirmación firmada sobre un sistema concreto. Y es exactamente el lado «ESTADO» de la Puerta 18.**

### Receta 122 — Comprar el estatuto en vez de construirlo: la decisión PDP/PAC/CSP (Global, con inversión en Norteamérica)

**La pregunta correcta nunca es «¿podemos implementar el formato?» — el censo dice que sí, 2.859 repos. Es «¿quién va a SOSTENER el estatuto, y cuánto cuesta entrar?».** Las seis formas medidas, con su precio de admisión:

| Jurisdicción | Forma de cierre | Precio de admisión | Decisión por defecto |
|---|---|---|---|
| **España** | **Autodeclaración** del productor | **0 €** — se redacta | **CONSTRUIR.** Es la única donde el estatuto es gratis. |
| **Alemania** | **Certificación de un MÓDULO SEPARADO** (TSE, BSI TR-03153); **el software NO se certifica** | coste de la TSE de un tercero; certificado ~8 años | **INTEGRAR una TSE certificada.** No se certifica el software: no se intente. |
| **Austria** | Prestador acreditado (RKSV) | coste del prestador | **INTEGRAR** (`A-Trust/RKSV`, MIT, es la interfaz). |
| **Francia** | **Inmatriculación del OPERADOR** (Plateforme Agréée, ex-PDP, DGFiP) | expediente + **pruebas de interoperabilidad** | **COMPRAR.** Hay **≈155 PA inmatriculadas** (2026-10-13): el mercado ya existe. |
| **México** | **Autorización del PROVEEDOR** (PAC) | **capital social ≥ 10 M MXN** ⚠️ (fuente secundaria), vigencia 2 ejercicios renovable, **obligación de ofrecer una app CFDI GRATUITA** | **COMPRAR.** El piso de capital excluye al integrador. |
| **EE. UU.** | **Certified Service Provider del SST** | **lo PAGA EL ESTADO** | ★★★ **EVALUAR SER UNO.** Ver abajo. |

★★★ **La inversión de Norteamérica es la oportunidad escondida del plano.** En las cinco jurisdicciones restantes el productor **paga** por ser admitido. En el **Streamlined Sales Tax** de EE. UU. (24 estados miembros a octubre de 2026 — 23 plenos + Tennessee asociado) **los estados miembros PAGAN al Certified Service Provider** por el cálculo y la presentación del vendedor que cumple los requisitos. ⇒ **Es la única jurisdicción medida donde la acreditación es una LÍNEA DE INGRESO y no un coste de cumplimiento.** El censo de proveedores es corto y conocido (Avalara, TaxCloud, Sovos, AccurateTax, Avior). ⚠️ Las fuentes discrepan entre **24 y 25** estados: confírmese en el *Streamlined Sales Tax Governing Board* antes de modelar.

### Receta 123 — El agente que no puede firmar, y qué se le deja hacer (Global)

**El límite, que es el mismo que esta KB encontró en el pase 24 («un agente no puede firmar») y aquí reaparece con una causa distinta:** en el pase 24 el agente no podía firmar porque no tiene identidad jurídica. **Aquí no puede firmar porque lo que se firma es un ESTATUTO SOBRE UN PROGRAMA, y el agente es parte del programa.** Un sistema no se declara responsable de sí mismo.

**Lo que SÍ se le deja hacer, cableado sobre lo medido:**

1. **Leer el estado de cumplimiento** — `francodesystems/odoo-verifactu-mcp` (MIT) expone estado Veri\*Factu/SII de Odoo; `B2Brouter/b2brouter-mcp` da OAuth **de sólo lectura** (⚠️ sin licencia).
2. **Preparar y validar el registro** — `ldiazcuadrado/verifactu-python` (MIT) para huella + XSD + QR; `mustangproject` (Apache-2.0) para el veredicto EN 16931. **El agente propone; el validador decide.**
3. **Reconciliar el inventario de la Receta 121** — leer el parque de sistemas, cruzarlo con las declaraciones responsables archivadas y **listar los huecos**. Es trabajo de lectura masiva y es donde el agente paga.
4. **Vigilar el calendario multi-jurisdicción** — seis jurisdicciones, fechas que se mueven (España se movió **tres veces**). Un agente con las fechas en un almacén versionado detecta el cambio; un documento no.

⛔ **Lo que NO se le deja hacer, y va en el contrato:** emitir la declaración responsable, firmar la conformidad, declararse PDP/PAC/CSP, ni **decidir** que un registro es conforme. **Y una advertencia de licencia específica para la capa agéntica: `ArceeDev/verifactu-mcp` es Business Source License 1.1 y exige que las llamadas pasen MEDIDAS por la pasarela del licenciante. Un agente de cumplimiento cuyo tráfico fiscal atraviesa la infraestructura de un tercero es un problema de confidencialidad ANTES de ser un problema de licencia.** No se use en un despliegue de cliente.

### Matriz de la Puerta 18 por región (resumen; el detalle está en `intel/market.md`)

| Región | Deber sobre el productor | Capa FUNCIÓN (abierta) | Capa ESTADO (abierta) | Lo que Globant vende |
|---|---|---|---|---|
| **EMEA** | ★★★ El más denso del mundo: ES autodeclaración (viva desde 2025-07-29), DE módulo certificado, FR inmatriculación, AT prestador, + GR y **Kosovo (EFS, nueva en 2026)** | **1.300+ repos**, techo 507★ | **2 repos** (registra, simula) | El **expediente** (Receta 121) y la decisión PDP (122) |
| **LATAM** | MX autorización con piso de capital · BR homologación de *layout* + emisor estatal · AR homologación de dispositivo · CL software autorizado | **2.000+ repos**, techo 200★ · ★★★ **lidera la capa agéntica: 278★ frente a 15★ de EMEA (18,5×)** | **1 repo** (consume) | Integración multi-país y el puente agéntico |
| **Norteamérica** | **Sin deber federal.** SST CSP por estado, **y lo paga el estado** | difusa (no hay formato obligatorio) | **0 repos** | ★★★ **Evaluar SER CSP (ingreso, no coste)** |
| **APAC** | ⛔ **CASI SIN MEDIR.** PH certifica dispositivo **y** software; CN sin certificación de POS (fuente única, sin fecha); KR listado EFD/EFDMS sin detalle; **JP: nada encontrado** | sin censar en este pase | **1 repo**, y es de datos fiscales, no de acreditación | **Nada todavía: hay que medirlo antes de vender** (`1078-G1`) |

## Puerta 19 — recetas del DEBER CON RELOJ (pase 45, 2026-12-08)

> Cinco recetas, **124-128**, cada una definida UNA vez. La `124` **se ejecutó en este pase**: 17 casos, 0 fallos, 1.568 resoluciones comprobadas contra los invariantes, salida 0. Las otras cuatro están especificadas con repos reales, licencia citada y la frontera copyleft/permisivo explícita, porque en este plano **la licencia decide dónde vive cada pieza**.

### Receta 124 — **El resolutor de relojes regulatorios**: tres valores de verdad para un plazo, y el número prohibido en dos de ellos — ⚙️ EJECUTADA EN ESTE PASE

**El problema:** trece regímenes, plazos de 1 hora a 30 días, dos que no están en vigor y uno que no cuantifica. Un entero no los representa.

**El diseño, con los tres estados y el invariante que los separa:**

```
DUE(deadline)   el régimen está EN VIGOR y cuantifica  -> SIEMPRE lleva fecha
NOT_IN_FORCE    el instrumento existe, no es derecho   -> NUNCA lleva fecha
NO_CLOCK        en vigor y NO cuantifica ("promptly")  -> NUNCA lleva fecha

I1  NOT_IN_FORCE y NO_CLOCK nunca llevan fecha límite
I2  DUE siempre lleva fecha, estrictamente posterior a la consciencia
I3  un plazo en DÍAS HÁBILES nunca cae en sábado ni domingo
I4  el plazo se calcula desde la CONSCIENCIA, nunca desde la ocurrencia
    ni desde el envío de un informe anterior
```

**Cómo se monta, concretamente:** una tabla de regímenes parametrizada (`hours` o `business_days`, `unit`, `in_force`, `region`, `note` con la cita normativa), un sumador de días hábiles que salta fin de semana, y `fan_out(awareness)` que devuelve **los trece relojes a la vez** sobre un único instante de consciencia. **Nada de constantes incrustadas en el código:** los umbrales viven en la tabla, porque en este plano **tres de los trece dependen de reglamento futuro**.

**Lo que se ejecutó y lo que demostró (17 casos, 0 fallos, salida 0):**

| Caso | Lo que prueba |
|---|---|
| Abanico de 13 regímenes sobre un martes 09:00 | Los 10 con reloj dan `DUE`; orden `1<2<3<6<12<24 h` verificado |
| Chile 3 h desde viernes 23:00 | Vence **sábado 02:00**: las horas de reloj **no respetan el calendario** |
| Brasil 3 días hábiles desde viernes | Vence **miércoles**; y **12 instantes de arranque** sin caer nunca en fin de semana |
| Brasil pequeño porte (Res. CD/ANPD 2/2022) | El doble: **lunes 21** |
| CIRCIA contra pago-de-rescate australiano | **Las mismas 72 h con estados distintos**: `NOT_IN_FORCE` frente a `DUE` |
| México y Reino Unido | `NOT_IN_FORCE` **pese a llevar número**: el invariante prohíbe la fecha |
| Japón | `NO_CLOCK`, sin fecha, con informe completo a 30 días aparte |
| **El contador de ENISA, 25 horas de envío** | La ley da hasta **24 h más** que el contador; coinciden **sólo** si se presenta en el límite |
| Barrido de 28 días × 4 horas × 14 regímenes | **1.568 resoluciones**, `I1`-`I3` asertados, 0 violaciones |

⚠️ **LÍMITE DECLARADO, igual que en `energy` 37 y `travel` 45:** los tests prueban que la implementación respeta **la regla que se le dio**, no que la regla esté vigente. **No hay calendario de festivos**: `I3` sólo excluye sábados y domingos, de modo que un 25 de diciembre brasileño daría una fecha optimista. **Es el primer arreglo que necesita antes de usarse con un cliente.**

📌 **Elegida, como la `133` de energy, porque NO necesita cliente, ni credencial, ni dato personal, ni dato descargado.** Dos ficheros y un minuto.

### Receta 125 — **El sello de consciencia al lado del CSAF**, sin tocar el esquema de OASIS

**Por qué existe:** CSAF 2.0 no tiene campo para el instante de consciencia (`aware` 0 apariciones en 57.152 B de esquema; `discovery_date` es opcional, cuelga de la vulnerabilidad y significa *«descubierta originalmente»*). **Y todos los relojes cuentan desde ahí.**

**Cómo se monta:**

1. **El sello**: un registro append-only `{incident_id, awareness_ts, source, actor, evidence_hash}` donde `awareness_ts` se fija **una vez** y nunca se edita. La atestación con [`chainloop-dev/chainloop`](https://github.com/chainloop-dev/chainloop) (**Apache-2.0**, 623★), que ya firma atestaciones del ciclo de vida: **se reutiliza su cadena de custodia en vez de inventar una.**
2. **El documento**: el aviso se redacta en [`BSI-Bund/secvisogram`](https://github.com/BSI-Bund/secvisogram) (**Apache-2.0**, 34★) y se valida con [`secvisogram/csaf-validator-lib`](https://github.com/secvisogram/csaf-validator-lib) (**Apache-2.0**) antes de salir.
3. **El vínculo**: el sello referencia el `document.tracking.id` del CSAF; **el CSAF no referencia el sello.** Dirección única, a propósito: así una versión nueva del estándar nunca rompe el expediente.
4. **La excepción**: si la conclusión es *«presente pero no explotable»*, se emite VEX con [`openvex/vexctl`](https://github.com/openvex/vexctl) (**Apache-2.0**, 220★) y se atesta igual.
5. **El plazo**: el sello alimenta la `Receta 124`, que devuelve los trece vencimientos.

⇒ **Toda la receta es Apache-2.0: concesión de patente en las cuatro piezas y cero fricción con compras.** **Tercera vez que esta flota resuelve un hueco de esquema poniendo la pieza AL LADO** (NetBox en energy 37, el expediente de la Puerta 18 en enterprise 44, y esto).

### Receta 126 — **Adoptar la categoría que ya existe con 2★**, en vez de crearla

**Por qué existe:** los dos únicos artefactos del mundo que tratan un plazo regulatorio como dato de primera clase están escritos y abandonados en la práctica: [`cyanheads/cisa-cybersecurity-mcp-server`](https://github.com/cyanheads/cisa-cybersecurity-mcp-server) (**2★, Apache-2.0**, KEV + plazos de la BOD 26-04 + SSVC) y [`jmshinhwa/rulestamp-mcp`](https://github.com/jmshinhwa/rulestamp-mcp) (**0★**, «45 regulation-and-deadline linters» como MCP).

**Cómo se monta:** se parte del **Apache-2.0** (el de `cyanheads`, leído en bytes: 11.317 B / `7915fc5b0477`), **no del de licencia dudosa** — `rulestamp-mcp` lleva 1.371 B / `e24e8baa0a2d` con 209 palabras y la API lo informa `NOASSERTION`, así que **se toma su idea y no su código**. Se añade (a) la tabla de regímenes de la `Receta 124`, (b) el sello de la `125` como entrada, y (c) una herramienta MCP `deadlines(awareness_ts, jurisdictions[])` que devuelve los tres estados. **El agente nunca presenta: calcula, avisa y deja constancia.**

⇒ **Coste: adoptar y mantener, no construir.** Y el argumento de venta es el recuento: **4★ en todo el mundo en el lado de la obligación contra 14.270★ en el lado del contenido.**

### Receta 127 — **El plazo como SLA, al lado del ITSM y nunca dentro**

**Por qué existe:** el único software libre que sabe vencer un plazo y escalar es el motor de SLA/SLT del ITSM — y **once de once plataformas medidas son copyleft** (GLPI GPL-3.0 6.721★, Zammad AGPL-3.0, iTop AGPL-3.0, Znuny GPL-3.0, DFIR-IRIS LGPL-3.0…).

**Cómo se monta:** el expediente de plazos **vive fuera** y habla por API con la plataforma que el cliente ya tenga; cada régimen `DUE` se materializa como un SLT con su propio instante de arranque; `NO_CLOCK` y `NOT_IN_FORCE` se materializan como **tareas sin fecha**, nunca como un SLT con una fecha inventada. Si hay que elegir plataforma nueva: **`dfir-iris/iris-web` (1.660★, LGPL-3.0)**, por ser la menos invasiva de las once **y porque sustituye al líder muerto**.

🔴 **La advertencia que acompaña a esta receta:** [`TheHive-Project/TheHive`](https://github.com/TheHive-Project/TheHive) (**3.953★**) es el nombre que todo el mundo propondría y **está descontinuado, sin un commit desde 2025-07-25**. **En un plano con fechas, la fecha de último empuje se censa ANTES que las estrellas.**

### Receta 128 — **El memo de alcance de los deberes que NO existen**, para Norteamérica, Reino Unido y México

**Por qué existe:** tres jurisdicciones grandes en las que un número circula como obligación sin serlo — **CIRCIA** (72 h, regla final en la OMB desde 2026-10-01, sin fecha de vigencia), el **UK Cyber Security and Resilience Bill** (24+72, sin Royal Assent) y **México** (sin ley en el DOF; las 72 h que circulan son del RGPD).

**Cómo se monta:** un memo que dice, por jurisdicción, **qué deber NO existe hoy, qué número está circulando, de dónde viene realmente** y qué deber sectorial **sí** aplica mientras tanto (SEC Item 1.05 a 4 días hábiles para emisores; notificación «inmediata» al titular por la ley mexicana de datos personales). **El entregable es el hallazgo negativo**, y se cierra con el disparador: *«esto cambia el día que se publique la regla final; el resolutor de la `Receta 124` cambia de `NOT_IN_FORCE` a `DUE` tocando un campo»*.

⇒ **Quinto plano de la flota con esta forma** (automotive 32, energy 37, enterprise 44 y 45): **en NA el entregable recurrente es decir qué no hay que hacer.** Y la pregunta de interlocutor que `automotive` abrió y `energy` amplió se contesta aquí distinto de las tres veces anteriores: **no es *«quién debe comprar»* ni *«quién quiere el incentivo»*, es *«quién firma el reloj»* — y la respuesta es el CISO en EMEA y APAC, el comité de auditoría en NA (porque el deber que sí existe es de divulgación al mercado) y el DPO en Brasil (porque el canal es la autoridad de datos, no la de ciberseguridad).**

### Matriz de la Puerta 19 por región (resumen; el detalle está en `intel/market.md`)

| Región | Plazo del primer aviso | ¿En vigor? | Destinatario | Lo que Globant vende |
|---|---|---|---|---|
| **EMEA** | **24 h** + 72 h + 14 días (CRA art. 14); 24 h + 72 h + 1 mes (NIS2 art. 23) | **sí, CRA desde 2026-09-11**; NIS2 en 24/27 Estados; **UK NO** | CSIRT coordinador **y** ENISA, un solo envío por la plataforma única | El **sello de consciencia** (`125`) y la defensa contra el contador del portal (`124`) |
| **APAC** | **1 h** (MAS) · **2 h** (CII SG) · **6 h** (IN) · **12 h** (AU) · **«promptly»** (JP) | sí en los cinco | Regulador sectorial o ministro; **cero reutilización de la pila europea** | ★★★ **El resolutor multi-reloj: es la región que fija la especificación** (`124`, `126`) |
| **LATAM** | ★★★ **3 h** (Chile, ANCI) · **3 días hábiles** (Brasil, ANPD) | sí en los dos; **México NO** | ANCI / CSIRT Nacional (CL); ANPD (BR) | El reloj de 3 h como requisito de ingeniería, y el memo de alcance para México (`128`) |
| **NA** | **72 h** (CIRCIA) · **4 días hábiles** (SEC Item 1.05) | 🔴 **CIRCIA NO**; SEC sí | CISA (cuando haya regla) / la SEC | ★★★ **El hallazgo negativo** (`128`) + el expediente para el comité de auditoría |

## Puerta 20 — recetas del DEBER DE DEJAR MARCHAR AL CLIENTE (pase 46, 2026-12-08)

**Encuadre.** El sustrato de movimiento está completo y es permisivo (387.572★, `repos/foundations.md`) y el destino también (183.796★, 7 de 9 permisivo, `verticals/solutions.md`). **Lo que no existe es el EXPEDIENTE que prueba que el cambio cumplió los plazos del art. 25.** Todas las recetas de abajo atacan esa pieza, y ninguna propone escribir infraestructura. **La fecha que las ordena: 12 de enero de 2027 — 35 días desde la medición del 2026-12-08, 34 desde la publicación del 2026-12-09.**

### Receta 129 — **El expediente del cambio de proveedor**: el entregable del plano, y se monta sobre el único repo que ya mapea los artículos *(nueva, pase 46 — EMEA, con alcance global por domicilio del cliente)*

**Problema.** Desde el 12-ene-2027 el cliente puede exigir un cambio gratis, parcial y sin ticket. El proveedor tiene que **probar** que respetó el preaviso (≤2 meses, art. 25(2)(d)), el período transitorio (≤30 días naturales, art. 25(2)(a)), el aviso de inviabilidad (≤14 días hábiles, art. 25(4)), la ventana de recuperación (≥30 días naturales, art. 25(2)(g)) y el borrado posterior (art. 25(2)(h)). **Ningún producto comercial medido en este pase lo hace.**

**Montaje concreto.**
1. **Perfil de proveedor como dato, no como documento.** Tomar el **JSON Schema del perfil** de [`afkzonagroup/offramp`](https://github.com/afkzonagroup/offramp) (campos `services[].deliveryModel`, `regime`, `exportableData`, `digitalAssets`, `interfaces`, `switchingMethods`, `functionalEquivalence`, `contract.noticePeriod`, `transitionDays`, `retrievalDays`) y rellenarlo **una vez por servicio del cliente**. Es el único modelo de datos del deber que existe en abierto.
2. **El reloj, al lado y no dentro.** Calcular los vencimientos con el `timeZone` IANA del contrato y un calendario de festivos **nombrado explícitamente** — el reglamento no dice de quién son los festivos, así que el calendario es una decisión que hay que dejar escrita (`calendarName`).
3. **Los documentos, generados y firmados.** *Information pack* (art. 26), plan de cambio, acuse del requerimiento, aviso de inviabilidad (art. 25(4)), confirmación de borrado (art. 25(2)(h)).
4. **La ejecución, con el sustrato permisivo:** [`rclone/rclone`](https://github.com/rclone/rclone) (MIT) para el movimiento objeto a objeto, [`velero-io/velero`](https://github.com/velero-io/velero) (Apache-2.0) para recursos y volúmenes de Kubernetes, [`opentofu/opentofu`](https://github.com/opentofu/opentofu) (MPL-2.0) para rehacer la infraestructura en destino.
5. **El hash de cada entrega en el expediente**, para que el acta no dependa de la palabra de nadie.

🔴 **ADVERTENCIA DE LICENCIA, Y DECIDE LA ARQUITECTURA: `offramp` es AGPL-3.0-only *más* términos del §7(b) incorporados POR REFERENCIA** (`LICENSE-ADDITIONAL-TERMS.md`), que obligan a que **`"Offramp by AFKzona Group"` aparezca en el pie de CADA documento generado y en el campo `generator` de CADA JSON**; quitarlo exige **licencia comercial**. ⇒ **Usa su ESQUEMA y su TABLA DE ARTÍCULOS como especificación —son hechos sobre el reglamento, no código suyo— y escribe el generador de documentos propio; o paga la licencia y entrega con su marca. Lo que NO se puede hacer es empotrarlo y entregar documentos blancos.**

### Receta 130 — **La auditoría de los tres proveedores contra sus propias exenciones**: tres casillas de diferencia, y es la conversación de entrada *(nueva, pase 46 — Global)*

**Problema.** El cliente cree que ya está cubierto porque «AWS y Google quitaron el *egress* de salida en 2024». **Las exenciones publicadas están condicionadas a pedir permiso y a irse del todo; el art. 29 no está condicionado a ninguna de las dos cosas.**

**Montaje concreto.** Un cuadro por servicio con tres columnas —**¿hay que pedirla? / ¿vale para salida parcial? / ¿hay exclusiones?**— y la cuarta columna que es la del abogado: **qué dirá el contrato el 12-ene-2027**. Alimentar la columna de hechos con el censo de SDK de [`dragonincjp-droid/eu-data-act-saas-switching-auditor`](https://github.com/dragonincjp-droid/eu-data-act-saas-switching-auditor) (MIT, **36 SDK con huella digital**, 6 reglas estatutarias) y el coste con [`moveinfra/cloud-exit-cost-analyzer`](https://github.com/moveinfra/cloud-exit-cost-analyzer) (Apache-2.0) y [`escapecloud/cloudexit`](https://github.com/escapecloud/cloudexit) (**AGPL-3.0 — herramienta de evaluación, NO la empotres en el entregable**).

⇒ **El gancho, en una frase que cabe en un correo: «su exención de 2024 exige un ticket y salir del todo; desde el 12 de enero una salida de UN servicio, sin ticket, tiene que ser gratis — ¿su contrato lo dice?»** 📌 **Es una venta de DOS SEMANAS, no un programa, y abre el programa.**

### Receta 131 — **La separación que salva el entregable**: el expediente al lado del ITSM, nunca dentro *(nueva, pase 46 — Global)*

El motor de SLA que sabe contar plazos vive en plataformas **todas copyleft** (`GLPI` GPL-3.0, `Zammad` AGPL-3.0, `iTop` AGPL-3.0 — medido en el pase 45, once de once). El expediente del art. 25 tiene que ser **propiedad del cliente y sin contaminar**.

**Montaje concreto.** El expediente vive en un servicio propio que **lee y escribe por API** contra el ITSM del cliente: el ticket queda en GLPI/iTop para la operación y la escalada; **el acta de plazos, los documentos y los hashes quedan fuera.** Es la misma conclusión a la que llegaron el pase 45 (por la licencia) y `energy` 37 con NetBox (por la magnitud ausente), y las dos veces el patrón correcto fue el mismo: **pieza al lado, esquema ajeno intacto.**

### Receta 132 — **Vender la equivalencia funcional como ARQUITECTURA y no como promesa del proveedor** *(nueva, pase 46 — EMEA y Norteamérica)*

El art. 30 impone «equivalencia funcional» **sólo al IaaS**; PaaS y SaaS quedan con deberes de interfaz abierta y exportación. ⇒ **El cliente que compró PaaS/SaaS no va a recibir equivalencia funcional de nadie: tiene que construirla.**

**Montaje concreto, y es el único sitio donde esta receta nombra piezas grandes:** [`kubernetes/kubernetes`](https://github.com/kubernetes/kubernetes) (Apache-2.0) como contrato de despliegue, [`crossplane/crossplane`](https://github.com/crossplane/crossplane) (Apache-2.0) para que «una base de datos» sea una petición y no un proveedor, [`kubevirt/kubevirt`](https://github.com/kubevirt/kubevirt) (Apache-2.0) para lo que de verdad corre en máquinas virtuales —**sin KubeVirt la equivalencia funcional no cubre el parque real del cliente**—, [`apache/iceberg`](https://github.com/apache/iceberg) y [`apache/arrow`](https://github.com/apache/arrow) (Apache-2.0) para que el dato analítico siga siendo legible después, y [`skypilot-org/skypilot`](https://github.com/skypilot-org/skypilot) (Apache-2.0) para el caso del **art. 34(2)** (uso en paralelo, que **sigue siendo cobrable a coste** incluso después de 2027).

⚠️ **Honestidad de alcance: la equivalencia funcional es una propiedad de PAREJAS origen-destino, no de una plataforma suelta. Esta receta reduce el riesgo; no lo certifica, y no se debe vender como certificación.**

### Receta 133 — **APAC: vender el plan de salida PROBADO al proveedor de una entidad financiera regulada** *(nueva, pase 46 — APAC)*

En APAC no hay deber de cambio de proveedor; **hay deber prudencial de salida ordenada.** Australia: **APRA CPS 230** exige salida ordenada **de cada acuerdo material** (párr. 56) y evaluación de concentración en la diligencia debida (párr. 53), y la **carta de APRA de abril de 2026** señaló a entidades muy dependientes de un solo proveedor para múltiples casos de uso de IA **sin estrategia de salida probada**. Singapur: la consulta **MAS P004-2026** (6-mar-2026) pide **planes de salida probados**, registro remitido **dos veces al año** y **recomienda portabilidad y estándares abiertos**.

**Montaje concreto.** El mismo expediente de la `Receta 129`, con dos cambios: (a) el entregable se llama **«prueba de salida ejecutada»** y no «expediente de cumplimiento» —porque lo que el supervisor pide es que **se haya probado**, no que se pueda—; (b) el comprador no es el proveedor, **es la entidad financiera que exige la prueba a su proveedor**. ⇒ **Y ahí está lo vendible: en APAC Globant cobra por hacerle a un proveedor la prueba que su cliente bancario le exige, y el mismo artefacto sirve para el art. 25 europeo.** ⚠️ **Las fechas de CPS 230 están en conflicto entre fuentes (ver `intel/market.md`); confírmalas antes de citarlas a un cliente.**

### Receta 134 — **LATAM: el requisito contractual bancario como puerta de entrada, en español y portugués** *(nueva, pase 46 — LATAM)*

Brasil: **Resolución CMN 4.893/2021** obliga a las instituciones financieras a mantener gobernanza sobre los datos del cliente **incluida la capacidad de migración**, y el plan de salida funciona como requisito contractual. México: la **CNBV** exige contrato claro con el proveedor, cifrado, trazabilidad y recuperación ante desastres; el **IMCO** recomienda mecanismos de transición y portabilidad en el contrato.

**Montaje concreto.** Un **memo de cláusula** —no un producto— que traduzca los cinco plazos del art. 25 a lenguaje contractual y lo ofrezca como **anexo de migración** al contrato con el proveedor de nube. Es barato, es un entregable de abogado con apoyo técnico, y **abre la conversación de la `Receta 129` sin necesidad de que exista norma local.** ⚠️ **Las dos referencias regulatorias de esta receta son SECUNDARIAS (blogs sectoriales); hay que verificarlas en `bcb.gov.br` y `cnbv.gob.mx` antes de ponerlas en un documento de cliente.**

### Receta 135 — **El servidor MCP del plazo**: adoptar la única categoría que existe, en vez de crearla *(nueva, pase 46 — Global)*

Existe **exactamente un** servidor MCP del deber en el mundo: [`dragonincjp-droid/eu-data-act-saas-switching-auditor`](https://github.com/dragonincjp-droid/eu-data-act-saas-switching-auditor), **MIT, 0★, 0 forks, creado el 25-nov-2026**, con 36 SDK con huella y 6 reglas estatutarias. **MIT verificada en bytes (1.082 B / 170 palabras).**

**Montaje concreto.** Forkear, **no** reescribir: añadirle (a) el **sello de la fecha de requerimiento** con atestación, que es el equivalente en este plano del «sello de consciencia» de la `Receta 125`; (b) el cálculo de los cinco plazos del art. 25 con zona horaria y calendario nombrado; (c) salida como **expediente**, no como informe. Conectarlo a los 1.579 repos que ya existen de operación y coste (`kubernetes mcp server` 895, `terraform mcp server` 400, `aws cost mcp` 146, `finops mcp server` 138) **como consumidor, no como competidor**.

⇒ **Es la receta más barata del pase: la categoría está creada, es MIT, no tiene dueño activo y no tiene competencia.** 📌 **Y es la segunda vez en dos Puertas que la jugada correcta es ADOPTAR una categoría de 0-2★ en vez de abrirla (cf. `Receta 126`).**

## 🧭 Qué **no** proponer en este plano (medido en el pase 46)

- 🔴 **No proponer escribir infraestructura de migración.** 387.572★ permisivos ya la cubren y nueve de diez tuvieron empuje hoy. Proponerlo es cobrar por reescribir `rclone`.
- 🔴 **No empotrar `escapecloud/cloudexit` (AGPL-3.0, 34.523 B verificados) ni `cloudogu/ces-importer`/`ces-exporter` (AGPL-3.0) en un entregable del cliente.** Son excelentes **herramientas de evaluación**; como componente contaminan el servicio.
- 🔴🔴 **No empotrar `afkzonagroup/offramp` y entregar documentos sin marca.** Su `LICENSE` es AGPL canónica al byte **pero incorpora términos del §7(b) por referencia** que exigen la atribución **en cada documento generado y en el campo `generator` de cada JSON**; el blanqueado de marca **es de pago**. **Usa su esquema como especificación o paga.**
- 🔴 **No usar `DionysisKD/omnibus-visualisation`** (el único artefacto del mundo que modela la reforma en vuelo): **no tiene fichero de licencia**, así que no es utilizable.
- 🔴 **No prometer «equivalencia funcional» como resultado.** Es una propiedad de parejas origen-destino, el art. 30 sólo la impone al **IaaS**, y este pase **no ejecutó ni una migración**.
- 🔴 **No vender el plano como si el deber ya estuviera firme en su forma final.** La **reforma del *Digital Omnibus*** está en vuelo y las fuentes **se contradicen sobre si el Consejo tiene mandato** (21-oct-2026 aprobado por Coreper, frente a una fuente que dice que Coreper **FRACASÓ el 7-oct-2026** y que al 12-oct **no había mandato confirmado**). **Lo único en que todas coinciden es que la prohibición del cargo NO se toca.** **Di eso y no más.**
- 🔴 **No citar ni un artículo de este plano como leído.** **EUR-Lex respondió HTTP 000 en este pase** y la tabla artículo-por-artículo mejor estructurada que se usó es **el README de un repo de 0★**. Es fuente secundaria, por bien ordenada que esté.
- 🔴 **No usar `SWIPO`, `"switching charges"` ni `"cloud exit"` como términos de censo.** Dan, respectivamente, librerías de gesto táctil, cargadores de batería y nodos de salida de VPN (detalle en `repos/trending.md`).

## Puerta 21 — recetas del INFORME ESTRUCTURADO AL REGULADOR (pase 47, 2026-12-10)

> **Regla de altitud de este plano, antes de las recetas:** mira la cuarta puerta **primero**. Si el corpus del
> regulador se descarga en bloque, **no escribas sustrato: adóptalo y vende análisis.** Si no se descarga,
> **el entregable es el expediente y la prueba, no un producto reutilizable.**

### Receta 136 — **El validador del Registro de Información que no existe en 29 repositorios**: el entregable del lado cerrado de DORA *(nueva, pase 47 — EMEA, con alcance global por domicilio del obligado)*

**El hueco, medido:** `DORA register of information` → **29 repos, techo 1★**, y **ninguno valida contra la taxonomía de la EBA**. El art. 28 pide **xBRL-CSV**; lo que hay son hojas de cálculo y comprobadores de campos.

**Cómo montarlo con lo que existe:**
1. **Base de validación: [`Arelle/Arelle`](https://github.com/Arelle/Arelle)** (Apache-2.0 por referencia, 361 forks) cargando la taxonomía de la EBA. **Es el único motor abierto que valida xBRL-CSV contra taxonomía, y ya es el que usan los reguladores.** ⚠️ **Lee `2047-R1` antes: su licencia se resuelve en cuatro saltos y los plug-ins declaran términos en código.**
2. **Escritura/comparación del informe: [`dgm9704/Xoxo`](https://github.com/dgm9704/Xoxo)** (**LGPL-3.0**, 31★) — el único medido que **escribe y compara** XBRL. ⚠️ **Copyleft débil: va en proceso separado o como servicio, nunca enlazado en el producto del cliente.**
3. **Inventario de proveedores TIC: [`jvch0512/dora-ict-register`](https://github.com/jvch0512/dora-ict-register)** (MIT) para planes de salida y derechos de auditoría ausentes, y **[`veera-vsn/EvidenceOS`](https://github.com/veera-vsn/EvidenceOS)** (Apache-2.0) como capa de evidencia.
4. **Plantilla de referencia: [`lesleyxyz/dora-register-of-information`](https://github.com/lesleyxyz/dora-register-of-information)** (Unlicense) — la plantilla oficial sin la protección del Excel.
5. 🔴 **NO uses [`ToolOracle/registeroracle`](https://github.com/ToolOracle/registeroracle) ni [`incidentoracle`](https://github.com/ToolOracle/incidentoracle)**: su `LICENSE` de **214 B** no concede derecho a modificar ni redistribuir (`2047-R2`).

**Qué se vende:** el **expediente validado y su prueba de validación**, no una licencia de software. **El cliente no puede comprarlo hecho porque no existe.**

### Receta 137 — **El agregador ESEF que la UE no tiene**: convertir la fragmentación de 27 depósitos en el producto *(nueva, pase 47 — EMEA)*

**La tesis de la Tendencia 121 hecha encargo.** ESEF obliga a publicar y no agrega, y **eso es exactamente lo que vale 226× en EDGAR.**
1. **Recolección** por OAM nacional; **el agregador ES el entregable**, no un detalle de implementación.
2. **Normalización con [`ggravlingen/pyesef`](https://github.com/ggravlingen/pyesef)** (MIT, 13★) y **[`RoboFinSystems/xbrlkit`](https://github.com/RoboFinSystems/xbrlkit)** (MIT, 3★), que ya parsea **SEC y ESEF** a un modelo portable con Arelle.
3. **Validación con el [`esef_toolkit` de ESMA](https://github.com/European-Securities-Markets-Authority/esef_toolkit)** (**EUPL-1.2**, 9★/0 forks) ⚠️ **copyleft con compatibilidad por lista: úsalo como herramienta externa, no lo empotres.**
4. **Ventana temporal a favor:** ESMA **no modificará el RTS ni la taxonomía en 2026** y publicó la taxonomía 2025 el **21-abr-2026** ⇒ **el esquema está congelado al menos un ejercicio.**

⚠️ **Antes de vender esta receta, paga `2047-G3`: comprueba si `filings.xbrl.org` ya ofrece descarga masiva. Si la ofrece, esta receta no tiene mercado.**

### Receta 138 — **Comprar el motor y no heredar su cadena de licencia**: cómo empotrar Arelle sin sorpresas *(nueva, pase 47 — Global)*

**El problema, medido (`2047-R1`):** Arelle es Apache-2.0 **por referencia**, incorpora **22 licencias de dependencia por URL**, y la licencia de sus plug-ins vive como **cadena en `__pluginInfo__`**.
1. **Fija la versión y archiva el árbol de licencias** en el momento de la integración: `LICENSE.md`, `COPYRIGHT.md` **y** el `__init__.py` de cada plug-in que actives. **La URL de `apache.org` puede cambiar; tu copia fechada, no.**
2. **Activa sólo los plug-ins que hayas leído.** Los de la **SEC** son **dominio público (`17 U.S.C. 105`)** — los más limpios del conjunto.
3. **Corre Arelle como PROCESO o SERVICIO**, nunca enlazado, y así el análisis de dependencias deja de ser bloqueante.
4. **Comprueba `"license"` contra SPDX**: el valor real es **`"Apache-2"`**, que **no es un identificador válido** y romperá cualquier inventario automático de licencias del cliente.

### Receta 139 — **El MCP permisivo sobre EDGAR**: 651★ de demanda demostrada con la licencia equivocada *(nueva, pase 47 — North America)*

**El hueco, medido:** las dos capas agénticas grandes del corpus más rico del plano son **AGPL-3.0** — [`sec-edgar-mcp`](https://github.com/stefanoamorelli/sec-edgar-mcp) **393★** y [`Equibles`](https://github.com/daniel3303/Equibles) **258★**. ⇒ ***Un cliente enterprise no puede empotrar ninguna de las dos, y la demanda está probada por estrellas.***
1. **Base permisiva: [`dgunning/edgartools`](https://github.com/dgunning/edgartools)** (**MIT**, 2.938★, empuje 2026-12-10) para lectura y XBRL, y **[`sec-edgar/sec-edgar`](https://github.com/sec-edgar/sec-edgar)** (**Apache-2.0**, 1.426★) para la descarga en bloque.
2. **Capa MCP propia** encima — **no derives de los AGPL**, ni leas su código: el valor está en el *tooling*, no en el parser.
3. **Modelo a imitar: [`ajtgjmdjp/edinet-mcp`](https://github.com/ajtgjmdjp/edinet-mcp)** (Apache-2.0, 21★), que es la prueba de que el patrón funciona con licencia limpia.
4. **Trazabilidad como diferencial: [`MaxSchoon/ixbrl`](https://github.com/MaxSchoon/ixbrl)** (Apache-2.0) traza **cada regla al regulador que la dicta** — eso es lo que un comité de riesgos aprueba.

### Receta 140 — **APAC: recoger un relevo abandonado en vez de competir con él** *(nueva, pase 47 — APAC)*

**El techo de APAC, [`BuffettCode/edinet_xbrl`](https://github.com/BuffettCode/edinet_xbrl) (140★/33 forks, Apache-2.0), no se toca desde el 2020-10-30: seis años.** La pieza viva es [`matthelmer/edinet-tools`](https://github.com/matthelmer/edinet-tools) (**61★, MIT, 2026-10-13**).
1. **Construye sobre `edinet-tools` (MIT)**, no sobre el repo muerto — **pero cita el muerto en la propuesta como evidencia de demanda histórica**, no como dependencia.
2. **Diferénciate con evaluación**: [`SakanaAI/EDINET-Bench`](https://github.com/SakanaAI/EDINET-Bench) (Apache-2.0, **ICLR 2026**) te da un **banco de pruebas publicado** contra el que demostrar calidad. **Ninguna otra región del plano ofrece este argumento.**
3. **Corpus para entrenamiento/evaluación:** [`SakanaAI/edinet2dataset`](https://github.com/SakanaAI/edinet2dataset) (Apache-2.0).
4. ⚠️ **Antes de proponer: 140★ abandonados son una advertencia, no un hueco libre.** Comprueba por qué se paró (ruptura de API de EDINET es la hipótesis obvia, **y NO la verifiqué**).

### Receta 141 — **LATAM: el normalizador CVM→XBRL, donde el cliente y el sustrato ya existen los dos** *(nueva, pase 47 — LATAM)*

**El diagnóstico, medido:** `CVM dados abertos` → **38 repos** y techo **14★** (por delante de ESEF); `CVM XBRL Brasil` → **0**. ⇒ ***Brasil regala el dato y NO lo da en XBRL; el mundo tiene herramientas XBRL permisivas y maduras. El puente es el producto.***
1. **Parte de [`robertoecf/OpenFinData`](https://github.com/robertoecf/OpenFinData)** (**MIT**, 14★, empuje 2026-12-07) como capa de acceso, y de la cola larga ya existente — [`GustavoRosso/DadosAbertosCVM-Fundos`](https://github.com/GustavoRosso/DadosAbertosCVM-Fundos) y [`luquinhss/cvm-fundos-downloader-py`](https://github.com/luquinhss/cvm-fundos-downloader-py), **las dos MIT**.
2. **Normaliza a XBRL con [`dgm9704/Xoxo`](https://github.com/dgm9704/Xoxo)** (LGPL-3.0, como servicio externo) y **valida con Arelle**.
3. **Resultado:** un corpus nacional que **las herramientas globales ya saben leer** — y por tanto comparable con EDGAR y ESEF.
4. 🟢 **Por qué esta receta es la más limpia del pase: la comunidad existe, está activa y escribe en portugués; el sustrato es MIT; y el regulador ya hizo la parte cara (publicar en bloque).** 📌 **Véndela en portugués y con los repos de la región citados por nombre.**

### Receta 142 — **El inventario de licencias que el cliente cree que tiene**: auditar por árbol, no por insignia *(nueva, pase 47 — Global)*

**Es la receta que este pase puede vender a cualquier cliente de las doce industrias, y sale de `2047-R1` a `2047-R6`.** Un inventario de licencias basado en la API de GitHub o en el `LICENSE` **falla en los tres modos medidos hoy**:

| Modo | Caso medido | Qué ve un inventario por insignia | Qué es en realidad |
|---|---|---|---|
| **Por referencia** | `caprover` 15.214★, `Arelle` | `NOASSERTION` ⇒ «sin licencia» | **Apache-2.0 válido** (565 B / 3.990 B) |
| **Diferida al árbol** | `OpenCTI` 10.537★ | `NOASSERTION` ⇒ «sin licencia» | **Apache-2.0 + EE PROPIETARIA**, elegida por cabecera por fichero |
| **Elidida** | `ToolOracle` ×2 | «MIT» | **214 B sin derecho a modificar ni redistribuir** |

**El procedimiento, y es mecánico:**
1. **Sonda de rutas CON VARIANTES DE CAJA** (`LICENSE`, `license.txt`, `LICENSE.md`, `COPYING`, `LICENCE`…) **y GUARD DEL CÓDIGO HTTP.** 📌 **Centinela: si una medición da `raw=14` / `d5558cd419c8`, el fichero NO EXISTE** — es el cuerpo del 404 de `raw.githubusercontent.com`, y **cazó dos errores en este mismo pase.**
2. **Sigue `COPYRIGHT` / `COPYRIGHT.md`** — lo usan **Arelle y Odoo**, y **no aparece en ninguna lista de hermanos `LICENSE-*`.**
3. **Busca cabeceras por fichero** (`Enterprise Edition`, `SPDX-License-Identifier:`) y **campos de licencia en código** (`__pluginInfo__`).
4. **Mide bytes y ancla en la cláusula de CONDICIONES**, no en la de concesión: es lo que delata la elidida.
5. 🔴 **NO sondees ficheros hermanos `LICENSE-*`/`COMMERCIAL*` como mecanismo principal: 1 acierto en 12 repos, y el acierto era un `NOTICE` inocuo** (`2047-R4`).

**Qué se vende:** un **inventario de licencias que resiste una auditoría**, en un momento en que el cliente cree que la insignia de GitHub es la respuesta. **Entregable corto, medible y repetible en cualquier industria.**

## Puerta 22 — recetas del DEBER DE TENER LICENCIA POR CADA ASIENTO (pase 48, 2026-12-10)

> **La regla de este plano:** el inventario es gratis y está resuelto; el **derecho a usar** no está en ningún repositorio. Todo lo que sigue nombra repos verificados hoy por bytes, y **ninguna receta propone construir un ERP**.

### Receta 143 — **El contador de consumo agéntico que no existe en 812 repositorios**: medir lo que tu propia capa de IA le cuesta al cliente en licencias de otro *(nueva, pase 48 — Global)*

**El hueco, medido:** `mcp sap in:name,description` = **812**, `mcp odoo` = **587**, `"mcp server" erp` = **280**; `"indirect access" SAP` = **0** y `"digital access" SAP license` = **0**.

**Cómo se monta:**
1. **Punto de observación**, no de adivinación: instrumenta el propio servidor MCP. Partir de [`marianfoo/sap-ai-mcp-servers`](https://github.com/marianfoo/sap-ai-mcp-servers) (**MIT**) para el catálogo y de [`w1ccc/sap-data-mcp`](https://github.com/w1ccc/sap-data-mcp) (**MIT**, 206★) como referencia de lectura a S/4HANA.
2. **Clasificador de evento → unidad facturable:** cada llamada del agente se etiqueta como lectura, o como creación de uno de los tipos de documento que el modelo *Digital Access* cuenta (pedido, factura, orden de compra, asiento, documento de material).
3. **Reconciliación** contra el inventario: [`allegro/ralph`](https://github.com/allegro/ralph) (**Apache-2.0**) o [`netbox-community/netbox`](https://github.com/netbox-community/netbox) (**Apache-2.0**) — **las dos únicas bases permisivas de la capa A**, lo que importa porque este entregable se revende.
4. **Salida tipada y auditable** con [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) (**MIT**): el resultado es una cifra que se discute con un auditor, así que el esquema no es opcional.
5. **Orquestación** con [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) (**MIT**): grafo con estado, porque un ciclo de auditoría dura semanas y hay que reanudarlo.

🔴 **NO uses [`HelpCode-ai/anythingmcp`](https://github.com/HelpCode-ai/anythingmcp) como pasarela (861★): es AGPL-3.0 y la despliegas como servicio.** 🔴 **NO partas de [`Jignesh749/software-license-position`](https://github.com/Jignesh749/software-license-position) creyendo que es un motor: es MIT y está vivo, pero su README declara todos sus datos sintéticos.**

**Qué se vende:** *«antes de encender el agente, te digo cuánto va a consumir; después, te lo demuestro llamada a llamada.»* 📌 **Es el único entregable del plano que Globant está en posición privilegiada de vender, porque el que construye la capa agéntica es el único que puede instrumentarla desde dentro.**

### Receta 144 — **La posición efectiva de licencia como producto, partiendo de los 102 KB que ya existen** *(nueva, pase 48 — Global)*

[`PaulSemaan007/OpenSAM`](https://github.com/PaulSemaan007/OpenSAM) es **MIT** (1.070 B `5ccd873119f3`), 102 KB sobre Streamlit, y hace ELP, alertas de renovación y coste. **Está quieto desde 2025-11-12 y tiene 0★ — eso es una oportunidad de adopción, no un defecto**, porque la licencia permite tomarlo y la ausencia de comunidad significa que no compites con nadie.

1. **Toma `OpenSAM` como esqueleto de ELP** (MIT, empotrable y revendible).
2. **Alimenta el descubrimiento** desde [`grokability/snipe-it`](https://github.com/grokability/snipe-it) o [`glpi-project/glpi`](https://github.com/glpi-project/glpi) si el cliente ya los tiene — **⚠️ AGPL-3.0 y GPL-3.0 respectivamente: consúmelos por API, no los empotres.**
3. **El lado del contrato es trabajo de extracción documental**, no de inventario: *order forms* y PDF de contrato. Aquí sí hay encaje de LLM con [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) para salida tipada.
4. **No reinventes el puente a GLPI sin mirar** [`Rarioty/glpi-plugin-sam`](https://github.com/Rarioty/glpi-plugin-sam) (GPL-3.0, 2★, **muerto desde 2018-08-21**): es un mapa de lo ya intentado.

### Receta 145 — **EMEA: recolocar licencias infrautilizadas, que es una palanca que SOLO existe en esta región** *(nueva, pase 48 — EMEA)*

Por agotamiento del derecho de distribución (*UsedSoft*, C-128/11, 2012) la reventa de licencias perpétuas es legal en la UE, y **[2026] EWCA Civ 872** (2026-07-07) confirmó en el Reino Unido que **una licencia por volumen se puede subdividir** y que el agotamiento **no se anula redactando el contrato**.

**El entregable:** un informe de *re-harvesting* — asientos pagados y no usados— **con la vía de salida puesta**: reasignación interna, y donde el contrato lo permita, reventa. **Partir de `OpenSAM` (MIT) + inventario vía GLPI, que es lo que el cliente europeo ya tiene instalado.**
⚠️ **Dos límites que van EN la propuesta, no en la letra pequeña:** la reventa exige que el primer adquirente **inutilice su copia**, y en Alemania la práctica documental añade **certificados de destrucción del anterior propietario**. **Y esto es consultoría jurídica: no lo vendas sin abogado local.** 🔴 **`Gebrauchtsoftware` y `Lizenzbilanz` dan 0 repositorios: aquí no hay software que adoptar, hay método y expediente.**

### Receta 146 — **North America: vender el ANÁLISIS, porque la palanca de reventa no existe** *(nueva, pase 48 — North America)*

*Vernor v. Autodesk* (621 F.3d 1102, 9.º Cir., 2010): el que recibe una licencia **no es dueño de la copia** y no puede invocar la primera venta. **La consecuencia operativa es que la Receta 145 NO se puede ofrecer en Estados Unidos.** Lo que sí: **optimización por derecho de auditoría y por métrica de contrato** — reducir la exposición antes de que llegue la auditoría, con el contador de la Receta 143 como prueba técnica. 📌 **El mismo deber, el mismo proveedor, y la mitad del catálogo de servicios desaparece al cruzar el Atlántico. Esto va en la propuesta regional, no en una nota.**

### Receta 147 — **El inventario de licencias que resiste una auditoría: el arreglo de huella Apache-2.0 que mide el CUERPO y no el formulario** *(nueva, pase 48 — Global)*

Esta KB arrastraba un «invariante» de 10.223 B para Apache-2.0 que **se rompe en 3 de 6 ficheros** (`2048-R4`). **El arreglo, verificado 6/6:**

```bash
# Huella de licencia robusta: normaliza SOLO el cuerpo normativo
sed '/APPENDIX: How to apply/,$d' LICENSE | tr -s ' \n\t' ' ' | sha256sum
# Apache-2.0 -> 9131 B / d97fc22f2be3  (6 de 6 dueños independientes)
```

**Y las tres guardas que lo hacen honesto:**
1. **Token de contenido positivo ANTES de comparar** (`grep -cowiE 'apache license|mit license|gnu ...'`): un 404 son **14 B** (`d5558cd419c8`) que *diffean* limpiamente contra cualquier cosa — **y el 404 es dependiente de la RAMA, así que le pasa a repos reales y vivos** (`2048-R5`).
2. **La lista de tokens tiene que ser MULTILINGÜE:** una guarda solo en inglés no distingue «no es una licencia» de «es una licencia en chino» — que es exactamente la trampa de `zhihua-tech/zhuatech-sam`.
3. **El nombre canónico solo de una búsqueda POR NOMBRE** (`2048-R6`): 3 de 25 handles estaban muertos, uno con 95.282★.

**Qué se vende:** un inventario de licencias que **resiste una auditoría** en un momento en que el cliente cree que la insignia de GitHub es la respuesta. **Corto, medible y repetible en cualquier industria** — y ahora con la huella arreglada.

### Receta 148 — **La cláusula del agente: el entregable de 20 páginas que se escribe ANTES de la arquitectura** *(nueva, pase 48 — Global)*

Las fuentes de asesoría coinciden en que, cuando el contrato **no nombra** a los agentes de IA, ese silencio es *«un argumento a tu favor a corto plazo y un riesgo abierto»*. **El entregable no es software:** es el inventario de integraciones y de flujos que crean documentos, hecho **antes** de que el agente entre en producción, más la redacción que se le pide al proveedor (derechos de acceso indirecto incluidos en la licencia de las funciones de IA que ese mismo proveedor vende).

📌 **Por qué esta receta es de Globant y no de una consultora jurídica:** el inventario de flujos **solo lo puede hacer quien está construyendo la integración**. El abogado redacta; el que sabe cuántos documentos va a tocar el agente es el que lo está programando. ⚠️ **Y por eso mismo va con firma legal del cliente al lado: aquí no se opina de derecho.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 48)

1. 🔴 **No propongas un SBOM cuando te piden auditoría de licencias.** Son capas distintas: la de OSS tiene **14.972★** de herramienta abierta y la comercial **0★**. Entregar la barata es el error más común del plano (`Tendencia 127`).
2. 🔴 **No partas de `zhihua-tech/zhuatech-sam`** aunque sea el encaje temático perfecto: su licencia propietaria **prohíbe por su nombre** consultoría, formación, entrega subcontratada y licitación.
3. 🔴 **No tomes `Jignesh749/software-license-position` por un motor**: MIT, vivo, y **datos sintéticos por declaración propia**.
4. 🔴 **No ofrezcas la Receta 145 (reventa/recolocación) en Estados Unidos**: *Vernor* lo cierra. Es la única receta de esta KB con una región **vetada** explícitamente.
5. 🔴 **No construyas un ERP.** Las siete verticales del plano suman 166.937★ y el cliente ya tiene una instalada; lo que falta va **encima**.
6. ⚠️ **No cites `"true-up"` (75 repos) como tamaño de nada**: es `Serie de ruido #58`, sin curar.

## Puerta 23 — recetas del DEBER DE PACTAR CON UN TERCERO QUE NO ES EL CLIENTE (pase 49, 2026-12-11)

> **La regla de este plano, y es distinta de todas las anteriores:** aquí **no se puede partir de la capa abierta**, porque la capa abierta es la del *counterparty* (11 repos del comité, 3 del empleado, 2 neutrales, **0 del empleador o del integrador**). El sustrato del **expediente** sí está completo y es permisivo. **Lo que se vende es el expediente negociado, no software.** Todo repo nombrado abajo se verificó hoy por `ls-remote` y su licencia se leyó **por bytes**.

### Receta 149 — **El expediente de codecisión en fase de PLANIFICACIÓN**: el entregable que desbloquea el *go-live* alemán, y que no existe en ningún repositorio *(nueva, pase 49 — EMEA)*

**El hueco, medido:** `Betriebsvereinbarung` **0** · `Musterbetriebsvereinbarung` **0** · `Mitbestimmungsrecht` **0** · `Einigungsstelle` **0**, con seis controles inventados a 0.

**Por qué hay que hacerlo ANTES y no después:** el **§ 90(1) n.º 3** obliga a informar sobre la **planificación** de flujos de trabajo **«incluido el empleo de Inteligencia Artificial»**, y el **§ 90(2)** exige que la consulta sea **tan temprana que las objeciones puedan influir en la planificación**. **Un expediente redactado cuando el piloto ya corre llega tarde por definición legal.**

**Cómo se monta:**
1. **Modela el acuerdo como objeto, no como `.docx`.** Tipos con [`accordproject/concerto`](https://github.com/accordproject/concerto) (**Apache-2.0**, cuerpo 9.131 B, 229★): *medida técnica*, *finalidad permitida*, *dato tratado*, *plazo de retención*, *evaluación excluida*, *órgano competente*.
2. **Plantilla versionada y parametrizable** con [`accordproject/template-archive`](https://github.com/accordproject/template-archive) (**Apache-2.0**, 383★): el acuerdo deja de ser prosa suelta y pasa a tener *diff*, versión y parámetros por centro de trabajo.
3. **Genera el borrador por entrevista guiada** con [`jhpyle/docassemble`](https://github.com/jhpyle/docassemble) (**MIT**, 1.081 B / `ca75fc0aa7c9`, 1.025★). ⚠️ **El handle NO es `docassemble/docassemble`, que no existe** (`2049-R3`).
4. **Ancla el texto a la norma** con el corpus de [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) (**Apache-2.0**), que trae los 148 parágrafos extraídos de la **XML oficial con SHA-256 por fichero**. **Cada cláusula del acuerdo cita su parágrafo y el parágrafo es verificable por bytes.**
5. **Convierte lo pactado en reglas que el agente consulta** con [`open-policy-agent/opa`](https://github.com/open-policy-agent/opa) (**Apache-2.0**, 12.577★): finalidades permitidas, retención, qué no se evalúa. **Lo que no está en la política, el agente no lo hace.**

🟢 **Lo que esto vende de verdad:** no es un documento, es **la condición de arranque**. Y se cotiza contra el coste de parar un despliegue en la *Einigungsstelle*, cuyo **laudo sustituye al acuerdo** (§ 87(2) y § 95(1)).

### Receta 150 — **El peritaje del § 80(3)**: el único mandato de este plano que la LEY declara necesario y paga el empleador *(nueva, pase 49 — EMEA)*

**La frase operativa, del texto primario verificado:** *«Muss der Betriebsrat zur Durchführung seiner Aufgaben die Einführung oder Anwendung von Künstlicher Intelligenz beurteilen, **gilt insoweit die Hinzuziehung eines Sachverständigen als erforderlich**.»*

📌 **Por qué es extraordinario comercialmente, y es el hallazgo más accionable del pase:** en el § 80(3) la pelea normal es si el peritaje era **«necesario»**, porque de eso depende que lo pague el empleador. **Para la IA, la ley ya ha decidido que sí.** ⇒ **Existe un mandato de asesoría técnica, recurrente, no discrecional y financiado por mandato legal, sentado AL OTRO LADO de la mesa del cliente que contrata al integrador.**

**Cómo se monta, y la advertencia que va primero:**
1. ⚠️ **Decide de qué lado estás y escríbelo.** Asesorar al comité y al empleador en el mismo grupo empresarial es un **conflicto de interés**, no una sinergia. Esta receta es un **servicio separado**, con equipo separado, o no se ofrece.
2. **El entregable es una evaluación legible por no técnicos:** qué datos toca el sistema, qué puede inferir sobre conducta o rendimiento, qué queda registrado y cuánto tiempo.
3. **Instrumenta con lo neutral:** [`vxrz/zaehlwerk`](https://github.com/vxrz/zaehlwerk) (**Apache-2.0**, cuerpo 9.131 B) para demostrar qué se mide y dónde se queda.
4. **Deja constancia de lo entregado** con la Receta 152.

### Receta 151 — **La arquitectura que evita el supuesto del § 87(1) n.º 6**: la condición legal se cumple con TOPOLOGÍA, no con una cláusula *(nueva, pase 49 — Global)*

**El supuesto, literal del texto oficial:** *«Einführung und Anwendung von technischen Einrichtungen, die **dazu bestimmt sind**, das Verhalten oder die Leistung der Arbeitnehmer zu überwachen.»* El disparador es que el medio esté **destinado** a vigilar conducta o rendimiento.

**Cómo se monta:**
1. **Que la telemetría no salga de la base de datos de la aplicación.** [`vxrz/zaehlwerk`](https://github.com/vxrz/zaehlwerk) (**Apache-2.0**, 9.131 B / `d97fc22f2be3`) hace exactamente eso: los eventos se quedan en el SQLite o PostgreSQL propio.
2. **Agrega antes de persistir y no guardes identificador de persona** donde la pregunta de negocio sea de proceso. Si la métrica es «cuánto tarda el flujo», no necesita saber **quién**.
3. **Si hace falta autoalojar analítica completa**, [`matomo-org/matomo`](https://github.com/matomo-org/matomo) (**GPL-3.0**, 22.097★) o [`plausible/analytics`](https://github.com/plausible/analytics) (**AGPL-3.0**, 30.068★). ⚠️ **Copyleft fuerte: componente operado, NO empotrado en producto cerrado.**
4. **Escribe la finalidad en la política** (`opa`) y **no sólo en el contrato**.

⚠️ **El límite, dicho sin adornos:** esto **reduce** el riesgo de caer en el supuesto; **no lo elimina y no es un dictamen.** La jurisprudencia alemana que mis fuentes secundarias describen atiende a la **aptitud objetiva** del medio para vigilar, con la intención del empleador como irrelevante. 🔵 **Es el mismo patrón que esta KB ya usó en el plano del sesgo —«la condición legal se cumple con topología, no con una cláusula»— y ésta es su segunda aplicación independiente.**

### Receta 152 — **El sello de información fechado del art. 26(7)**: convertir «ya os informamos» en una prueba que el empleador no puede rehacer *(nueva, pase 49 — EMEA/Global)*

**El deber:** el art. 26(7) del AI Act obliga al **desplegador que es empleador** a informar a **los representantes de los trabajadores y a los trabajadores afectados** de que van a estar sujetos al sistema de alto riesgo, **antes** de ponerlo en servicio; las obligaciones de desplegador de alto riesgo se aplican **desde el 2 de agosto de 2026** *(fecha de fuente secundaria; `eur-lex` inalcanzable, `2049-G1`)*. Y es **«sin perjuicio»** de los deberes nacionales, que en Alemania son los de la Tendencia 132.

**Cómo se monta:**
1. **Un registro de transparencia**, no una fila en una tabla: [`sigstore/rekor`](https://github.com/sigstore/rekor) (**Apache-2.0**, 9.131 B, 1.243★) o, si el cliente quiere log propio, [`google/trillian`](https://github.com/google/trillian) (**Apache-2.0**, 3.769★).
2. **Qué se sella:** el *hash* del documento entregado, la lista de destinatarios por rol —no por nombre—, la fecha y la versión del sistema desplegado.
3. **La propiedad que compras:** inclusión demostrable y **ausencia de reescritura**. En una discrepancia sobre **cuándo** se informó, el empleador que sólo tiene un correo está en la misma posición que quien no tiene nada.
4. **Enlaza el sello al acuerdo** de la Receta 149 por su *hash*: el expediente queda encadenado.

🔵 **Por qué encaja con lo que esta KB ya sabe:** el pase 45 concluyó que *«el dato del que depende toda la responsabilidad es el único que nadie estandariza y que el propio obligado declara sin contradictorio»* y propuso un **sello de consciencia**. **Ésta es la misma pieza, en un plano donde hay un contradictorio real sentado enfrente.**

### Receta 153 — **La cláusula en la convención colectiva**: el camino LATAM, y en banca brasileña ya está recorrido *(nueva, pase 49 — LATAM)*

**El mecanismo regional, medido:** en Brasil **no encontré deber legal general** de negociar el despliegue de IA. El derecho **se conquista en la mesa** — y en banca se conquistó: la **Fenaban** aceptó abrir negociación sobre reglas de uso de IA y de monitorización digital tras presión sindical; una cláusula de monitorización digital de un **ACT** de banco **se incorporó a la Convención Coletiva del sector en 2026**; y la convención bancaria **2024-2026** ya contiene cláusulas de IA y recualificación más una **«Negociação Nacional sobre Novas Tecnologias»**. ⚠️ **Fuentes sindicales y patronales de sector, es decir PARTES INTERESADAS, y así etiquetadas.**

**Cómo se monta:**
1. **El entregable es el expediente PARA LA MESA**, no un sistema: qué hace el agente, qué datos toca, qué decide y qué no decide.
2. **Parte de la vertical que el cliente ya tiene:** [`odoo/odoo`](https://github.com/odoo/odoo) (**LGPL-3.0** confirmada por bytes —`LESSER` ×2, 42.322 B—, 56.434★), la más instalada de la región, **y la LGPL permite módulos propios sin contaminar**.
3. **Usa el precedente como plantilla, no como derecho:** la cláusula bancaria existe y es pública; **replicarla en otro sector es negociación, no cumplimiento.**
4. **Prohibición concreta que ya está en convenio y conviene conocer:** la convención bancaria prohíbe divulgar públicamente el **ranking individual** de empleados. **Un *leaderboard* de productividad agéntica choca de frente con una cláusula ya firmada.**

### Receta 154 — **El corpus normativo verificable por checksum**: cómo citar derecho primario cuando el host oficial está cerrado *(nueva, pase 49 — Global, portable a toda la flota)*

**El problema, medido en este pase:** **13 de 13** hosts legales oficiales rechazados en `curl` **y** en `WebFetch`, con control positivo de `raw.githubusercontent.com` a 200.

**Cómo se monta, y es la receta más portable del pase:**
1. **Busca un espejo en GitHub que archive el fichero oficial**, no que lo parafrasee. Señal de calidad: un `verification.json` con **URL, fecha, HTTP y SHA-256 por fichero**.
2. **Baja el archivo por `raw.githubusercontent.com` y verifica el sha256 contra el declarado.** Aquí: `betrvg-official.zip`, 48.627 B, `9e8f265657bb…` **COINCIDIÓ**.
3. **Extrae el texto del XML oficial, no del comentario.** Los §§ 80(3), 87(1) n.º 6, 90(1) n.º 3 y 95(2a) de la Tendencia 132 salen de `BJNR000130972.xml`, 248.784 B.
4. **Fija el snapshot y hazlo re-ejecutable:** `compose/code/p49-ley-nombra-ia/` (sólo biblioteca estándar, TSV resueltos contra `__file__`, **re-ejecutado desde `/`**).
5. **Etiqueta el límite en el entregable:** el checksum prueba integridad **desde la descarga de ese tercero**, no que el tercero bajara lo que dice.

⚠️ **Qué NO hace esta receta:** no convierte el espejo en fuente autorizada y **no sirve para asesorar**. Sirve para que una KB **cite texto primario verificable** en vez de prensa, que es la diferencia entre `2049-G1` como hueco total y como hueco parcial.

## 🧭 Qué **no** proponer en este plano (medido en el pase 49)

1. 🔴 **No propongas partir de la capa abierta de este plano.** Es la del *counterparty*: **11 repos del comité, 3 del empleado, 2 neutrales, CERO del empleador o del integrador**, y el plano entero suma **6 ★**. Aquí se construye.
2. 🔴 **No partas de [`mariokobolla/BR-OrgAnalyzer`](https://github.com/mariokobolla/BR-OrgAnalyzer)** aunque sea el encaje perfecto —es el **único** que detecta los cambios sujetos a codecisión y **genera la propuesta de acuerdo**, y se empujó el 2026-12-09—: **no tiene fichero de licencia en ninguna de las cinco rutas canónicas.** La pieza más cercana al deber es la que no se puede incorporar.
3. 🔴 **No tomes [`googlarz/betriebsrat`](https://github.com/googlarz/betriebsrat) por Apache-2.0 porque lo diga la API.** Su cuerpo mide **9.687 B** contra los 9.131 B canónicos y el `diff` muestra **tres ediciones en el texto OPERATIVO** de la licencia. En revisión legal es **licencia a medida**, no Apache-2.0 (`2049-R2`).
4. 🔴 **No ofrezcas la Receta 149 ni la 150 en Estados Unidos** para un empleador no sindicado: **no hay contraparte y no hay deber**, y el **GC 25-05 rescindió el GC 23-02**. Es la **segunda** receta de esta KB con una región vetada explícitamente, tras la 145.
5. 🔴 **No propongas [`decidim/decidim`](https://github.com/decidim/decidim) ni [`loomio/loomio`](https://github.com/loomio/loomio) para «digitalizar el comité».** Son deliberación; el BetrVG exige **procedimiento**: acuerdo escrito, lista de asistencia, acta con forma legal y un desbloqueo por *Einigungsstelle*. `br-sitzungsmanager` lo entiende y las dos AGPL no.
6. 🔴 **No asesores al comité y al empleador en el mismo cliente.** Es conflicto de interés, no sinergia (Receta 150, paso 1).
7. ⚠️ **No cites `co-determination` (51), `Personalrat` (11), `Leistungskontrolle` (4) ni `労使協定` (1) como tamaño de nada**: son las `Series de ruido #59`, `#60`, `#61` y `#62`, con **cuatro mecanismos distintos** (guion, prefijo, polisemia, mención incidental).
8. ⚠️ **No cites la «BAG-Verschärfung 2026».** Media docena de blogs la afirman, **ninguno da número de resolución** y varios dominios parecen granjas de contenido generado (`2049-G3`).
9. ⚠️ **No prometas que [`Cloud500/br_manager`](https://github.com/Cloud500/br_manager) cumple el BetrVG:** su propia insignia dice **`BetrVG: pending`** y su estado **`Work in Progress`**.

## Receta 155 — Cláusula de control de cambios con anexo versionado (la que cierra la Puerta 24)

**El problema.** El acuerdo de codecisión se firmó sobre GPT-X con un *prompt* y tres herramientas. Seis semanas después el proveedor cambia el modelo por defecto. **El sistema ya no es el que se pactó y nadie tiene el deber legal de decirlo** (`2050-R1`: la ley alemana no contiene la palabra `Software`; `2050-R2`: el art. 26(7) del AI Act se agota al encender).

**El cableado, y es documental antes que técnico.**

1. **Saca la lista de sistemas del cuerpo del acuerdo y métela en un anexo** (`Tool-Anlage`). Si está en el cuerpo, cada modelo nuevo es una modificación del acuerdo y hay que renegociarlo entero (T124).
2. **El anexo es un fichero versionado en git**, una fila por sistema: `sistema`, `proveedor`, `modelo`, `version`, `finalidad`, `categorias_de_datos`, `alojamiento`, `fecha_de_pacto`.
3. **Clasifica los cambios en tres niveles en el propio acuerdo**: (a) **menor** —corrección de error— sin trámite; (b) **cambio de modelo dentro de la arquitectura descrita** → **notificación** y actualización del anexo; (c) **cambio de categoría de datos, de finalidad o de alojamiento** → **procedimiento completo de codecisión**. La guía de Bitkom de febrero de 2026 prevé expresamente las excepciones del nivel (a).
4. **Pacta expresamente plazo de denuncia y *Nachwirkung***, porque el § 77(5)/(6) sólo da el **supletorio** de tres meses y las fuentes de práctica **se contradicen** sobre si conviene excluirla (T125).

**Licencia:** no hay repo que licenciar; el entregable es el documento y el esquema. **Sustrato normativo citable:** [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) (Apache-2.0, instrumentado).

⚠️ **Límite que se dice al cliente:** la arquitectura de arriba viene de **literatura de práctica**, no de un acuerdo real leído (`2050-G1`). Es un diseño defendible, **no un modelo calcado de un documento en vigor.**

## Receta 156 — Detector de salida de perímetro: unir el `model registry` con el anexo pactado

**El hallazgo que la hace posible.** La capa de deriva existe **cinco mil veces** (`model drift` 5.217 repos, `change control` 9.459, `ai policy versioning` 215) y el objeto contra el que comparar **no existe ni una vez** (`Betriebsvereinbarung` 0). **No hay que construir el detector: hay que construir el perímetro y enchufárselo.**

**El cableado.**

1. **Perímetro**: el anexo de la Receta 155 como YAML/TSV en el repo, firmado y fechado.
2. **Estado real**: lo que el `model registry` o el *gateway* ya reportan — modelo servido, versión, herramientas habilitadas, destino de datos.
3. **Comparador**: trabajo programado que diferencia (2) contra (1) y emite **tres salidas, no una**: `dentro-del-perímetro`, `cambio-notificable` (nivel b), `requiere-codecisión` (nivel c).
4. **Salida**: no una alerta a ingeniería, sino **el borrador del anexo nuevo** más el acta de notificación, porque el destinatario del artefacto es el comité, no el SRE.

**Repos sobre los que montarlo**, todos permisivos y verificados este pase: el *gateway* o registro que el cliente ya tenga del lado técnico; [`googlarz/betriebsrat`](https://github.com/googlarz/betriebsrat) (Apache-2.0, ★2, `mcp`+`cli`) para resolver qué parágrafo aplica; y el corpus del BetrVG para citar la norma.

📌 **La frase que lo vende: «el detector de deriva que ya tienes mide contra la última versión; esto mide contra la versión PACTADA, que es la única que importa si hay comité».**

## Receta 157 — El corpus normativo como RAG, con su propio `REVIEW.md` como límite declarado

**Por qué aquí y no antes.** Hasta este pase la KB citaba el comentario al BetrVG por su `README`. Abierto por dentro (`2050-R3`), resulta estar **instrumentado como un libro**: `validation.json` con `verbatim_ratio=1.0` y `ok=true`, **148/148** unidades, 182.493 caracteres de comentario, `units.jsonl` de 213 KB, `source-manifest.json` con hashes, y un `REVIEW.md` de **segunda pasada independiente** que releyó las 148 unidades contra el texto oficial y **corrigió 18 pasajes en 15 parágrafos** con pares antes/después.

**El cableado.** Indexa `units.jsonl` (una unidad por parágrafo) y sirve **el `Wortlaut` y el comentario por separado**: el primero es texto oficial con hash, el segundo es borrador comentado. **Nunca los fusiones en el mismo campo.**

⚠️ **Los límites, que el propio artefacto declara y hay que repetir al cliente:** es un **borrador comentado**, **no una revisión de abogado externo**; las fichas de sentencias son **cuatro, una selección deliberada**, sin análisis exhaustivo de jurisprudencia posterior; y reglamentos electorales, convenios y otras leyes **no están comentados**. 🔵 **Un artefacto que publica sus límites en un fichero legible es más citable que uno que no los tiene, aunque diga cosas peores de sí mismo.**

## Receta 158 — Vigilancia del instante de puesta en servicio (art. 26(7) AI Act)

**El deber es de ENCENDIDO.** El art. 26(7), leído verbatim (`2050-R2`), obliga al empleador a informar a los representantes y a los trabajadores afectados **antes de poner en servicio o usar** un sistema de alto riesgo en el lugar de trabajo — y **no vuelve a dispararse** cuando el sistema cambia. El comentario afina el instante por el lado estricto: **incluso un piloto sobre empleados reales es uso.**

**El cableado.** Un control en el *pipeline* de despliegue que, para cualquier sistema clasificado de alto riesgo por el anexo III —**empleo y gestión de trabajadores es el punto 4**—, exige como artefacto previo al primer tráfico de producción: **constancia de información a los representantes, con fecha anterior**. Es un `gate` de despliegue, barato, y su salida es un documento, no un *log*.

⚠️ **No prometas que esto cubre el mantenimiento: no lo cubre, porque el deber no existe ahí.** Lo que cubre el mantenimiento es la Receta 155.

## Receta 159 — Censar el único registro público del plano: el `Mediador` brasileño

**Por qué Brasil y no Alemania.** Alemania tiene la mejor **regla** y **ningún registro**; Corea tiene el mejor **acuerdo** y su ministerio **declara no guardar registro** de seguimiento; EEUU no tiene registro. **Brasil deposita sus convenios colectivos en el `Mediador` del Ministerio de Trabajo, que es público** (T129).

**El cableado.** Censar las CCT depositadas por cláusula de IA: preaviso, evaluación de impacto, requalificación, auditoría técnica, transparencia de métricas. Salida: **un mapa de qué cláusula está realmente pactada por sector**, que es exactamente lo que no existe en ninguna otra región.

🔴 **Estado real: NO EJECUTADA.** El host está rechazado por la política de egreso de esta sesión (`2050-G2`), así que **no sé si el `Mediador` es consultable por máquina.** La receta queda escrita con su bloqueo declarado: **decide entre un *scraper* y una negociación de acceso, y hasta medirlo no se puede prometer ninguno de los dos.**

## Receta 160 — Verificador de instrumentación: no cites la fábrica en bloque

**El riesgo que crea el propio hallazgo de este pase.** Es tentador escribir «hay 1.404 comentarios legales Apache-2.0 disponibles». **Sería el peor error posible con este hallazgo**, porque la instrumentación no es uniforme (`2050-R3b`) y el tamaño va **al revés** que la verificabilidad.

**El cableado, y cuesta minutos por repo.** Para cada repo de la fábrica, comprobar la presencia de los siete: `validation.json`, `status.json`, `REVIEW.md`, `completeness-report.json`, `source-manifest.json`, `units.jsonl`, `AUTHOR-CHECKS.md`. **Clasificación en tres clases:** `instrumentado` (trae `validation.json` **y** `REVIEW.md`), `parcial`, `sin instrumentar`. Luego leer `validation.json` y exigir `ok=true` y `verbatim_ratio=1.0`.

**Medido hoy: 2 de 1.455.** Uno instrumentado (BetrVG, los siete), uno sin instrumentar (AI Act, cero de siete). **Los otros 1.453 están sin clasificar y no son citables hasta que lo estén** (`2050-G7`).

## 🧭 Qué **no** proponer en este plano (medido en el pase 50)

1. ⛔ **No propongas un escáner de cumplimiento de la Puerta 24.** El deber no está en la ley de ninguna de las cuatro regiones: está dentro de un contrato privado que no se publica. Un escáner necesitaría el documento, y el documento no es público en ningún sitio salvo Brasil.
2. ⛔ **No propongas construir la plataforma de gestión de acuerdos de codecisión.** `Betriebsvereinbarung` **0** repos, `Dienstvereinbarung` **0**, `Rahmenbetriebsvereinbarung` **0**: no es un hueco de mercado, es un mercado de un comprador por país que además no está obligado a tener sistema.
3. ⛔ **No cites «1.455 comentarios legales abiertos».** Cita el repo que hayas comprobado, con su clase de instrumentación al lado (`2050-R3b`, Receta 160).
4. ⛔ **No uses `size` de la API de GitHub como proxy de volumen de contenido** en esta fábrica: el repo con 4,4 veces más texto pesa **menos** (740 KB contra 961 KB).
5. ⛔ **No cites `openlex-project/openlex-demo-commentary` como base construible:** es **AGPL-3.0**.
6. ⚠️ **No prometas que el AI Act obliga a re-informar cuando cambie el modelo.** No lo hace (`2050-R2`). Prometerlo es el error más fácil de cometer en este plano y el más caro de retirar delante de un cliente.
7. ⚠️ **No cites las cláusulas coreanas ni las brasileñas como texto.** Se conocen por prensa sindical y especializada; **no he leído ninguno de los dos documentos.**
8. ⚠️ **No presentes las pautas de Sindpd-SP ni de Sinttec como vigentes:** son **propuestas de negociación** para la CCT 2026/2027.
9. ⚠️ **No presentes Japón como medido:** es un estudio de **dos** empresas (JILPT nº 299, marzo 2026), y en una de las dos no hubo consulta.
10. ⚠️ **No publiques un cero alemán medido sobre la forma de diccionario** (`2050-R4`): `technische Einrichtung` da 0 y `technischen Einrichtungen` da 1. La flexión fabrica ceros.

## Receta 161 — La matriz de tres objetos: ligar el motor a la cifra

**El problema, medido:** el sustrato de este plano suma **120.627★** de capacidad y **cero cifras legales** (`repos/foundations.md`, pase 51). Los motores saben hacer *append-only* y saben redactar; **no saben hasta cuándo ni por qué.** Y los tres suelos del mundo **gobiernan tres objetos distintos**, así que un solo número no sirve (`T141`).

**La receta, concreta:**

1. **Declara los tres objetos por separado**, en un YAML versionado en el repo del cliente:
   - `traza_ejecucion` → suelo **180 d** · base: **AI Act art. 19(1) / 26(6)** · región **EMEA**
   - `historia_cambio` → suelo **1.095 d** · base: **Colorado SB 26-189** (versión de modelo, *change log*, modificación material) · región **North America**
   - `expediente_gobernanza` → suelo **1.825 d** · base: **Corea, Decreto art. 27** (medidas del art. 34(1)) · región **APAC**
2. **Para cada objeto, nombra quién lo ESCRIBE.** Es el paso que la gente se salta: `traza_ejecucion` la escribe [`open-telemetry/opentelemetry-collector`](https://github.com/open-telemetry/opentelemetry-collector) (Apache-2.0); **`historia_cambio` y `expediente_gobernanza` NO LOS ESCRIBE NINGUNA BIBLIOTECA** — salen de tu registro de modelos y de tu gestor documental. ⚠️ **Subir `retention.minimumDays` de 180 a 1.825 NO produce los otros dos. Es el error central del plano.**
3. **Liga cifra y objeto en un solo sitio**: [`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log) (**MIT**) ya tiene el campo `retention.minimumDays` **citado a artículo** y una tabla sectorial. **Tiene campo para UNO de los tres objetos: añadir los otros dos es la aportación.**
4. **Pon el techo donde el dato nace, no donde muere:** [`data-privacy-stack/presidio`](https://github.com/data-privacy-stack/presidio) (**MIT**, 12.282★) delante del almacén, para que el objeto conservado **no contenga** PII y el suelo largo no choque con el art. 17.

⇒ **Entregable: un fichero de política de tres objetos + el *binding* al campo del repo MIT. Días, no meses.**

## Receta 162 — La ruta permisiva completa, medida, sin tocar AGPL

**El techo de licencia del plano es el repo más estrellado:** `grafana/loki` **29.644★** es **AGPL-3.0**, y si el entregable es un **servicio**, la obligación alcanza a los usuarios por red. **Ruta alternativa, con cada licencia leída o verificada:**

| Paso | Pieza | Licencia | Papel |
| --- | --- | --- | --- |
| 1 · captar | [`open-telemetry/opentelemetry-collector`](https://github.com/open-telemetry/opentelemetry-collector) | **Apache-2.0** | *processors* como punto de inserción |
| 2 · enrutar y redactar en tránsito | [`vectordotdev/vector`](https://github.com/vectordotdev/vector) | **MPL-2.0** | suelo para unos campos, techo para otros |
| 3 · detectar PII | [`data-privacy-stack/presidio`](https://github.com/data-privacy-stack/presidio) | **MIT** | el techo realizable a escala |
| 4 · suelo verificable | [`google/trillian`](https://github.com/google/trillian) o [`sigstore/rekor`](https://github.com/sigstore/rekor) | **Apache-2.0** | no sólo *append-only*: **demostrable** |
| 5 · la cifra legal | [`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log) `>=0.2.0` | **MIT** | plazo citado a artículo + detector de conflicto |
| 6 · repositorio documental | [`mayan-edms/mayan-edms`](https://github.com/mayan-edms/mayan-edms) | **Apache-2.0** (585 B, leída por bytes) | el expediente coreano y el *change log* de Colorado |

🔵 **MPL-2.0 es copyleft de FICHERO, no de obra: obliga a publicar los ficheros modificados, no el producto.** Para un estudio es aceptable, y **conviene decirlo en la propuesta en lugar de evitar la pieza por miedo.** ⚠️ **`codenotary/immudb` queda FUERA de esta ruta hasta leer su licencia por bytes: la API devuelve `NOASSERTION`.**

## Receta 163 — El detector de conflicto suelo-techo, portado a cualquier almacén

**Lo único que ningún otro repo del plano tiene** (`2051-R4`): `aiact-audit-log` comprueba con `lifecycle_policy_exists` que **ninguna regla de ciclo de vida expire los objetos ANTES de `retention.minimumDays`**. Es decir: **comprueba que el techo que tú mismo configuraste no perfore el suelo legal.**

**Portarlo es trivial y vale para cualquier nube.** El invariante es una desigualdad: `dias_expiracion_configurados >= suelo_legal_del_objeto`, evaluada **por objeto** de la Receta 161 y **por región**. Se implementa como prueba de arranque que **falla el despliegue**, no como aviso en un panel. 📌 **Un informe verde con el suelo perforado es el peor estado posible de este plano, y es el estado por omisión** — porque las reglas de ciclo de vida las pone normalmente el equipo de costes, que no conoce la cifra legal. **Esta receta es, literalmente, poner a hablar a finanzas con *legal* mediante una aserción.**

## Receta 164 — La decisión que hay que tomar ANTES de crear el *bucket*

🔴 **Es la receta más barata y la de mayor consecuencia del pase.** `S3 Object Lock` **sólo se puede habilitar al CREAR el *bucket***, nunca después; y en modo **`COMPLIANCE`** no cede **ante ningún principal, ni ante la cuenta raíz**, hasta la fecha de retención ⇒ **una supresión del art. 17 RGPD no se puede satisfacer borrando el objeto** (`2051-R2`).

**Checklist, en este orden, ANTES del `create-bucket`:**

1. ¿El objeto va a contener **dato personal**? Si sí → **hashea entrada y salida** (`pii.hashInputs`/`pii.hashOutputs`) para que el objeto bloqueado no contenga dato en claro. **Primera salida documentada.**
2. ¿Necesitas poder atender supresión sobre el objeto? Si sí → **modo `GOVERNANCE`**, donde un principal privilegiado puede borrar **y ese borrado queda auditado**. **Segunda salida documentada.**
3. ¿El cliente es **entidad financiera**? Entonces el plazo **no es** el del AI Act: lo fija el derecho financiero sectorial por el **art. 19(2)** y el **26(6)-II**. Resuélvelo **antes** de fijar `retainDays`.
4. Sólo entonces, crea el *bucket*.

📌 **La consecuencia comercial, que es la frase para el cliente: hoy esta decisión la toma un ingeniero que no sabe que está tomando una decisión jurídica, y es irreversible en los dos sentidos.** Es el mismo patrón que la `T124` del pase 50 (la lista de herramientas en el cuerpo o en el anexo) en un plano completamente distinto: **la decisión barata y temprana nunca es la técnica.** ⚠️ **`2051-G1`: esto está tomado de la documentación del repo, NO de un experimento. Montar un *bucket* en `GOVERNANCE` y comprobar que el borrado queda auditado cuesta una hora y convertiría la receta en demostración.**

## Receta 165 — Censar un plano por ARTÍCULO, nunca por concepto

**Resultado medido en este pase, con el mismo plano y el mismo día:**

| Consulta | Repos | Precisión |
| --- | --- | --- |
| `ai act article 12 logging` | 14 | **13/14 ≈ 93 %** |
| `ai act logging compliance` | 70 | con ruido |
| `retention` | **58.219** | **0/4** |
| `WORM` | 17.302 | **0/4** |
| `ADMT` | 312 | **0/5** |

⇒ **Censar por el ARTÍCULO (`article 12`) da 93 % de precisión; censar por el CONCEPTO (`retention`) da 0 %.** 📌 **Y es coherente con la regla de la flota: `education` dijo nombra el PRODUCTO, no el concepto; `automotive` añadió nunca el NÚMERO DE INSTRUMENTO; `energy` añadió tampoco la ABREVIATURA OFICIAL si es corta. Este pase añade el caso positivo: NOMBRA EL ARTÍCULO JUNTO AL INSTRUMENTO (`ai act` + `article 12`). La pareja instrumento+artículo es el mejor localizador medido en 51 pases.**

⚠️ **Y el aviso de ruido más caro de esta industria:** `ADMT`, el acrónimo con el que **Colorado** nombra a su sujeto obligado, tiene **cinco expansiones distintas** en sus cinco primeros resultados —*flasheo* de Android, depuración de contenedores, oceanografía, administración de GT.M y una multiherramienta— **y ninguna es la del regulador**. **No se puede filtrar excluyendo un término**, porque está astillado, no capturado. 📌 **En `enterprise`, el ruido viene de dentro de casa: el acrónimo del regulador colisiona con herramientas que el propio departamento de TI del cliente ya tiene instaladas.**

## Receta 166 — Resolver un `NOASSERTION` por bytes, y por qué cambia la recomendación

**Caso real de este pase, con consecuencia material** (`2051-R8`): la vertical de este plano parecía **copyleft 4 de 4**, lo que habría llevado a recomendar **no partir de ninguna**. Leído el fichero por bytes, **Mayan EDMS (853★, la más estrellada) es Apache-2.0** — **585 B**, con la concesión presente y el cuerpo referenciado por URL. **Es 3 de 4, y la cuarta es permisiva.**

**El procedimiento:**

1. **Nunca aceptes `NOASSERTION` como «sin licencia».** Esta KB tiene documentadas **siete causas** y ninguna significa eso.
2. **Sondea los 11 nombres** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `COPYING.md`, `LICENCE`, `LICENSE-MIT`, `LICENSE-APACHE`, `COPYRIGHT`, `NOTICE`, `UNLICENSE`). **`LICENSE-MIT`/`LICENSE-APACHE` son imprescindibles**: sin ellos un repo **dual** (convención Rust) devuelve «sin licencia» **en silencio**.
3. **Lee los bytes con `raw.githubusercontent.com`**, que está **vivo y es discriminante** (404 para un repo inventado) aunque `gh api repos/{owner}/{repo}` dé **403** en repo no adjunto (**21ª confirmación**).
4. **Reconoce el MODO AVISO:** un fichero de **500-700 B** que diga *«Licensed under the … you may obtain a copy at …»* **es una concesión válida con el cuerpo ausente.** Apache a 585 B (este pase) y GPL a 643 B (`energy`, pase 47) son el mismo fenómeno.
5. **Usa las bandas de tamaño para DUDAR, nunca para identificar.** El cuerpo Apache canónico ronda **11.337-11.357 B** y los cuatro medidos aquí **difieren entre sí hasta 20 B**.

🥇 **Y el cierre con el pase 48:** ese pase descubrió que el apéndice de Apache rompe el «invariante de longitud». **Aquí, el apéndice usado SOLO rompe el clasificador entero: un proyecto que sigue al pie de la letra la instrucción oficial de Apache acaba marcado por GitHub como «sin licencia determinada».**

## Avisos de este pase — lo que NO hay que prometer

1. ⚠️ **No vendas «resolver el conflicto AI Act / RGPD».** No existe en el texto: el art. 19(1) **se subordina al RGPD en la misma frase** (`2051-R1`). Prometerlo es el error más fácil de este plano y el más caro de retirar delante de un cliente que tenga abogado.
2. ⚠️ **No prometas supresión del art. 17 si el *bucket* ya existe con Object Lock `COMPLIANCE`.** No se puede, y **no se arregla después** (Receta 164).
3. ⚠️ **No prometas «cumplimiento del AI Act» a un banco** sin resolver antes el art. 19(2) / 26(6)-II: el plazo lo fija el derecho financiero sectorial, no los seis meses.
4. ⚠️ **No cites las tres filas no generales de la tabla sectorial** (MiFID II 7 años, sanidad 10, empleo 3) **como derecho**: son recomendación de un repo de ★9 (`2051-G3`).
5. ⚠️ **No cites el art. 27 coreano ni sus 5 años como texto literal**, ni des por resuelta su fecha de entrada en vigor: hay discrepancia 22-01-2026 / 21-07-2026 sin cerrar (`2051-G4`).
6. ⚠️ **No cites fechas del AI Act ni el «Digital Omnibus»**: aparece un 2 de diciembre de 2027 en fuente secundaria **sin verificar**, y `eur-lex` sigue inalcanzable (18 pases).
7. ⚠️ **No presentes Colorado como ejecutable hoy:** derogó SB 24-205 y está **suspendida desde el 27-04-2026**. El argumento de venta es **«este histórico no se puede reconstruir»**, no la multa.
8. ⚠️ **No fijes `aiact-audit-log` sin versión:** **`<0.2.0` aceptaba `objectLock` y no lo aplicaba** (`2051-R10`).
9. ⚠️ **No presentes LATAM como «sin medir» ni como «sin deber» indistintamente:** Brasil **no tiene ley vigente** (eso está medido); **México y Chile no se han mirado** (`2051-G6`).
10. ⚠️ **No cites ninguna cifra de adopción de este pase** (IDC 9 %, Gartner 22 %, Deloitte, Creatio, RSM, Veeam, Lenovo): consultora, patrocinada o encuesta de proveedor.

## Receta 167 — El reloj de siete disparadores: calculadora de plazos de notificación, auditable y con el motivo firmado

**Problema que resuelve.** Un incidente en un cliente europeo regulado arranca hasta cuatro regímenes a la vez, con **siete hechos generadores distintos** (`T147`), y el sustrato abierto medido calcula **cero** de ellos correctamente salvo una app de Jira para una sola norma (`T148`).

**Piezas, todas verificadas por bytes en el pase 52:**
- **Núcleo de cálculo:** `compose/code/p52-cinco-relojes/incident_clocks.py` de esta KB (sin dependencias, 85 aserciones verdes). Aporta `Deadline` de cinco campos, `comparable()`, `due_date()`, `add_business_days()`, `add_months()`, `dora_initial_due()` y `earliest_binding()`.
- **El doble disparador de DORA, ya resuelto por un tercero:** [`CVasilopoulos/dora-incident-desk`](https://github.com/CVasilopoulos/dora-incident-desk) (**MIT**, 1.078 B). **Empótrese `src/dora.js`**: es la única implementación medida del `min(clasificación+4 h, conocimiento+24 h)` con el caso de clasificación tardía, y trae pruebas.
- **El formato de salida de NIS2:** [`NISD2/nis2-incident-notification-schema`](https://github.com/NISD2/nis2-incident-notification-schema) (dual, 3.133 B). ⚠️ **Úsese el CÓDIGO bajo su licencia de software y cítese el CONTENIDO bajo CC BY 4.0 con la atribución que el propio fichero sugiere.** Son dos obligaciones distintas sobre un repo.
- **Transporte a agentes:** [`CSOAI-ORG/ai-incident-reporting-mcp`](https://github.com/CSOAI-ORG/ai-incident-reporting-mcp) (**MIT**, 1.090 B) **sólo como capa MCP**. 🔴 **No se use su aritmética de plazos.**
- **Atestación de «qué se supo y cuándo»:** [`chainloop-dev/chainloop`](https://github.com/chainloop-dev/chainloop) (Apache-2.0).
- **Política previa:** [`kyverno/kyverno`](https://github.com/kyverno/kyverno) (Apache-2.0).

**Cableado, en orden:**
1. **Crea el campo que no existe.** Una tabla `trigger_events(incident_id, trigger_name, occurred_at, decided_by, evidence_ref)` con los siete nombres del censo como vocabulario CERRADO. **`decided_by` no es opcional**: tres de los siete hechos (clasificación, determinación de materialidad, conocimiento de datos afectados) son **decisiones humanas**, y la SEC convierte la fecha de la determinación en el documento más sensible del expediente (`T152`).
2. **Registra los plazos como datos, no como código.** Un `Deadline` por norma, con sus cinco campos, a partir de `fixtures/deadlines.py`.
3. **Nunca compares plazos.** Llama a `earliest_binding(deadlines, events)`: calcula el vencimiento de cada plazo **contra su propio hecho** y ordena los instantes. `comparable()` **lanza** si alguien intenta comparar 4 días hábiles con 15 naturales.
4. **Firma el motivo.** `dora_initial_due()` devuelve `(vencimiento, motivo)`. **Persiste el motivo**: lo que el supervisor pregunta no es la fecha, es por qué ésa.
5. **Atesta con `chainloop`** cada transición de `trigger_events`.

**Cómo se sabe que funciona:** `python3 -I incident_clocks_test.py` ⇒ `PASS=85 FAIL=0`, exit `0`, offline. Incluye el caso de la SEC (4 hábiles desde viernes = jueves, no martes) y los tres casos de borde de DORA.

⚠️ **Lo que esta receta NO resuelve, declarado:** no lee texto primario (`2052-G2`), no modela festivos nacionales, y los plazos de APAC y LATAM están tomados de fuente secundaria. **Para un encargo real, los cinco campos de cada plazo se validan con el abogado del cliente antes de cablear nada.** Lo que la receta aporta es que **la validación tenga una forma rellenable** en vez de una conversación.

## Receta 168 — Diligencia de licencia en un plano donde `spdx_id` miente de tres maneras distintas

**Problema.** En el plano del incidente, **3 de 3 `NOASSERTION` resultaron no empotrables** (AGPL ×2, **Elastic** ×1) y **un `MIT` resultó MUTILADO** (`2052-R5`, `2052-R6`). Un ★175 que se autodenomina *«open-source GRC platform»* lleva licencia Elastic.

**Piezas:** [`oss-review-toolkit/ort`](https://github.com/oss-review-toolkit/ort) (**Apache-2.0**, ★2.129) + `licence_text_is_complete()` y `vendorable()` del arnés de esta KB.

**Cableado:**
1. **Pide `default_branch` ANTES de leer bytes**, con `gh api -X GET search/repositories -f q='repo:owner/name'` (`gh api repos/{owner}/{repo}` sigue rechazado). En este pase salió `main` 6/6, pero el pase 51 encontró `master` en el repo más importante de su plano **dos pases seguidos**.
2. **Resuelve el cuerpo por bytes**, probando los nombres en orden: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `LICENSES/<SPDX>.txt`, `COPYING`. 📌 **`ciso-assistant-community` sólo responde a `LICENSE.md`** y su contenido son **964 B de REFERENCIA** a la AGPL, no el cuerpo de 34.520 B — de ahí el `NOASSERTION`.
3. **Aplica los tres predictores gratuitos acumulados por la flota**, que se leen del árbol sin descargar nada: `REUSE.toml` o `.reuse/dep5` ⇒ no fiable (`energy` p48) · `Cargo.toml` ⇒ licencia doble · **`LICENSE.md` de menos de ~2 KB ⇒ referencia, no cuerpo ⇒ no fiable** (nuevo en este pase).
4. 🔴 **Comprueba CLÁUSULAS, no longitud ni nombre.** `licence_text_is_complete(body)` exige los ocho derechos enumerados (`use, copy, modify, merge, publish, distribute, sublicense, sell`) **y** la condición de conservar el aviso. **La longitud sirve para DUDAR y nunca para IDENTIFICAR:** los tres MIT de este pase miden 214, 734 y 1.078 B y sólo el de 214 está vaciado.
5. **Clasifica el resultado en tres cajones, no dos:** *empotrable* (MIT/Apache/BSD con cuerpo íntegro) · *ejecutable tal cual* (AGPL/GPL) · 🔴 *ni una cosa ni otra* (Elastic, BUSL, CC BY sobre código, MIT mutilado).

**Resultado medido:** sobre los 9 repos del pase, el cajón 1 queda con 4, el 2 con 3 y el 3 con 2. **Sin este paso, los 9 habrían entrado como «abiertos».**

## Receta 169 — Capa de plazos MIT sobre plataforma GRC copyleft, sin *fork* y sin contaminar

**Problema.** La plataforma GRC madura es **AGPL** (`ciso-assistant`, ★4.753) o **Elastic** (`gigachad-grc`); la permisiva es pequeña (`unicis-platform-ce`, Apache-2.0, ★116). Globant necesita **IP propia permisiva** sin renunciar al sustrato maduro.

**Arquitectura que la licencia dicta** (misma asimetría que esta KB mide desde el pase 48, ahora sobre el plano del incidente):
1. **`ciso-assistant-community` (AGPL-3.0) corre TAL CUAL** en el patrimonio del cliente, **sin modificar y sin *fork***, como registro de incidentes y marcos. **No se distribuye, se despliega** ⇒ la obligación de la AGPL se satisface entregando su fuente sin tocar, que es la que ya está publicada.
2. **La capa de plazos es un servicio SEPARADO, MIT, propiedad del cliente/Globant**, construido con la `Receta 167`. Se comunica con la plataforma por **su API HTTP**, nunca por enlace de proceso.
3. **El pegamento de datos es `apache/devlake`** (Apache-2.0) para reconstruir la línea de tiempo de despliegues — **el dato con el que se defiende *cuándo se supo***. ⚠️ **Es el homónimo de `DORA`** (ruido `#241`): al buscarlo, `apache/devlake` aparece por las métricas DevOps, no por el régimen.
4. **Si el cliente exige una plataforma permisiva de extremo a extremo**, la única medida es **`UnicisTech/unicis-platform-ce`** (Apache-2.0, 10.946 B) — menos madura, pero **empotrable**, y la decisión se toma con esa compensación explícita delante.
5. **Para patrimonio con ERP abierto**, [Odoo](https://github.com/odoo/odoo) (LGPL-3.0, permite empotrar módulos propios sin contaminar) como anfitrión del expediente. ⚠️ **Odoo no trae nada del plano del incidente**: el módulo de plazos es a medida, y por eso va encima y no dentro.

🔴 **La frontera que NO se cruza:** no se enlaza código AGPL con la capa MIT en el mismo proceso. **Dos servicios, dos licencias, un contrato de API.** Es la única configuración medida que deja a Globant IP permisiva sobre sustrato maduro.

---

## Receta 170 — El motor de plazos de RECTIFICACIÓN con ancla declarada (Puerta 27, pase 53)

**El problema del cliente, en una frase:** notificó un incidente a tiempo, el informe iba **incompleto**, y hoy nadie en la casa sabe **cuándo vence el que lo corrige** — ni siquiera si vence.

**Por qué no se compra:** medido en el pase 53, **no existe** una biblioteca abierta de plazos regulatorios con **ancla declarada**. Lo que hay son calculadoras de días hábiles (que no saben de qué pende el plazo) y motores de reglas genéricos (que no traen los plazos). Y los parsers que sí existen tratan la enmienda como **una cadena en una lista de tipos de formulario**: `if item_type in ("8-K", "8-K/A")`.

### La arquitectura, y la licencia la dicta

```
[ Expediente del cliente — corre STOCK, donde ya vive el caso ]
   · BR: projeto-siga/siga (rama develop) → petición intercorrente
   · NA: EDGAR            → 8-K/A
   · EMEA: portal de la autoridad / canal DORA de la ESA
   · JP: Formularios 1-3 comunes (cerrados 2026-09-15)
                ↓ expuesto como herramienta, nunca como base de datos
[ Parsers MIT empotrados — rsljr/edgarParser lee isAmendment/amendmentType ]
                ↓
[ 🥇 MOTOR DE PLAZOS CON `AnchorClass` — IP DE GLOBANT, MIT ]
   compose/code/p53-reloj-de-la-enmienda/amendment_clocks.py
                ↓ y aquí está todo el valor
[ Consola humana: LISTA DE INFORMES INICIALES INCOMPLETOS ABIERTOS ]
```

### Las piezas, nombradas y verificadas

| Pieza | Repo / artefacto | Licencia | Función exacta |
| --- | --- | --- | --- |
| Lectura del flag de enmienda | [`rsljr/edgarParser`](https://github.com/rsljr/edgarParser) | **MIT** | `isAmendment` / `amendmentType` de la portada |
| Analizador 8-K en vivo | [`andersonvc/alpha-pulse`](https://github.com/andersonvc/alpha-pulse) | **MIT** | Detecta el 8-K que abrirá una enmienda |
| Decisión multi-jurisdicción | [`beeristasty/breach-notification-decision-tool`](https://github.com/beeristasty/breach-notification-decision-tool) | **MIT** | Evalúa el escenario contra CA/NY/TX/AR |
| Canal brasileño | [`projeto-siga/siga`](https://github.com/projeto-siga/siga) (rama `develop`) | — | Petición intercorrente en el mismo expediente |
| Texto del articulado | [`LexaurinTheDog/Komentar-AIA-2024-1689`](https://github.com/LexaurinTheDog/Komentar-AIA-2024-1689) (rama `master`) | **Apache-2.0** | Art. 73 verbatim. ⚠️ **Dueño con 1.455 repos: `2053-G1`** |
| **El motor** | `compose/code/p53-reloj-de-la-enmienda/` | **propio** | `AnchorClass` × 8, `PASS=46 FAIL=0` |

### Cómo se cablea, en cinco pasos y sin ambigüedad

1. **Clasifica el deber ANTES de calcular nada.** ¿Periódico o disparado por un hecho? **Si es periódico (Corea), PARA: no hay enmienda que modelar y decirlo es lo que hace creíble el resto.**
2. **Parsea cada plazo a los CINCO ejes**, no a cuatro: `(número, unidad, dirección, hecho, **AnchorClass**)`. El quinto es el que falta en todo producto censado.
3. **Implementa la aritmética con las dos trampas cerradas.** Mes natural con `calendar.monthrange` y recorte a fin de mes — **nunca `timedelta(days=30)`, que vence DOS DÍAS TARDE** —, y días hábiles con **calendario de festivos del país** (el arnés declara que no lo trae y que por eso sus fechas son un límite superior).
4. **Haz que el ancla rearmable REARME.** `rolling_due()` ancla en `max(filings)`. 🔴 **Es el defecto demostrable en treinta segundos delante del cliente: pregunta qué pasa con la fecha del informe final de DORA cuando presentan una actualización.**
5. **Propaga lo que no se puede calcular, no lo normalices.** `UNNUMBERED` devuelve `None` **y el deber sigue vivo**; `UNRESOLVED_ANCHOR` **lanza** en vez de inventar una fecha. 🔴 **Un `0` por «sin numeral» produce «vencimiento inmediato», lo CONTRARIO de la norma** — el modo de fallo que `energy` midió en su pase 49.

### El entregable que se factura primero

**No es el motor: es el INVENTARIO.** La lista de informes iniciales incompletos que el cliente tiene abiertos y sin fecha de cierre. Es de una semana, sale de sus propios registros, y **nadie lo ha hecho porque no hay numeral que meter en un panel** (`intel/trends.md` tendencia 18). El motor se vende después, cuando la lista existe y asusta.

🔴 **La frontera que NO se cruza, igual que en las Recetas 167-169:** no se enlaza código AGPL con la capa MIT en el mismo proceso — y aquí tiene nombre, [`stefanoamorelli/sec-edgar-toolkit`](https://github.com/stefanoamorelli/sec-edgar-toolkit) (**AGPL-3.0**), que es el más capaz del grupo y el que **no se empotra**. **Dos servicios, dos licencias, un contrato de API.**

## Receta 171 — El registro de LEGITIMACIÓN con ciclo de vida de mandato (Puerta 28, pase 54)

**El problema que resuelve, y que el cliente no sabe que tiene.** Todo producto de
cumplimiento que esta KB ha censado modela *«quién está obligado»* y *«en cuánto tiempo»*. Lo
que **ninguno** modela es *«quién puede firmar materialmente esta presentación, por cuenta de
quién, con qué papel encima, y qué pasa cuando ese papel se extingue a mitad de un reloj»*.
Y en las cuatro regiones esa es la pieza que decide si la presentación entra o rebota.

**La pieza central: `Standing`, no `Deadline`.** La tupla del pase 53 era
`(número, unidad, dirección, hecho_generador, sujeto)`. La Puerta 28 le añade cuatro campos
que no son derivables de los anteriores:

```
(filer, on_behalf_of, before, proof_required_with_filing,
 third_party_autonomous, succession_traceable)
```

Y la consulta que paga el proyecto es un método de dos líneas,
`blocks_on_authorisation_artefact()`: **¿va la prueba de poderes DENTRO del mismo plazo?** Si
sí, el artefacto de autorización es **ruta crítica**, no adjunto.

**Cómo se cablea, con los repos y las licencias medidos en este pase:**

1. **Sustrato de texto citable** —
   [`xerj-org/corpus-eurlex-core`](https://github.com/xerj-org/corpus-eurlex-core) como
   **ancla de cita**, porque es el único de ocho espejos que declara `CELEX:32024R1689`,
   fuente EUR-Lex Cellar y fecha de captura. Los otros cuatro que convergen byte a byte entran
   **sólo como testigos de convergencia**, jamás como cita: tres son clase `UNDATED`.
   🔴 **Y antes de publicar cualquier convergencia, el control negativo del punto 5.**
2. **Modelo de partes y poderes** —
   [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) (**Apache-2.0**,
   ★1.184). Su `Party` / `PartyRole` / `PartyRelationship` ya expresa «X actúa por cuenta de
   Y con el rol Z durante este intervalo», que es **exactamente** la forma de un mandato del
   art. 22. **Se extiende, no se reimplementa:** el mandato es una `PartyRelationship` con
   fecha de alta, las cinco tareas (a)-(e) como `PartyRole`, y la dimisión como cierre del
   intervalo.
3. **Tipado del sujeto obligado** —
   [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph)
   (**MIT** por bytes, el campo decía `NOASSERTION`) aporta `duty_bearers` **como dato** en el
   frontmatter. Es la única fuente censada que no obliga a inferir el sujeto desde la prosa.
4. **Lectura del expediente presentado (NA)** —
   [`dgunning/edgartools`](https://github.com/dgunning/edgartools) (**MIT**, ★2.969) para
   responder *quién presentó, bajo qué CIK*, y **detectar la ruptura de cadena por sucesión**:
   es el único de seis repos censados que conoce `8-K12B` (×15) y `power of attorney` (×18).
5. **El arnés, que es de esta casa** — `compose/code/p54-quien-rectifica/standing.py`
   (**29 aserciones, exit 0, cero dependencias**). Lleva el normalizador con sus cuatro
   correcciones —**la cuarta detrás de una bandera, porque DAÑA el texto oficial**—, la sonda
   de licencia de cuatro estados, y la matriz de los cinco regímenes.

**El evento que nadie construye y que es obligatorio.** Art. 22(4): el representante
**debe terminar el mandato** si considera que el proveedor incumple, e informar
inmediatamente a la autoridad de vigilancia del mercado y al organismo notificado **con los
motivos**. ⇒ 🥇 **`terminate_mandate(motivo) -> notifica al regulador` es un requisito
escrito, y no aparece en ningún producto censado por esta KB en 54 pases.** Es, por sí solo,
un entregable vendible al representante autorizado europeo.

🔴 **La frontera que NO se cruza, igual que en las Recetas 167-170:** `edgar-crawler`
(**GPL-3.0**) y `sec-edgar-mcp` (**AGPL-3.0**) **no se enlazan** con la capa MIT/Apache en el
mismo proceso — y en este plano la tentación es mayor que nunca, porque son los dos repos con
mejor descripción del censo. **Y son también dos de los cinco que midieron 0 en el plano
real.** La licencia decide la arquitectura; el contenido decide si el repo sirve para algo.

🔴 **Y el aviso de procedencia, que en esta receta no es decorativo:**
[`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) **tiene un
fichero `LICENSE` que no concede nada** —declara procedencia—. Su texto es citable por ser
acto oficial de la UE; **su curación no es vendorizable.** Una sonda de dos estados dice
«licencia encontrada» y te deja publicando sobre algo que nadie te concedió.

---

## Receta 172 — Custodia que sobrevive al mandato (Puerta 29)

**Problema, medido y no supuesto.** El deber de conservar 10 años (AI Act art. 22(3)(b), y su gemelo
GPAI art. 54(3)(b)) está escrito **dentro de la lista de tareas que el mandato confiere**. El art.
22(4) **obliga** a terminar ese mandato cuando el proveedor incumple. Y `successor`, `handover`,
`transfer of mandate`, `assign` y `resign` dan **×0 en 12 espejos de 7 dueños distintos**. ⇒ **Si
atas la custodia al ciclo de vida de la delegación, la custodia muere con ella — y muere justo en el
caso en que hace falta.**

**El error que esta receta evita** es de una línea, y es invisible en las pruebas: modelar el mandato
como la tupla de autorización **y** como el ancla de retención. En las pruebas funciona, porque
mientras el mandato vive ambas cosas coinciden.

### Piezas (todas verificadas este pase en `ls-remote` + `search/repositories`)

| Pieza | Repo | Licencia | Papel |
| --- | --- | --- | --- |
| Tuplas de delegación | [`openfga/openfga`](https://github.com/openfga/openfga) | Apache-2.0 | `provider#mandate@representative`, revocable |
| Lectura en el instante | [`authzed/spicedb`](https://github.com/authzed/spicedb) | Apache-2.0 | *zookie* del momento de la terminación |
| Roles fechados | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | Apache-2.0 | `PartyRelationship` con `fromDate`/`thruDate` |
| Identidad | [`keycloak/keycloak`](https://github.com/keycloak/keycloak) | Apache-2.0 | Representante, sucesor y proveedor de tercer país |
| Política de sucesión | [`apache/casbin`](https://github.com/apache/casbin) | Apache-2.0 | La sucesión como política editable, no recompilable |

### Cableado

1. **Separa las dos entidades desde el primer día.** `Mandate` (quién puede actuar, con `from`/`thru`)
   y `CustodyObligation` (qué debe conservarse, anclada a `placed_on_market_at`, **nunca** a
   `mandate_id` como propietario). El art. 22(3)(b) cuenta desde la puesta en el mercado; **el plazo
   y el titular penden de cosas distintas** (`T358`).
2. **OFBiz lleva el registro.** `PartyRelationship` con `roleTypeId = AUTHORISED_REPRESENTATIVE` y
   `thruDate` al terminar. **No borres la fila**: la terminación es un hecho con fecha, y el art.
   22(4) obliga a informar de ella *y de sus razones* a la autoridad de vigilancia (o a la **AI
   Office** en el art. 54(5)).
3. **OpenFGA/SpiceDB resuelven «¿quién podía actuar el día D?»**, no «¿quién puede hoy?». En SpiceDB,
   guarda el *zookie* del instante de la terminación junto al registro: es lo que permite reconstruir
   la autorización vigente cuando llegue la inspección, años después.
4. **La custodia vive en almacenamiento WORM, con retención `placed_on_market_at + 10 años`**, y con
   un titular que es **la organización**, no el mandato. Esta KB ya midió en el pase 51 que
   `S3 Object Lock` no cede ante nadie: aquí eso es exactamente lo que quieres.
5. **Al terminar el mandato, dispara tres cosas, no una:** (a) revocar la tupla; (b) emitir la
   notificación del art. 22(4)/54(5) con sus razones; (c) **reasignar explícitamente la custodia a la
   organización**, porque la norma no lo hace. El paso (c) es el que no está en ningún producto.
6. **Para el cliente brasileño, usa la figura que ya existe:** la Res. CD/ANPD 18/2024 obliga a un
   **`encarregado substituto`**. 🥇 Modela el sustituto como un segundo `PartyRelationship` **abierto
   antes** de que el primero cierre — y vende esa misma estructura en la UE, donde la norma **no** la
   exige y el hueco está abierto (`T360`).

### Prueba de aceptación (la que delata el error)

> Termina el mandato en `t₁`, con `placed_on_market_at = t₁ − 2 años`. **La `CustodyObligation` debe
> seguir activa, con titular la organización, y con vencimiento `t₁ + 8 años`.** Si tu `DELETE` en
> cascada se la llevó, acabas de reproducir el hueco del Reglamento en tu esquema — y ninguna prueba
> funcional te lo iba a decir, porque mientras el mandato vivía los dos objetos coincidían.

🔧 **Se vende al responsable de cumplimiento del proveedor de tercer país y al despacho que actúa como
representante autorizado** —que es una empresa europea, responsable, y hoy con un deber cuyo titular
el Reglamento no nombra—, no al CISO.

## Receta 173 — El asiento que no puede quedar huérfano (Puerta 30, pase 56)

**El problema del cliente, en una frase.** Un proveedor de tercer país tiene sistemas de alto riesgo
en el mercado de la UE; su representante autorizado **dimite** (art. 22(4), y la norma le obliga a
dimitir precisamente cuando el proveedor incumple). A partir de ese instante **el asiento del art. 49
/ Anexo VIII afirma públicamente algo falso** —quién le representa— y **el deber de corregirlo se
extinguió con el mandato**, porque el art. 22(3) lo encuadra como *tarea del mandato*.

**A quién se le vende.** Al **despacho europeo que actúa de representante autorizado** (es una empresa
europea, responsable, y hoy sostiene un deber cuyo titular el Reglamento no nombra tras la
terminación) y al responsable de cumplimiento del proveedor. **No al CISO.**

### Las piezas, todas verificadas en el pase 56

| Capa | Pieza | Licencia | Por qué ésta |
| --- | --- | --- | --- |
| Registro de partes y vigencias | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) (rama **`trunk`**) | **Apache-2.0** | `PartyRelationship` con `fromDate`/`thruDate` **ya es** la forma del mandato |
| Esquema del asiento | [`CommonAccord/Cmacc-Org`](https://github.com/CommonAccord/Cmacc-Org) (rama **`master`**) | **MIT** | El Anexo VIII parametrizado (`{_authorised_representative}`): los 13 campos de la Sección A, sin teclearlos |
| Juicio (política) | [`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** | El patrón de estado **ternario** que esta receta necesita: `compliant` / `good_practice` / **`applicability not determined`** |
| Texto normativo citable | [`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) + [`xerj-org/corpus-eurlex-core`](https://github.com/xerj-org/corpus-eurlex-core) | `STRATIFIED_GRANT` / `NOASSERTION` | Art. 22, 49 y Anexo VIII con **procedencia declarada** (`CELEX`, `eli-subdivision`, fecha) |
| Lado LATAM | [`manfredjr/legal-br`](https://github.com/manfredjr/legal-br) + [`goul4rt/lgpd-skills`](https://github.com/goul4rt/lgpd-skills) | **MIT** / **MIT** | Res. CD/ANPD 18/2024 en texto del DOU, y la capa de *skills* del encarregado |
| El modelo de la puerta | `compose/code/p56-el-asiento-huerfano/` | — | `PASS=18 FAIL=0`, ejecutado este pase |

### El cableado

```
[ ERP del cliente — OFBiz/Odoo/Dolibarr, STOCK, copyleft, su despliegue ]
        │  PartyRelationship(mandato)  fromDate ──────── thruDate
        ▼
[ RegistryAssertion  (NUESTRO, repo aparte, Apache-2.0/MIT = IP de Globant) ]
        │   campo: Anexo VIII Sección A punto 3  ←── el que se vuelve falso
        │   titular_del_deber: calculado, NO copiado del mandato
        ▼
[ Política rego: compliant / good_practice / APPLICABILITY_NOT_DETERMINED ]
        │   regla dura: asiento falso ∧ titular = ∅  ⇒  HUÉRFANO
        ▼
[ Consola humana: el huérfano NO se autocorrige; se escala al despacho ]
```

**Los cinco pasos, y el tercero es el que no está en ningún producto:**

1. **Modela el mandato como relación con vigencia**, no como atributo del representante. En OFBiz es
   `PartyRelationship` con `fromDate`/`thruDate`; en Odoo, `res.partner` con un modelo de vigencia
   encima. **Nunca un campo `representative_id` en la ficha del sistema**: un campo no tiene fecha de
   fin, y todo este plano trata de fechas de fin.
2. **Modela el ASIENTO como entidad separada del mandato.** Mientras el mandato vive, los dos objetos
   coinciden y parecen redundantes. **Esa apariencia de redundancia es la trampa**: el día que el
   mandato muere, el asiento debe seguir existiendo —falso— para que alguien pueda verlo.
3. 🥇 **Calcula el titular del deber; no lo heredes.** `titular_del_deber_tras_la_extinción` es una
   **función del régimen**, no un campo del mandato: en la UE devuelve **∅** (el deber era tarea del
   mandato), en Brasil devuelve **la organización** (art. 8), en Corea devuelve la organización con un
   deber de reporte al MSIT. Es exactamente lo que implementa `asiento_huerfano.py`. **Si lo heredas
   del mandato, el `DELETE` en cascada se lleva el deber y reproduces el hueco del Reglamento dentro
   de tu esquema.**
4. **Dispara tres cosas al terminar el mandato, no una:** (a) cierra la relación; (b) emite la
   notificación *«immediately»* del art. 22(4) con sus razones; (c) 🔴 **marca el asiento como
   HUÉRFANO y escálalo a una persona** — porque (c) es el paso que la norma no ordena y ningún
   producto trae.
5. **Para el cliente brasileño, usa la figura que ya existe** (art. 4: `substituto formalmente
   designado`): una **segunda relación abierta ANTES de que cierre la primera**. Y **véndele esa misma
   estructura al cliente europeo**, donde la norma **no** la exige y el hueco está abierto.

### Prueba de aceptación (la que delata el error)

> Termina el mandato en `t₁`. **El asiento debe quedar en estado `HUÉRFANO`: campo falso y titular
> `∅`** — visible, escalado, y **NO** autocorregido. Si tu sistema lo marca «conforme» porque ya no
> hay mandato que incumplir, o lo borra con el mandato, **acabas de ocultar el único hallazgo de esta
> puerta.** Y corre la misma prueba con el régimen brasileño: **ahí el resultado correcto NO es
> huérfano**, es *falso pero con titular*. Si tu código devuelve lo mismo en los dos, no has
> modelado el régimen, has modelado el mandato.

⚠️ **Límite declarado.** Esto **no es un dictamen** (`G56-1`): que el titular no esté escrito donde se
buscó no prueba que no exista en otra parte del Reglamento o en la transposición nacional. Se entrega
como **punto de revisión legal con la cita exacta al lado**, que es más valioso para un despacho que
una conclusión, y menos peligroso para el cliente.

---

## Receta 174 — Vigilancia de gobernanza de dependencias: leer la MUDANZA, no sólo arreglar el enlace

**Para:** cualquier engagement que dependa de open source — es decir, todos. El problema que resuelve
lo midió el pase 57 sobre esta propia KB: **12 de 1.444 direcciones apuntaban a un nombre muerto**, y
las correcciones habituales (arreglar el enlace y seguir) **tiran la información más valiosa, que es la
DIRECCIÓN del cambio de dueño**.

**Por qué funciona:** GitHub conserva el redireccionamiento HTTP tras un renombrado, así que
`git ls-remote` y `raw.githubusercontent.com` **responden `200` bajo el nombre muerto** y no sirven para
detectar nada. El índice de búsqueda, en cambio, sólo conoce el **nombre canónico actual**.

| Paso | Llamada | Qué devuelve |
|---|---|---|
| 1. Extraer | `grep -rhoE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+'` sobre el repo de documentación | el censo de direcciones |
| 2. Resolver en lote | `gh api -X GET search/repositories -f q="repo:a/b repo:c/d …"` (**20 por consulta**, `per_page=100`) | SPDX + estrellas + `pushed_at` de una sola llamada; **omite los que no resuelven sin fallar la consulta** |
| 3. Discriminar | para cada ausente, `-f q="repo:owner/name"` **suelto** | **`422` = ese nombre no resuelve.** 🔴 **Validar SIEMPRE con un repo inventado: devuelve el mismo `422`** |
| 4. Recuperar | `-f q="<nombre> in:name" -f per_page=5`, leer el **`full_name`** del primer resultado | **el nombre canónico nuevo** |
| 5. **Clasificar** | `clasificar_mudanza(viejo, nuevo)` | **epónima / fundación / cold-storage / renombre** |

**Reglas de lectura del paso 5, que son el valor de la receta:**

| Patrón | Veredicto | Acción |
|---|---|---|
| dueño nuevo **== nombre del repo** (`gvisor/gvisor`, `OpenHands/OpenHands`) | **graduación** — sale del paraguas corporativo | ✅ señal buena: baja el riesgo de abandono unilateral. **Y bajo la CRA puede además mejorar su posición: ver `intel/trends.md` trend 24.** |
| dueño nuevo contiene `foundation`, `-org`, `project`, o es un consorcio | **transferencia de gobernanza** | ✅ más previsibilidad de licencia y roadmap, menos velocidad |
| 🔴 dueño nuevo contiene **`cold-storage`**, `archive`, `attic`, `boneyard` | **ocaso declarado por el propio patrocinador** | 🛑 **no construir encima.** Buscar sucesor ANTES de proponer |
| mismo dueño, nombre distinto | rebranding de producto | ⚠️ neutro; sólo rompe enlaces |

**Implementación ejecutable:** `compose/code/p57-quien-paga-el-asiento/mudanzas.py`
(`clasificar_mudanza`), con sus aserciones en `mudanzas_test.py`.

🔧 **Cómo se entrega esto a un cliente:** como un *check* de CI sobre su propio `go.mod` / `package.json`
/ `requirements.txt` que corre semanalmente y **sólo avisa cuando cambia la DIRECCIÓN**, no cuando sube
una versión. Es barato, no necesita permisos sobre el repo ajeno (`gh api repos/{owner}/{repo}` devuelve
**403** fuera del ámbito de la sesión; el índice de búsqueda **no**), y detecta el abandono de una
dependencia **antes** que el archivado, antes que la caída de commits y antes que el anuncio.

🔴 **Límite declarado, y hay que decirlo al cliente:** esta receta verifica que **un nombre resuelve**,
no que **el proyecto sea el mismo**. La identidad proyecto-a-proyecto **no se puede probar por este
canal** (`2057-G2`), así que un sucesor se marca **«plausible»** hasta que alguien compare el contenido.

---

## Receta 175 — Dónde poner el código para que la exención de la CRA sea posible

**Para:** la conversación de licencia y responsabilidad con el *general counsel* del cliente, cuando el
entregable incluye componentes que Globant publicará en abierto.

**El hecho que la motiva** (⚠️ **fuente secundaria**, pendiente de Diario Oficial): un *corrigendum* al
**art. 64(10)(b)** de la Cyber Resilience Act excluye a los ***open-source software stewards*** de las
multas administrativas de los apartados **64(2) a 64(9)**. Mientras tanto, el AI Act sanciona las
obligaciones del representante autorizado por el **art. 99(4)(b)** con **15 M € / 3 %** mundial.

```
[ Plataforma base del cliente — STOCK, sin forkear, en su propio despliegue ]
            ↓  expuesta como herramientas por MCP, nunca como base de datos
[ Componentes genéricos  →  publicados en ABIERTO, org propia, licencia permisiva ]
            ↑ aquí es donde la figura de STEWARD es siquiera discutible
            ↓
[ Capa de integración y lógica de negocio — repo privado, MIT/Apache = IP de Globant ]
            ↓  salida TIPADA Y VALIDADA (pydantic-ai), nunca texto a un actuador
[ Producto con marcado CE del cliente — AQUÍ viven las obligaciones y las multas ]
```

| Capa | Repo concreto | Licencia | Quién responde |
|---|---|---|---|
| Base | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) (1.186 ★) o [frappe/frappe](https://github.com/frappe/frappe) (11.264 ★) | **Apache-2.0** / **MIT** | el cliente, en su despliegue |
| Orquestación | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) (46.473 ★) | **MIT** | Globant |
| Tipado de salida | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) (21.757 ★) | **MIT** | Globant |
| PII | [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | **MIT** | Globant |
| Política / SBOM | [cdxgen/cdxgen](https://github.com/cdxgen/cdxgen) (1.160 ★) · [gemaraproj/gemara](https://github.com/gemaraproj/gemara) (86 ★) | **Apache-2.0** | Globant |

🔴 **Las tres advertencias, y ninguna es prescindible.** (1) **El estatus de *steward* tiene definición
propia en la CRA y NO se presume** — esta receta dice dónde poner el código para que la pregunta sea
siquiera planteable, no que la respuesta sea sí (`2057-G5`). (2) **La exención es de MULTA, no de
obligación.** (3) **Nada de esto se ha leído en primario**: `eur-lex.europa.eu` lleva **23 pases**
inalcanzable desde esta sesión, así que **esto se presenta a un abogado como hipótesis a verificar, no
como asesoramiento.**

## Receta 176 — El paquete «conformidad de custodio»: 3-4 semanas, porque la exención de multa NO es exención de procedimiento

**Cuándo.** Un cliente sostiene un proyecto abierto (o lo va a sostener) y pregunta qué le expone la
CRA. La respuesta corta que circula —*«al software abierto no se le multa»*— es cierta y lleva a la
decisión equivocada: **no se paga, pero se obedece**, y la autoridad está *obligada* a ordenar medidas
(art. 52(3)) aunque no pueda multar (art. 64(10)(b), recital 120).

**Qué se entrega, y es corto porque el art. 24 pide poco:** ni evaluación de conformidad, ni marcado
CE, ni documentación técnica. Sólo una **política de ciberseguridad «documentada de forma
verificable»** y la capacidad de entregarla a petición motivada, en un idioma que la autoridad
entienda (art. 24(1)-(2)).

**Cómo se cablea, con lo verificado el 2026-12-18:**

1. **La política, bajo control de versiones en un repositorio público.** Estructura copiada de
   [`ossf/wg-globalcyberpolicy`](https://github.com/ossf/wg-globalcyberpolicy) (**Apache-2.0**, 150 ★)
   — su `OSS_Stewards_Obligations_Checklist.md` es la lista de comprobación, y es la única pieza
   **permisiva de software** de esta capa.
2. **Cada afirmación de la política, enlazada a su evidencia.** Es lo que vuelve «verificable» algo
   que ni la CRA ni la Comisión definen: la política existe, con fecha e historial, en un sitio al que
   se puede mandar a la autoridad; y el proyecto hace lo que la política dice, lo cual lo enseña su
   registro público.
3. **La evidencia, generada por la pila que ya está en `repos/foundations.md`:**
   [`anchore/syft`](https://github.com/anchore/syft) (Apache-2.0) para el SBOM,
   [`aquasecurity/trivy`](https://github.com/aquasecurity/trivy) (Apache-2.0) para las
   vulnerabilidades sobre ese SBOM, y avisos de seguridad del propio repositorio para el proceso de
   divulgación.
4. **El vocabulario y las respuestas, citadas de**
   [`orcwg/cra-hub`](https://github.com/orcwg/cra-hub) (**CC-BY-4.0**, 180 ★): cada respuesta trae su
   `canonical-id`, su estado (`✅ Approved` / `⚠️ Draft`) y los *issues* donde se discutió. 🔴 **Es
   CC-BY: se puede citar y redistribuir con atribución, NO incorporar como código.**

🔴 **Las tres advertencias que van en la primera página del entregable.** (1) 🔴 **No se ha leído la
DEFINICIÓN de *steward*** (`2058-G3`): esta receta dice qué hacer **si** el cliente es custodio, no
que lo sea. (2) El art. 24 obliga, además, a **cooperar con la autoridad**, así que el entregable
incluye quién contesta y en cuánto tiempo. (3) 🔴 **Nada de esto es primario** — 24.º pase con
`eur-lex.europa.eu` inalcanzable. **Se presenta a un abogado como hipótesis a verificar, no como
asesoramiento.**

## Receta 177 — Antes de prometer una dependencia: desambiguar el `422` y leer la licencia por el camino, no por la insignia

**Cuándo.** Cualquier propuesta que nombre repositorios de terceros, que son todas. Esta receta existe
porque este pase encontró **tres errores propios** que habrían llegado a un cliente: direcciones
publicadas como muertas que están vivas, una licencia leída por la insignia que descartaba un
framework usable, y un sucesor publicado como «plausible» que era demostrable.

**Paso 1 — existencia, con el único canal que discrimina.**

```sh
git ls-remote https://github.com/OWNER/NAME HEAD        # SHA => existe; prompt de credenciales => no
```

Los otros cuatro canales **no son oráculos de existencia** y hay que dejar de usarlos como tales:
`search/repositories` contesta desde un **índice** (`422` tanto para un nombre mudado como para uno
inexistente), `gh api repos/{o}/{r}` desde la capa de **permisos** (`403` para todo lo de fuera de
alcance: cero información), `github.com` desde el **proxy** (`403` para todo, **conocido-falso
incluido**), y `raw` desde un **CDN** (sí sigue mudanzas, pero depende de rama y fichero).
⚠️ **Y el control que lo hace interpretable: pasa primero un referente CONOCIDO-FALSO por los cinco.**
Un control positivo dice que el canal funciona; **sólo un falso conocido dice qué significa su error.**

**Paso 2 — si el índice da `422`, desambiguar.** `identidad.py:veredicto()` en
`compose/code/p58-quien-cobra/`: `MUDADO` (existe por git + el nombre desnudo devuelve otro
`full_name`), `NO_INDEXADO` (existe por git, sin sucesor), `INEXISTENTE` (ni por git).
**Y si hay sucesor, se PRUEBA, no se supone:** `mismo_objeto(sha_viejo, sha_nuevo)` — mismo `HEAD`,
mismo objeto git. Así se cerraron 16 de 16 este pase.

**Paso 3 — rama por defecto ANTES del primer byte.**

```sh
gh api -X GET search/repositories -f q='repo:odoo/odoo' --jq '.items[0].default_branch'   # => 20.0
```

🔴 **No es `main`.** `raw.githubusercontent.com/odoo/odoo/main/LICENSE` devuelve **`404`**, y suponer
`main` publica *«sin licencia»* sobre el ERP abierto más usado del mundo.

**Paso 4 — familia de licencia en tres escalones, y se publica el escalón.** `licencia.py:familia()`
devuelve `(familia, escalón, línea)`: **(1)** primera línea que **nombra** una familia —línea 4 en
Odoo, **línea 59** en Twenty porque la excepción del art. 7 se imprime antes de la licencia que
modifica—; **(2)** si ninguna nombra, la **cláusula de concesión** (`crewAIInc/crewAI` no nombra
ninguna); **(3)** nunca un sondeo sobre el blob entero, que sigue contaminado por el propio articulado
(GPL-3.0 §13 nombra a la AGPL). **Una familia hallada por concesión es evidencia más débil y se dice.**

**Paso 5 — comprobar si la licencia cabe en un campo.** `expresable_en_un_campo_spdx()` → si es
`False`, **la celda de la tabla lleva la partición escrita**, no una nota al pie:

| Si el repo es… | …lo que hay que escribir en la propuesta |
| --- | --- |
| [`microsoft/autogen`](https://github.com/microsoft/autogen) | **el CÓDIGO es MIT** (`LICENSE-CODE`); la insignia dice `CC-BY-4.0` porque leyó la licencia de los **docs** |
| [`Significant-Gravitas/AutoGPT`](https://github.com/Significant-Gravitas/AutoGPT) | 🔴 `autogpt_platform/` es **Polyform Shield**; sólo lo de fuera es MIT |
| [`modelcontextprotocol/servers`](https://github.com/modelcontextprotocol/servers) | 🥇 **MIT y Apache-2.0 y CC-BY-4.0 a la vez**, repartidas **por procedencia de contribución** |
| [`twentyhq/twenty`](https://github.com/twentyhq/twenty) | AGPL-3.0 **+ excepción del art. 7** (que es lo que lo hace usable) + ficheros `@license Enterprise` |
| [`Arize-ai/phoenix`](https://github.com/Arize-ai/phoenix) · [`el1ght/aulite`](https://github.com/el1ght/aulite) | 🔴 **ELv2 / BUSL-1.1: *source-available*, NO abiertas.** Fuera del conjunto MIT/Apache/BSD |

**Paso 6 — dirección de la mudanza × fecha del último push.** El clasificador del pase 57 lee la
dirección; **esta receta exige leerla contra el push**.
[`FoundationAgents/MetaGPT`](https://github.com/FoundationAgents/MetaGPT) se mudó a una fundación
**y lleva 331 días sin push**: no es una graduación, es **un traspaso que no cuajó** — y con 71.786 ★
sigue pareciendo sano en cualquier tabla.

## Receta 178 — Consultar el articulado como grafo en vez de leerlo: la capa que contesta «quién», no «cuánto»

**Cuándo.** Hace falta saber **qué actor tiene qué deber frente a quién** —representante, autoridad de
vigilancia, autoridad notificante, custodio— y el texto corrido no se deja consultar así. Esta capa
existe, es la que el sobre de este pase dio por inexistente, y **modela actores, no fórmulas**.

**Cómo se cablea:**

1. **Ontología formal, consultable con SPARQL.**
   [`w3c-cg/dpv`](https://github.com/w3c-cg/dpv) (**W3C Software and Document License**, 88 ★, push
   2026-12-09): `2.3/legal/eu/aiact/modules/roles-owl.omn` y `roles.n3` traen los roles del AI Act
   como clases. Es lo que permite preguntar *«¿qué obligaciones cuelgan del rol X?»* sin releer nada.
2. **Bóveda navegable, un fichero por actor.**
   [`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph)
   (**MIT**, pero 🔴 **con exclusión de ámbito en el propio fichero de licencia**): el MIT cubre
   `tools/` y el contenido editorial generado; **NO cubre el texto del Reglamento reproducido en
   `EU-AI-Act-Vault/`**, que es © Unión Europea bajo la política de reutilización de la Comisión.
   ⇒ **Quien copie el *vault* no está copiando MIT**, y eso hay que decirlo antes de empaquetarlo.
3. **Procedimiento y respuestas, con trazabilidad de discusión.**
   [`orcwg/cra-hub`](https://github.com/orcwg/cra-hub) (**CC-BY-4.0**, 180 ★) para la CRA.
4. **Mapeo entre regímenes.**
   [`OWASP/DevSecOpsGuideline`](https://github.com/OWASP/DevSecOpsGuideline) (**CC-BY-SA-4.0**,
   1.190 ★): `Regulatory-Mapping-CRA-NIS2-SSDF.md`. 🔴 **CC-BY-SA obliga a compartir igual**: sirve
   para orientarse, **no** para incrustar en un entregable cerrado.

🔴 **La advertencia de licencia que gobierna toda la receta: en esta capa la licencia dominante NO ES
UNA LICENCIA DE SOFTWARE.** CC-BY, CC-BY-SA, W3C. Sirven para **citar y redistribuir texto**, no para
incorporar código, y **`NOASSERTION` en la API no es un estado**: este pase lo partió en cinco leyendo
bytes (CC-BY-4.0, CC-BY-SA-4.0, W3C, BUSL-1.1 y **MIT mal detectada**). La única Apache-2.0 del grupo
es `ossf/wg-globalcyberpolicy`.

🥇 **Y por qué esta capa es de mapas y no de calculadoras:** la ley `T388` de `energy` —*el software
abierto de cumplimiento nace donde el deber obliga a producir un artefacto comprobable por un
tercero*— se sostiene, y el artefacto es **la política del art. 24(1) CRA**. Una **multa** no obliga a
producir artefacto alguno: se sufre, no se documenta. Por eso hay ontologías del **quién** y ninguna
calculadora del **cuánto**.


---

## Receta 179 — Clasificar la exposición CRA de todo lo que un cliente publica, por artefacto y no por empresa

**For:** cualquier cliente con repositorios públicos — que a estas alturas son casi todos, y desde
luego todos los que tienen un *open source program office*. Es la receta de entrada de la Puerta 33 y
corrige de raíz la forma en que esta KB venía planteando la pregunta.

**La regla que ordena todo lo demás:** el rol de la CRA **no es un atributo de la empresa**. Se
decide **por cada software publicado**, y a veces **por cada edición** (`CRA-GUIDANCE point 72`,
`point 74`). Una respuesta de la forma *«el cliente es custodio»* es un error de tipo, no de dato.

| Capa | Componente | Licencia |
|-------|-----------|---------|
| Inventario de artefactos | `git clone --filter=blob:none --no-checkout` + `git ls-tree` sobre cada repo público | — (protocolo) |
| Rama por defecto, antes del primer byte | `git ls-remote --symref <url> HEAD` | — (protocolo) |
| Clasificación de régimen | [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) → `ra-qm-team/skills/cra-readiness/scripts/cra_scope_classifier.py` | **MIT** |
| Fuente de interpretación | [`orcwg/cra-hub`](https://github.com/orcwg/cra-hub) `faq/stewards/**` | **CC-BY-4.0** (cita, **no incorporar como código**) |
| Lista de obligaciones del custodio | [`ossf/wg-globalcyberpolicy`](https://github.com/ossf/wg-globalcyberpolicy) | **Apache-2.0** |

**Wiring:**
1. **Enumera, no adivines.** Un clon parcial por repositorio y `git ls-tree` da el índice de nombres
   sin descargar contenidos. 🔴 **No sondees grafías de fichero con `curl`:** en este pase, catorce
   conjeturas sobre `AvaloniaUI/Avalonia` dieron `404` y la buena era `licence.md`.
2. **Para cada artefacto publicado, en este orden:** ¿se pone en el mercado (se monetiza)? → **es
   fabricante**, art. 13, y el reloj de notificación es **11 sep 2026**. ¿No se monetiza pero la
   organización lo sostiene sistemáticamente y asegura su viabilidad? → **es custodio**, art. 24, y
   el reloj es **11 dic 2027**. ¿Sólo se aloja? → **ninguno de los dos**.
3. **Separa las ediciones.** Comunitaria gratuita + *enterprise* de pago sobre el mismo código =
   **custodio de una y fabricante de la otra**, con dos reloj distintos sobre el mismo repositorio.
4. **Marca el límite de la forma jurídica.** Si quien sostiene el proyecto es **una persona física**,
   no hay custodio posible: o está fuera, o —si monetiza— es fabricante con las obligaciones
   completas. Una sociedad unipersonal **sí** puede serlo.
5. **Entregable:** una tabla `(repositorio, artefacto, edición, rol, artículo, fecha de deber,
   evidencia)`. Una fila por artefacto. **Nunca una fila por cliente.**

🔴 **Lo que esta receta NO puede prometer:** la Comisión **no ha aclarado** qué cuenta como *legal
person* a efectos del art. 3(14) (`pending-guidance/legal-person-definition`, **🛑 Pending
Guidance**). Los casos de **grupos de mantenedores sin personalidad jurídica** quedan sin respuesta
y se entregan como tales.

---

## Receta 180 — El expediente de conducta del custodio: lo que sustituye al certificado que no existe

**For:** un cliente que ya sabe que es custodio de algún proyecto y pregunta *«¿cómo lo
acredito?»*. La respuesta incómoda es que **no hay nada que acreditar ante nadie**, y por eso el
entregable es distinto de todo lo demás de este plano.

**El hecho que la determina:** no hay registro, no hay designación, no hay alta y no hay baja
voluntaria. Lo único que la organización decide es **su propósito**, y el propósito *«shown by what
the organisation then does, not a declaration»*. ⇒ **El artefacto no es un certificado: es un
expediente de lo hecho.**

| Capa | Componente | Licencia |
|-------|-----------|---------|
| Política de ciberseguridad del art. 24(1) | plantilla propia, cotejada contra `orcwg/cra-hub` `faq/stewards/duties/policy-content` | **CC-BY-4.0** (cotejo) |
| Declaración pública del rol | `SECURITY.md` del propio repositorio — **el fichero canónico de facto: 7 de 12 proyectos medidos** | la del repo |
| Buzón nominal | dirección dedicada, al modo de `cra-steward@<dominio>` de [`ansible/awx`](https://github.com/ansible/awx) | — |
| Canal de vulnerabilidades | [`ossf/wg-globalcyberpolicy`](https://github.com/ossf/wg-globalcyberpolicy) (lista de obligaciones) | **Apache-2.0** |
| Plataforma de notificación | registro en la *single reporting platform* **sólo cuando haya algo que notificar**, pero **cuentas EU Login creadas antes** | — |

**Wiring:**
1. Redacta la **política del art. 24(1)** y publícala donde se pueda leer sin pedir permiso.
2. Pon la declaración de rol en **`SECURITY.md`**, nombrando **el *legal person*, el artículo y el
   proyecto concreto**. El modelo medido más completo es el de `ansible/awx` (*«stewarded by Red Hat,
   Inc., an open-source software steward as defined in Article 3(14)»* + buzón); el modelo más fino
   es el de `AvaloniaUI/Avalonia`, que además declara **en negativo** que el software *«is not placed
   on the market within the meaning of the…CRA»*, que es justo el test del `point 74`.
3. Abre el **buzón nominal** y conéctalo a alguien, no a un alias muerto.
4. **Deja rastro de las decisiones de sostenimiento** (gobierno, infraestructura, recursos de
   ingeniería): son las cuatro formas de soporte que la guía reconoce (`point 75`) y son lo que se
   enseña cuando alguien pregunta por el propósito.
5. Crea las cuentas **EU Login** ahora; el registro en la plataforma se hace al notificar.

🔴 **Decirlo en la primera página del entregable:** publicar un `SECURITY.md` que diga *«somos
custodio»* **no constituye el rol** —*«A project calling a foundation its steward doesn't make it
one»*— y publicarlo **eligiendo la casilla equivocada a favor propio** es el riesgo real, no la
omisión. Un mantenedor individual que se declare custodio se ha declarado **fuera de la única
casilla que podría protegerle**.

---

## Receta 181 — La revisión de reloj: media tarde, una página, y el cliente comprueba el defecto él mismo

**For:** entrada comercial. Es la oferta más barata de colocar de este plano porque el defecto que
busca **es sistemático, tiene dirección conocida y es verificable por el cliente en cinco minutos**.

**El defecto:** hay dos fechas —**11 sep 2026** para la notificación del **fabricante** y **11 dic
2027** para las obligaciones del **custodio**— y la primera se está aplicando al segundo. Medido de
primera mano en este pase: `thelia/thelia` lo escribe así en su propio documento de respuesta a
incidentes de la CRA, y el canal secundario repite la misma conflación. **Siempre adelanta el reloj,
nunca lo atrasa**, porque la fecha de los fabricantes es la que circula.

| Capa | Componente | Licencia |
|-------|-----------|---------|
| Clasificador determinista | `cra_scope_classifier.py` en [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) — 22.242 B, `sha256₁₂ 2d29903f20a5`, *stdlib only, no network* | **MIT** |
| Referencia de fechas | `orcwg/cra-hub` `faq/stewards/duties/start-date` y `faq/cra-itself/timeline` | **CC-BY-4.0** |
| Localización del defecto | `gh api search/code` con `"open-source software steward"` entrecomillada | — |

**Wiring:**
1. Localiza en el repositorio del cliente **toda mención del régimen** (`SECURITY.md`, `docs/`,
   `ROADMAP.md`: las tres ubicaciones medidas).
2. Clasifica cada artefacto con la `Receta 179`.
3. **Cruza rol contra fecha.** Rol custodio con fecha de septiembre de 2026 = defecto. Rol
   fabricante con fecha de diciembre de 2027 = defecto **en la dirección peligrosa**.
4. Entrega **una página** por proyecto: rol, artículo, fecha correcta, cita de la fuente y el
   `diff` propuesto sobre el fichero.

🥇 **Por qué cierra bien con lo que esta página ya decía.** El cierre de la `Receta 178` sostenía que
hay *«ontologías del quién y ninguna calculadora del cuánto»*. **Sigue siendo cierto** —nadie ha
escrito la calculadora de la multa— pero este pase encontró lo que faltaba en medio: **un
clasificador del QUÉ RÉGIMEN**, determinista y MIT. ⇒ 📌 **La ley `T388` de `energy` se afina: el
software abierto de cumplimiento nace donde el deber obliga a producir un artefacto, y por eso hay
clasificador (el rol decide qué artefacto debes) y no hay calculadora (la multa no obliga a producir
nada).**

🔴 **Y el límite, en la misma línea: `0 de 14` artefactos de este pase se EJECUTARON.** El
clasificador se leyó por bytes; su comportamiento real está **sin medir** (`G59-7`), y la primera
tarea de quien venda esta receta es correrlo contra sus propios *fixtures*.

## Receta 182 — **El inventario (organización, proyecto, versión): el esquema mínimo sobre el que se puede escribir un rol, una fecha y un deber**

**Problema que resuelve.** El cliente tiene una tabla con *«rol: custodio»* y *«fecha: 2026-09-11»*
por empresa. **Las dos celdas publican datos que no existen**: el rol es del par *(organización,
proyecto)* (pase 59) y el reloj también (pase 60, `stewards/start-date`), y la obligación sobre
versiones obsoletas es de la **versión** (`stewards/obsolete-versions`).

**Piezas, todas verificadas el 2026-12-22 por `search/repositories` y/o bytes:**

| Pieza | Repo | Licencia | Papel |
| --- | --- | --- | --- |
| Esquema del estado | [ossf/security-insights-spec](https://github.com/ossf/security-insights-spec) | 🔴 **Community Specification License 1.0** | `spec/schema.cue:362` da el enum `status` de 8 valores |
| Fechas de fin de vida | [endoflife-date/endoflife.date](https://github.com/endoflife-date/endoflife.date) | **MIT** | fin de soporte por producto y versión, legible por máquina |
| Medición de conducta | [ossf/scorecard](https://github.com/ossf/scorecard) | **Apache-2.0** | el control `Maintained` calcula actividad real del repo |
| Vulnerabilidad | [ossf/osv-schema](https://github.com/ossf/osv-schema) | **Apache-2.0** | lo que el custodio sí reporta mientras lo es |
| Articulado | [orcwg/cra-hub](https://github.com/orcwg/cra-hub) | 🔴 **CC-BY-4.0** | la FAQ que justifica cada campo *(cita la norma, no la es)* |
| Orquestación | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | **MIT** | el grafo que recorre la cartera y rellena la terna |

**Cómo se cablea.**

1. **Enumera, no adivines** (`60-L1`): `git clone --filter=blob:none` + `git ls-tree -r HEAD` sobre
   cada repo de la cartera. **Nunca** `search/code` con un token con forma de ruta.
2. Por cada repo, lee por bytes `SECURITY-INSIGHTS.yml` / `SECURITY.md` y extrae `status`. **Si no
   existe, el valor NO es `active`: es `undeclared`**, y ésa es la fila que se vende.
3. Cruza con `endoflife.date` por producto+versión para las versiones que el cliente **publica**.
4. Corre `scorecard` sólo para el control `Maintained` y **compara la conducta medida con el
   `status` declarado**. 🥇 **La discrepancia entre los dos es el entregable**: un repo `active`
   con `Maintained` bajo es una declaración que la conducta no sostiene — y es exactamente lo que la
   guía mira (*«ceases to provide systematic support on a sustained basis»*).
5. Resuelve el nombre canónico **cruzando los dos canales** (`60-L4`): `git ls-remote` prueba que
   vive, `search/repositories` da el canónico. **Mismo recuento de `refs` en dos nombres = mismo
   objeto git**, que es prueba de identidad sin leer bytes.

**Entregable:** una tabla `(organización, proyecto, versión) → (rol, status, fecha de inicio del
deber, fecha de fin de vida, conducta medida)`, más la lista de discrepancias. **Dos días.**

## Receta 183 — **El expediente de cese: cómo se deja de ser custodio dejando constancia, cuando no hay nadie a quien notificárselo**

**Problema que resuelve.** El cliente quiere soltar un proyecto open source que sostiene. Pregunta
cuánto tiempo sigue expuesto. **Respuesta medida: cero** —*«A steward has none [no support period]:
its obligations last as long as it sustains the project and end when it stops»*
(`stewards/old-projects`)—. **Pero no hay padrón donde darse de baja** (`stewards/registration`:
*«no registration, declaration or listing… Nobody designates stewards either»*) y el único registro,
la SRP de ENISA, **es de evento**: sólo apareces cuando reportas. ⇒ **Sin un acto datable creado a
propósito, un cese es indistinguible de un abandono.**

**La receta es crear ese acto datable**, que es lo único que la guía pide (*«communicate clearly the
change in its status»* → *«say so where the project's users will see it»*):

1. **Fija el umbral en contrato antes de nada.** La norma no da cifra (ver `intel/trends.md` `## 32`).
   El único disponible en el plano es **6 meses sin actividad** (`security-insights-spec`,
   `docs/GOVERNANCE.md:88`, estado `Emeritus`). **Se cita como lo que es: gobernanza de un proyecto,
   no norma.**
2. **Declara en el árbol, que es donde el usuario mira:** `status: inactive` (o `abandoned`,
   `unsupported`, `moved`, `suspended` — el enum tiene ocho valores y **cinco son formas de haberse
   ido**) en `SECURITY-INSIGHTS.yml`, más una línea fechada en `SECURITY.md`. **20 ficheros del
   índice ya lo hacen en prosa** (`pac4j/pac4j`, `nilsteampassnet/TeamPass`,
   `mongodb/mongo-bi-connector-odbc-driver` entre ellos); **el valor de hacerlo en YAML es que una
   máquina aguas abajo lo lee.**
3. **Declara el fin de vida POR VERSIÓN**, no sólo del proyecto: es la declaración que **define el
   perímetro** del deber de reportar (`stewards/obsolete-versions`).
4. **Archiva el repositorio** (bandera de GitHub) como señal redundante y datable.
5. **Separa, por escrito, lo que no se extingue:** el cese **no borra** la responsabilidad por
   incumplimientos cometidos mientras era activo (`[[stewards/penalties]]`). Decirlo protege la
   propuesta de prometer de más.

🔴 **Trampa que esta receta evita y que vale dinero:** *«meto el proyecto en una fundación y me
quito el deber»* **no funciona**. *«A steward's obligations are its own, not a project's obligations
handed to someone else… there is nothing for a steward to take over»*
(`maintainers/scope/hand-to-steward`). La fundación **constituye su propio deber por su propia
conducta**; el tuyo se extingue **por dejar de sostener, no por haber entregado**. Y si monetizas,
eres **fabricante**, y eso **nadie** te lo puede asumir.

**Entregable:** una página por proyecto, fechada, publicada en el árbol. **Media tarde.**

## Receta 184 — **La revisión del contrato de soporte extendido: dónde un acuerdo rutinario convierte al proveedor en FABRICANTE**

**Problema que resuelve.** Es el riesgo con consecuencia comercial más directa de las 34 puertas, y
casi nadie lo ha mirado. Literal, `stewards/obsolete-versions`: **«Selling security updates for an
obsolete version is monetising it. That makes the seller the version's manufacturer»**
(`CRA-GUIDANCE point 57`).

⇒ **El contrato clásico de LTS / soporte extendido sobre una versión abandonada de open source
reclasifica al proveedor de CUSTODIO a FABRICANTE de esa versión** — con el régimen del fabricante
entero encima (marcado CE, requisitos esenciales, periodo de soporte declarado del art. 13(19),
reporte desde el **11 sep 2026** y no desde el 11 dic 2027) **y sin la exención de multa que el
custodio sí tiene** (art. 64(10)(b), medido en el pase 58).

**Cómo se ejecuta, sobre papel que el cliente ya tiene:**

1. **Lista todo contrato en el que el cliente COBRA por actualizaciones de software que no fabrica.**
   Soporte extendido, LTS, parches de seguridad sobre una versión congelada, mantenimiento de un
   *fork* interno vendido al cliente final.
2. **Por cada uno, decide la terna** `(organización, proyecto, versión)` con la Receta 182 y marca si
   esa versión está **declarada fin de vida por el proyecto upstream** (es decir: si upstream ya la
   soltó, el que cobra por parcharla **es el fabricante**).
3. **Compara las dos fechas**: 11 sep 2026 (fabricante) vs 11 dic 2027 (custodio). **El error tiene
   dirección constante** —ver `intel/trends.md` `## 30.`—: quien se cree custodio y es fabricante
   **llega quince meses tarde**.
4. **Verifica el nombre canónico del upstream antes de escribir nada** (`60-L4`): este pase encontró
   **tres** repositorios publicados bajo nombre no canónico, uno de ellos con **cambio de licencia a
   AGPL-3.0** (`ever-co/ever-gauzy` → `ever-co/gauzy`), y **un espejo de la Apache Software
   Foundation parado desde 2020** (`apache/ofbiz` frente a `apache/ofbiz-framework`).
5. **Entregable:** matriz contrato → rol → fecha → exposición, con las reclasificaciones marcadas en
   rojo y la recomendación por contrato (renegociar, dejar de cobrar por el parche, o asumir el
   régimen de fabricante conscientemente).

🔴 **Límite declarado, igual que en las dos recetas anteriores: `0 de 8` artefactos de este pase se
EJECUTARON** (`2060-G2`, quinto pase con esta deuda). Todo se leyó por bytes; `ossf/si-tooling`
**no se corrió**. **La primera tarea de quien venda estas recetas es correr el validador contra sus
propios *fixtures*.**

## Receta 185 — **El inventario de bifurcaciones internas: de `git ls-tree` a un `FORK.yaml` poblado**

**Para quién.** Cualquier cliente enterprise que haya bifurcado una plataforma base (ERP, CRM, BPM)
para meterle lo que el upstream no acepta. Es, por el propio motivo que el estándar declara,
*«a certain feature … that can't be integrated into the upstream project for business reasons»*.

**Qué se compone, con nombre y licencia.**

| Pieza | Repo / artefacto | Licencia | Papel |
| --- | --- | --- | --- |
| Enumeración del árbol | `git ls-tree -r` (git) | GPL-2.0 (herramienta, no se redistribuye) | **Nunca `search/code`**: no indexa forks (`61-L6`) y `filename:` está tokenizado (`61-L7`) |
| Formato de la declaración | [SAP/fork-metadata-standard](https://github.com/SAP/fork-metadata-standard) | **Apache-2.0** | `FORK.yaml` en la raíz del fork o en el subdirectorio del componente vendorizado |
| Linaje en el SBOM | [CycloneDX/specification](https://github.com/CycloneDX/specification) | **Apache-2.0** | `component.pedigree.ancestors` / `descendants` / `commits` / `patches` |
| Generación del SBOM | [anchore/syft](https://github.com/anchore/syft) | **Apache-2.0** | produce el documento donde el `pedigree` viaja |
| Estado declarado | [ossf/security-insights](https://github.com/ossf/security-insights) | **CSL-1.0 + MIT** | `#Repository.status`, 8 valores |
| Clasificador del sujeto | `compose/code/p61-custodio-de-la-bifurcacion/linaje.py` | propio | decide si un fichero de custodia habla **de este** repositorio o **del padre** |

**Cómo se cablea.**

1. `git ls-tree -r HEAD` sobre cada repositorio interno → lista de rutas. **Enumerar, no adivinar.**
2. Para cada fichero de custodia encontrado, `linaje.sujeto_de_la_declaracion(repo, doc)`. **Todo lo
   que devuelva `ajeno` es una declaración del padre atribuida al hijo** — y es el hallazgo que
   justifica el proyecto ante el cliente en la primera reunión.
3. Rellenar `FORK.yaml`: `upstream_project` (repo, rama, SPDX, autores, `purl`) y `details`
   (`purpose`, `changes`, `created`). 🔴 **En `maintainer` poner una PERSONA JURÍDICA**, no la
   persona física del ejemplo del estándar: la CRA exige *«a legal person»* ([[CRA Article 3(14)]]).
   **Es la corrección que convierte un artefacto conforme al estándar en un artefacto conforme a la
   norma**, y es gratis.
4. `syft` → SBOM CycloneDX, con `pedigree.ancestors` apuntando al upstream y `commits`/`patches`
   documentando la desviación.
5. `upstream_sync.last_sync` **automatizado desde el propio flujo de CI de sincronización** — si el
   cliente ya tiene un `sync_fork.yaml` (y 20 de 20 repos medidos en el corpus lo tienen), **el dato
   ya existe y sólo hay que publicarlo**.

**Qué entrega.** Un inventario `(repositorio, upstream, última sincronización, rol regulatorio)` y,
por cada fila, el `FORK.yaml` y el `pedigree`. **Media jornada por repositorio.** Se vende como
preparación del **11-dic-2027** en EMEA y como **diferenciación** en NA, donde el único disparador
por modificación (M-22-18) **fue derogado el 23-ene-2026**.

## Receta 186 — **La cadena `fork → pedigree → SBOM → Artículo 13`, que existe entera y que no recorre ningún producto**

**La tesis.** Las cuatro piezas están publicadas, todas permisivas o de especificación abierta, y
**ninguna referencia a la siguiente**:

```
FORK.yaml (FMS, Apache-2.0)            ← quién bifurcó, de qué, cuándo, y quién lo mantiene
        ↓  [no hay puente publicado]
pedigree (CycloneDX, Apache-2.0)       ← ancestors / descendants / commits / patches
        ↓  syft, Apache-2.0
SBOM del producto
        ↓
CRA Articulo 13(5), 13(8)              ← deber del FABRICANTE, 11-dic-2027, con multa
```

**Dónde está el trabajo real: el puente.** FMS escribe `upstream_project.purl` **obligatorio** y
`upstream_sync.purl` (el del propio fork) **opcional** — ⇒ 🔴 **el artefacto que de verdad se
embarca es el menos identificable de los dos, por diseño**. Un conversor
`FORK.yaml → component.pedigree` de **menos de cien líneas** cierra el hueco, y hoy no existe en
ningún repositorio medido.

**Entregable.** El conversor + el *pipeline* de CI que lo corre en cada sincronización. **Es IP
pequeña, es de Globant, y se apoya íntegramente en Apache-2.0** — compatible con cualquier
plataforma base, incluidas las copyleft, porque **no toca el código de la base: anota su
procedencia**.

## Receta 187 — **La tabla de equivalencias entre los dos vocabularios de abandono (la pieza que nadie ha publicado)**

**El problema, medido en código.** Los dos esquemas publicados que modelan si alguien sigue
sosteniendo un proyecto **comparten UN token**:

```python
SI_STATUS  = ("active","abandoned","concept","inactive","moved","suspended","unsupported","WIP")
FMS_STATUS = ("actively-synchronized","one-time-fork","abandoned")
set(SI_STATUS) & set(FMS_STATUS)   # -> {'abandoned'}
```

(`compose/code/p61-custodio-de-la-bifurcacion/linaje.py`, suite en verde.) Y el de Security Insights
**no es suyo**: viene de `repostatus.org` ([jantman/repostatus.org](https://github.com/jantman/repostatus.org),
★194, **CC-BY-SA-4.0** — ⚠️ *share-alike*, que condiciona cómo se redistribuye una tabla derivada).

**La receta.** Publicar una tabla de equivalencias `FMS ↔ Security Insights ↔ repostatus` con una
columna de **pérdida semántica declarada** (`one-time-fork` no tiene equivalente en los 8 valores;
`moved` y `unsupported` no lo tienen en los 3). **No se inventa la equivalencia que falta: se
declara el hueco**, que es la única forma de que un auditor pueda usarla.

**Por qué importa ahora.** Cualquier producto de cumplimiento que lea las dos fuentes —y tendrá que
leerlas, porque una describe el repositorio y la otra la bifurcación— **necesita esta tabla antes de
la primera línea de código**. Es media jornada de trabajo, y **el artefacto resultante es citable**:
convierte a Globant en la referencia de un empalme que los dos consorcios dejaron sin hacer.

## Receta 188 — **El inventario del componente vendorizado y modificado, copiando el ÚNICO ejemplo poblado que existe**

**Para quién:** cualquier cliente enterprise con un monorepo y un directorio `third-party/`,
`vendor/`, `external/` o `addons/`. **Coste:** una tarde. **Es el entregable de día uno de la
Puerta 36.**

El patrón no se inventa: **se copia de [defenseunicorns/aster](https://github.com/defenseunicorns/aster)**
(Apache-2.0, ★6), el único `pedigree` poblado del corpus abierto, leído por bytes en este pase.

1. **Enumerar el árbol, no adivinarlo.** `git ls-tree -r --name-only HEAD | grep -E '^(third-party|vendor|external|addons)/'`.
   🔴 **No usar `search/code` ni `filename:`**: el primero no ve subdirectorios vendorizados, el
   segundo está tokenizado (`61-L7`, reconfirmado hoy).
2. **Generar el SBOM base** con [anchore/syft](https://github.com/anchore/syft) (Apache-2.0, 10.110 ★)
   en formato CycloneDX: `syft dir:. -o cyclonedx-json`.
3. **Poblar `pedigree` por cada copia modificada**, con la convención de `aster`:
   - el `purl` del componente lleva **`?download_url=file://<ruta relativa real>`**;
   - **`pedigree.ancestors[]`** lleva el `purl` upstream **con `hashes`**, para que el antepasado sea
     verificable;
   - la modificación se marca **en la versión** (`0.8.2-<sufijo-de-tu-org>`), porque el formato no
     tiene campo obligatorio para ella.
4. **Validar y puntuar.** [CycloneDX/cyclonedx-cli](https://github.com/CycloneDX/cyclonedx-cli)
   (Apache-2.0) valida el esquema; [interlynk-io/sbomqs](https://github.com/interlynk-io/sbomqs)
   (Apache-2.0, 336 ★) **puntúa si el `pedigree` está poblado o vacío** — es el control que impide
   entregar un SBOM que pasa el esquema y no dice nada.
5. **Persistir** en [DependencyTrack/dependency-track](https://github.com/DependencyTrack/dependency-track)
   (Apache-2.0, 4.653 ★), **el único de la cadena que conserva el `pedigree` entre entregas.**

⚠️ **No usar `renovatebot/renovate` en esta cadena si el entregable se empaqueta: es AGPL-3.0.**

## Receta 189 — **La puerta de «modificación sustancial» del CRA, como control de CI**

**Para quién:** cliente EMEA que vende, o monetiza, software con componentes abiertos parcheados.
**Dispara:** CRA — notificación desde **11-09-2026**, grueso desde **11-12-2027**.

El criterio de la Comisión es que una modificación es sustancial cuando **cambia el nivel de riesgo
de ciberseguridad de un modo que el fabricante no previó en su evaluación inicial**. Eso es
auditable si —y sólo si— el parche está declarado.

1. **Declarar el vendorizado en YAML versionado** con
   [carvel-dev/vendir](https://github.com/carvel-dev/vendir) (Apache-2.0, 420 ★): `vendir.yml` fija
   origen, versión y *checksum* de cada directorio vendorizado. **Deja de ser «una carpeta que
   alguien copió».**
2. **Hacer el parche reproducible** con [google/copybara](https://github.com/google/copybara)
   (Apache-2.0, 3.985 ★) en vez de ediciones a mano: la transformación queda como código.
3. **Diff contra el antepasado en cada PR**: si cambia un fichero bajo `third-party/`, el control
   exige que el PR actualice `pedigree.patches[]` **y** adjunte una frase de evaluación de riesgo.
4. **Atestar quién lo hizo** con [in-toto/attestation](https://github.com/in-toto/attestation)
   (**Apache-2.0 leída por bytes**, la API dice `NOASSERTION`) **firmada con
   [sigstore/cosign](https://github.com/sigstore/cosign)** (Apache-2.0, 6.561 ★). 🥇 **Este paso es
   el único de toda la cadena que responde «QUIÉN»**, y por eso es el que no se puede saltar: de 17
   herramientas del plano, **2 nombran un actor**.

## Receta 190 — **El informe que va HACIA ARRIBA: notificar la vulnerabilidad al mantenedor upstream**

**Para quién:** todo fabricante CRA que integre componentes abiertos. **Es la obligación que ninguna
de las 35 puertas anteriores de esta KB había visto, porque corre en dirección contraria:** el CRA
obliga al fabricante que integra FOSS a **reportar vulnerabilidades a los mantenedores**, no sólo al
regulador ni al cliente.

1. **Detectar** con [google/osv-scanner](https://github.com/google/osv-scanner) (Apache-2.0, 11.856 ★)
   o [anchore/grype](https://github.com/anchore/grype) (Apache-2.0, 13.520 ★) sobre el SBOM de la
   Receta 188.
2. **Resolver a QUIÉN notificar.** 🔴 **Aquí se rompe la cadena y hay que decirlo al cliente:** el
   `pedigree` nombra el componente antepasado, **no a su mantenedor**. El puente es
   `SECURITY.md`/`security-insights.yml` del upstream (el sustrato del **pase 59**), y
   **`SAP/fork-metadata-standard` es el único artefacto que obliga a nombrar un mantenedor — con el
   tipo jurídico equivocado, y con adopción medida en CERO** (pase 61, reconfirmado hoy).
3. **Construir el grafo** con [guacsec/guac](https://github.com/guacsec/guac) (Apache-2.0, 1.594 ★),
   que une SBOM + atestaciones + vulnerabilidades y es lo más cerca que hay de «de mi binario al
   mantenedor de su antepasado».
4. **Entregable honesto:** la lista de componentes vendorizados **cuyo mantenedor no es
   determinable por ningún canal abierto**. Esa lista es, hoy, el riesgo CRA no mitigable del
   cliente — y **nombrarla vale más que fingir que la cadena cierra.**
## Receta 191 — **Rellenar `security-contact` en el SBOM que el cliente ya genera (la pieza más barata de la Puerta 37)**

**El hueco:** el cliente ya emite SBOMs con `syft`, `cdxgen` o `trivy`, y **ninguno rellena
`security-contact`**, aunque los tres llevan el campo en su copia del esquema.

**Ingredientes, todos verificados en este pase:**
- [anchore/syft](https://github.com/anchore/syft) **Apache-2.0**, ★10.110 — genera el CycloneDX.
- [CycloneDX/specification](https://github.com/CycloneDX/specification) **Apache-2.0**, 11.341 B —
  el enum de 43 tipos y la definición normativa de `security-contact`.
- [interlynk-io/sbomqs](https://github.com/interlynk-io/sbomqs) **Apache-2.0** — **el juez**: ya sabe
  puntuar si un SBOM nombra contacto. Se usa como *gate*, no hay que escribirlo.
- [CycloneDX/cyclonedx-go](https://github.com/CycloneDX/cyclonedx-go) **Apache-2.0**, ★124 — para el
  post-procesado en Go.

**El cableado:**
1. `syft` produce el BOM del monorepo del cliente.
2. Un post-procesador en Go (**IP de Globant, MIT**) recorre `components[]` y, por cada componente
   de tercero, resuelve el contacto en este orden: **(a)** `.well-known/security.txt` del dominio del
   proyecto, **(b)** `SECURITY.md` del repositorio —**resolviendo la rama con
   `git ls-remote --symref HEAD`, nunca adivinando `main`** (`63-L2`)—, **(c)** el README
   (`63-L3`), **(d)** marcar `UNRESOLVED`.
3. Escribe `externalReferences[{type: "security-contact", url: ...}]`.
4. `sbomqs` corre en CI y **falla la build** si la proporción de `UNRESOLVED` sube de un umbral.

**Lo que entrega el día uno:** la lista de componentes vendorizados **para los que el cliente no
sabría a quién avisar**. Medido hoy, eso es ~**15 % de una muestra de 20 componentes reales** — y
son los de más uso (`openssl`, `libpng`, `libyaml`).

## Receta 192 — **El `UNRESOLVED` como entregable: el informe de destinatarios que falta, por capas**

**La idea:** no vender «cumplimiento CRA». Vender **una tabla de tres columnas** que el cliente no
tiene: *componente · a quién se le avisa · por qué canal*. Lo medido en este pase dice que el
resultado no es binario sino **de cuatro clases**, y la clase decide el coste:

| Clase | Qué publica el upstream | Ejemplos medidos hoy | Coste de avisar |
| --- | --- | --- | --- |
| **Dirección** | `mailto:` o proceso propio | `curl`, `libexpat`, `wolfssl`, `c-ares`, `mbedtls` | bajo, automatizable |
| **Un salto más** | markdown de **otro repositorio** | `grpc/grpc` → `grpc/proposal` | medio, hay que seguirlo |
| **Plataforma ajena** | acortador o programa de recompensas | `google/brotli` (`g.co/vulnz`), `facebook/zstd` (`facebook.com/whitehat`) | medio, con T&C de un tercero |
| 🔴 **Un botón** | una función de la interfaz de GitHub | `madler/zlib` | **alto: inaccesible si vendorizaste el tarball** |

**Por qué la cuarta clase es la cara:** zlib se vendoriza **como tarball** en la inmensa mayoría de
los casos. La copia del cliente **no tiene contexto de repositorio**, así que el «destinatario» que
la norma exige **no existe desde donde el cliente está parado**. El entregable es precisamente esa
lista.

**Ingredientes:** el censo de `## 🏭 El censo del DESTINATARIO` de `verticals/solutions.md` como
corpus de arranque, y [google/oss-vulnerability-guide](https://github.com/google/oss-vulnerability-guide)
(**CC-BY-4.0**, ★145) como guía de redacción del aviso.

## Receta 193 — **El emisor CSAF que falta: convertir el aviso ascendente en un documento, no en un correo**

**El hueco medido:** de 13 artefactos de la capa alta, **cuatro ESCRIBEN** un aviso —y los cuatro lo
escriben **para el regulador o para el público**. **Ninguno para el mantenedor.**

**Ingredientes:**
- [gocsaf/csaf](https://github.com/gocsaf/csaf) **Apache-2.0** (leída por bytes en
  `LICENSE-Apache-2.0.txt`), ★75, del **BSI alemán** — implementación de referencia en Go:
  *trusted provider*, agregador y validador.
- [BSI-Bund/secvisogram](https://github.com/BSI-Bund/secvisogram) **Apache-2.0**, ★34 — el editor
  donde un humano redacta el documento.
- [oasis-tcs/csaf](https://github.com/oasis-tcs/csaf) — el estándar (ISO/IEC, mayo 2025).
- [openvex/spec](https://github.com/openvex/spec) **CC0-1.0**, ★207 — para la respuesta
  *«no explotable»*, que es lo que el fabricante manda **hacia abajo** el mismo día.

**El cableado:** `secvisogram` redacta → `gocsaf/csaf` valida y publica como *trusted provider* →
un conector (**IP de Globant, MIT**) toma el `security-contact` de la Receta 191 y **entrega el
documento al mantenedor por el canal de su clase** (correo, formulario, plataforma). El mismo
hallazgo se publica hacia abajo en **OpenVEX**.

🔴 **Lo que NO hay que usar:** [l3montree-dev/devguard](https://github.com/l3montree-dev/devguard)
(★251) parece el encaje perfecto y es **AGPL-3.0** leída por bytes (DEP5, 34.947 B) pese al
`NOASSERTION` de la API. **No es empaquetable en un entregable de cliente.**

## Receta 194 — **Atribuir el coste del arreglo upstream sin contaminar el producto con copyleft**

**El problema del cliente:** el art. 13(6) le obliga a entregar arreglos upstream y nadie le paga;
quiere saber **a qué componentes y a qué mantenedores** dirigir un presupuesto finito, y necesita que
esa capacidad viva **dentro** de su producto.

**La trampa medida este pase:** las dos únicas piezas que *reparten dinero* son
`drips-network/app` (**GPL-3.0**) y `ecosyste-ms/funds` (**AGPL-3.0**). **Embeberlas obliga a abrir
el producto.** Todo lo demás del plano es permisivo. La receta se construye entera con la mitad
permisiva y deja la de pago **fuera del proceso**.

**El cableado:**

1. **Inventario** — SBOM con [`CycloneDX/specification`](https://github.com/CycloneDX/specification)
   (**Apache-2.0**, ★597) como formato; el cliente ya lo genera.
2. **Priorización** — [`ossf/criticality_score`](https://github.com/ossf/criticality_score)
   (**Apache-2.0**, ★1.503) puntúa cada dependencia del SBOM. Es el insumo natural del reparto y
   **no reparte nada**, que es justo lo que lo hace embebible.
3. **Salud** — [`ossf/scorecard`](https://github.com/ossf/scorecard) (**Apache-2.0**, ★5.957) añade
   señales de mantenimiento; cruzar `criticality` alta × `scorecard` baja da la lista corta.
4. **¿A quién se le paga?** — [`funding-manifest/go-funding-json`](https://github.com/funding-manifest/go-funding-json)
   (**MIT**, ★14) parsea y valida el `funding.json` de cada proyecto de la lista corta. **Es la única
   pieza permisiva del lado del dinero.** Para descubrimiento, consultar
   [`funding-manifest/dir`](https://github.com/funding-manifest/dir) (AGPL-3.0, ★36) **como servicio
   HTTP externo, sin enlazarlo**.
5. **Ejecución del pago** — `drips` o `ecosyste.ms/funds` **como sistemas de terceros, vía API**. El
   entregable de Globant termina en la **orden de pago**, no en el motor de pago.

**Entregable:** un informe ordenado *componente → criticidad → salud → destinatario de pago
resuelto → `UNRESOLVED`*, con la columna `UNRESOLVED` como primera clase (la mayoría de proyectos no
publica `funding.json`: el token entero devuelve **27** repositorios en todo GitHub).

## Receta 195 — **El expediente del art. 13(6), con el tercer estado dentro del esquema**

**Qué entrega:** el dossier que demuestra que el fabricante avisó a quien debía, con cada
destinatario resuelto o **declarado inalcanzable**, que es el campo que todas las implementaciones
omiten.

**El cableado:**

1. **Destinatario declarado** — campo de contacto de seguridad en **CycloneDX** (Apache-2.0),
   poblado para cada componente vendorizado (continúa la Receta 191).
2. **Canal publicado** — sonda `/.well-known/security.txt` del dominio del proyecto (RFC 9116;
   [`securitytxt/security-txt`](https://github.com/securitytxt/security-txt), ★1.892, ⚠️ **cuyo
   `LICENSE` de 270 B es un puntero a los términos IPR del IETF, no una concesión de software** — se
   usa la **especificación**, no se redistribuye el repositorio).
3. 🔴 **El tercer estado, obligatorio** (`E64-L3`) — cada sonda escribe `OK` / `NO_CONTACT` /
   **`UNREACHABLE`**. Sin esa tercera celda el expediente afirma *«este proyecto no publica
   contacto»* cuando lo que pasó es que **la red del que mide no llegó**. Medido hoy: **15 de 20
   dominios** cayeron en `UNREACHABLE` y la lectura ingenua habría sido «1 de 10 publica contacto»,
   cuando entre los alcanzados es **2 de 2**.
4. **Identidad del fallo** — [`ossf/osv-schema`](https://github.com/ossf/osv-schema)
   (**Apache-2.0**, ★281) para que el aviso lleve identificador estable.
5. **Gobernanza de la cadena** — [`ossf/s2c2f`](https://github.com/ossf/s2c2f) (★248) como marco.
   ⚠️ **Licencia mixta leída por bytes: Community Specification License 1.0 para la especificación +
   MIT para el código de muestra, y la CSL PREVALECE en caso de conflicto.** Reutilizar el *código*
   es libre; **copiar el articulado a un entregable de cliente arrastra la CSL-1.0**.

## Receta 196 — **La puerta de censo de licencias que no miente: `symref` primero, ruta después, README al final**

**Por qué existe:** este pase declaró 404 la licencia de **Odoo, ERPNext y OFBiz el mismo día** con
una sonda razonable. Las tres tienen la concesión publicada. **La ausencia era del censo.**

**El orden exacto, y los tres ejes son independientes:**

```bash
# EJE 1 — LA RAMA (63-L2). Primera sonda, siempre. Cuesta una llamada.
B=$(git ls-remote --symref "https://github.com/$R" HEAD | awk '/^ref:/{print $2}' | sed 's#refs/heads/##')
# medido hoy: odoo/odoo -> 20.0 | frappe/erpnext -> develop | apache/ofbiz -> trunk

# EJE 2 — LA RUTA (51-L5 / 64-L3). Enumerar SOBRE ESA rama, no sobre main.
for P in LICENSE LICENSE.md LICENSE.txt license.txt COPYING licenses/*; do ... done
# medido hoy: frappe/erpnext necesitó CAMBIAR LOS DOS EJES -> license.txt@develop (35.149 B)

# EJE 3 — EL README ES TERMINAL, no sólo índice (64-L3 ampliada).
curl -s ".../$B/README.md" | grep -m1 -oE 'SPDX-License-Identifier: [A-Za-z0-9.+-]+'
# medido hoy: opensourcepledge.com -> 0 ficheros en 18 sondas, y CC-BY-SA-4.0 en la LINEA 4 del README

# EJE 4 — VERIFICAR TODA REDIRECCION ANTES DE SEGUIRLA (E64-L5).
git ls-remote "https://github.com/$TARGET" | wc -l   # refs=0 => no existe
# medido hoy: apache/ofbiz dice "moved to ofbiz-frameworks" -> refs=0. El vivo es ofbiz-framework.
```

**Y la regla de interpretación, que es la parte que esta KB tardó seis pases en aprender:**
`NOASSERTION` **tiene dos causas opuestas** y tratarlas igual fabrica licencias. Medido hoy:
`ossf/s2c2f` **infra-reporta** (hay concesión, la insignia no la ve) pero **`langgenius/dify`
(★163.550) y `securitytxt/security-txt` (★1.892) NO**: el primero tiene una licencia propia real
(*Dify Open Source License*, 1.801 B) y el segundo **no tiene concesión de software en absoluto**
(270 B de remisión al IPR del IETF). **Un censo que asuma «`NOASSERTION` ⇒ falso negativo» le
inventa una licencia a los dos.** Y existe un **cuarto estado**: `camunda/camunda` **no trae objeto
de licencia**, y su README resuelve *Camunda License 1.0 + Apache-2.0 por partes*.

## Receta 197 — **El expediente de fabricante: la celda «¿actividad comercial?» resuelta repo por repo**

**Problema.** Desde el **8/9-12-2026** la PLD convierte en fabricante a quien integra un componente
abierto en un producto que vende, **sin topes de responsabilidad**, y **no entregar parches de
seguridad bajo su control puede hacer defectuoso el producto**. El cliente no sabe cuáles de sus
componentes caen dentro.

**Montaje concreto.**
1. **Inventario:** [`anchore/syft`](https://github.com/anchore/syft) (Apache-2.0, ★10.110) genera el
   SBOM **por PRODUCTO**, no por repositorio — la unidad de imputación es el producto, tanto en la
   PLD como en el 製造物責任法 japonés.
2. **Procedencia:** [`guacsec/guac`](https://github.com/guacsec/guac) (Apache-2.0, ★1.595) construye
   el grafo que **une cada componente con el producto que lo lleva**, que es exactamente la relación
   que el art. 8(1) presupone.
3. **Prueba de versión entregada:** [`sigstore/cosign`](https://github.com/sigstore/cosign)
   (Apache-2.0, ★6.561) firma cada release ⇒ evidencia de **qué** se entregó y **cuándo**.
4. **Política en CI:** [`oss-review-toolkit/ort`](https://github.com/oss-review-toolkit/ort)
   (Apache-2.0, ★2.131) bloquea la mezcla de familias y **marca los `NOASSERTION`** para revisión.
5. **La celda que ninguna herramienta trae:** una columna manual **«¿se suministra en el curso de una
   actividad comercial?»** por componente. **Es la que decide la exclusión del recital 14**, y ningún
   SBOM la modela.

**Entregable.** Un expediente por producto: componentes, procedencia, firmas, ruta de entrega del
parche upstream (CRA 13(6)) y **registro fechado de entregas de actualizaciones**. **Las cuatro
herramientas son Apache-2.0: el expediente entero es empaquetable.**

## Receta 198 — **El censo de licencias que sobrevive a la DOBLE CONCESIÓN**

**Problema.** Dos repositorios de este pase prueban que un repo con **código + datos** rompe el
supuesto de un solo SPDX, **y lo rompe en las dos direcciones opuestas**:
`microsoft/autogen` (la API sirve `CC-BY-4.0`, que es la licencia de la **documentación**, mientras
el código es **MIT** en `LICENSE-CODE`) y `aboutcode-org/scancode-toolkit` (la API **no sirve nada** y
el README nombra `apache-2.0.LICENSE` para el código y `cc-by-4.0.LICENSE` para los datasets).

**Orden de sondas, en este orden exacto y no otro.**
1. `git ls-remote --symref https://github.com/<slug> HEAD` → **rama por defecto y existencia**.
   `refs=0` ⇒ no existe. **Siete valores distintos de rama en este pase (`main`, `master`, `develop`,
   `trunk`, `20.0`): asumir `main` pierde la mitad del censo** (`63-L?`).
2. `gh api -X GET search/repositories -f q="repo:<slug>"` → `license.spdx_id` **y** `stargazers_count`.
   *(El endpoint de recurso `gh api repos/{owner}/{repo}` está REFUSADO para terceros en esta sesión;
   `search/*` sirve el mismo campo.)*
3. `curl -s https://raw.githubusercontent.com/<slug>/<rama>/<ruta>` sobre la enumeración de rutas →
   **200 con el fichero / 404 con 14 B**. **Éste es el canal que verifica Y lee a la vez.**
4. **Si las rutas se agotan: el README nombra la ruta** (`E64-L3`, confirmada hoy en una segunda
   industria sobre la herramienta cuyo oficio es detectar licencias).
5. **Celda nueva y obligatoria: `¿doble concesión? [código | datos | docs]`.** Si el repo trae dos
   ficheros, **la licencia del CÓDIGO es la que decide si Globant puede empaquetar**, y la otra
   decide qué puede redistribuir de la documentación.

**Regla de lectura.** Excedente de bytes (35.889 B para un MIT) **y** defecto (560 B para un Apache)
**producen el mismo `NOASSERTION`**: la insignia vacía no significa «sin licencia», significa **«no
reconocí el objeto»**.

## Receta 199 — **El agente que vigila la entrega del parche upstream, y el registro que la prueba**

**Problema.** El CRA art. 13(6) obliga a entregar el arreglo al mantenedor; **nadie paga por ello
(Puerta 38) y nadie responde de él (Puerta 39)** — pero **no hacerlo** es incumplimiento, y **no
entregar la actualización al cliente** puede constituir defecto bajo la PLD.

**Montaje concreto.**
- **Orquestación:** [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) (MIT,
  ★46.653) como máquina de estados: *vulnerabilidad detectada → parche en producto → parche ofrecido
  upstream → aceptado/rechazado/sin respuesta → actualización entregada al cliente*.
- **Durabilidad:** [`temporalio/temporal`](https://github.com/temporalio/temporal) (MIT, ★25.214)
  porque **los plazos de este plano se miden en meses** y el proceso debe sobrevivir a reinicios.
- **Capacidad del receptor:** [`ossf/scorecard`](https://github.com/ossf/scorecard) (Apache-2.0,
  ★5.957) para estimar si el upstream **puede** siquiera recibir el parche (actividad, revisión,
  mantenedores).
- **Estado terminal que hay que modelar y casi nadie modela:** **«entregado y sin respuesta»**. No es
  un error ni un éxito: es **el estado normal** de este plano, y es el que hay que poder enseñar a un
  regulador o a un demandante.

**Lo que NO se puede prometer.** Que aceptar el parche traslade responsabilidad: **no la traslada en
ninguna de las cuatro regiones.** El valor del agente es **probatorio**, no liberatorio.

## Receta 200 — **La puerta de dos canales: distinguir RENOMBRADO de INEXISTENTE**

**Problema.** Un nombre que no resuelve tiene **dos** causas con remedios opuestos, y **ningún canal
las separa por sí solo**: la API dice `NOTFOUND` para las dos, y `ls-remote` dice «vivo» también para
el nombre viejo, **porque sigue el redirect en silencio**.

**Tabla de verdad, medida en este pase.**

| API `search/repositories` | `git ls-remote --symref` | Veredicto | Caso medido | Remedio |
| --- | --- | --- | --- | --- |
| fila servida | `refs ≥ 2` | ✅ **canónico y vivo** | 27 filas | ninguno |
| `NOTFOUND` | `refs ≥ 2` | 🔄 **RENOMBRADO** | `All-Hands-AI/OpenHands` → **`OpenHands/OpenHands`** (★96.134) | **buscar por nombre** (`<name> in:name`) |
| `NOTFOUND` | `refs = 0` | ⛔ **NO EXISTE** | `SAP/cla-assistant` → el real es **`cla-assistant/cla-assistant`** (★1.567) | **buscar por FUNCIÓN**, no por nombre |
| `NOTFOUND` | `refs = 0` | ⛔ control negativo | `gmilano/repo-inventado-control-p65` | — |

**Y el corolario que cuesta un pase si se ignora:** cuando una lista semanal nombra un producto
(«Bifrost»), **el nombre del producto no es la dirección**: `bifrost in:name` devuelve **sólo forks de
0 ★**, y el canónico, **`maximhq/bifrost` (Apache-2.0, ★10.609)**, sólo aparece buscando por función
(`bifrost llm gateway`). **Toda fila de esta KB que venga de una lista secundaria pasa por esta
puerta antes de escribirse.**

## Receta 201 — **El registro de procedencia de runtime: la tabla que ningún estándar tiene y la Puerta 40 exige**

**Problema que resuelve.** El cliente despliega un agente que resuelve dependencias o invoca
herramientas en tiempo de ejecución. Si una de ellas causa el daño, **no hay acto de integración que
imputar** y —según la IMDA de Singapur— *«the loss currently falls where it lands»*, es decir, **sobre
el cliente**. Ni CycloneDX 1.6 ni SPDX 2.3/3.0.1 tienen campo para la **procedencia de la selección**
(medido por bytes en el pase 66), así que **esto se añade, no se cumple**.

**Piezas, todas verificadas en el pase 66:**

| Capa | Repo | Licencia | Papel |
| --- | --- | --- | --- |
| Generación de SBOM | [anchore/syft](https://github.com/anchore/syft) | **Apache-2.0** | SBOM de lo que de verdad hay desplegado |
| Firma / atestación | [sigstore/cosign](https://github.com/sigstore/cosign) | **Apache-2.0** | convierte el registro en prueba oponible |
| Procedencia de pasos | [in-toto/in-toto](https://github.com/in-toto/in-toto) | **Apache-2.0** (⚠️ rama `develop`) | **la única primitiva abierta que modela *quién hizo qué paso*** |
| Política de capacidad | [liyixuan201211/skillnotary](https://github.com/liyixuan201211/skillnotary) | **MIT** (⚠️ **1 ★** — prototipo, no producto) | lockfile + política de capacidades **de skills de agente** |
| Traza (ya la tiene el cliente) | el framework que use — los 7 medidos la traen | MIT/Apache | **NO sustituye al registro: responde otra pregunta** |

**Cómo se cablea.**

1. **En el límite del agente**, no dentro del modelo: todo `install`, `import` dinámico o alta de
   herramienta MCP pasa por un **choke point** que escribe una fila `{componente, versión, hash,
   QUIÉN LO PIDIÓ, ámbito concedido, timestamp}`. **El campo «quién lo pidió» es el que no existe en
   ningún estándar y es el único que contesta la Puerta 40.**
2. **La fila se ancla a la ejecución** con `in-toto` (paso) y se **firma** con `cosign`, para que el
   registro sea oponible y no un log editable.
3. **`syft` corre en el contenedor desplegado**, no en el build, y su salida se **diffea** contra el
   lockfile de build. 🔑 **Todo lo que aparezca en el diff es, por definición, lo que eligió el
   agente**: ésa es la medición, y no hace falta instrumentar el framework para obtenerla.
4. **La tabla vive en el ERP/CRM del cliente** (Odoo, ERPNext, OFBiz…), no en el repo de Globant: es
   un **asiento del cliente**, y así la frontera copyleft/permisiva sigue en la interfaz MCP.
5. **Al cliente se le dice que lo está AÑADIENDO él, no cumpliendo una norma.** Ninguna de las cuatro
   regiones lo exige hoy. **Se vende como reducción de una pérdida que, por escrito, cae donde cae.**

⚠️ **Lo que esta receta NO hace:** no decide quién responde. **Hace que la pregunta tenga respuesta
fáctica** el día que alguien la haga — que es lo máximo que el derecho de las cuatro regiones permite
hoy.

## Receta 202 — **El argumento de venta por región, porque el MISMO entregable se vende con CUATRO argumentos distintos**

Mismo artefacto (`Receta 201`), cuatro conversaciones. **Confundirlas es perder la reunión.**

| Región | Argumento | Frase que abre la puerta | Lo que NO hay que decir |
| --- | --- | --- | --- |
| **EMEA** | **Cumplimiento**, y con reloj: la **PLD se aplica desde el 09-12-2026** | *«El test de control se satisface AUTORIZANDO el suministro por un tercero. ¿Qué has autorizado a instalar a tu agente?»* | «cumple la PLD» — **ninguna fuente aplica el test a este supuesto**; es analogía |
| **APAC** | **Riesgo residual intransferible** | *«Tu regulador ya publicó que, si todos actuasteis razonablemente y el agente falla, la pérdida se queda donde cae. No hay a quién pasársela.»* | presentarlo como obligación: **el paper de la IMDA declara que no pide regulación inmediata** |
| **North America** | **Diligencia contractual**, no conformidad | *«Desde enero de 2026 ya no puedes apoyarte en la atestación federal: la OMB rescindió M-22-18. Quien conserve la evidencia voluntariamente se diferencia.»* | prometer *safe harbor*: **sigue siendo propuesta desde 2023** |
| **LATAM** | **Posición** — la norma aún se escribe | *«El Marco Legal brasileño todavía discute la exención del desarrollador open source, y en Brasil el primer requisito no llega por ley general sino por tu regulador sectorial.»* | tratar la región como atrasada: **es la única cuya regla el runtime no derrota** |

🔑 **La regla general detrás de la tabla:** en EMEA y APAC **el riesgo ya está escrito** y la venta es
de ejecución; en North America y LATAM **hay que escribirlo en la propuesta**, y entonces la venta es
de criterio. **El entregable no cambia. El documento que lo acompaña, sí.**

## Receta 203 — **La puerta de censo de licencias que sobrevive al licenciamiento POR UNIDAD**

Las `Recetas 196`/`198` resolvieron rama, ruta y doble concesión. El pase 66 añadió dos estados que
**ninguna de las dos detecta**, porque la licencia no es del repo ni del fichero sino **de la unidad**.
Orden de ejecución, y cada peldaño existe porque un peldaño anterior falló en un caso real:

1. **`git ls-remote --symref HEAD`** → la rama por defecto. **7 de 9 plataformas ERP/CRM no usan
   `main` ni `master`** (`20.0`, `develop`×3, `v3`, `2.2`, `trunk`). Sin esto no hay censo.
2. **Glob de rutas, VARIANDO EL CASO** (`65-L3` de `energy`): `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
   `license.txt`, `COPYING`, **y `LICENSE-CODE`**.
3. **Si el glob se agota: ENUMERA, no sigas adivinando.**
   `git clone --depth 1 --filter=blob:none --no-checkout` + `git ls-tree -r --name-only HEAD`.
   **Medido en el pase 66:** `spdx/spdx-spec` falló **la rama Y la ruta a la vez** y sólo lo resolvió
   la enumeración.
4. **Escalera de concesión, con el peldaño del AVISO CORTO** (`66-L6`): `permission is hereby
   granted|hereby grants` → `Apache License` → `MIT` **con `-w`** → `Creative Commons|CC BY` →
   `waive|public domain`. ⚠️ **El aviso corto de Apache da `grant` = 0** (`in-toto`, 560 B): la
   concesión está **por referencia**.
5. 🆕 **¿POR UNIDAD? (`66-L5`) — el peldaño nuevo, y el que más caro sale saltarse.** Si el `LICENSE`
   dice **`mostly`, `transition`, `certain files` o `except`**:
   - buscar **`@license` en las cabeceras** (`twentyhq/twenty`: **934 ficheros** comerciales dentro de
     un repo «AGPL»);
   - buscar **`license` en los manifiestos de paquete** (paquetes MIT sueltos);
   - si el discriminante **no está en el repo** (`modelcontextprotocol/servers`: *«authors who have
     not yet granted explicit permission to relicense»*), **no resolver a un SPDX** y registrar **la
     fecha de la copia**.
6. 🆕 **DOS CAMPOS, no uno (`66-L1`):** `spdx_code` y `spdx_content`. `microsoft/autogen` prueba que un
   solo campo **obliga a la API a elegir, y eligió CC-BY-4.0 para un repo cuyo código es MIT**.
7. **Control negativo obligatorio en los dos canales.** `gmilano/repo-inventado-control-p66`: **`422`**
   en `search/repositories` y **`refs=0`** en `ls-remote`. **Sin control negativo, el censo no se
   publica.**

## Receta 204 — **El registro de concesión: el objeto que reconcilia el `intended purpose` del art. 3 (12) con lo que el agente realmente pudo hacer**

**Qué problema resuelve.** La Puerta 41 preguntó quién responde cuando el agente actúa **dentro** del
ámbito concedido y aun así causa el daño. La respuesta medida es que **no hay titular, y no por falta
de cobertura sino por falta de categoría**: las normas enganchan en la **desviación** (`not in
accordance with its intended purpose`, art. 3 (13)) y el fallo agéntico que importa es **conforme**.
Para discutirlo siquiera hace falta un objeto que hoy no existe en ningún SBOM ni en 6 de 7 marcos:
**el acta de qué le fue concedido a este ejecutor, en este momento, por quién.**

**Por qué es vendible hoy.** Veeam mide **88 %** de organizaciones EMEA **ya operando agentes** y
**7 %** que se creen preparadas para gestionarlos. **No se vende cumplimiento —no hay nada que
cumplir—: se vende PRUEBA PROPIA.**

### El objeto, en tres campos y una regla

```
GrantRecord                          # durable, versionado, firmado
  ├── grantee        : ExecutorRef   # QUÉ AGENTE (no qué usuario) — el error de 9 de 9 ERPs
  ├── granted_scope  : [Capability]  # herramientas, destinos, techos de gasto, datos
  ├── granted_by     : PartyRef      # el DESPLEGADOR, que es quien de verdad concede
  ├── valid_from/thru: timestamp     # solapado al reemplazar, nunca cerrado antes de abrir
  └── declared_purpose: URIRef  -->  el `intended purpose` DOCUMENTAL del proveedor (art. 3 (12))
RULE: toda acción del agente se resuelve contra un GrantRecord VIGENTE,
      y la acción y el id del grant se escriben juntos en la evidencia.
```

🔑 **El campo que lo hace jurídico es `declared_purpose`:** es el puntero del ámbito **de runtime** al
documento **del proveedor**. Sin él hay control de acceso; con él hay **la única comparación que la
norma europea permite hacer**.

### El cableado, con repos reales y su licencia (todas verificadas 2026-12-23 por API + `ls-remote`)

| Capa | Repo | Licencia | Rama | Papel exacto |
| --- | --- | --- | --- | --- |
| **Frontera de ejecución** | [`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) | **Apache-2.0** | `main` | 🥇 **La pieza central: el único artefacto medido con CONCESIÓN (*approved destinations*, presupuestos, política) y REGISTRO (*audit evidence*) en la misma caja.** Gobierna **gobernanza de herramientas MCP y confianza A2A con el mismo modelo de frontera** |
| **Concesión como dato** | [`open-policy-agent/opa`](https://github.com/open-policy-agent/opa) | **Apache-2.0** | `main` | El `granted_scope` se escribe en **Rego**: fichero versionable, revisable y **durable** — que es justo la propiedad que al runtime le falta |
| **Concesión demostrable** | [`cedar-policy/cedar`](https://github.com/cedar-policy/cedar) | **Apache-2.0** | `main` | Donde haga falta **demostrar** que una concesión no autoriza una acción, en vez de comprobarlo caso a caso |
| **Vigencia** | [`permitio/opal`](https://github.com/permitio/opal) | **Apache-2.0** | 🔴 **`master`** | Mantiene OPA/Cedar al día: impide que **la concesión publicada y la vigente** diverjan — el fallo que produce un `GrantRecord` mentiroso |
| **Identidad del ejecutor** | [`oauth2-proxy/oauth2-proxy`](https://github.com/oauth2-proxy/oauth2-proxy) | **MIT** | 🔴 **`master`** | Da al agente **credencial propia**, no la del humano. **Sin esto los otros cuatro campos son decorativos** |
| **Transporte de herramienta** | [`modelcontextprotocol/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) | **MIT** | `main` | Sus *scopes* OAuth son **el único modelo de concesión nativo del ecosistema agéntico — y es prestado de OAuth 2.1** |
| **Capa de agente** | [`pydantic/pydantic-ai`](https://github.com/pydantic/pydantic-ai) | **MIT** | `main` | **El único de los 7 marcos con módulo de permisos de primera clase** (`permissions/README.md` en el paquete de harness) ⇒ es el que menos hay que envolver |
| **Gateway multi-modelo** | [`maximhq/bifrost`](https://github.com/maximhq/bifrost) | **Apache-2.0** | 🔴 **`dev`** | Si el encargo necesita gateway LLM+MCP+A2A en una pieza. ⚠️ **Clonar `dev`: asumir `main` lo declara ausente** |

🥇 **Postura de licencia, y es la mejor noticia comercial del pase: 8 de 8 son MIT o Apache-2.0 —
100 %.** La capa de política entera es **Apache-2.0** y la de interfaz **MIT**. ⇒ **La frontera
copyleft/permisiva de este plano NO TOCA la capa de gobierno:** Globant construye y **empaqueta** el
`GrantRecord` como IP propia sin heredar una sola obligación de copyleft, y lo enchufa a una plataforma
base que corre **stock** (Odoo **LGPL-3.0**@`20.0`, ERPNext **GPL-3.0**@`develop`, EspoCRM
**AGPL-3.0**@`master`) por API.

### Los seis pasos, en orden, con el que no se puede saltar marcado

1. **Dar credencial propia al agente** (`oauth2-proxy`). 🔴 **Paso no omitible: mientras el agente actúe
   con la credencial de una persona, *qué se autorizó* y *qué se hizo* son incomparables, y eso es el
   defecto que 9 de 9 plataformas base comparten.**
2. **Escribir el `granted_scope` como política** (Rego en OPA, o Cedar si hay que demostrarlo). **Es un
   fichero en el repo, no una tabla de la app**: así es versionable y auditable hacia atrás.
3. **Poner `declared_purpose` apuntando al documento del proveedor** — las *instructions for use* del
   art. 3 (12). Si el proveedor no publica una, **eso ya es el primer hallazgo del encargo.**
4. **Interponer la frontera** (`busbar`, o `bifrost` si hace falta multi-protocolo) de modo que
   **ninguna llamada de herramienta la esquive**. Una frontera esquivable no es una frontera.
5. **Escribir la acción y el `grant_id` JUNTOS** en la evidencia. 🔴 **Es el paso que el pase 66 midió
   ausente en 7 de 7: hay trazas y no hay acta.** La traza sin el id del grant no responde la pregunta
   de la Puerta 41.
6. **Solapar vigencias al cambiar una concesión** (`valid_from`/`thru`, patrón del `encarregado
   substituto` brasileño de la `Receta 172`): **nunca cerrar la anterior antes de abrir la nueva**, o
   queda una ventana en que el agente actúa sin concesión vigente.

### Lo que hay que decirle al cliente, y conviene decirlo antes de firmar

- 🔴 **Esto NO es cumplimiento normativo. No hay norma que lo exija en ninguna de las cuatro
  regiones.** Se está **añadiendo** una capacidad de prueba, no cerrando un incumplimiento. Venderlo
  como cumplimiento es exactamente el error que `verticals/solutions.md` lleva seis pases advirtiendo.
- ⚠️ **No existe formato estándar donde publicarlo.** CycloneDX 1.6 no tiene campo de concesión y su
  único `scope` **ordena** registrar el componente prohibido-por-política como `required`; SPDX 3.0.1
  clasifica fase, no autorización. ⇒ **El `GrantRecord` es un artefacto PROPIO**, y eso hay que decirlo
  —con la ventaja de que, al no haber estándar, **tampoco hay nada a lo que migrar a la fuerza**.
- ⚠️ **Verificar la rama por defecto antes de clonar nada**: `bifrost`@`dev`, `opal`@`master`,
  `oauth2-proxy`@`master`, y en plataformas base `odoo`@`20.0`, `ofbiz`@`trunk`, `nocobase`@`v3`,
  `erpnext`/`dolibarr`/`huly`@`develop`, `krayin`@`2.2`. **Suponer `main` fabrica una ausencia.**
- 🔴 **Y la licencia se lee por BYTES, nunca por insignia ni por artículo de blog.** Tres de las nueve
  plataformas base son **API-MUDA** (`NOASSERTION`) y el fichero sí habla: Odoo es **LGPL-3.0**, Twenty
  **AGPL «mostly»**, y **NocoBase no es OSI en absoluto** — `NocoBase License Agreement`, con
  **cláusula de no competencia (§ 5.5)** que prohíbe publicar extensiones con funciones sustancialmente
  similares a su Commercial Edition. **Hoy mismo el canal agregador volvió a publicar «NocoBase es
  AGPL-3.0», que es falso desde el 2026-11-16.**
- 🔴 **Al leer una licencia por bytes, anclar el peldaño a la LÍNEA DE TÍTULO** (`67-L1`): la GPL-3.0
  cita a la AGPL en su § 13 y la LGPL-3.0 incorpora el texto íntegro de la GPL-3.0, de modo que una
  escalera que haga `grep` en cualquier parte del fichero **declara AGPL a todo GPL-3.0 y a todo
  LGPL-3.0** — sobre-declarando copyleft, que es la dirección que rompe la arquitectura del encargo.
## Receta 205 — **El registro de suspensión: el único artefacto del AI Act que obliga a APAGAR algo, y no existe en ninguno de los 8 marcos**

**Para quién.** Cliente europeo que despliega agentes sobre su propio ERP/CRM y ya tiene trazas
(pase 66) y, con suerte, un portón de aprobación (pase 67). **Le falta la tercera capa, que es la
única con consecuencia jurídica directa.**

**Por qué.** Art. 26 (5): detectar riesgo **en uso conforme** → informar al proveedor/distribuidor **y
a la autoridad de vigilancia** → **suspender el uso**, todo *«without undue delay»*. Medido este pase:
`kill switch` y `circuit breaker` dan **0 on-function en 8 de 8** marcos, `openclaw/openclaw`
(396.729 ★) incluido. **No hay de dónde copiarlo.**

**Cómo se cablea, con los repos verificados hoy:**

```
[ Plataforma base STOCK — p. ej. apache/ofbiz-framework (Apache-2.0, @trunk) ]
        │  entidad nueva: agent_suspension  (NO se toca el modelo de la plataforma)
        ▼
  agent_suspension
  ├─ agent_id, deployment_id            → a quién se le apaga
  ├─ detected_at                        → arranca el reloj «without undue delay»
  ├─ detected_by (natural_person_id)    → art. 26 (2): el supervisor es una PERSONA
  ├─ conforming  (bool)                 → 🔑 ¿fue dentro de las instrucciones? ESTE es el campo
  ├─ risk_basis  (art.79(1) ref)        → por qué se considera riesgo
  ├─ notified_provider_at               → art. 26 (5), 1.ª obligación de aviso
  ├─ notified_authority_at              → art. 26 (5), 2.ª obligación de aviso
  ├─ suspended_at                       → el acto, no la intención
  └─ log_retention_until                → art. 26 (6): detected_at + 6 meses MÍNIMO
        ▲
        │  el punto de estrangulamiento donde se ejecuta el apagado
[ maximhq/bifrost (Apache-2.0, @dev) o GetBusbar/busbar (Apache-2.0, @main) ]
        ▲
[ Capa de agentes — repo SEPARADO, MIT/Apache = IP de Globant ]
```

**El campo que lo distingue de un `status = inactive`** es `conforming`. Sin él no se puede demostrar
el cumplimiento del art. 26 (5), porque el supuesto del artículo **es precisamente** el uso conforme:
una suspensión registrada sin esa casilla no prueba que se vigilaba el caso que la norma vigila.

**Dónde ponerlo.** En la pasarela, no en el agente: `bifrost` y `busbar` ya son el punto por el que
pasa todo. **Lo que no hay que hacer** es esperar que el marco lo traiga — los ocho medidos no lo
traen, y el `circuit breaker` que sí aparece en `pydantic-ai` es **reintento de llamada al modelo**,
que es lo contrario de una suspensión: reintenta en vez de parar.

**⚠️ Antes de venderlo, la casilla sectorial:** si el cliente es una **institución financiera**
europea, el art. 26 (5) párrafo 2 declara su deber de monitorización **«deemed to be fulfilled»** por
su normativa de gobierno interno. **Ahí esto no es un build: es un mapeo.** Ver `Receta 206`.

## Receta 206 — **El mapeo en vez del build: cuando el cliente es un banco, el deber de detectar YA está cumplido por otra norma**

**Para quién.** Banca, seguros y cualquier *financial institution* europea sujeta a requisitos de
gobierno interno bajo normativa de servicios financieros de la Unión.

**Por qué.** Texto leído por bytes, art. 26 (5) párrafo 2: *«the monitoring obligation set out in the
first subparagraph shall be **deemed to be fulfilled** by complying with the rules on internal
governance arrangements, processes and mechanisms pursuant to the relevant financial service law»*. Y
el art. 72 (4) párrafo 2 hace lo simétrico del lado del proveedor para el punto 5 del Anexo III.

**Qué se entrega entonces** — y es más barato y más defendible que la `Receta 205`:

1. **Matriz de correspondencia**, una fila por exigencia del art. 26 y una columna por control de
   gobierno interno ya existente. La columna «control existente» es la que convierte el encargo en
   mapeo.
2. **Las filas que NO se dejan mapear**, dichas explícitamente. El párrafo 2 cubre **la obligación de
   monitorización del párrafo 1** — *no* cubre el nombramiento de la persona física del art. 26 (2),
   ni la retención de seis meses del art. 26 (6), ni la suspensión en sí. 🔑 **El alcance de la
   excepción es la mitad del valor del entregable.**
3. **Nota de defensa** con la cita literal y su `sha256_12`, para que el cliente pueda enseñar en una
   inspección de dónde sale la equivalencia.

🔴 **Lo que NO se propone:** el build completo de la `Receta 205` a un banco. **Es pedirle que pague
dos veces por el mismo control**, y la primera pregunta de su equipo de cumplimiento será por qué no
se invocó el párrafo 2.

## Receta 207 — **La puerta de reproducción: dos filas que re-miden un valor ya publicado, y por qué una sola no vale**

**Para quién.** Cualquier KB o catálogo de esta flota que publique `bytes` + `sha256_12` de ficheros
de terceros. **Nació de un defecto encontrado en esta misma KB, no de teoría.**

**Por qué.** El pase 67 publicó `frappe/erpnext` `license.txt` como **35.148 B / `8b1ba204bb69`**. La
re-medición dio **35.149 B / `3972dc9744f6`**. La causa no era el mundo, era el idioma del script:

```bash
body=$(curl -s "$url")             # la sustitución de órdenes ELIMINA los \n finales
n=$(printf "%s" "$body" | wc -c)   # => se publica el hash del contenido SIN el \n final
```

**Cómo se monta la puerta** (`compose/code/p68-deber-de-mirar/p2_reproduccion_dos_convenciones.sh`,
sin red más allá de `raw.githubusercontent.com`, sin clonar):

1. Elegir **≥ 2** valores publicados por un pase anterior, con su byte-count y su hash.
2. Medirlos **bajo las dos convenciones**: fichero tal y como lo sirve el canal, y
   `$(…)`-recortado.
3. **Declarar cuál coincide.** Si coincide la recortada, el valor publicado no es el hash del fichero.

**El control que hay que incluir, y es la parte que casi se me escapa:** una fila **sin `\n` final**
(aquí `maximhq/bifrost`, 11.308 B en ambas). **Ahí las dos convenciones coinciden**, así que una fila
que reproduce **no prueba que la convención sea correcta: sólo que ese fichero no distingue.** Con una
muestra de puros ficheros sin salto final, la puerta da verde y el defecto sigue ahí.

**Regla que queda:** publicar `bytes` y `sha256_12` **del fichero tal y como lo sirve el canal**, y
nombrar el canal. Un hash sin su convención no es verificable, y dos convenciones bajo una etiqueta
**hacen indecidible** si un desacuerdo es deriva o idioma.
