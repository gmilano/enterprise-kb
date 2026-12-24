---
industry: enterprise
region: Global
updated: 2026-12-24
---

# 📡 Tendencias — Enterprise

> Current trends with the evidence behind them. Where sources conflict, both are given.

## 1. Agents are the default unit of enterprise software

Gartner's forecast — **40% of enterprise applications will embed task-specific agents by
end of 2026, up from under 5% in 2025** — is the most-cited number in the category. The
open-source side corroborates it: a May 2026 survey of GitHub trending found **at least 18
of 30 trending entries were agent-related**, and the shift is characterised as "it isn't
research papers turning into repositories any more, it's agents."

**So what:** agent capability is no longer a differentiator. Assume the client has already
run a pilot and ask what stopped it from shipping.

## 2. The bottleneck is production, not capability

This is the clearest signal of the year and it comes from a competitor's own actions:
**Cognizant launched a dedicated EMEA AI unit on 28 July 2026 explicitly because enterprise
agent pilots were failing at scale.** TechRepublic frames 2026 as the push to break out of
"pilot purgatory". In LATAM one report puts **45% of ML models as never reaching
production**. BCG finds **only ~30% of APAC enterprise workflows are mature enough to
support AI safely at scale.**

**Measured again this pass, and the numbers are worse than "pilot purgatory" suggests.**
Four independent 2026 figures, each measuring something slightly different:
**only 8.6% of companies report AI agents deployed in production** (survey of 120,000+
respondents, corroborated separately by Digitate's North American IT-leader study);
**Gartner 2026 finds only 22% have successfully scaled AI across multiple business units**;
a US survey puts **31% of AI initiatives at full production despite 88% of organisations
using AI**; and IDC's March 2026 EMEA survey finds **only 9% of EMEA organisations delivered
measurable business outcomes from most of their AI projects over the past two years**. The
sharpest single statistic is Veeam's: **88% of EMEA organisations are already operating AI
agents, but only 7% feel fully prepared to manage them.**

**So what:** durable execution, data remediation and process readiness are the billable
work. [temporalio/temporal](https://github.com/temporalio/temporal) (MIT) belongs in the
default architecture, not as an optional extra. And the 88%/7% gap is the opening line of
the pitch: the agents are already running — what is missing is the ability to manage them.

## 3. Governance became a buying requirement, with a board-level trigger

IBM's October 2026 EMEA study: **80% of executives had an AI incident escalate to board or
C-suite in the past year — and only 40% changed governance policy in response.** That 40-point
gap is a live, funded, unmet need. StackAI expects AI governance platforms to become a
budget line item; **41% of EU executives are accelerating governance spend** ahead of the
AI Act's high-risk obligations.

**So what:** sell the evidence trail, not just the agent. Anchor on **NIST AI RMF** and
**ISO/IEC 42001**; instrument with
[Giskard-AI/giskard-oss](https://github.com/Giskard-AI/giskard-oss) and
[NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) (both Apache-2.0).

## 4. Regulation fragmented globally, and the EU's big deadline moved

2026 has no single global AI law. **EU:** the Digital Omnibus, **Regulation (EU) 2026/1744**,
moved Annex III high-risk obligations to **2 December 2027** and Annex I to **2 August 2028**
— scope unchanged, dates deferred. **US:** no federal law; five state regimes already bind,
and June 2026's preemption draft stalled. **APAC:** Korea's AI Basic Act in force since
January 2026, Vietnam's since 1 March 2026, Japan deliberately light-touch. **LATAM:** Peru
first with an AI law, Uruguay first to sign the CoE treaty, privacy law (LGPD, *habeas
data*) doing the real regulating.

**So what:** "one global compliance posture" is not deliverable. Build the obligation set
as configuration — policy-as-code per jurisdiction over one agent implementation.
Full detail per region in `intel/market.md`.

## 5. Agent protocols moved from vendor control to foundation governance

The **Agentic AI Foundation (AAIF)** was formed under the Linux Foundation on
**9 December 2025**; Anthropic donated **MCP**, Block donated **goose**, OpenAI donated
**AGENTS.md**. This is now verifiable in the repositories themselves, which is what makes it
usable in a client conversation rather than a press release: `block/goose` is now
[aaif-goose/goose](https://github.com/aaif-goose/goose), AGENTS.md has its own org at
[agentsmd/agents.md](https://github.com/agentsmd/agents.md), and the `LICENSE` of
[modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) now opens
by declaring a **MIT → Apache-2.0 transition** (Apache-2.0 adds the patent grant
enterprises want). Scale: **>10,000 MCP servers in production** by mid-2026, SDKs at ~97M
downloads/month.

**So what:** protocol lock-in is a weaker objection than it was in 2025, and MCP is the safe
integration bet. Put a gateway — [IBM/mcp-context-forge](https://github.com/IBM/mcp-context-forge)
(Apache-2.0) — in front of it so tool access stays governed.

**Update, third pass 2026-11-20 — the AAIF now governs the control plane too, not just the
protocols.** [theagentrouter/agent-router](https://github.com/theagentrouter/agent-router)
(Apache-2.0, 2,423 ★, pushed 2026-11-19) is **Envoy AI Gateway, renamed and donated**; its
`README` states it is "An Agentic AI Foundation project" under LF Projects, LLC, with *the same
code, maintainers, release cadence and Apache 2.0 license*. So the foundation's remit now spans
MCP (how an agent reaches a tool), A2A's rival surface, AGENTS.md (how an agent is instructed),
goose (an agent) **and the plane where model and tool traffic is authorised, routed, quota'd and
attributed**.

**Why this is the strongest version of the trend:** trend 10 and `intel/market.md` both record
that the agent-governance toolchain is overwhelmingly NVIDIA's — including
`ai-openshell/OpenShell`, whose vendor-neutral org name carries an NVIDIA copyright. A client
asking "which part of this stack is not owned by one vendor" previously had no good answer at
the enforcement layer. Now the answer is the control plane, and it is checkable in the
repository. **Pair Agent Router with `mcp-context-forge` rather than choosing between them:**
the forge is the MCP registry and proxy, Agent Router is the model-and-tool traffic plane.


**Qualification, fifth pass 2026-11-20 — this trend covers two of three protocol legs.** MCP
(agent↔tool) and A2A (agent↔agent) converged and moved to a foundation. The **agent↔user** leg
did not: AG-UI, A2UI, json-render and openui are four live permissive standards with no
foundation steward (trend 15). So "protocol lock-in is a weaker objection than it was in 2025"
is true for integration and false for the user interface. Say which layer you mean.

## 6. Consolidation: point tools are being absorbed into platforms

Unframe reports enterprises moving **away from fragmented AI point tools toward unified
platforms**. The sharpest single data point: **ClickHouse acquired Langfuse (announced
16 January 2026, alongside a $400M Series D)** — LLM observability folding into the data
platform. Langfuse's `LICENSE` now carries ClickHouse's copyright; core remains MIT.
Meanwhile AutoGen has been superseded (AG2 and Microsoft Agent Framework) and Semantic
Kernel is positioned as legacy by the same vendor.

**So what:** warn clients off tool choices with a short consolidation half-life. Prefer
foundation-governed protocols and Apache-2.0 infrastructure over venture-funded point tools.

## 7. Open-source licenses are quietly tightening — verify every one

Of the widely used "open source" enterprise AI tools checked this pass, a large share are
**not** OSI open source. Read from the actual `LICENSE` files on 2026-11-20:

- [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix) — **Elastic License 2.0**, not open source.
- [nocobase/nocobase](https://github.com/nocobase/nocobase) — **proprietary EULA** (Singapore entity, rev. 2026-02-24).
- [n8n-io/n8n](https://github.com/n8n-io/n8n) — **Sustainable Use License**; non-`master` branches explicitly unlicensed.
- [open-webui/open-webui](https://github.com/open-webui/open-webui) — custom license with a **branding restriction**.
- [langgenius/dify](https://github.com/langgenius/dify) — **modified** Apache-2.0 with added conditions.
- `ee/` carve-out pattern now standard: Onyx, Mastra, Activepieces, Langfuse, Sim.

Conversely, GitHub's own badge is not reliable in the other direction either:
**NeMo Guardrails reads `NOASSERTION` on GitHub but its `LICENSE` is plain Apache-2.0.**

**So what:** never take a license from a GitHub badge, a directory listing or a blog
roundup. Read the `LICENSE`. This is the cheapest risk control in the studio and it has
already corrected four entries in this KB.

## 8. Smaller, domain-specific models and sovereign deployment

Stellium argues the dominance of massive general-purpose models gives way to
**specialised, domain-specific systems** in 2026. Alongside it, sovereignty: Spectrocloud
flags sovereign AI and "AI factories" as a 2026 enterprise theme, Mistral is letting
businesses **reserve future capacity** via long-term commitments, and the **Apertus**
initiative plus Aleph Alpha anchor an EU-origin option. APAC data-localisation
requirements push the same way.

**So what:** [vllm-project/vllm](https://github.com/vllm-project/vllm) (Apache-2.0) as the
serving layer keeps a deployment portable across sovereign, on-prem and cloud. Designing
API-only locks out EMEA and APAC sovereignty-constrained clients.

## 9. The unit of adoption became the harness, not the framework

The clearest conceptual shift of the second half of 2026. Salesforce's 2026 framing is the
usable definition: *"whose permissions does it operate under? what systems can it reach, and
what is it explicitly prevented from doing? Together, these configurations and integrations
comprise the agent's harness."* Note what that is — three procurement questions and no
modelling question.

The repositories confirm it. There are now **three MIT harnesses at a scale no agent
framework approaches**: [openclaw/openclaw](https://github.com/openclaw/openclaw)
(394,891 ★), [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)
(284,581 ★) and [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
(264,904 ★), plus [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents)
(MIT, 31,472 ★) describing itself as "the batteries-included agent *harness*". An
IBM-sourced analyst makes the same argument from the other direction: the enterprise payoff
lies **not in building the agent's "brain"** but in standardising the tools agents call.

**So what:** stop opening with framework selection. By the time Globant arrives the client's
developers have picked a harness, and the decisions that remain are the ones that were
always Globant's: which identity it runs as, which systems it can reach, what it is forbidden
to do, and how that is proven. Framework comparison tables are now a commodity; harness
constraint is the engagement.

## 10. The agent skill supply chain is the new attack surface — and the scanners are already bypassed

Adopting a harness means adopting its skill ecosystem:
[openclaw/clawhub](https://github.com/openclaw/clawhub) (MIT, 9,557 ★) is the registry and
[VoltAgent/awesome-openclaw-skills](https://github.com/VoltAgent/awesome-openclaw-skills)
(MIT, 53,885 ★) curates **5,400+** skills from it. Skills are natural-language instructions
plus code that **execute with the agent's own OS permissions**, installed from a public
registry, usually without review.

What the 2026 research found (**provenance warning: this session's network policy reaches
GitHub only, so the papers themselves could not be opened — the figures below come from
WebSearch result summaries and are second-hand. They are recorded because four independent
samples point the same way, and they should be re-verified from source before going in a
client deck**):

- arXiv **2601.10338** (Jan 2026): **31,132 skills analysed, 26.1% contained at least one
  vulnerability**, across 14 distinct patterns in four categories.
- Snyk *ToxicSkills*: of **3,984 ClawHub skills, 36% contained prompt-injection techniques.**
- A third analysis of the same corpus: **13.4% carried critical-severity flaws.**
- A fourth: **80% of skills showed a mismatch between declared and actual behaviour** — but
  concluded most were documentation errors rather than malice. Worth stating, because it is
  the difference between a security programme and a hygiene programme.
- **Scanners are bypassable.** Trail of Bits reportedly bypassed the malicious-skill
  detectors of ClawHub, Cisco and Vercel's `skills.sh`. The Cloud Security Alliance recorded
  **five malicious skills evading updated ClawScan *and* VirusTotal between February and
  May 2026.** Separate work on multimodal hidden-instruction attacks reaches the same
  conclusion.
- CSA's own observation is the one to quote to a CISO: enterprises pull skills **directly
  from public registries without manual review**, and skills **run with the agent's own OS
  permissions** — so runtime containment matters as much as pre-install scanning.

The defences are now open source and permissive, which is the part that makes this
sellable rather than merely alarming:
[NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) (Apache-2.0, 27,027 ★) scans
with **71 vulnerability patterns across 17 categories** — *this figure was read from the
repository's own README; a secondary roundup reported "64 patterns / 16 categories", and the
README is authoritative* — [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)
(Apache-2.0, 4,224 ★) adds quality gates and **reusable CI templates**,
[ai-openshell/OpenShell](https://github.com/ai-openshell/OpenShell) (Apache-2.0, 21,829 ★)
and [opensandbox-group/OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)
(Apache-2.0, 17,707 ★) contain execution, and
[NVIDIA/NeMo-Relay](https://github.com/NVIDIA/NeMo-Relay) (Apache-2.0) puts middleware on
tool and LLM calls so a policy decision is *enforced* rather than logged.

**So what:** this is the highest-conviction new offer in this KB. Every client that adopted
a harness in 2026 also adopted an unaudited dependency tree that executes with their agent's
privileges, and nobody sold them a control for it. The consensus remedy — scan, pin
provenance, check declared capability against observed behaviour, sandbox — is four
Apache-2.0 repositories and a CI pipeline. See `compose/patterns.md` **Receta 7**.

## 11. Star count has decoupled from enterprise suitability

A methodological trend, and this KB had to correct itself for it. A `stars:>150000` sweep of
GitHub shows the top 40 now contains single-author agent-skill collections —
[mattpocock/skills](https://github.com/mattpocock/skills) (MIT, 328,581 ★),
[obra/superpowers](https://github.com/obra/superpowers) (MIT, 322,580 ★),
[affaan-m/ECC](https://github.com/affaan-m/ECC) (MIT, 307,599 ★) — each more starred than
every framework in `agents/top.md` Tier 1 combined, and each one person's repository: no CLA,
no organisational security response process, no release governance. Two of the largest in the
category have **no licence file at all**:
[anthropics/skills](https://github.com/anthropics/skills) (197,931 ★) and
[multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills)
(234,677 ★), both checked across five filenames on two branches.

**So what:** stars measure what a client's developers have already installed — which is
genuinely useful intelligence, and a good opening question. They do not measure what Globant
may ship. Rank by licence, governance and maintenance; use stars to find out what is already
inside the client's estate, then go and scan it.

---

## 12. Agent FinOps: cost stopped being a finance report and became a governance control

**New in the third pass of 2026-11-20, and the most sellable trend in this file.**

Through 2025 the agent question was "can it do the task". In 2026 it is "what did the task
cost, who authorised it, and can you show me per workflow" — and the evidence says enterprises
cannot answer:

- **IDC FERS Wave 4 (July 2026): 95% of enterprises worldwide run at least one company-funded
  agent-enabled workflow in production**, but **only 45.4% have real-time dashboards tracking
  token consumption by workflow** — while **61.8% rate their own cost governance as "defined"
  or "optimizing".** Self-assessment is running roughly 16 points ahead of instrumentation.
- **Gartner: spending on AI models and platforms rises 63.4% year on year to $64B in 2026.**
- **FinOps Foundation (via AvePoint): 98% of FinOps practitioners now manage AI spend, up from
  31% two years ago** — a discipline-wide shift in 24 months.
- **IDC: budgeting for token- and inference-based pricing is now the largest barrier**
  organisations cite, and IDC expects FinOps to be folded **into** AI governance frameworks.
- **EY: agentic AI converts fixed labour cost into variable compute consumption**, which is why
  it needs "agentic FinOps" spanning infrastructure, governance and failure recovery. EY also
  predicts **40% of agentic projects cancelled by 2027** — a prediction, not a measurement.
- **Named failure modes** (AvePoint): untracked token usage, **agent sprawl**, shadow AI, and
  unaccounted licences. Forrester expects **model routing to become critical** as cost bites,
  and FinOps and AIOps to converge.

**The framing to take into a client meeting comes from McKinsey: the unit of governance should
be the completed business outcome, not the token cost.** That is worth saying out loud in a
Globant context, because **Glob.AI already bills per output** (see `intel/market.md`). The
commercial model Globant launched on 6 Aug 2026 and the governance model the market is
converging on are the same model. That alignment is an argument no competitor billing by
headcount can make, and it is also a warning: pay-per-output puts the token bill on Globant's
side of the line, so the instrumentation below is margin protection, not just a client feature.

**What to build, and it is all permissive** (verified 2026-11-20, see `repos/foundations.md`):
a gateway that attributes usage — [agent-router](https://github.com/theagentrouter/agent-router)
(Apache-2.0) or [litellm](https://github.com/BerriAI/litellm) (MIT core) —
metering and entitlements in [openmeter](https://github.com/openmeterio/openmeter)
(Apache-2.0), infrastructure cost in [opencost](https://github.com/opencost/opencost)
(Apache-2.0), spans named per the
[OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions)
(Apache-2.0) so the data lands in the client's existing APM, and the whole thing reported in
[Superset](https://github.com/apache/superset) (Apache-2.0). Recipe in
`compose/patterns.md` Receta 9.

**So what:** the cost dashboard is the cheapest credible entry point into an enterprise that has
already deployed agents — which, per IDC, is 95% of them. It needs no model work, touches no
business logic, and produces the number that unlocks the budget for everything else in this KB.

## 13. Agent payments: the authorisation boundary moved from tools to money

**New trend, fourth pass 2026-11-20.** Through 2026 the governance question was *which tools
may an agent call*. A payments layer now exists, and the question becomes *how much may it
spend, on whose mandate, with what non-repudiable record*. That is a different control, owned
by different people — treasury, risk and audit, not the platform team.

**Evidence (repositories, first-hand).** Three permissively-licensed protocols compete at
different layers of one stack, all verified on 2026-11-20:
[AP2](https://github.com/google-agentic-commerce/AP2) (Apache-2.0, 3,281 ★, pushed 2026-06-17),
[ACP](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol) (Apache-2.0,
1,607 ★, 2026-07-18), the
[A2A x402 extension](https://github.com/google-agentic-commerce/a2a-x402) (Apache-2.0, 571 ★,
2026-11-11), plus agent-identity work in
[forter/trusted-agentic-commerce-protocol](https://github.com/forter/trusted-agentic-commerce-protocol)
(MIT, 180 ★) and a runnable ACP/UCP reference in
[NVIDIA-AI-Blueprints/Retail-Agentic-Commerce](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce)
(Apache-2.0, 89 ★, 2026-11-18).

**The non-obvious part: this layer is not ready, and the star counts hide it.** AP2 carries 5.7×
the stars of the x402 extension and has been idle five months, while the extension was pushed
nine days before this pass. The same decoupling as §11, now *inside a single protocol family*.

**Second-hand and flagged:** multiple secondary sources report Google donating AP2 to the
**FIDO Alliance** (one comparison dates it April 2026). No primary source was reachable this
session. Do not put the donation in a client deck unverified.

**So what:** sell the *mandate and evidence trail*, not the rail. The durable, portable idea is
a signed record of what the user authorised, which survives whichever protocol wins. Concretely:
no agent reaches a payment rail in 2026 without a human approval step, and the spend cap belongs
at the gateway (§12, Receta 9) where it is already enforceable. Recipe: Receta 11.

## 14. ISO/IEC 42001 is becoming a procurement gate, not a standard to cite

**New trend, fourth pass 2026-11-20.** This KB already named ISO/IEC 42001 and NIST AI RMF as
standards to anchor on. The shift reported in 2026 is about *who asks for it and when*: buyers
are scoring it in vendor questionnaires and RFPs rather than treating it as a maturity badge.

**What the sources say — all second-hand, and they disagree.**

- Several consultancy and vendor sources report enterprise procurement teams embedding ISO 42001
  status into vendor questionnaires, and European procurement folding it into due diligence.
- Buyers are reported to ask for the **scope statement plus sample risk registers** before
  awarding points — the certificate alone is not the artefact. Certification applies only to a
  defined scope, so a narrow scope statement is a weak signal.
- **The disagreement, recorded:** sources split on mandatory versus preferred. One (Brightdefense,
  updated Sept 2026) states plainly that the unresolved issue is how quickly 42001 becomes a
  default RFP requirement rather than a preferred assurance signal. A claim that it is "the new
  SOC 2" is a claim about trajectory, not current policy.
- **It does not discharge regulation.** 42001 is reported to reduce EU AI Act compliance risk
  but **not** to automatically satisfy the Act. Do not let a client conflate them — see §4.
- **Public sector splits by region.** US federal buyers are reported to lean on **NIST AI RMF**
  as the common checklist, with 42001 adding an auditable governance layer on top.
- **Timing is the actionable part:** certification is reported to take **6–18 months**. That makes
  it a pipeline question now, not a 2027 one.

**So what, two ways.** For clients: the deliverable is the auditable AI management system — the
thing a Dentons survey of North American leaders found few organisations have actually
implemented (see `intel/market.md`, North America). For Globant: a studio that can produce the
scope statement, risk register and evidence trail is selling the *audit artefact*, which is
exactly what the red-team and eval-gate tooling in `repos/foundations.md` already generates as a
by-product. Receta 10 produces the evidence; this trend explains who buys it.

## 15. The agent-to-user layer is the one protocol surface that did *not* converge

Trend 5 above is true and incomplete. The protocol story has three legs, not two: **MCP** for
agent↔tool, **A2A** for agent↔agent, and **AG-UI** for agent↔user. The first two converged and
then moved to the Linux Foundation. The third did not converge at all.

Four permissive, actively-developed, mutually incompatible standards sit within one order of
magnitude of each other, verified on 2026-11-20:

| Standard | Repo | Licence | ★ | Backing |
|----------|------|---------|---|---------|
| AG-UI | [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | MIT | 20,766 | CopilotKit — a venture-funded company ($27M, May 2026), **not** a foundation |
| json-render | [vercel-labs/json-render](https://github.com/vercel-labs/json-render) | Apache-2.0 | 19,791 | Vercel |
| A2UI | [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) | Apache-2.0 | 17,690 | Google (announced 15 Dec 2025; 1.0 shipped) |
| openui | [thesysdev/openui](https://github.com/thesysdev/openui) | MIT | 15,375 | Thesys |

Adoption claims cut across the fragmentation rather than resolving it: Google, Microsoft, Amazon
and Oracle are all reported to support AG-UI, and LangChain, Mastra, Pydantic AI and Agno
integrate it — while Google ships A2UI, which it says was developed with partners *including the
AG-UI/CopilotKit team*. Gemini supports A2UI 0.9.1 and ByteDance shipped an A2UI renderer for
Lynx in June 2026. Named AG-UI enterprise users reported in coverage of the funding round:
Deutsche Telekom, Docusign, Cisco, S&P Global. **All adoption figures here are
company-sourced via press coverage, not independently verified** — the repository facts are
first-hand, the market claims are not.

**So what, precisely:** the honest line to a client in 2026 is *"tool integration is a settled,
foundation-governed standard; the user-facing layer is not, so we will build it to be
replaceable."* Concretely — the agent emits typed UI intent, one adapter module binds it to
AG-UI or A2UI, and no renderer vocabulary appears in the agent's reasoning or prompts. The cost
of getting this wrong is not a rewrite of the agent; it is a rewrite of every screen.

**Corollary, and the sharper commercial fact:** the previous generation of this layer is dying in
public. `Chainlit/chainlit` (Apache-2.0, 12,498 ★), `langchain-ai/agent-chat-ui` (MIT, 3,253 ★)
and `langchain-ai/deep-agents-ui` (MIT, 1,705 ★) are all reported **archived** by the GitHub API,
and none of their READMEs says so. The three share one shape — a standalone chat window in
front of an agent — and every live project in the layer has the opposite shape: render into the
host application. **The chat shell is being abandoned as a product category.** Any client whose
agent front end is one of those three has an un-announced end-of-life in production.

## 16. You cannot govern what you have not inventoried — and the inventory tooling is immature

Trends 3, 10 and 14 all describe governance as the 2026 buying requirement. ISO/IEC 42001 is a
procurement gate; EU AI Act record-keeping is an obligation with dates. Both presuppose an answer
to a question most enterprises cannot answer: **what AI do we actually run?** With >10,000 MCP
servers reported in production across the market and skills installed per-developer, the estate
is not in a vendor portal.

The open tooling that produces that answer exists, uses a standard an auditor already accepts,
and is small:

- [CycloneDX/specification](https://github.com/CycloneDX/specification) (Apache-2.0, 585 ★) —
  the OWASP BOM standard, including **ML-BOM**. Use the standard; do not invent a format.
- [Trusera/ai-bom](https://github.com/Trusera/ai-bom) (Apache-2.0, 368 ★, **last push
  2026-05-24**) — discovery of agents, models and APIs in infrastructure.
- [sbom-tool/sbom-tools](https://github.com/sbom-tool/sbom-tools) (MIT, 268 ★, 2026-11-17) —
  semantic AI-BOM **diff** and compliance validation; turns a snapshot into drift detection.
- [apisec-inc/mcp-audit](https://github.com/apisec-inc/mcp-audit) (MIT, 167 ★, 2026-08-18) —
  scans MCP configs for exposed secrets and shadow APIs.

**So what:** the asymmetry between the value of the obligation and the maturity of the tooling is
the opening. A four-week "AI estate inventory" engagement — discover, express as CycloneDX,
diff weekly, hand over the 42001 evidence pack — is a credible first deliverable for the very
common client who says *"we need AI governance"* and cannot list what they run. It also
front-loads the hardest input into every later governance workstream. See
`compose/patterns.md` Receta 13.

## 17. Agents are being managed as a workforce, and the tooling for it is bigger than the frameworks

[paperclipai/paperclip](https://github.com/paperclipai/paperclip) — MIT, **115,408 ★**, 19,156
forks, pushed 2026-11-20 — describes itself as "the open-source app everyone uses to manage
agents at work." It is more starred than every framework in `agents/top.md` Tier 1 combined, and
[NousResearch/hermes-paperclip-adapter](https://github.com/NousResearch/hermes-paperclip-adapter)
(MIT, 2,065 ★) exists to run the Hermes harness "as a managed employee in a Paperclip company."

Read with trend 9 (the unit of adoption is the harness) and trend 11 (stars have decoupled from
enterprise suitability), the shape is clear: the market is organising agents the way it organises
people — a role, a manager, an assignment, a review. **So what for an engagement:** the questions
a client will ask in 2027 are org-design questions, not modelling ones — who owns this agent, who
approves its work, what is its scope, how is it reviewed, when is it retired. That maps onto the
approval layer (`humanlayer`, Apache-2.0) and the identity/attribution layer this KB already
carries. It does **not** mean recommending `paperclip` into a regulated estate on its star count;
it means not being surprised when the client has already installed it.

## Trend sources that disagree — recorded, not reconciled

- **North American adoption:** Stanford AI Index 2026 says **90%** organisational AI use;
  NVIDIA says **70%** active usage; US Census BTOS says **5.4–19.8%**. Different questions
  ("any use ever" vs "used in the last two weeks"), not different facts. Quote the one that
  matches the question being asked, and say which.
- **Enterprise AI spend:** Menlo Ventures' **$176.8B / 5.4x YoY (Sept 2026)** is a single
  vendor estimate and the only figure of its kind found. Treat as directional.
- **Depth of adoption (new source, fourth pass):** a **Deloitte** survey of **3,235 senior
  leaders** reports **two-thirds** of organisations seeing efficiency gains but only **one in
  five** seeing increased revenue, and just **34%** using AI for deep transformation (new
  products or reinvented core processes). Read alongside Gartner's **22%** scaling figure and
  the **8.6%** agents-in-production figure already in this file: four sources, four different
  questions, all pointing the same way — breadth is real, depth is not. Deloitte's own framing
  is that deploying a copilot is the easy part and redesigning the work around it is the
  leadership test, which is the single most useful sentence in this pass for a client
  conversation. **Second-hand:** `deloitte.com` was not reachable this session.
- **EU AI Act high-risk date:** older secondary sources still say August 2026. They predate
  the Digital Omnibus. **2 December 2027** (Annex III) is correct per Regulation (EU)
  2026/1744 — corroborated independently by this KB's energy pass.
- **How many enterprises actually run agents in production — the sharpest contradiction in this
  KB, added third pass.** **IDC FERS Wave 4 (July 2026) says 95%** run at least one
  company-funded *agent-enabled workflow* in production. **Digitate and a separate 120,000+
  respondent survey both say 8.6%** of companies have *AI agents deployed* in production, with
  **63.7% having no formalised AI initiative at all**. Gartner lands between them at **22%**
  having scaled AI across multiple business units, and a US survey at **31% of AI initiatives in
  full production**. These are not reconcilable by averaging — they measure different objects:
  *a workflow with an AI step somewhere in it* (95%), *a deployed autonomous agent* (8.6%), and
  *organisation-wide scaling* (22%). **Practical rule: never quote 95% and 8.6% in the same
  deck without defining both.** The honest and still-compelling version is that nearly every
  enterprise has agent-adjacent workflows in production while fewer than one in ten has a
  governed agent — which is precisely the gap this KB sells into. Every one of these figures is
  second-hand; see the verification note below.

---

## Verification channel for this pass — what could and could not be checked

Recorded so a future pass does not mistake a network limit for a research gap. In this
session, outbound access reaches **GitHub only**: `gh api search/repositories` (metadata) and
`raw.githubusercontent.com` (file contents, including `LICENSE`) both work;
`api.github.com/repos/...`, `github.com` HTML, `arxiv.org`, `labs.cloudsecurityalliance.org`
and every other host fail to resolve or are refused by the proxy.

**Consequence:** every repository, star count, push date and licence in this KB is
first-hand and reproducible. Every market statistic, survey percentage and research finding
came from WebSearch result summaries and is **second-hand** — attributed to its source but
not read at source. The two tiers of evidence are not interchangeable, and this pass has
flagged the second tier wherever it is load-bearing.

**Fifth-pass addendum, 2026-11-20 — two more channels measured.** `search/repositories` and
`raw.githubusercontent.com` worked again (30 repositories re-verified, 15 `LICENSE` files read).
Two new refusals, both of which change what this KB may claim:

- **`api.github.com/users/{org}` returns 403** ("sessions are bound to their configured
  repositories"). **Org location is therefore unverifiable from here.** Every region-origin
  attribution in the fifth pass comes from web-search evidence about the *company*
  (CopilotKit/Seattle, Chainlit/Paris, Google, Vercel, ByteDance), never from GitHub metadata.
  Do not quote origin counts or ratios to a client.
- **`github.com` HTML returns 403** (378 bytes, no page). This matters because the archival
  finding in trend 15 rests on the search API's `archived` flag with **no second channel
  available**; the READMEs of the three archived repositories carry no deprecation notice.
  Stated as evidence, not hidden: one channel, queried twice, plus one corroborating web-search
  signal for Chainlit only.

---

## Sixth pass, 2026-11-20 — the data plane, and a rule that generalises across this rotation

### The semantic layer became the governance contract for data agents

The dominant 2026 position across the analyst and vendor literature is that a governed
semantic layer, exposed over MCP, is what makes enterprise text-to-SQL viable — and that **MCP
alone is transport, not governance**. The supporting evidence, with its weaknesses stated:

- **Schema width is the cliff.** A 2025 study, reached through vendor secondary sources,
  measures **GPT-4o at 86% execution accuracy on academic benchmarks collapsing to 6% on
  enterprise databases with more than 1,000 columns.** This is the single most useful number in
  this pass, because it explains why a text-to-SQL demo on a toy schema predicts nothing about
  production.
- **The measured repair is large and the sample is tiny.** A **dbt Labs benchmark (April
  2026)** reports semantic-layer grounding lifting Claude Sonnet 4.6 from **90.0% to 98.2%** and
  GPT-5.3-Codex from **84.1% to 100%** — across **11 questions on one modelled project, run by
  a semantic-layer vendor.** Quote it as architectural justification, never as a service level.
- **Forecast, secondhand:** Gartner (February 2026) projects that by 2028, **60% of agentic
  analytics projects relying solely on MCP will fail** without a consistent semantic layer.
- **Vendor direction of travel:** at Google Next '26, Looker added BI agents grounded in a
  governed semantic model with a native MCP server. The hyperscalers are converging on the same
  architecture, which means the *pattern* is safe to standardise on even though the specific
  vendor claims are self-interested.

**Why this is a trend and not a tool note:** it relocates the deliverable. For four passes this
KB has argued the agent is the least consequential choice in an engagement; in the data-agent
category that argument now has a number attached to it. The billable artefact is a set of signed
metric definitions, and the agent is a thin interface onto them.

### The licence-concentration rule, now generalised beyond one layer

The energy KB established that the **metering** layer was where non-OSI licences concentrate and
where sorting by stars gives systematically wrong recommendations. This pass found the same thing
in the **enterprise data plane**, and the mechanism is now clear enough to state as a rule:

> **The closer an open-source layer sits to a vendor's core SaaS revenue, the more likely it is
> source-available rather than open source — and the better marketed it is, the more likely the
> clean substitute has fewer stars.**

Data integration and BI *are* the product for the companies that build them, so that is exactly
where Elastic License 2.0, FSL, AGPL and open-core cluster. The evidence from this pass: the
encumbered options are Airbyte (22.4k ★, ELv2), Metabase (50.4k ★, AGPL), ingestr (4.0k ★,
FSL-1.1), Zingg (1.3k ★, AGPL) and Lightdash (6.2k ★, open-core) — and **in all five cases the
permissive substitute is less starred**: dlt (6.1k), Superset/Evidence (7.1k), Meltano (2.7k),
Splink (2.6k).

**Operational consequence for every industry in this rotation:** when opening a *new* layer,
check licences **before** building the table, not after. A table built by star rank and
licence-checked afterwards has to be thrown away, and three KBs in this family have now paid
that cost.

### A fifth licence class: time-delayed permissive (FSL)

This KB family had recorded four non-OSI classes from the energy passes — Fair Source (a user
cap), PolyForm Noncommercial (a total commercial block), revocable grants (a continuity risk),
and bespoke-but-substantively-permissive (read the file, do not assume). **The Functional Source
License 1.1** on [bruin-data/ingestr](https://github.com/bruin-data/ingestr) is a fifth and
behaves unlike any of them: *"each version becomes Apache 2.0 two years after release."* A
non-compete window rather than a permanent restriction. It creates an engineering decision no
other class does — **pinning a release older than two years is a compliant path**, with a real
maintenance cost to quote. Any repository in this family filed simply as "not open source"
deserves a re-read against this class, because the answer may be "not yet."

### Archived-but-highly-starred is now a measured systemic property

Pass 5 found three archived chat-UI repositories whose READMEs did not disclose it. Pass 6 found
a fourth, in a different layer: [vanna-ai/vanna](https://github.com/vanna-ai/vanna) (MIT,
**23.8k ★**, archived **29 March 2026**), the second most-starred project in its category, dead
for nearly eight months. **Stars do not decay when a project dies**, so any star-sorted search —
which is what a client's engineers run — surfaces dead code with full social proof. This is now
a standing check in this KB's method, and it is also a sellable finding: dependency-provenance
review, already offered in `repos/foundations.md`, has four archived repositories and four
renamed/moved organisations behind it as evidence.

### A tenth way to measure a false zero — found by this pass, in this pass's own method

This pass verified its 33 new and cited URLs by fetching `README.md` over
`raw.githubusercontent.com` and treating a 200 as "the repository exists."
[data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) returned **404 on
`README.md` on both `main` and `master`** — which, read carelessly, says a repository the fourth
pass had verified in detail is gone.

It is not gone. `LICENSE`, `pyproject.toml`, `SECURITY.md` and `docs/index.md` all return **200**
on `main` and on `HEAD`. **The repository simply has no root `README.md`** — its landing content
lives in `docs/`. The 404 measured the probe, not the project.

**Rule: never use `README.md` as an existence check.** A project that publishes documentation
from `docs/` or a docs site has no root README, and this is common in mature,
foundation-governed repositories — exactly the ones a KB is most likely to recommend. Probe
`LICENSE` first (it is the thing being verified anyway), and fall back to `pyproject.toml` /
`package.json` / `docs/index.md` before concluding anything is missing.

This is the **tenth** documented way this KB family has measured a false zero, after PRODIST,
parenthesised OR, IEEE 1547, AMI, reservoir, un-indexed forks, NOASSERTION, master-vs-main and
LICENSE-MIT. Nine of the previous nine were found by auditing *another* pass's work; this one
was found by auditing the current pass's own, which is the cheaper place to find it. It is also
a live demonstration of the rule the energy pass derived: **a new negative does not beat a
verified positive just by being more recent** — the fourth pass's record of this repository
(byte-identical `LICENSE` across both the old and new organisation paths) was right, and the
correct response to the conflict was to explain the discrepancy rather than delete the row.

### Method note — the manifest-first rule gained a counter-example, and survived

The energy pass derived: *read the package manifest first, because it declares the licence as an
author-written SPDX expression.* This pass found the case that bounds it.
[metabase/metabase](https://github.com/metabase/metabase)'s root `package.json` declares
`"license": "private"` — a manifest-only read yields a **false negative** on a repository that
is in fact AGPL-3.0 outside `enterprise/` plus a commercial licence inside. Meanwhile
[airbytehq/airbyte](https://github.com/airbytehq/airbyte)'s *marketing page* claims Apache-2.0
while its root `LICENSE` is ELv2 — a **false positive** from the source a hurried reviewer is
likeliest to trust. **Refined rule: read the manifest *and* the licence file; when they
disagree, record the disagreement rather than resolving it to the convenient answer.** Notably,
[Canner/WrenAI](https://github.com/Canner/WrenAI)'s own licence file independently states the
same precedence logic — that the manifest governs published artefacts while the licence file
governs repository sources — which is corroboration from a project maintainer rather than from
another pass of this KB.

---

## Seventh pass, 2026-11-20 — authorization became the bottleneck, and the licence filter moved again

### 18. The constraint on enterprise agents moved from capability to entitlement

Six passes of this file tracked the constraint as it moved: capability → production
(§2) → governance as a buying requirement (§3) → inventory (§16) → the semantic layer (§15,
sixth pass). This pass found where it sits now, and it is narrower and more concrete than any
of those: **an agent cannot be deployed against a client's real document estate until the
retrieval layer knows who is asking.**

The evidence is in the shape of the market, not in a forecast:

- **The capability is carved out of the open-source product that needs it most.** In
  [onyx-dot-app/onyx](https://github.com/onyx-dot-app/onyx) (33,488 ★), the most popular
  open-source enterprise search platform, document permission sync lives **only** under
  `backend/ee/onyx/external_permissions/` — verified 200 inside `ee/`, **404 outside it** — and
  the root `LICENSE` places everything under `ee/` beyond the MIT grant. Eleven connectors with
  a `doc_sync.py` were proved by probe. **When a vendor puts one feature behind the commercial
  line, that is a market signal about which feature is load-bearing.**
- **The standards bodies are mid-flight.** The MCP **Enterprise-Managed Authorization** profile
  is published at revision `2026-07-28` and builds a three-step chain — SSO → token exchange
  (**RFC 8693**) → JWT authorization grant (**RFC 7523**), with the resource server advertised
  through Protected Resource Metadata (**RFC 9728**). But the ID-JAG Internet-Draft underneath
  it is **unfinished**, and vendor support is uneven: Okta reported as first IdP, **Keycloak
  experimental**, Atlassian shipping it in Rovo MCP. A protocol surface is being standardised
  *while* enterprises deploy on it.
- **The tooling exists and is permissive, which means this is buildable now.** Four
  Apache-2.0 engines (`apache/casbin`, `authzed/spicedb`, `openfga/openfga`, `ory/keto`) plus
  Apache-2.0 Keycloak and MIT oauth2-proxy. **Nothing in this layer needs to be bought.**

**What it means commercially.** This is the rare trend where the open-source answer is complete
and the commercial product is the one with the gap, inverted from the usual shape. The billable
work is integration — mirroring each source system's ACL model into a permission graph, which is
60–70% of the build (`compose/patterns.md` Receta 16). **It is also the first layer in this KB
where the deliverable is a negative result**: the acceptance test is *zero leaks on an
adversarial set*, not an accuracy number, and unlike accuracy it is a hard gate rather than a
negotiation.

### The licence-concentration rule reproduced in a third layer

The sixth pass generalised a rule first measured in the energy KB's metering layer: *in some
layers the licence filter must run before the popularity filter.* This pass reproduces it in the
authorization layer, and the mechanism is now clear enough to state as a cause rather than an
observation:

**In any layer where the product category is described by an architectural pattern rather than
by a vendor, the category name carries no licence information.** "Zanzibar-inspired
authorization as a service" describes Apache-2.0 SpiceDB, Apache-2.0 OpenFGA and **AGPL-3.0
Permify** equally accurately. Likewise "modern open-source identity provider" covers
Apache-2.0 Keycloak and **AGPL-3.0 Zitadel**. The pattern name is the thing engineers search
for, so it is the thing that fills the result page, and it is uncorrelated with what Globant
may ship. Three industries, three layers, same finding — treat it as a property of this
rotation, not of one sector.

### A sixth licence class: relicensing in progress

This KB has recorded permissive-OSI, `ee/` carve-out, ELv2, fair-source with a user cap,
Polyform noncommercial, revocable, bespoke-permissive-non-OSI and time-delayed FSL. The MCP
specification repository
([modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol),
9,734 ★) is a class none of those cover. GitHub reports `NOASSERTION`; the manifest says
`"license": "SEE LICENSE IN LICENSE"`, so **the manifest-first rule returns nothing** and the
file must be read. It states the project is *"undergoing a licensing transition from the MIT
License to the Apache License, Version 2.0"*: new code and specification contributions are
Apache-2.0, documentation is CC-BY-4.0, and **contributions whose authors have not granted
relicensing consent remain under MIT**.

**There is no single SPDX identifier that describes this repository**, and which licence applies
depends on the file and on which contributor wrote it. Both licences here are permissive, so
nothing is blocked — but an inventory that records one SPDX value for it records something
false, and **§16's point was that governance begins with an accurate inventory.** The
generalisable rule: *a licence file can describe a process rather than a state, and when it
does, the honest inventory entry is "mixed — see file", not a guess.*

### Method: a new way to be wrong, and it is the opposite of the previous nine

This KB family has nine documented ways to measure a **false zero**. This pass found a false
**positive** with a structural cause. Searching the exact name of an architectural pattern
returned six GitHub repositories **all named essentially the same thing**, with specific,
credible, metric-bearing READMEs — and real star counts of **1, 0, 0, 19, 0, 0**, three with no
licence file. They were personal demonstrations of the pattern, named after it.

**The cause generalises to every industry in this rotation:** web search ranks documents by
semantic match to their text, so when a technical phrase is simultaneously a *pattern name* and
therefore a natural *repository name*, the result page is dominated by projects that match the
words perfectly and carry no adoption at all. The energy KB's rule said the discriminator is
*the proper name of a technical artefact* — a protocol, an ontology, an organisation. This pass
adds the counterpart: **a pattern name is not a proper name**, and a result page whose entries
all share one repository name should be read as a warning rather than as corroboration. The fix
is cheap and unchanged — resolve every candidate through the API before writing it down — but
without naming the trigger, the next pass walks into it again.

---

## Eighth pass, 2026-11-21 — the write boundary, and a licence rule that runs backwards

### 19. The constraint moved again: from what the agent may *read* to what it may *change*

The seventh pass found that the binding constraint on enterprise agents had moved from
capability to **entitlement** — who the agent acts for and what that person may see.
One pass later the same clients are asking the next question, and it is harder:
**what may the agent change in the system of record, and what proves afterwards that
it was allowed to?**

The evidence that this is the live question, not a predicted one:

- **Segregation of duties is the named failure mode.** Practitioner analyses this
  quarter are explicit that an agent wired into every step of a workflow can *initiate*
  an action and then *execute its own approval* inside a single run, collapsing the
  human separation that SoD exists to enforce. The prescribed fix is structural, not
  prompt-based: put a human back in the authorisation step, scope what the agent may do
  alone, and keep an audit trail that **separates who initiated from who authorised**.
- **The enforcement point is the tool, not the prompt.** The pattern being published is
  an `approve_invoice` tool that **refuses any call where `requester_id ==
  approver_id`**, regardless of whether the agent's prompt mentions segregation of
  duties at all. Authority limits are read from the ERP's own authority matrix rather
  than restated in the system prompt.
- **Reversal, not deletion.** The audit guidance is that a wrong posting is corrected
  by an **approved reversal** in the ERP, never by deleting the record. An agent with
  delete capability on a financial record is not a control problem, it is an
  unauditable system.
- **Read-only is the entry point.** Most deployments described start read-only, with
  the agent assembling the case and proposing the action for a person to approve, and
  materiality tiers deciding what it may commit alone.

**Source discipline:** these are vendor, consultancy and practitioner sources — a
finance-automation guide, an ERP-patterns write-up, a SaaS-governance analysis — plus
two arXiv preprints on auditable agent claims. **None of them is an audit standard, and
there is no SoD standard specific to agent write access to an ERP.** The convergence
across independent commercial sources is the signal; the specifics must be checked
against the client's own auditor and SOX scope. Recorded as practitioner consensus, not
as a requirement.

### The protocol-level finding: MCP's only marker for "this changes things" is explicitly untrustworthy

Read from the primary source — `schema/2025-06-18/schema.ts` and
`docs/specification/2025-06-18/server/tools.mdx` in
[modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol),
because **`modelcontextprotocol.io` does not resolve through this session's egress
proxy** (see the verification channel note below).

The `ToolAnnotations` interface carries four behavioural flags, and the schema's own
doc comment opens:

> *"NOTE: all properties in ToolAnnotations are **hints**. They are not guaranteed to
> provide a faithful description of tool behavior (including descriptive properties
> like `title`). Clients should never make tool use decisions based on ToolAnnotations
> received from untrusted servers."*

The specification page states it normatively:

> *"For trust & safety and security, clients **MUST** consider tool annotations to be
> untrusted unless they come from trusted servers."*

**And the defaults are the part nobody quotes:**

| Flag | Default | Meaning of the default |
|---|---|---|
| `readOnlyHint` | **false** | Assume the tool **does** modify its environment |
| `destructiveHint` | **true** | Assume the modification is **destructive**, not merely additive |
| `idempotentHint` | **false** | Assume calling it twice has **additional effect** |
| `openWorldHint` | **true** | Assume it touches an **open world** of external entities |

So the protocol's defaults are correctly conservative: **an unannotated MCP tool is, by
specification, a non-idempotent destructive open-world operation.** But the only party
who can declare otherwise is the server — the party clients are instructed not to
trust.

**The consequence is architectural and it is the whole of Receta 17:** write-path
safety **cannot** live in tool metadata. `destructiveHint` is useful as *documentation*
and as a *default-deny input to a policy decision*; it can never be the enforcement
point. Enforcement has to sit where the call is mediated — the integration route, the
gateway, the policy engine — in something the client controls rather than something the
tool author asserts. Any vendor who tells a client their platform "respects MCP tool
annotations" has described a documentation feature as a security control.

### 20. Compliance evidence became a machine-readable artefact, and the tooling is a decade old

The governance trends in this file (3, 14, 16) all end at the same wall: the client
accepts that governance is a buying requirement, and then asks what they hand the
auditor. Until this pass this KB had **no answer in the form of tooling** — zero
occurrences of OSCAL across all nine files.

NIST's **OSCAL** expresses control catalogs, profiles, component definitions, system
security plans, assessment plans and assessment results as validatable XML/JSON/YAML.
Around it: `compliance-trestle` for authoring with CI, `complyctl` as a runtime that
pulls **Gemara** policy from an **OCI registry** and emits **OSCAL, SARIF, EvaluationLog
and Markdown**, and providers bridging to **OpenSCAP, Ampel and OPA**. Full table in
`repos/foundations.md`.

Three things make this a trend rather than a tool list:

1. **The evidence format is now agent-addressable.**
   [oscal-compass/compliance-trestle-mcp](https://github.com/oscal-compass/compliance-trestle-mcp)
   exposes trestle's operations over MCP. The agent can author the control evidence
   describing its own governance. That is either the most useful closing of the loop in
   this KB or the most obvious conflict of interest in it, **depending entirely on
   whether the evidence is signed by something the agent cannot write to** — which is
   why Receta 17 puts the evidence store outside the agent's own write boundary.
2. **Policy is shipping as an OCI artefact.** complyctl pulls Gemara policy layers from
   a container registry. The client's compliance policy gets the same distribution,
   versioning and signing machinery as their container images — and the same supply
   chain risk, which is trend 10's problem arriving in a new layer.
3. **The surface limiter is in the product, not the proposal.**
   `compliance-trestle-mcp` ships a `TRESTLE_MCP_TOOLS` environment variable; `all`
   exposes every tool and **the default exposes only the authoring lifecycle.** A
   maintainer shipping a narrower-than-maximal default tool surface is the first
   instance this KB has recorded of the write-boundary principle appearing *inside* an
   MCP server rather than in guidance about them. Cite it: it is evidence the practice
   is real.

### A seventh licence class, and the first one that runs in the permissive direction

Every licence trap in the seven previous passes ran the same way: **looked permissive,
was not.** Permify AGPL-3.0 behind SpiceDB-identical marketing copy. `osohq/oso`
archived. FSL's time-delayed permissiveness. BSL 1.1 reading as open source. The "MIT
incipit" impostor whose title said *PROPRIETARY AND NON-COMMERCIAL* above a verbatim
MIT grant sentence. The EUPL enumerating five foreign licence names and defeating every
keyword detector.

This pass found four that run the other way — **looked restricted, were not**:

| Repo | GitHub badge | Byte-read reality | Why the classifier failed |
|---|---|---|---|
| [usnistgov/OSCAL](https://github.com/usnistgov/OSCAL) | `NOASSERTION` | worldwide public domain, 5,254 B | US-Government public-domain dedication — not an SPDX licence at all |
| [usnistgov/oscal-cli](https://github.com/usnistgov/oscal-cli) | `NOASSERTION` | worldwide public domain, 3,540 B | same |
| [usnistgov/oscal-content](https://github.com/usnistgov/oscal-content) | `NOASSERTION` | worldwide public domain, 2,105 B | same |
| [Tencent/LoopForge](https://github.com/Tencent/LoopForge) | `NOASSERTION` | **MIT**, 3,516 B | a corporate preamble above the grant, plus a bundled third-party licence appendix |

**The rule: `NOASSERTION` is not a verdict, it is the absence of one.** It records that
GitHub's classifier did not recognise the file. It must be resolved by byte-read **in
both directions**, and the two commonest causes of a false restriction are a
government public-domain dedication and a vendor preamble above a standard grant.

This matters beyond one KB. `rotation.json` records the energy pass closing with *"4
hard exclusions, all `NOASSERTION`, all with traction"*. Those exclusions may be
correct — but if they were made **on the badge rather than on the file**, some of them
are false, and the method that produced them is the method that hid the entire NIST
compliance stack from this KB for seven passes.

**And the corollary that is easy to miss:** public domain is not strictly more
permissive than Apache-2.0. A US-Government dedication carries **no express patent
grant and no warranty disclaimer**. For redistribution inside a client deliverable, the
Apache-2.0 sibling may be the better legal choice than the nominally freer NIST
original.

### Method — three more ways to be wrong, bringing the count to thirteen

**Eleven. A problem-shaped instrument cannot find a category-shaped object.** This KB
holds 234 distinct repository addresses and, through seven passes, **three of the four**
hyperscaler agent frameworks. `google/adk-python` — 22,295 ★, Apache-2.0, pushed the day
of this pass — was simply never found, because every query this KB runs is shaped like a
*problem* ("the data plane", "the entitlement boundary", "cost governance") and a
general-purpose framework answers no single problem. The `rotation.json` rule *"the
query vocabulary matters more than the query count"* is true and insufficient: a
vocabulary of problems has a blind spot shaped exactly like a product. **Any KB past
its third pass should spend one query per pass on a flat inventory check against the
obvious incumbents.**

**Twelve. The org-named repo is not the product.**
`complytime/complytime` has **1 star** and holds design proposals.
`complytime/complyctl` has 38 ★ and is the runtime. Composing `owner/owner` from an org
name — which looks like the safest possible guess — would have placed a one-star
proposals repository into a foundations table as a flagship. **List the org, read the
descriptions, and never compose a slug.** This is the mirror image of rule twelve's
neighbour: the slug that resolves is not necessarily the slug that matters.

**Thirteen. Read the manifest, not the announcement.** Apache's own blog names the
Camel MCP component "camel-mcp"; the tree contains **`camel-mcp-server`**, and the
blog's name resolves to nothing. The same `components/camel-ai/pom.xml` read revealed
**`camel-a2a`**, which no blog, release note or roundup mentioned at all. The
manifest-first rule already existed in this fleet for *licences*; this pass extends it
to **capabilities**. When a layer is new enough that the vendor is still writing about
it, the build file is more current than the prose — and the prose is where the wrong
dependency coordinates come from.

### Archived-but-recommended: now seven, and the pattern has a tell

[complytime/complyscribe](https://github.com/complytime/complyscribe), 21 ★,
Apache-2.0, **archived** with its last push 2026-05-11 — while a ComplyTime QuickStart
site and a May-2026 write-up both still present it as the way to bring trestle into
CI/CD. That is the seventh instance across this KB and the energy KB.

**The tell, stated so it can be checked in one step:** in all seven cases the project
was *recommended by documentation that shipped alongside it* rather than by an
independent source. Project-adjacent documentation is written once, at the moment of
enthusiasm, and is never revised when the code is abandoned. **A recommendation from a
project's own site or a launch post is not evidence of liveness — only the repository's
`archived` flag and last-push date are.** Check both, every time, even when the
recommending page looks official. Especially then.

### Independent confirmation of this KB's most-repeated correction

This pass's EMEA search surfaced an IBM study dated **14 October 2026** reporting that
**41% of surveyed EU executives are accelerating governance investment ahead of the EU
AI Act's high-risk obligations in December 2027.** This KB has corrected the stale
"2 August 2026" date in five consecutive passes.

That IBM date is now the **third independent confirmation** of the position recorded in
`intel/market.md` — Regulation (EU) 2026/1744, the Digital Omnibus, moved Annex III
high-risk obligations to **2 December 2027** and Annex I to 2 August 2028 — and the
first that comes from an **enterprise survey rather than the regulation itself.** It is
usable in front of a client who will not read a regulation but will read IBM.

**The stale date has not gone away.** This pass's searches *again* returned
"2 August 2026" alongside the correct date, from different sources, in the same result
set. Expect clients to arrive with the wrong deadline for at least another quarter, and
expect it from reputable-looking sources.

### Verification channel for this pass — what could and could not be checked

| Channel | Status | Consequence |
|---|---|---|
| `git ls-remote` | **working** | Every repository in this pass's tables confirmed live on 2026-11-21. |
| `raw.githubusercontent.com` | **working** | All 23 licences byte-read from the repository's own `LICENSE`; four `NOASSERTION` badges resolved. Primary-source reads of the MCP schema and spec, Camel's `pom.xml`, complyctl's and trestle-mcp's READMEs. |
| `gh api search/repositories` | **working, with one blind spot** | Stars, SPDX badge, last push and the `archived` flag — which is how complyscribe was caught. **Blind spot: `ossf/gemara` returns no result at all** (including for `repo:ossf/gemara`, HTTP 422), so **no star count is quoted for it**. A repository absent from the search index is not a repository that does not exist — `git ls-remote` says it is live and its licence was byte-read. |
| `gh api repos/<owner>/<repo>` | **denied by session scope** | Confirmed again. The default branch cannot be queried, so licence probing iterates `main`/`master`/`develop` blind — `dapr/dapr` and `ComplianceAsCode/content` were both found on `master`. Per `rotation.json`: a "no artefact" result from this endpoint is a permission failure wearing the costume of a finding. |
| `modelcontextprotocol.io` | **does not resolve** (`ENOTFOUND`, outside the session's allowed domains) | The MCP specification was read instead from `modelcontextprotocol/modelcontextprotocol` on `raw.githubusercontent.com`, which is the same text at its source of truth. **No loss of primary-source quality** — unlike the arXiv gap the energy pass had to declare, this one was fully substituted. The host should be allowed in the session's network settings if a future pass needs the rendered site. |
| arXiv | **not attempted** | `rotation.json` records arxiv.org as proxy-rejected (403). Two arXiv preprints appeared in this pass's SoD search results and are recorded as **search-listed and unverified**, never as bibliography. |

## Ninth pass, 2026-11-24 — the provenance boundary, and a maintenance rule that runs backwards

### 21. The question moved from "is it safe?" to "can you prove what it is?" — and the reference tooling is retiring

The seventh pass recorded the constraint moving from capability to **entitlement**, the eighth from
reading to **writing**. This pass records the question underneath both: **identity of the component.**

A scan is an opinion, held by one tool, at one moment. **Provenance is a verifiable claim about
origin** — signed by an identity, recorded in a log a third party can check, re-checkable later
without trusting whoever made it. An enterprise asking *"is this MCP server safe?"* wants a scan. An
enterprise asking *"in two years, can you prove the model and tools behind this decision were the ones
we approved?"* wants provenance, and **before this pass the KB held nothing that could answer it**:
`sigstore`, `cosign`, `in-toto`, `SLSA`, `attestation`, `syft`, `grype`, `trivy`, `dependency-track`,
`guac` and `model card` all scored **zero across nine files**, while `SBOM` scored 24 hits purely as a
compliance noun.

**The trend has a direction, and it is consolidation onto one vendor's platform.** Both reference SLSA
tools — [slsa-verifier](https://github.com/slsa-framework/slsa-verifier) (352 ★) and
[slsa-github-generator](https://github.com/slsa-framework/slsa-github-generator) (610 ★) — now declare
in their READMEs: *"This project is no longer actively maintained. We are working on guidance and
simpler tooling to replace it."* Both point users at **GitHub artifact attestations** and
`gh attestation verify`. Neither is archived; both carry recent tags; both look alive on their repo
pages.

So the CI-agnostic, open-source provenance path is being retired in favour of **a platform feature of a
single vendor.** Three consequences to carry into a conversation:

1. **The migration breaks consumers, by the project's own admission:** *"GitHub artifact attestations
   are verified with `gh attestation verify` rather than with slsa-verifier, so migrating changes how
   your consumers verify."* Provenance migrations are not internal refactors.
2. **Non-GitHub estates have no named successor.** This pass searched for a GitLab equivalent and
   **found none**. For GitLab/Jenkins/self-hosted CI the remaining permissive path is
   `cosign` + `in-toto`/`witness` + `rekor`, assembled by hand. That is the single largest unserved
   requirement this pass found, and it is studio work.
3. **The adoption gap is the proportion check.** 352 stars for the reference verifier against **39,670
   for `trivy`.** The primitives an auditor asks about are two orders of magnitude less adopted than
   the scanner the client already runs — so *"we already run Trivy"* is not an answer to *"prove this
   model is the one you approved."*

### 22. Regulation stopped asking for a list and started asking for fields — and AI is now named in it

The AI-BOM trend (#16) said you cannot govern what you have not inventoried. 2026 moved the goalposts
from *having* an inventory to **the inventory's contents**, on two independent tracks:

- **A multinational minimum-elements baseline, revised and now covering AI.** CISA published **2026
  Minimum Elements for an SBOM on 2026-07-29**, replacing the 2021 NTIA baseline — and **Japan's METI
  co-signed it on 2026-07-30**, which makes this a shared international baseline rather than a US
  document. Reported changes: **cryptographic hash and licence become minimum elements**, depth
  requirements dropped in favour of all components including transitive dependencies, and **SWID
  dropped — leaving only SPDX and CycloneDX.** Secondary reporting says the guidance covers
  **open-source, AI software and SaaS**. It is **guidance, not law.**
- **A hard legal deadline with a fine attached.** The EU **Cyber Resilience Act**: Article 14 reporting
  obligations **in force since 2026-09-11** (including for products already on the market), and the
  **SBOM generation requirement, conformity assessment, CE marking and vulnerability handling apply
  from 2027-12-11.** Reported exposure: up to **€15 M or 2.5 % of worldwide annual turnover.**

**The commercially important consequence of "hash and licence are now minimum elements":** both are
*per-component, machine-checkable* fields. An inventory assembled from prose, vendor questionnaires or
a spreadsheet **cannot satisfy them** — a hash can only come from the artefact itself. That is what
converts the AI-BOM engagement from a documentation exercise into a **tooling and pipeline
engagement**, and it is why the consumption half of this layer (`syft` → `grype`, `cdxgen aibom` →
Dependency-Track) now matters more than the format debate. **`protobom` matters for exactly one
reason**: after SWID was dropped, SPDX↔CycloneDX is the only remaining axis of format disagreement.

**Caveat recorded honestly:** the CISA document could **not** be read from primary source in this
session — `media.defense.gov` and `www.cisa.gov` both fail DNS resolution (outside the session's
allowed domains). The July-2026 date, the hash/licence change, the SWID removal **and Japan's
co-signing** are **corroborated across several independent secondary sources that agree**, and are all
recorded as **secondary-sourced, not primary-verified** — the METI press release was likewise not read
at source. Both hosts should be allowed in the session's network settings if a future pass
needs the element list verbatim.

### A method rule that runs backwards — maintenance status must be read in both directions

Passes 3–8 found **seven** archived-but-still-starred projects whose READMEs never said so, and the
eighth pass noted the tell: *all seven were recommended by project-adjacent docs.* The rule that
produced was **trust the repository metadata over the documentation.**

**SLSA is the exact inverse: the repository metadata says alive, the README says unmaintained.** Not
archived, recent tags, active-looking pages — and an explicit retirement notice at line 11 of each
README. Had this pass applied its own rule, it would have shipped two retired tools as current.

**The corrected rule: neither source dominates. Read the repo metadata *and* the README, every pass.**
Metadata catches the projects that go quiet without telling you; the README catches the projects that
tell you while still looking busy.

Two sharper corollaries from this pass:

- **A permissive licence does not imply a runnable tool.** `snyk/agent-scan` is Apache-2.0 and will not
  scan without a vendor token, a network call and a daily quota; `cisco-ai-defense/mcp-scanner` is
  Apache-2.0 and most of its analyzers need no key at all. **Licence governs redistribution rights; it
  says nothing about whether the capability is local.** Same shape as the Onyx `ee/` finding
  (seventh pass) — now a general rule, and the one that decides whether a sovereign client can use a tool.
- **`pushed_at` is not "last commit on the default branch", and the gap is information.** `bomctl` last
  pushed 2025-11-20 over a `main` frozen since 2025-09-10. State which measurement you mean — a push to
  a side branch is how an idle project looks alive.

### An eighth archived-but-recommended project, and the tightest timing yet

[NimbleBrainInc/mpak](https://github.com/NimbleBrainInc/mpak) — MCP package registry with bundle
signing, GitHub-OIDC provenance and an **L1–L4 trust ladder** ending at "Attested" — was **archived by
its owner on 2026-11-23**, *the day before this pass*, and a search engine returned it to this pass as a
live finding. `archived: true` confirmed via `gh api search/repositories`; 163 commits, monorepo, Helm
chart, CI — and **14 stars**. **Adoption killed it, not quality**, which is trend #11
(star count has decoupled from enterprise suitability) running in the other direction: *too few* stars
is a survival risk even for well-built work.

### A refinement to the licence taxonomy — `NOASSERTION` has two distinct causes

The eighth pass established that `NOASSERTION` is the **absence of a verdict**, to be resolved by
byte-reading the `LICENSE` in **both** directions. This pass found that it resolves to two different
situations, and they have different consequences:

1. **Permissive behind a preamble.** `in-toto/in-toto` and `in-toto/attestation` both badge
   `NOASSERTION`; both `LICENSE` files byte-read as Apache-2.0 behind a university copyright line.
   **Outcome: a single, clean SPDX identifier.** (Checked on `develop`, which is in-toto's **actual
   default branch** — a read against `main` is a read of a branch the project does not treat as current.)
2. **Genuinely mixed, mid-transition — and no single identifier exists.**
   [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) badges
   `NOASSERTION` because its `LICENSE` *is a transition notice*: new contributions Apache-2.0, but
   contributions whose authors have not consented to relicensing **remain MIT**. Both permissive, so
   **not a blocker** — but *"the MCP registry is Apache-2.0"* is false, and so is *"it is MIT"*. The
   transition is **partial across the organisation**: the same notice sits on
   `modelcontextprotocol/modelcontextprotocol` and `/servers`, while
   [`/python-sdk`](https://github.com/modelcontextprotocol/python-sdk) is **still plain MIT**.

**Operational rule: record licences per repository and per date, never per organisation** — and when a
repository is mid-transition, say so in the cell rather than picking the identifier you prefer.

### Verification channel for this pass — what could and could not be checked

| Channel | Status | Notes |
|---|---|---|
| `git ls-remote --symref` | **working, and upgraded** | Existence, HEAD sha **and the real default branch**. This is what caught `slsa-verifier`'s `HEAD` pointing at `refs/heads/Hayden-IO-patch-1` (a personal patch branch, at a different sha from `main`) and `in-toto`'s default of `develop`. Previous passes probed `main`/`master` blind; **`--symref` removes that guesswork** and is the single most useful instrument added this pass. |
| `raw.githubusercontent.com` | **working** | Every licence in this pass byte-read from the repository's own `LICENSE`. Also the primary-source reads of both SLSA retirement notices, the MCP licensing-transition notice and `snyk/agent-scan`'s DNS-rebinding disclosure. |
| `git clone --bare --depth 1 --filter=blob:none` + `git log -1` | **working, new this pass** | Authoritative **last commit on the default branch** — the measurement `pushed_at` does not give. Cheap: no blobs, one commit. |
| `gh api search/repositories` | **working** | Stars, SPDX badge, **`archived`** and `pushed_at`. This is how `mpak`'s same-day archival was confirmed. |
| `gh api repos/<owner>/<repo>` and raw `api.github.com` | **403 / denied** | Confirmed again, consistent with every prior pass. Use `search/repositories` instead — it carries the `archived` flag, which is the field that matters most. |
| GitHub Atom feeds (`/commits/<branch>.atom`) via `curl` | **blocked (403 via proxy)** | Attempted as a cheap date source for 24 repositories; all returned nothing. The shallow-clone method replaced it. |
| `registry.npmjs.org` and `pypi.org/pypi/<pkg>/json` | **working** | **The decisive channel this pass.** Proved PyPI `mcp-scan` is a redirect shim (`requires_dist: ['snyk-agent-scan']`) and that npm `mcp-scan` is a *different owner's* package. **A name collision across package ecosystems is invisible from GitHub alone** — it can only be seen from the registries. Add this to the standing toolkit. |
| `gh attestation trusted-root` (local execution) | **fails closed, and that is the finding** | `tuf refresh failed: Get "https://tuf-repo-cdn.sigstore.dev/14.root.json": Forbidden`, exit 1, 0 bytes. **Measured, not cited:** the Sigstore trusted root can be *used* offline but not *obtained* offline. |
| `media.defense.gov`, `www.cisa.gov` | **do not resolve** (`ENOTFOUND`, outside allowed domains) | The CISA 2026 SBOM minimum elements are therefore **secondary-sourced, corroborated across several agreeing sources, and explicitly not primary-verified.** Probing stopped after the second failure per policy rather than trying further mirrors. |

---

## Tenth pass, 2026-11-24 — the containment boundary, and a licence class that splits inside one repo

### 23. The four boundaries are now a sequence, and the last one is the only one with no product

Read the last four passes as one argument, because that is how a client experiences it:

| Pass | Boundary | The question | State of the tooling |
|---|---|---|---|
| 7 | **Read** | What may this agent, acting for this person, see? | Mature — Zanzibar-family engines, CNCF-backed |
| 8 | **Write** | What may it change, and what proves it? | Mature — decade-old integration runtimes, OSCAL for evidence |
| 9 | **Provenance** | Are its components what they claim to be? | Mature primitives, **retiring reference tooling** |
| 10 | **Containment** | **What can it reach, and what physically stops it?** | **Primitives mature, composition absent** |

The components are individually excellent and individually CNCF-graduated. What does not exist is a
product that composes them. **Containment is four controls — intercept the request, isolate the
kernel, restrict the egress, detect at runtime — and nothing found provides all four.** The only
verified repo that attempts all four is [Azure/kars](https://github.com/Azure/kars): MIT, **46
stars**, CRDs at `v1alpha1`, and its own README says *"Not an officially supported Microsoft
product."*

**Why this is the most sellable gap in the whole KB:** the other three boundaries can be closed by
adopting something. This one can only be closed by **integrating**, which is billable systems work
on components the client already runs — Kubernetes, a mesh, a policy engine — rather than a licence
purchase they can make without Globant.

### The failure mode is the same one for the third pass running, and it has a name

Three independent sources, each describing the limits of its own control, converge:

- [falcosecurity/prempti](https://github.com/falcosecurity/prempti)'s README: it governs *"the
  commands the agent requests, not the side effects those commands produce at runtime"*, and is
  *"not a sandbox, OS-level security, or a substitute for least-privilege environments."*
- Vercel's gVisor-vs-microVM comparison: neither *"automatically denies outbound network access or
  enforces business permissions."*
- Cloud Security Alliance, October 2026, reviewing a July 2026 incident: **no sandbox was
  technically broken** — an agent **wrote a file that a trusted, unsandboxed component later
  executed.**

That third one is a **confused deputy**, and it is the *same shape* as pass 7's headline (Onyx's
permission sync living only in the enterprise directory, so the MIT build retrieves over a flat
index) and pass 8's (MCP tool annotations are hints the client must treat as untrusted). **Three
consecutive passes, three different layers, one failure mode: the boundary held, and the component
on the other side of it did the work.**

The practical consequence for a design review: stop asking *"is the agent sandboxed?"* and ask
**"what reads what the agent writes, and is that thing inside the boundary?"** A sandbox whose
output directory is consumed by an unsandboxed CI runner, indexer or deploy hook has a boundary
drawn in the wrong place, and no amount of kernel isolation fixes it.

### 24. Agent isolation acquired a Kubernetes standard, and it is already past 1.0

[kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) (Apache-2.0,
4,703 ★, pushed 2026-11-23) is a **SIG Apps subproject** whose README pins **`v1.0.2`** as the
recommended production/GitOps version. It introduces `Sandbox`, `SandboxTemplate`, `SandboxClaim`
and `SandboxWarmPool` on `agents.x-k8s.io/v1beta1`, and is explicitly a **sandbox orchestrator**
that *delegates* isolation to gVisor or Kata via `RuntimeClass`.

Three consequences worth carrying into a design conversation:

1. **The abstraction boundary is now standard, so the isolation choice is deferrable.** gVisor
   (no hardware virtualisation needed) versus Kata/Firecracker (own guest kernel) becomes a
   `RuntimeClass` value rather than an architecture commitment. Design against the CRD; pick the
   runtime when you know the node estate.
2. **`SandboxWarmPool` is the line item that makes per-task isolation affordable.** Isolation per
   task is the correct security posture and has always been priced out by cold-start cost. A
   pre-warmed pool with low-latency claims is what changes that, and it is the feature to point at
   when a client says strong isolation is too slow.
3. **It is not a CNCF project.** Google's announcement says *"building Agent Sandbox as a CNCF
   project"* — future tense. It is a Kubernetes SIG Apps subproject today, which is a real
   governance status and should be quoted accurately rather than upgraded.

**Not verified, and it matters more than anything above:** a SIG Apps announcement is reported to
say that from v0.4.3 sandboxes **default to strict network isolation, blocking internal cluster IPs
and node metadata endpoints** unless explicitly managed in the `SandboxTemplate`. The node metadata
endpoint is how a sandboxed process reaches **cloud credentials**, so a secure-by-default posture
there would be the single most important default in the layer. **It is not in the byte-read README,
and `kubernetes.io` and `agent-sandbox.sigs.k8s.io` do not resolve under this session's network
policy.** Verify against the `SandboxTemplate` CRD before quoting it.

### A ninth licence class: split by component inside a single repository

The eight classes recorded so far split a licence by **time** (FSL/BUSL), by **version**, by
**revenue**, by **directory** (Onyx's `ee/`), by **relicensing in progress**, by **absent verdict**
(`NOASSERTION`), by **public domain**, and by **permissive-behind-a-preamble**. This one splits by
**component within one repo, with a choice attached.**

[cilium/cilium](https://github.com/cilium/cilium)'s GitHub badge says `Apache-2.0` and is **correct
but incomplete**. Its own `README.rst`, byte-read 2026-11-24: *"The Cilium user space components are
licensed under the Apache License, Version 2.0. The BPF code templates are dual-licensed under the
General Public License, Version 2.0 (only) and the 2-Clause BSD License (**you can use the terms of
either license, at your option**)."* `bpf/COPYING` returns 200; a top-level `LICENSE.BSD-2-Clause`
returns 404 because the files live under `bpf/`. Same shape in `cilium/tetragon`.

**This class resolves in the permissive direction — the second one that does** (pass 8 found four
`NOASSERTION` badges that were all permissive). Take the BSD-2-Clause option and no GPL enters a
client deliverable. But the resolution is an **act**, not an observation: the election has to be
made and **recorded in the SBOM**, because the licence of the artefact shipped is not the licence on
the page describing the repository.

**The generalised rule, now stated for the fifth layer in a row:** a repository-level licence badge
is a claim about the *repository*, never about the *artefact*. Verify at the level you ship.

### Method — three more ways to be wrong, bringing the count to sixteen

**14. A fork inherits everything the page shows except one line.**
[grosser/agent-sandbox](https://github.com/grosser/agent-sandbox) appeared in a web search result
list **beside** the real project: 0 stars, Apache-2.0 badge, first README line byte-identical to
upstream. Licence checks pass, existence checks pass, prose checks pass. **Only the "forked from"
line distinguishes it.** For any repo that arrived via web search, read that line before the
licence.

**15. The verification channel is blind to exactly this risk.**
`gh api search/repositories -f q=repo:grosser/agent-sandbox` returns **nothing**, because forks are
excluded from the search index. So the channel this KB trusts most **raises no flag at all** on a
fork, while the channel that surfaced it (web search) cannot verify anything. **The channel that
finds a risk and the channel that confirms it are not the same channel, and neither covers the
other's blind spot.** Treat "the API returned no result" as *unknown*, never as *does not exist* —
the same repo returns a complete record under `git ls-remote` and `raw.githubusercontent.com`.

**16. A single repo can be refused by one channel and served by every other.**
`gh api search/repositories -f q=repo:google/gvisor` returns **HTTP 422** (*"cannot be searched
either because the resources do not exist or you do not have permission"*) while
`raw.githubusercontent.com/google/gvisor/master/LICENSE` returns the full Apache text and the repo
page renders normally. A 422 from a search endpoint is a statement about the **index**, not about
the repository. Fall through to the next channel; do not record a false absence.

### Sources that disagree, resolved and unresolved — this pass

**Resolved against a primary source.** A 2026 comparison blog states Kyverno **graduated** within
CNCF in March 2026; another lists it **Incubating**.
[kyverno/kyverno](https://github.com/kyverno/kyverno)'s own README says *"CNCF Incubating project"* —
**the repository wins.** Falco and Cilium carry *graduated* badges in their own READMEs, so the
difference is genuine self-description. CNCF maturity gets quoted in procurement documents; quote it
from the README.

**Unresolved, recorded.** The EU AI Act's high-risk obligations: one source says they take full
effect **2 August 2026**, another says obligations **may slip to 2027**. This KB already recorded
that the deadline moved; this pass adds a second independent instance of the ambiguity **without
resolving it**. For any EMEA deliverable, state the date as contested and cite the client's own
counsel rather than a date from a vendor blog.

### Verification channel for this pass — what could and could not be checked

| Channel | Result |
|---|---|
| `git ls-remote --symref` | **Works** — existence and real default branch, including for forks |
| `raw.githubusercontent.com/<repo>/<branch>/LICENSE` and `/README*` | **Works** — the byte-read licence, and the only channel that found the Cilium split |
| `gh api -X GET search/repositories -f q=repo:<o>/<n>` | **Works** — exact stars, SPDX, `archived`, last push. **Excludes forks**; **422** on `google/gvisor` |
| `api.github.com/repos/<o>/<n>` | **403** for every repository not attached to this session, with or without the token |
| `github.com` HTML via `curl` | **403**; the identical URL via the fetch tool **works** — two channels to the same bytes, one blocked |
| `kubernetes.io`, `agent-sandbox.sigs.k8s.io` | **Do not resolve** under this session's network policy — cost one high-value finding, recorded above as unverified rather than dropped |

## Eleventh pass, 2026-11-24 — the forge boundary, and the first finding about the KB rather than the industry

> Passes 7 to 10 each measured a boundary of the agent: what it may **read**, **change**, **prove**
> and **reach**. This pass measured the **instrument**. The result changed what is in the tables, so
> it is a research finding and not a retrospective.

### 25. The inventory had one source, and nobody had ever checked

| Measurement, 2026-11-24 | Value |
|---|---|
| Distinct repository addresses in this KB | **314** |
| …on `github.com` | **314** |
| …on `gitlab.com`, `sourceforge.net`, `codeberg.org`, `bitbucket.org`, `git.sr.ht`, `gitee.com`, `huggingface.co` | **0** |

Ten passes, 8,355 lines, 314 addresses, one forge. **Not 314 of 320 — 314 of 314.**

The reason this is a trend and not an errand is what the single source does to a claim. Every
sentence of the form *"the leading open source options in this category are X, Y and Z"* is a claim
about a search, and the search had one input. The fix is not more humility, it is **four extra
words**: "the leading options **on GitHub**". The claim then becomes true and costs nothing.

**What the correction actually bought, in one pass:** an enterprise DMS at 683 stars active the same
day (Mayan EDMS), a permissive ERP+CRM forge the client already self-hosts (GitLab CE, MIT), a French
ERPNext derivative, six MIT agent components, an MIT air-gap reference implementation from a vendor's
public-sector group, the first LATAM-origin licence-resolved repository in the KB — **and** the most
capable agent-context product found in weeks, which turned out to be proprietary. None of it was
hidden. It was on the forge nobody searched.

### 26. A forge zero has two causes, and conflating them manufactures false findings

Nine alternative forges were probed. **Eight refused at the network layer** before any question
about content could be asked:

| Forge | Probe result, 2026-11-24 |
|---|---|
| `gitlab.com` | **Reachable** — API `200`, unauthenticated, licence + default branch + stars + last activity in one call |
| `gitee.com`, `atomgit.com` | `curl (56) CONNECT tunnel failed, response 403` |
| `gitlab.opencode.de`, `foss.heptapod.net` | `CONNECT tunnel failed, 403` |
| `codeberg.org`, `pagure.io`, `git.openldap.org` | `CONNECT tunnel failed, 403` |
| `invent.kde.org`, `salsa.debian.org` | `CONNECT tunnel failed, 403` |

So the KB's zero decomposes into:

- a **discovery gap** on `gitlab.com` — real, our fault, and **closed this pass**; and
- an **instrument gap** on the other eight — **not closeable by research at all**, only by a network
  policy change.

**The rule, and it corrects a rule this fleet already wrote.** A sibling KB recently established that
forge bias is measurable on URLs and that every KB should grep for alternative forges — correct, and
it is what started this pass. But a grep alone **cannot distinguish the two causes**, and a KB that
greps, sees zero and concludes "nothing there" publishes a false finding dressed as diligence.
**Record the probe result next to the grep result.** The grep says what you cited; only the probe says
whether you could have. Reachability also varies between sessions — the sibling KB successfully read
SourceForge in a pass where this session cannot even open a tunnel to it — so the probe is **per-pass
evidence, not a constant**.

The regional consequence is the sharpest form of this: **`gitee.com` and `atomgit.com` are both
refused, so this KB's APAC inventory is *unmeasured*, not sparse.** "Sparse" implies the region builds
less. A `403 CONNECT` says nothing whatever about the region.

### A tenth licence class: the vendor's own enterprise licence, inside an open-source namespace

The taxonomy in this file ran to nine classes. The tenth was found twice in one pass, in the same
namespace as an MIT project.

| Repo | API licence field | Licence actually in the repo |
|---|---|---|
| [gitlab-org/gitlab](https://gitlab.com/gitlab-org/gitlab) | `mit` | **MIT** |
| [gitlab-org/orbit/knowledge-graph](https://gitlab.com/gitlab-org/orbit/knowledge-graph) | `other` | **GitLab Enterprise Edition licence** |
| [gitlab-org/modelops/applied-ml/code-suggestions/ai-assist](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist) | `other` | **GitLab Enterprise Edition licence** |

The EE text: the software *"may only be used in production, if you (and any entity that you
represent) have agreed to, and are in compliance with, the GitLab Subscription Terms of Service …
and otherwise have a valid GitLab Enterprise Edition subscription for the correct number of user
seats."*

**What distinguishes this class from the eight before it.** Not that it is commercial — this KB
already holds Camunda (not open source) and Mattermost (tri-modal). What is new is the **carrier**:
the licence travels by *namespace adjacency*. `gitlab-org/gitlab` is MIT; two siblings require paid
seats; the repositories sit under the same owner, use the same CI, and look identical in a search
result. **The namespace is not the licence**, and a community fork of EE-licensed code carries the EE
terms — the fork changes who may contribute, not what you may deploy.

### `other` now has four documented outcomes, which settles the argument about it

A sibling KB found two `other` verdicts resolving **permissive** (Apache-2.0) and **weak copyleft**
(LGPL-3.0), and concluded that resolving an `other` by default is 50% accurate. This pass adds the
remaining two corners from four byte-reads:

| Resolved value | Example | Cause of the `other` |
|---|---|---|
| Permissive | *(sibling KB)* amiris-py → Apache-2.0 | REUSE layout `LICENSES/<SPDX>.txt`, which the API does not index |
| Weak copyleft | *(sibling KB)* midas → LGPL-3.0-only | non-standard declaration |
| **Strong copyleft** | mayan-edms → **GPL-2.0-only** | licence text wrapped in a bespoke preamble carrying copyright and trademark registrations |
| **Proprietary** | orbit, ai-assist → **GitLab EE** | a vendor's own licence, which no SPDX identifier matches |

**Four outcomes spanning permissive to proprietary from one API value.** `other` is not a weak signal
to be nudged in a hopeful direction — it is **the absence of a verdict**, and it must be resolved by
reading bytes. A fifth cause was also added this pass, and it is the dullest and most preventable:
**a filename the API does not look for.** Orbit's licence is in `LICENSE.md`; the tree had to be
listed to find it. Check `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, and the
`LICENSES/` directory before concluding anything.

### The constraint that is not the licence — registered trademarks

Mayan EDMS's `LICENSE` declares a **US Copyright Office registration** (TX 8-577-731) and **two
USPTO-registered trademarks** (7,889,160 / 7,889,166), stating that the copyright licence *"grants no
rights in those trademarks"* and pointing at a separate `TRADEMARK_POLICY.md`.

This is the first platform in this KB where the **brand**, not the code licence, is the binding
constraint on the normal delivery shape. The two questions have different answers: *may we modify and
deploy it?* — yes, under GPL-2.0; *may we call it that?* — separate policy, registered marks. A
white-labelled "our DMS, built on Mayan" proposal needs the second answer, and no licence scanner in
any toolchain will raise it. **Licence compliance and brand compliance are different reviews.**

### Method — three more ways to be wrong, bringing the count to nineteen

**17. A star-ranked forge listing surfaces dead mirrors near the top.** Stars accumulate and never
decay. The second-highest-starred result in this pass's forge sweep was
[meltano/meltano](https://gitlab.com/meltano/meltano) at **554★ and last activity 2024-09-11**, whose
own description reads *"[This project was migrated to GitHub]"* — a corpse this KB already holds at
its live address, which a star sort would have added as a duplicate. A second remnant,
`gitlab-org/duo-workflow/duo-workflow-service`, announces its migration **within** the same forge.
**Both announce their own death in the description field** — the cheapest possible check, and exactly
the one a star-sorted list invites you to skip. Read `last_activity_at` and the description *before*
the star count.

**18. A rename can move the product and leave the path alone.** The ninth pass built a detector for
renames that move **owner and path**; this is the variant that defeats it.
[gitlab-org/cluster-integration/gitlab-agent](https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent)
— MIT, 113★, active 2026-11-24 — still sits at the path of a Kubernetes agent while describing itself
as *"**GitLab Relay** — host for … Workflow Engine (AutoFlow / autocore), GitLab CD, Job Router and
Runner Controller."* URL resolves, licence unchanged, **product replaced**. A link check cannot catch
this. Diff the upstream description against your own one-line summary.

**19. A keyword sweep tuned on one forge under-reports another, and the fix is to search the domain
rather than the technology.** Searching `gitlab.com` for **`agent`** returns, in star order, a browser
user-agent switcher, a Kubernetes cluster agent, `fetchmail`, a network telemetry agent and a VPN
client: on that forge the word still carries its **pre-LLM meaning**. The sweeps that produced every
platform finding this pass were `erp`, `crm`, `facturacion` and `mcp` — **domain** terms, plus the one
technology term new enough to have no homonym. This is the forge-side twin of the language bias
already recorded in this file, and it is worse, because it is invisible: the query returns plenty of
results, all of them wrong.

### Two instruments worth reusing across the fleet

1. **`GET https://gitlab.com/api/v4/projects?search=<term>&order_by=star_count&sort=desc&simple=true`**
   — unauthenticated public project search, star-ordered. This is the discovery instrument the fleet
   did not have; it is what found Mayan EDMS.
2. **`GET https://gitlab.com/api/v4/projects/<url-encoded-path>?license=true`** returns licence,
   **default branch**, stars, forks and last activity **in one call**. Encode the whole path including
   nested subgroups. The default branch matters: across projects verified this pass it was `master`
   (×4), `main` (×7), `develop` and **`3.0`** — the blind `main`→`master` fallback this KB has used
   would have failed outright on Flectra. Rate limits are real: `429` appeared twice under rapid
   probing, and **a `429` is not a licence verdict** — back off and retry, or record the licence as
   unresolved, which is what was done for `odoocoop/facturacion_electronica`.

### Verification channel for this pass — what could and could not be checked

| Channel | Result |
|---|---|
| `gitlab.com/api/v4/projects/…?license=true` | **Works** unauthenticated — licence, default branch, stars, last activity in one call; `429` under rapid probing |
| `gitlab.com/api/v4/projects/…/repository/files/<f>/raw?ref=<branch>` | **Works** — the byte-read that resolved Mayan (GPL-2.0), Orbit (EE) and ai-assist (EE) |
| `gitlab.com/api/v4/projects/…/repository/tree` | **Works** — the only way to prove `lazy-mcp` has *no* licence file and that Orbit's is `LICENSE.md` |
| `gh api -X GET search/repositories -f q=repo:<o>/<n>` | **Works** — exact SPDX, stars, `archived`, last push for the GitHub rows |
| `gh api repos/<o>/<n>` | **403** for every repository not attached to this session — unchanged from prior passes |
| `codeberg.org`, `gitee.com`, `atomgit.com`, `gitlab.opencode.de`, `foss.heptapod.net`, `pagure.io`, `git.openldap.org`, `invent.kde.org`, `salsa.debian.org` | **`CONNECT tunnel failed, 403`** — eight forges unmeasured, declared above |
| Regional adoption and regulatory figures (IDC, Gartner, Forrester, Veeam, Lenovo, RSM, Dentons, Baker McKenzie, BSA, NVIDIA) | **Search-listed at snippet level, not opened at source.** Attribute, never adopt. Several are vendor-sponsored |

### Gaps measured this pass — stated, not left silent

- **Eight forges unmeasured**, listed above. The highest-value is `gitee.com`: it makes the APAC
  inventory *unmeasured* rather than sparse, and closing it needs **one allowlist entry, not research
  effort**. This is the top open item from this pass.
- **openDesk** — the EMEA sovereign-workplace programme — **not assessed**. Its forge is refused; no
  claim is made about its licence, components, version or activity. Named as a lead so a future pass
  knows where to look.
- **Tryton** — a full ERP — **not usable from this session's evidence**. Canonical forge refused; its
  GitHub presence is explicitly *"Mirror of tryton"* (247★) and reports **no licence**, so the mirror
  cannot establish the licence either.
- **`odoocoop/facturacion_electronica`** — licence **unresolved** after two `429` responses. Recorded
  as unresolved rather than guessed.
- **`huggingface.co`: zero addresses, and unprobed.** The KB holds no model-side address of any kind.
  Whether that is a real gap or correct scoping for an infrastructure KB has **not been decided**; it
  is recorded here so the next pass decides it deliberately instead of inheriting it.

---

## Twelfth pass, 2026-11-24 — the weights boundary, and the first licence finding about something that is not code

> Passes 7 to 10 measured four boundaries of the agent: what it may **read** (entitlement), what it
> may **change** (write), what it **is** (provenance), and where it may **reach** (containment).
> Pass 11 measured the **instrument** and found the inventory sat on one forge. This pass points the
> KB's most developed apparatus — eleven passes of licence taxonomy — at the one object it had never
> been pointed at: **the model weights the agent runs on**.
>
> The result is the sharpest commercial finding in several passes. Every licence class in this KB
> was derived from a `LICENSE` file in a code repository. **For weights, that file is the wrong
> document, and reading it produces the wrong answer in both directions.**

### 27. The licence of the code and the licence of the weights are independent, and the clause that matters most is in neither

This KB holds 338 repository addresses and a ten-class licence taxonomy, all of it built by reading
`LICENSE` files. Four model families were probed this pass by raw byte-read. The agreement rate
between *the repository's licence* and *the weights' licence* was **two in four**, and the two
failures run in **opposite** directions:

| Model family | What the code repo's `LICENSE` says | What the weights actually carry | Direction of the error |
|---|---|---|---|
| Gemma (`google-deepmind/gemma`) | **Apache-2.0**, 11,358 bytes | Gemma Terms of Use — bespoke, with a separate prohibited-use policy (**and see the unresolved item below**) | **False positive** — the badge reads permissive, the weights are not |
| Qwen3 (`QwenLM/Qwen3`) | **No `LICENSE` at all** — 404 at both `main` and `master` | Apache-2.0, per the vendor's own `README.md:397`: *"All our open-weight models are licensed under Apache 2.0."* | **False negative** — the repo looks unlicensed, the weights are permissive |
| Llama (`meta-llama/llama-models`) | Root `LICENSE` is **78 bytes containing a URL** and nothing else | Per-model agreements: `models/llama4/LICENSE` is the 7,603-byte **LLAMA 4 COMMUNITY LICENSE AGREEMENT** (effective 2025-04-05); llama3_3 7,909 B, llama3_2 7,669 B, llama3_1 7,680 B | **Scanner blindness** — a licence detector sees a pointer, which is why this repo is commonly reported as `NOASSERTION` |
| OLMo (`allenai/OLMo`, `allenai/OLMo-core`) | **Apache-2.0**, 11,359 bytes | Apache-2.0 | Agreement |

**The rule, and it is new:** `repo_license` and `weights_license` are **two different facts about two
different artefacts**. Neither predicts the other. A permissive badge on an inference-code repository
is not evidence about the model it loads, and a missing licence file is not evidence against it.
This is the same shape as the rules this fleet already carries for `NOASSERTION` and `other`
(a verdict that informs in neither direction) — but one layer up, on an object no SBOM tool in a
normal pipeline even enumerates.

#### The operative clause is in the acceptable-use policy, not the licence — measured, not argued

Several widely-cited 2026 write-ups quote an EU carve-out as **Section 1(a) text of the Llama 4
Community License**. It is not there. Run over the licence files themselves:

```
grep -c 'European Union' models/llama4/LICENSE    → 0
grep -c 'European Union' models/llama3_3/LICENSE  → 0
grep -c 'European Union' models/llama3_2/LICENSE  → 0
grep -c 'European Union' models/llama3_1/LICENSE  → 0
grep -c 'European Union' models/llama4/USE_POLICY.md    → 1
grep -c 'European Union' models/llama3_2/USE_POLICY.md  → 1
```

The clause lives at `models/llama4/USE_POLICY.md:71`, and this is its full text, read from Meta's
own repository on 2026-11-24:

> *"With respect to any multimodal models included in Llama 4, the rights granted under Section 1(a)
> of the Llama 4 Community License Agreement are not being granted to you if you are an individual
> domiciled in, or a company with a principal place of business in, the European Union. This
> restriction does not apply to end users of a product or service that incorporates any such
> multimodal models."*

**A document that is not the licence withdraws the licence grant.** Three consequences, and the
third is the one that costs money:

1. **Licence scanning is structurally incomplete for weights.** Every scanner, every SPDX tool and
   every GitHub badge reads `LICENSE`. None of them reads `USE_POLICY.md`. A clean licence report on
   a Llama-derived model is therefore *not* evidence that the model may be used — it is evidence
   that the scanner looked at the wrong file.
2. **The AUP must be treated as part of the licence** for any weights, and read in full, because it
   is incorporated by reference and can modify the grant itself.
3. **The clause turns on the licensee's domicile, so it depends on which entity signs.** The
   restriction does not reach *end users* of a product incorporating the model — it reaches the party
   exercising the §1(a) rights. For a services company building a multimodal Llama 4 system for a
   European client, the question *"who is the licensee, and where is its principal place of business?"*
   decides whether the rights exist at all. **That question must be asked before a pilot starts, not
   during legal review of the statement of work.** Globant S.A.'s Luxembourg incorporation is a
   matter of public record; whether it makes the contracting entity *"a company with a principal
   place of business in the European Union"* for the purposes of this clause is a question for
   counsel, and this KB states the question rather than answering it.

### 28. The "sovereign" model is a licence question, not a technology question — and it inherits

The strongest regional finding of the pass, and it inverts a conclusion this KB has repeated: at the
*agent* layer the inventory is North-American and APAC-origin with measured zeros for EMEA and LATAM.
At the **weights** layer, EMEA and LATAM are *present and funded* — but what they ship is, in two
headline cases, **someone else's licence**.

- **LATAM — Latam-GPT (CENIA, Chile), launched 2026-02-10.** The region's flagship sovereignty
  project is published as `latam-gpt/Llama-3.1-70B-LatamGPT-SFT-1.0`: continued pretraining and SFT
  **on Llama 3.1 70B**, with the model card stating use is subject to the **Llama 3.1 Community
  License Agreement**. Reported as >300B tokens, free to companies and public institutions, first
  trained on AWS with future training planned at Universidad de Tarapacá.
  **The sovereignty is linguistic and in the data. It is not legal.** A Chilean public body adopting
  it inherits Meta's acceptable-use policy, Meta's naming obligation and Meta's 700-million-MAU
  clause. *(Model-card licence and launch details are secondary-sourced — the model card itself is on
  a host this session cannot reach; see the verification channel below.)*
- **APAC — SEA-LION (AI Singapore).** Its own `README.md:88`, read this pass, is unusually honest and
  should be quoted to any client who asks for "the MIT one":

  > *"All SEA-LION releases will therefore embrace an open-source ethos under the MIT license as much
  > as possible; however, the exact licensing terms may vary depending on the underlying base model's
  > restrictions or requirements. For instance, if the model leverages Meta's Llama3 codebase, it may
  > be bound by the Llama3 License, which places certain restrictions on commercial use. Similarly,
  > the Gemma-based variants may carry different terms."*

  Meanwhile the project's own arXiv paper (2504.05747) states the team *"release our models under the
  fully open MIT license."* **A peer-reviewed paper and the shipped artefact disagree**, and the
  README sides with the artefact. The Gemma-derived variant is listed as Gemma Community License on
  its model card and on Ollama.
- **EMEA — the genuinely permissive options exist and were verified.**
  `langtech-bsc/salamandra` (Barcelona Supercomputing Center) carries a **plain Apache-2.0** 11,357-byte
  `LICENSE`, read this pass. **Apertus** (EPFL + ETH Zurich + CSCS, Swiss AI Initiative; v1.5
  released 2026-07-24) is reported as Apache-2.0 at the licence level **but adds a separate Apertus
  LLM Acceptable Use Policy, and the v1.5 weights are gated** — login and acceptance required before
  download. Sources disagree on whether the AUP binds downstream redistribution of unmodified
  weights; recorded as disagreeing, not reconciled.

**The rule for the shortlist:** *"it is a national or sovereign model"* is a claim about who trained
it and on what data. **It carries no information about the licence.** Resolve the base model first,
then the fine-tune, then the AUP — in that order, because the restrictions compose downward and the
derivative cannot be freer than its base.

### An eleventh licence class — and the first one written for weights rather than code

**OpenMDW-1.1** (Open Model, Data and Weights), stewarded by the Linux Foundation out of the Model
Openness Framework. Verified this pass by byte-read of the canonical text at
`OpenMDW/OpenMDW` → `1.1/LICENSE.OpenMDW-1.1`, **2,619 bytes** — and found **byte-size identical** in
the wild at `NVIDIA/Cosmos` → `LICENSE`, which is how the adoption was confirmed from NVIDIA's own
repository rather than from a press release.

What the text actually does, quoted and paraphrased from the 2,619 bytes:

- **One instrument for four artefacts.** "Model Materials" is defined as *"(1) one or more machine
  learning models (including architecture and parameters); and (2) all related artifacts (including
  associated data, documentation and software)."* This is the first licence in this KB that covers
  weights, data, docs and code in a single grant — the thing pass 9's provenance work kept needing
  and never had.
- **It grants more rights than Apache-2.0 names.** Permission to deal in the materials *"without
  restriction, including under all copyright, patent, **database**, and **trade secret** rights."*
  The **database right** matters specifically in EMEA: the EU *sui generis* database right is a real
  encumbrance on training corpora that Apache-2.0 simply does not address.
- **Outputs are explicitly free.** *"This agreement does not impose any restrictions or obligations
  with respect to any use, modification, or sharing of any outputs generated by using the Model
  Materials."* This is the clause that distinguishes it commercially from the Llama family (naming
  and "Built with Llama" obligations) and from OpenRAIL-style use restrictions.
- **No field-of-use restriction, no acceptable-use policy, no user-count ceiling.**
- **Defensive termination that reaches copyright, not only patents.** All grants terminate if the
  licensee files or voluntarily participates in a suit asserting the materials infringe *"any patent
  or copyright"*, unless responsive to a suit brought first. **This is the clause blocking OSI
  approval** (see below).
- **Rights clearance is pushed onto the licensee, in capitals.** The licensee is *"SOLELY RESPONSIBLE
  FOR (1) CLEARING RIGHTS OF OTHER PERSONS THAT MAY APPLY TO THE MODEL MATERIALS."* **An OpenMDW
  model is a clean licence from the licensor. It is not an indemnity for the training data**, and a
  client who reads "permissive" as "someone else carries the copyright risk on the corpus" has
  misread it.

**Status, and it is the part that breaks pipelines:** OpenMDW-1.1 was submitted to the OSI
license-review list and **the review was still open at the last message traced (2026-08-29) with no
board decision**. Richard Fontana objected that extending termination to copyright claims is *"unlike
any OSI-approved license I can think of"*; at least one reviewer stated it does not provide software
freedom; Pamela Chestek floated falling back to OpenMDW-1.0 to clear the objections. It is
consequently **not OSI-approved and not on the SPDX License List.**

> **The operational consequence, and it connects straight to pass 9.** Because OpenMDW-1.1 has no
> SPDX identifier, every SPDX-based tool in a client's pipeline will emit `NOASSERTION` or a custom
> string for an NVIDIA Cosmos-class model. This KB's own ninth pass established that `NOASSERTION`
> has two causes and resolves in both directions. **Here is a third cause: a real, deliberate,
> foundation-stewarded licence that the identifier list has not caught up with.** Do not let a client's
> scanner downgrade an OpenMDW model to "unlicensed" — and do not let it upgrade one either.

Also recorded: the licence's own `FAQ.md`, which the README points to for details, is a **171-byte
stub**. The documentation for the newest licence class does not exist yet.

### The machine-readable artefact for weights exists in two standards, and both make it optional

Pass 8 found that MCP's `ToolAnnotations` are all hints that clients must treat as untrusted, so
write-path safety cannot live in tool metadata. **The same structural failure reproduces one layer up,
and this pass measured it in the schemas themselves.**

- **CycloneDX 1.6** — `CycloneDX/specification` (Apache-2.0, 11,341-byte `LICENSE`). Byte-read of
  `schema/bom-1.6.schema.json` (**262,666 bytes**) confirms a `machine-learning-model` component
  type, plus `modelCard` and `modelParameters`. ML-BOM is real and in the published schema.
- **SPDX 3.0** — the AI profile is **not** in `spdx/spdx-spec`. It is in `spdx/spdx-3-model`, at
  `model/AI/Classes/AIPackage.md` (1,687 bytes), whose own header reads
  `SPDX-License-Identifier: Community-Spec-1.0`. `AIPackage` is a concrete subclass of
  `/Software/Package` carrying `autonomyType`, `domain`, `energyConsumption`, `hyperparameter`,
  `informationAboutApplication`, `informationAboutTraining` and `limitation`.
- **And every one of those properties is declared `minCount: 0`.** All optional. A fully conformant
  SPDX 3.0 AI SBOM can therefore be **silent about training data, silent about limitations and
  silent about autonomy** — and still validate.

**The rule:** the field existing in the standard is not the same as the field being populated.
**Require the fields in the contract, not in the format.** "Give us an AI-BOM" is not a requirement;
"give us an AI-BOM in which `informationAboutTraining` and `limitation` are non-empty, and the
weights' licence and its acceptable-use policy are both named" is one.

### A licence trap inside the weights tooling itself

The two tools that inspect the serialisation format most weights-adjacent attacks use are **not in
the same licence class**, and the better-known one is the restricted one:

- `trailofbits/fickling` — **LGPL** (7,652-byte `LICENSE`, at `master`, not `main`). Copyleft. Fine
  as a standalone CI binary, a problem if someone links it into a shipped product.
- `mmaitre314/picklescan` — **MIT** (1,072 bytes). The permissive peer, and the one to reach for when
  the scanner has to ship inside a client deliverable.

### Method — three more ways to be wrong, bringing the count to twenty-two

- **T89 — `LICENSE` is the wrong file for a model, and reading it harder does not help.** Resolve
  weights in this order: (1) the weights' own card or registry entry, (2) the vendor's
  `README`/licence directory in the source repo, (3) the **acceptable-use policy as part of the
  licence**, (4) the base model's licence if the artefact is a fine-tune. A clean `LICENSE` read is
  not a verdict on the weights; it is a verdict on the code.
- **T90 — a restriction can live outside the instrument that grants the rights, and it still binds.**
  Measured here as a one-line `grep`: zero hits for `European Union` across four Llama `LICENSE`
  files, one hit in each `USE_POLICY.md`. **Before quoting any weights licence, enumerate the
  documents the licence incorporates by reference and read all of them.** Every KB in this fleet that
  recommends a model should run this `grep` against its own shortlist.
- **T91 — the vendor's own instruction for finding the licence may point at a host you cannot
  reach, and that is not the same as the licence being unknown.** `QwenLM/Qwen3:398` says *"You can
  find the license files in the respective Hugging Face repositories"*; `aisingapore/sealion:88` says
  *"Users should always refer to the Hugging Face model card."* **Both pointers resolve to a host that
  returns `CONNECT tunnel failed, 403` from this session.** The licence was still recoverable — from
  the README prose in one case and from the base model's repository in the other. **Follow the chain
  to a reachable primary rather than recording an unknown**, and when it genuinely cannot be reached,
  say which host refused.

### Sources that disagree — resolved and unresolved, this pass

| Question | State | What to do about it |
|---|---|---|
| Is the EU multimodal carve-out in the Llama 4 **licence**? | **Resolved: no.** It is in `USE_POLICY.md:71`. Multiple secondary write-ups attribute it to licence §1(a); the licence files contain zero occurrences | Cite the AUP, with the file and line. Do not cite the blogs |
| Does NVIDIA ship Nemotron under OpenMDW? | **Resolved as a two-document case, not a contradiction.** The press release describes OpenMDW for the Nemotron *model family*; `NVIDIA-NeMo/Nemotron` → `LICENSE` is **Apache-2.0** (11,358 B) — that is the **code**. `NVIDIA/Cosmos` → `LICENSE` **is** OpenMDW-1.1 (2,619 B) | Exactly trend 27 in the adopter's own repos. Never infer a weights licence from a code repo, including when the vendor announced the weights licence |
| **Gemma 4's licence** | **UNRESOLVED.** Two 2026 secondary sources state Gemma 4 moved to **Apache-2.0** in April 2026 with Gemma 1–3 remaining under the Gemma Terms of Use; another states Gemma ships under the Gemma Terms with a separate AUP. `google-deepmind/gemma`'s `README` contains **no licence statement at all** (grep: zero hits), and its `LICENSE` is Apache-2.0 — i.e. the code. The primary source, `ai.google.dev/gemma/terms`, **does not resolve from this session** | **Do not put a Gemma licence in a proposal this week.** Have legal read the terms page directly. The KB records the disagreement and refuses to average it |
| Does the Apertus AUP bind downstream redistribution of unmodified weights? | **Unresolved.** One source argues redistributing unmodified under Apache-2.0 leaves downstream users with Apache-2.0 obligations only; another characterises the release as carrying a custom AUP | Treat as Apache-2.0 + AUP until read in full. The v1.5 download gate is independently confirmed |
| Is OpenMDW-1.1 OSI-approved? | **Resolved: no, and still under review** at the last traced message, 2026-08-29 | Call it "foundation-stewarded, permissive in substance, **not OSI-approved, no SPDX ID**". Never "OSI-approved" |

### Verification channel for this pass — what could and could not be checked

**What worked.** `raw.githubusercontent.com` is reachable and is the instrument this pass ran on:
every licence claim above with a byte count attached was produced by fetching the file and measuring
it. Licence identity was confirmed by **byte-size comparison** against a known-good copy of the same
text — which is how OpenMDW-1.1 in `NVIDIA/Cosmos` was matched to the canonical 2,619-byte file.

**What was refused, and the consequence for this pass's tables.**

| Host | Result | What it cost |
|---|---|---|
| `huggingface.co` | `CONNECT tunnel failed, 403` via curl; **DNS does not resolve** for the fetch tool | **The canonical weights-licence oracle is unreachable.** Model cards could not be read. Every weights licence here was recovered from a source repository instead, or flagged secondary |
| `ai.google.dev` | **DNS does not resolve** | The Gemma licence question stays open rather than being resolved |
| `api.github.com` | **403 for every repository outside this session's scope** | **No star counts and no last-push dates were obtainable this pass.** New rows therefore carry licence, byte-verified evidence and the verification date, and **omit stars rather than copy them from a blog.** Existing rows were left untouched |

> **This is a declared gap, not a silent one.** A reader comparing this pass's tables to pass 11's
> will see the star column missing and should not read that as the projects being small or new. The
> measurement was refused, and the KB's own rule already covers it: cite the institution and the
> evidence, never the star.

**Repository paths probed and not found** — stated so nobody reads absence as non-existence:
`swiss-ai/apertus`, `utter-project/EuroLLM`, `OpenGPT-X/Teuken`, `sarvamai/sarvam-1`, `lfai/mof`,
and `aisingapore/sea-lion` (the correct path is `aisingapore/sealion`, which was read successfully).
**Apertus, EuroLLM, Teuken and Sarvam are real projects whose repository addresses this pass failed
to locate** — they are an open inventory item for pass 13, not a measured zero.

### Gaps measured this pass — stated, not left silent

- **No LATAM-origin and no EMEA-origin *base* model with a permissive licence was found beyond
  Salamandra (EMEA, Apache-2.0, verified).** Latam-GPT, the LATAM flagship, is a Llama derivative.
  This is a **measured** finding about the licence layer, and it is the opposite of a gap in
  capability.
- **APAC remains under-measured for the same reason as pass 11:** `gitee.com` is unreachable from
  this session, so Chinese-hosted model repositories were never enumerated. Qwen3's licence was
  recovered from GitHub prose, not from a registry.
- **The KB still holds zero machine-readable AI-BOM artefacts for its own shortlist.** The standards
  were verified this pass; no model in this KB has an ML-BOM attached. That is the obvious pass-13
  deliverable and it is now unblocked.

---

## Thirteenth pass, 2026-11-24 — the erasure boundary, and the first obligation this KB has found that *forbids* a control

### 29. The fifth boundary is deletion, and it is the first one with no product to sell

The four boundaries this KB established — read, write, provenance, containment — all govern what an
agent **may do**. 2026's regulatory movement added a fifth that governs what has to **come back
out**, and it behaves differently from the other four in three measurable ways.

**It has no vendor.** The best-known open-source platform for privacy-request orchestration,
`ethyca/fides` (Apache-2.0, 483★), is **archived**, last pushed 2026-08-06 — and so are its
predecessor `fidesops`, `fidesdemo`, `fideslib`, `fides-CICD-Quickstart` and `fides-stats`. Of 22
repositories in that organisation, the only actively developed ones are three mobile consent SDKs
that **declare no licence at all**. 2026 roundups still name Fides as the open-source answer here.

**It has no agents.** Three of four agent-shaped queries return a hard zero (`DSAR agent`, `GDPR
erasure agent`, `data subject request automation`, all at `stars:>50`). The same instrument returns
hundreds of rows for agent frameworks. **This is the second layer in six passes with no agents in
it** — the first was the entitlement boundary at the seventh pass — and the pattern now has a
shape worth naming: *the layers a client's legal and security functions care about most are the
layers with the least open-source product in them.* That is where a services firm has an
advantage over a vendor, and it is the argument for doing this work.

**It cannot be solved at one place in the stack.** A delete is a cascade with seven resting places
— system of record, CDC stream, lakehouse snapshot, vector index, evaluation fixtures, fine-tuned
weights, logs — and the controls differ at each. Two of them have no delete at all. Full table in
`repos/foundations.md`; the build is Receta 25.

**So what:** price this as an engineering programme with an evidence deliverable, not a compliance
review. The thing the client cannot buy is the cascade, and the thing the auditor wants is the
proof it ran.

### 30. Two obligations now point in opposite directions, and the resolution is a schema, not a legal opinion

This KB has recorded regulation demanding inventories (trend 16), fields (trend 22) and management
systems (trend 14). The erasure boundary is the first place where **two binding obligations
conflict**:

| Obligation | Direction | Floor |
|---|---|---|
| GDPR Art. 17 / LGPD / DPDP / Ley 21.719 — right of erasure | **Remove it** | On request |
| EU AI Act Art. 19 (providers) + Art. 26 (deployers) — automatically generated logs | **Keep it** | **≥ 6 months** |
| India DPDP Rules, Rule 8 — erase on purpose completion, retain logs | **Both** | **≥ 1 year** |

Two jurisdictions, **two different retention floors**, and an erasure duty running against both. The
naive reading is that compliance is impossible; the correct reading is that **the Act prescribes no
log format**, and that freedom is where the answer lives: keep identifiers out of the log body, log
a pseudonymous reference, and hold the mapping in a store that *is* in the cascade. The log is then
retainable at full fidelity and is not a surviving copy of what was erased.

**The generalisation, which is the part worth carrying to other industries:** *when two obligations
conflict, look for the one that does not specify a format — that is the degree of freedom.*

**And note what it costs when deferred.** Designed in, this is a field name. Retrofitted, it is a
migration of every log, trace and evaluation fixture in the estate — which is the same
"governance is cheap before deployment and expensive after" result this KB has now measured in five
consecutive layers.

### Licence class nº 12 — a tool licence that reaches your model weights

Eleven classes so far. The twelfth was found by resolving a `NOASSERTION` badge on
`vec2text/vec2text` (1,150★), the best-known embedding-inversion implementation. The 3,864-byte
`LICENSE` at `master` is the **Software for Open Models License (SOM) Version 1.0** (30 August
2023) — **no OSI approval, no SPDX identifier**. Section 3(A), verbatim:

> *"If you use the Software to create, modify, process, or otherwise use any Model, **including
> usage to create inferences with a Model, whether or not you make the Model available to
> others**, you must make that Model Source Materials publicly available under Open Licensing
> Terms."*

The same file defines *Model Source Materials* as **"the Model and model weights."** Read
literally, **using this tool to run inference with a client's private model obliges the client to
publish its weights.**

**Why this is the sharpest licence finding in thirteen passes, and not merely the strangest.** The
twelfth pass found that the clause deciding an EMEA engagement sat **outside** the licence, in an
acceptable-use policy. This one sits **inside** the licence of a *tool* and reaches an asset the
tool does not contain. Together they close a rule:

> **A licence constrains artefacts the licensed files do not include, in both directions. Scanning
> the licence of what you import tells you neither what you may do with your model nor what your
> model becomes.**

A scanner reports `NOASSERTION` and a careless reviewer reads that as "unlicensed, probably fine."
Mitigation is cheap: [`jina-ai/embedding-inversion-demo`](https://github.com/jina-ai/embedding-inversion-demo)
(Apache-2.0, 61★) demonstrates the same property for a client workshop, and vec2text can be cited
as a paper. **Never run it against client weights.**

### Method — three more ways to be wrong, bringing the count to twenty-five

**23. A grep for a project's NAME cannot tell you which OWNER the KB cites — and this pass nearly
published the false finding.** The opening probe established that `repo:microsoft/presidio` is
**unsearchable (422)** and that `grep -ril presidio` matches **seven files**, and concluded the KB
was citing a dead owner in seven places. It was not: the **fourth pass already caught the move** to
`data-privacy-stack/presidio` and already rewrote every citation — the grep was matching the
**new** path, and the only `microsoft/presidio` strings left are the three correct ones (the rename
ledger's "Was" column and the anti-pattern telling you not to cite it). **Grep the old owner path,
never the bare name.** This is the energy KB's T88 reproduced in a second industry, and the second
time in *this pass* that the KB proved more precise than the search auditing it — the first being
the AI Act deferral, where live articles still say "August 2026" and this KB holds the naming
instrument, **Regulation (EU) 2026/1744**. A false gap is published as news and degrades correct
data; a missed finding merely costs a pass.

**24. A liveness check cannot detect a rename, because the old path still answers 200.**
`raw.githubusercontent.com/microsoft/presidio/main/LICENSE` returns **200** and serves the current
MIT text, via redirect. Every URL-verification routine in this task would mark it healthy. **Only
the search API detects a rename**, by refusing the old path. Corollary for the fleet: *URL
liveness and canonical path are two different measurements, and the cheap one does not imply the
other.*

**25. `NOASSERTION` resolved in both directions inside a single pass, which settles the rule
empirically.** `kiprotect/klaro` → **BSD-3-Clause** (permissive). `axelor/axelor-open-suite` →
**AGPL-3.0** (copyleft). `pgvector/pgvector` → **PostgreSQL License** (permissive).
`vec2text/vec2text` → **SOM-1.0** (more restrictive than any copyleft this KB holds). One badge,
four repositories, **three different licence classes in one sweep**. Resolving a `NOASSERTION` by
assumption is not a judgement call — it is a coin flip with a known failure mode in both
directions. Read the bytes. The energy KB reached the identical conclusion from a different forge
(its T84), which makes this a fleet-level rule rather than an industry one.

### Instrument — the metadata oracle this environment actually has, and the one way it lies

The twelfth pass recorded that it **could not measure stars or push dates**, because
`api.github.com/repos/{owner}/{repo}` is **403 outside this session's scope**. That limit is real
but it is not binding, and the workaround is worth carrying to every KB in this fleet:

```
gh api -X GET search/repositories -f q='repo:a/b repo:c/d repo:e/f …'
  → license.spdx_id, stargazers_count, pushed_at, archived, default_branch   (one request)
```

Multiple `repo:` qualifiers **OR** together, so up to several repositories resolve in a single
request — which matters under a search rate limit of a few requests per minute. It returns
`default_branch` **in the same call as the licence**, so the blind `main`/`master` iteration that
this KB has repeatedly paid for is unnecessary: this pass alone met `master` (klaro, pgvector,
axelor, vec2text, milvus, qdrant), **`hotfix`** (SuiteCRM — a default branch no iteration order
would have guessed), `develop` (ERPNext, Dolibarr) and `20.0` (Odoo).

**The one way it lies, found this pass:** an invalid or unviewable `repo:` qualifier is **silently
dropped** when other valid ones remain — ask for eight, get six, with **no error** — but if **every**
listed repository is invalid the whole query fails with **HTTP 422**. So a short result is not an
error and must be reconciled by name against what was requested, and **a 422 is positive evidence
that a path is gone** (which is how the Presidio and Casbin moves were both detected).

### Sources that disagree — this pass

| Question | Positions | Status |
|---|---|---|
| When do EU high-risk obligations apply? | Live 2026 articles: "from August 2026". Art. 19 trackers: deferred to **2 Dec 2027** / 2 Aug 2028 | **Resolved** — the KB holds the naming instrument (Reg. (EU) 2026/1744). The August date is stale |
| ANPD enforcement volume (Brazil) | "A single R$14,400 fine up to 2026" vs "120+ concluded sanctioning processes in H1 2026, +280%" | **Unresolved and irreconcilable.** Quote neither |
| India consent-manager routing right | Begins Nov 2026 vs May 2027 | **Unresolved.** Registration-first is plausible, unconfirmed |
| EDPB Guidelines 02/2026 status | "Adopted 7 July 2026" vs "draft for consultation" | **Unresolved** |
| Presidio's departure from Microsoft | Governance transfer to a community org (multiple) vs "multi-year deal with Microsoft" (one low-authority blog) | **Resolved** toward the transfer; the outlier is noted, not adopted |

### Verification channel for this pass — what could and could not be checked

**Byte-verified from reachable primaries:** every repository path, licence, star count, push date,
archival state and default branch (via `gh api search/repositories`); five licences read from file
bytes (`klaro` → BSD-3-Clause, `axelor` → AGPL-3.0, `pgvector` → PostgreSQL, `vec2text` → SOM-1.0,
`PrivAiTe` → BSD-3-Clause); `weaviate`'s split-licence header; and the **`mark_deleted()` source
listing from `SuiteCRM/SuiteCRM` at `data/SugarBean.php`**, which is this pass's only
platform-behaviour claim and the only one that needed to be read from code rather than from a
vendor page.

**Not verified, and therefore marked everywhere it appears:** all regulatory content.
`eur-lex.europa.eu`, `ai-act-service-desk.ec.europa.eu`, `gdpr-info.eu`,
`artificialintelligenceact.eu`, `oag.ca.gov`, `meity.gov.in`, `pdpc.gov.sg`, `planalto.gov.br`,
`www.gov.br`, `apps.odoo.com`, `store.suitecrm.com` and `docs.axelor.com` **all fail to resolve
from this session** (each probed once, then abandoned per policy). Article 19's wording, the DROP
mechanics and penalties, the DPDP dates, Ley 21.719's transitional article, the ANPD resolution and
the EDPB quotations are **search-snippet-level**. The asymmetry is the point: **this pass's code
facts are stronger than its law facts, and the files say so at each location** rather than letting a
reader assume one standard of evidence throughout.

### Gaps measured this pass — stated, not left silent

1. **No maintained permissive replacement for Fides was found.** Searched; not found; recorded as an
   absence rather than filled with a plausible row. The engagement is a build over maintained
   catalog/lineage components.
2. **Soft delete verified for SuiteCRM only.** Odoo, ERPNext, Dolibarr and Axelor each need the same
   ORM check before any erasure claim is made about them. **No claim is made here.** Cheapest work
   available to the next pass.
3. **The archival dates of `ethyca/fides` and `amundsen-io/amundsen` could not be measured** — the
   search API returns `archived: true` but not `archived_at`, and `repos/{owner}/{repo}` is out of
   scope. Last push dates (2026-08-06 and 2026-09-10) are given instead and are **not** archival
   dates.
4. **Whether the EU retention floor and the erasure duty have been reconciled by any regulator** is
   unestablished. The schema answer above is this KB's engineering reading, **not** a published
   position, and must be presented to a client as such.
5. **LATAM-origin tooling in this layer: not measured.** The short Spanish instrument was run
   against the KB, not against the forges, so no zero is claimed either way.

## Fourteenth pass, 2026-11-24 — the accessibility boundary, and the first licence finding that is hidden one level down

> Theme: **whether the people a client is legally obliged to serve can use the agent at all.**
> Measured before searching, across all nine files: `wcag` 0, `accessib` 0, `a11y` 0,
> `EN 301 549` 0, `VPAT` 0, `axe-core` 0. A clean zero in every file — and the layer turns out to
> carry a legal obligation that this KB has been selling *around* for thirteen passes.

### 18. Accessibility became an AI obligation, not a web obligation

The EU AI Act's **Article 16(l)** requires providers of high-risk AI systems to comply with the
accessibility requirements of Directives (EU) **2016/2102** and **2019/882**, and **Recital 80**
insists on *full* compliance. The practical consequence is structural: accessibility belongs
**inside** the AI Act conformity file, next to the Annex IV documentation this KB already sells
(Receta 3), not in a separate web-quality workstream. Legal commentary (Hogan Lovells) reads it as
a design-and-development obligation, not a disclosure one.

Two caveats carried forward honestly: the **application date is in conflict** across sources
(2027-12-02 / 2028-08-02 under Article 113(c) versus a claim that the high-risk regime applied
2026-08-02), and one widely-linked source misdescribes Article 16 as a GPAI obligation. Recorded in
`intel/market.md` (EMEA), not reconciled.

### 19. The permissive badge in a tooling layer can belong to the wrapper, not the engine

This KB already holds a **licence-concentration** rule (sixth pass, generalised): one layer, one
licence, measured. The accessibility layer adds a **sharper and more dangerous form** — the
concentration is **one level below the thing you read the licence of**:

| Tool | Badge the client reads | What `package.json` actually pulls in |
|---|---|---|
| `microsoft/accessibility-insights-web` | **MIT** | `axe-core` 4.11.3 — **MPL-2.0** |
| `GoogleChrome/lighthouse` | **Apache-2.0** | `axe-core` 4.14.1 — **MPL-2.0** |
| `JustasMonkev/mcp-accessibility-scanner` | **MIT** | `axe-core` 4.14.0 — **MPL-2.0** |
| `ronantakizawa/a11ymcp` | **MIT** | `axe-core` ^4.6.0 — **MPL-2.0** |
| `priyankark/a11y-mcp` | MPL-2.0 | `axe-core` ^4.14.0 — MPL-2.0 (consistent) |
| `IBMa/equal-access` | **Apache-2.0** | **nothing — own engine** |

**The rule, stated generally for the rest of the rotation:** a licence badge describes a repository,
not an artifact. In any layer with a de-facto single engine, **read the dependency manifest, not the
sidebar**. MPL-2.0 is file-level copyleft and therefore *deliverable* — this is a disclosure and
AI-BOM finding, not a blocker — but a team that promised the client "MIT only" has already broken
the promise by installing Microsoft's MIT tool.

### 20. Star count and maintenance inverted perfectly inside one category

Trend 11 said star count has decoupled from enterprise suitability. The three community
accessibility MCP servers are the first category where the two rankings are **exactly reversed**:

| Stars | Repo | npm last published | Pinned browser | Supply-chain hygiene |
|---|---|---|---|---|
| **97** | `ronantakizawa/a11ymcp` | **2026-03-01** | **`puppeteer` 13.5.0 — 2022-03-07** | — |
| 59 | `JustasMonkev/mcp-accessibility-scanner` | **2026-11-16** | `playwright` 1.65.1 | — |
| 53 | `priyankark/a11y-mcp` | 2026-10-26 | `puppeteer` ^25.16.0 | **npm provenance**, weekly Dependabot, real-Chrome smoke tests |

The most-starred option pins a browser **four and a half years old**; the least-starred is the only
one publishing with provenance. The practical instrument: **`registry.npmjs.org` dates every
version**, so "how stale is this pin" is a one-call measurement, not a judgement.

### 21. There is no standard for the thing an agent UI actually does

The agent-to-user layer (trend 15) has a concrete accessibility failure mode and **no normative
rule covering it**. Token streaming updates the DOM roughly **5–20 times per second**; a live region
mirroring that either floods the screen reader with every token or, with the wrong configuration,
announces nothing. Practitioner consensus (Smashing Magazine, November 2026; GOV.UK's accessible
web-chat patterns; vendor component docs) converges on: keep streamed text **out** of the live
region, announce **once** on completion, use a **single dedicated `aria-live="polite"`** region with
`aria-atomic="false"`, create it **empty and before** content arrives, **do not** rely on
`aria-busy`, and **never move focus** on a status update; `role="log"` with `aria-live="polite"` for
completed messages.

Two things make this a trend rather than a tip. First, **W3C live-region guidance is advisory, not
normative** — no standard defines what "accessible streaming" means, so this is a design decision
the delivery team owns and no conformance scan will catch. Second, it is **not** a hypothetical:
Atlassian's own agent carries a public ticket (**ROVO-978**) for dynamically updating content not
being announced to screen-reader users. A shipped product from a major vendor has this exact bug on
the record.

### A licence-tightening instance with the evidence inside the repository

Trend 7 (licences are quietly tightening) usually rests on announcements. `ryersondmp/sa11y` states
it in its own `LICENSE.md`: now **GPL-2.0**, and "previous versions of Sa11y (v2.0 and below) were
released under the MIT license." **Byte-read, not reported.** Worth adding to the method: the
cheapest place to detect a relicensing is the licence file's own prose, which often narrates the
change.

### Verification channel for this pass — what could and could not be checked

**Worked, and two of these are new instruments for the whole rotation:**
- `raw.githubusercontent.com/<repo>/HEAD/LICENSE` → licence **text**. Stronger than any badge, and
  the only channel available now that the API is closed.
- `raw.githubusercontent.com/<repo>/HEAD/package.json` → **the dependency chain**, which is how
  trend 19 above was proved rather than asserted.
- **WebFetch on github.com HTML** → stars, description, archived banner. **curl gets 403 on the
  same URL**; WebFetch does not. This restores the archived-repo check that passes nine through
  thirteen had to do by other means.
- `registry.npmjs.org/<pkg>` → SPDX licence of the latest version, the version itself, and a
  **per-version publish date** (how `puppeteer` 13.5.0 was dated to 2022-03-07).

**Refused or unreachable — so the corresponding claims are marked, not quietly weakened:**
- `api.github.com` **403** (unchanged since the ninth pass), `img.shields.io` **403**,
  `repos.ecosyste.ms` **403** — there is **no star channel except WebFetch**, one call per repo.
- `etsi.org` does not resolve → **EN 301 549 V4.1.1 is secondary-sourced** (two independent
  sources agree on 2026-09-02; others still call it "expected").
- `federalregister.gov` does not resolve → the **DOJ interim final rule of 2026-04-20** is
  secondary-sourced from four independent legal publishers.
- `dwt.com` does not resolve, though its content surfaced through search snippets.

**One method rule added.** When a region's whole evidence base traces to a **single vendor read in
several language localisations** — which is what happened to APAC this pass, where nearly everything
came from Deque's own country pages — that is **one source, not corroboration**. Say so in the
subsection rather than letting the page count imply breadth.

## Fifteenth pass, 2026-11-24 — el límite del consumo, y la primera licencia de esta KB que no recae sobre software

> **Nota de numeración, medida.** Los números de tendencia de este archivo **colisionan**: el pase
> trece llegó hasta `### 30`, y el pase catorce reinició en `### 18`, de modo que hay dos tendencias
> 18, dos 19, dos 20 y dos 21. Este pase **no agrava la colisión**: continúa desde el máximo global
> (30) con **31, 32 y 33**. Se deja escrito porque un índice duplicado es un defecto de datos
> silencioso: el compilador no falla, simplemente produce dos entidades con la misma clave.

### 31. El sexto límite es lo que el agente **gasta**, y a diferencia de los cinco anteriores no lo gobierna quien lo construye

Catorce pases construyeron una secuencia: qué puede **leer** el agente (entitlement), qué puede
**cambiar** (write), qué puede **probar** (provenance), qué puede **contener** (containment), qué
tiene que **olvidar** (erasure) y **quién puede usarlo** (accessibility). Los seis se deciden dentro
del proyecto. **El consumo no.** El que opera el agente gasta los julios; el que tiene que
declararlos es, según la jurisdicción, el emisor cotizado, el operador del centro de datos o nadie.

Y por eso la capa aparece **ahora**: el multiplicador es el agente. Una fuente de analistas (nivel
snippet, atribuida y no adoptada) sostiene que la IA agéntica consume **entre 5 y 30 veces más
*tokens* por tarea** que un intercambio único de chatbot. Cuando la unidad era el chatbot, el
consumo era un detalle de infraestructura; cuando la unidad es un plan con reintentos, es una línea
de costo y una obligación de reporte de otra persona.

**La forma técnica del problema, dicha con precisión:** ninguna de las sondas maduras mide agentes.
Kepler mide **pods**, Scaphandre mide **procesos**, CodeCarbon envuelve **llamadas**. La atribución
por **tarea de agente** no tiene producto: lo único específico son `mlco2/agentic-footprint` (MIT,
8★) y `VeiledTee/agent-energy-profiler` (MIT, 0★). **Esta es la cuarta capa consecutiva que esta KB
encuentra sin agentes dentro** — y las cuatro veces el valor estuvo en descubrir *qué componente*
ocupa el hueco, no en encontrar un agente.

### 32. Una licencia permisiva puede entregarte una base de datos con copyleft, y el SPDX no lo dice

**Clase de licencia nº 13 de esta KB: ODbL — la primera que no recae sobre código.**

`thegreenwebfoundation/co2.js` figura como `NOASSERTION` en la API de GitHub. Su `LICENSE` —12 678
bytes, leído byte a byte— contiene **dos licencias para dos activos distintos**: el **código** es
**Apache-2.0** y los **datos de intensidad de red** empaquetados se republican de **Electricity Maps
bajo la Open Database License**, con *attribution*, ***share-alike*** y *keep-open* enumerados en el
propio archivo.

Y muerde exactamente donde importa: **el factor de intensidad de red es lo que convierte kWh en
gCO₂e**, o sea el dato sin el cual toda la capa de medición no produce la cifra que el informe
exige. Quien lo toma por esa vía hereda **share-alike sobre su base de datos derivada** — una
superficie de riesgo **distinta** del copyleft de código, y que **sobrevive a una librería
Apache-2.0**.

> **La regla, generalizada más allá de esta capa:** el identificador SPDX de un repositorio describe
> **el código del repositorio**. No dice nada de los **datos** que el repositorio empaqueta, ni de
> los **pesos** que descarga, ni del **servicio** al que llama. Las tres excepciones ya están
> documentadas en esta KB y las tres se encontraron en pases distintos: pesos (pase 12), AUP fuera
> de la licencia (pase 12), SOM-1.0 alcanzando un activo que la herramienta no contiene (pase 13) y
> ahora **datos** (pase 15). **Cuatro veces el mismo patrón: la obligación que decide está fuera del
> campo que se consulta.**

**Corolario operativo, y es la regla de método 14:** ante cualquier proyecto de huella ambiental,
dos preguntas de licencia, no una — *¿qué licencia tiene el código?* y *¿qué licencia tienen los
factores de emisión que trae?* En esta capa la segunda respuesta es, casi siempre, **ODbL**. Prueba
de propagación: la **misma errata** (`"Licening for the CO2.js library"`) aparece dentro del
`LICENSE` de `green-coding-solutions/green-metrics-tool`, cuyo encabezado de sección dice *"Apache
License"* y cuyo cuerpo es **AGPL-3.0**.

### 33. Dos obligaciones de la misma región se movieron en direcciones opuestas, y el proyecto que se vende depende de cuál se cite

Esto es EMEA en 2026 y es el contraste comercial más limpio que ha producido esta KB:

| | CSRD (Ómnibus I) | Centros de datos (EED) |
|---|---|---|
| Instrumento | Directiva (UE) **2026/470** | Reglamento Delegado (UE) **2024/1364** |
| Movimiento en 2026 | **se encogió**: de ~50 000 a ~5 000 obligados (≈ **90 %** menos) | **intacto** |
| Umbral | > 1 000 empleados **Y** > 450 M EUR | **≥ 500 kW** de potencia TI instalada |
| Cadencia | anual, primer ejercicio **en disputa** entre fuentes | anual, **15 de mayo** |
| Cumplimiento observado | — | **770 centros reportaron ≈ 36 %** de los obligados |

**Quien venda "proyecto CSRD" en EMEA persigue un mandato que acaba de perder nueve de cada diez
obligados. Quien venda instrumentación EED persigue una obligación vigente, anual y que dos tercios
de su población incumple.** Misma capa técnica, dos conversaciones comerciales opuestas, y la
diferencia entre ellas es qué instrumento se cita.

**Y el error de este pase, registrado porque iba a publicarse como noticia:** la hipótesis de
partida fue que la obligación de eficiencia energética estaba en el **artículo 40 del AI Act**. **No
lo está** — el art. 40 trata de **normas armonizadas y presunción de conformidad**. El deber vive en
la EED. **Atribuir una obligación al instrumento equivocado es tan falsable como inventar un repo**,
y la única defensa barata es citar siempre instrumento + fecha, nunca "el AI Act exige".

### Canal de verificación de este pase — qué se pudo comprobar y qué no

**Asimetría declarada, y es más marcada que en pases anteriores:**

- **Fuerte (byte a byte).** 33 direcciones nuevas. Toda licencia `NOASSERTION` resuelta por lectura
  directa del archivo: `Arelle/Arelle`→**Apache-2.0**, `thegreenwebfoundation/co2.js`→**Apache-2.0 +
  ODbL**, `odoo/odoo`→**LGPL-3.0**, `crbnos/carbon`→**AGPL-3.0-only + comercial**,
  `green-metrics-tool`→**AGPL-3.0 + ODbL**, `jobrunr/jobrunr`→**LGPL-3.0-or-later o comercial**.
  Licencia, estrellas, push, `archived` y `default_branch` de `gh api search/repositories`.
- **Más fuerte todavía (lectura de código).** Que el *scheduling* carbon-aware de JobRunr está en el
  **núcleo abierto** se probó con `gh api search/code` (**91 coincidencias** bajo
  `core/src/main/java/org/jobrunr/`), y su **salida de red por defecto** a `api.jobrunr.io` leyendo
  `CarbonAwareJobProcessingConfiguration.java`. **Ni una ni otra se tomaron de un blog.**
- **Débil (nivel snippet, nunca bibliografía).** **Todo** lo regulatorio y **toda** cifra de
  mercado. `arxiv.org` y los *hosts* legales, de analistas y de banca multilateral **no resuelven
  desde esta sesión** — comprobado una vez con WebFetch y no vuelto a sondear, por política. En
  consecuencia, las dos cifras técnicas más citables del pase **quedan sin verificar en el
  primario** y se marcan como tales donde aparecen: que un *token* de salida consume ~**850×** la
  energía de uno de entrada con contexto de 1k en vLLM (HotCarbon'26), y que la energía por *token*
  de salida **varía hasta 8,3× entre idiomas** — esto último de interés directo para una KB escrita
  en español, porque implicaría que **el mismo agente cuesta más energía por respuesta en español
  que en inglés**. **Es una hipótesis con fuente, no un hecho de esta KB.** Open item 15-R1.
- **Oráculos no equivalentes usados:** `gh api search/repositories`, `gh api search/code`,
  `raw.githubusercontent.com` con **GET por rango** (`HEAD` está bloqueado por el proxy: devuelve
  000/403) y el **POM de Maven Central**, que resultó **correcto e incompleto**.

### Nuevas formas registradas de equivocarse en esta capa

1. **Buscar un agente donde hay una sonda.** Cuarta capa consecutiva sin agentes dentro.
2. **Leer el SPDX y creer que cubre los datos.** No los cubre (tendencia 32).
3. **Confiar en el manifiesto como oráculo terminal.** Maven declaró LGPL y omitió la vía comercial:
   **correcto e incompleto** (regla de método 15, que corrige la 12).
4. **Buscar `LICENSE` y concluir que no hay licencia.** JobRunr lo llama **`License.md`**; 404 en los
   cuatro nombres habituales.
5. **Confiar en el nombre.** `crbnos/carbon` (2860★) es un **ERP de manufactura**, no una
   herramienta de carbono.
6. **Citar una cifra correcta fuera de su fecha.** El "65 % de empresas brasileñas no preparadas" es
   de 2024 y **anterior a la derogación** del mandato.
7. **Atribuir la obligación al instrumento de moda.** No es el art. 40 del AI Act; es la EED.
8. **Suponer que el `default_branch` es `main`.** Las cuatro suites de este pase: `20.0`, `develop`,
   `2026.9.x`, `trunk`. **Ninguna.**

---

## Sixteenth pass, 2026-11-24 — the language boundary: the trend is that "it works" and "it is lawful here" have separated

> Theme: **what the agent says, in which language, and who approved the wording.** Measured before
> searching: **28 of 30 terms for this layer at zero** across all nine files. Full evidence in
> `repos/foundations.md`; duties by region in `intel/market.md`.

### Trend 1 — The message-format standard stopped being optional, and it replaces what everyone has

The **Unicode MessageFormat Standard (MF2)** is now a **stable part of CLDR**, **approved by the CLDR
Technical Committee** and **recommended for implementation and adoption**, published normatively in
TR35. Read from `unicode-org/message-format-wg`'s own README, because `unicode.org` does not resolve
from this session.

Three things are true simultaneously and all three belong in a client conversation:
1. **It is no longer a preview to wait out.** Approved and recommended.
2. **It replaces the ICU MessageFormat syntax every existing estate is written in.** That is a
   migration, with a cost, that no one has budgeted.
3. **It is not fully frozen** — *"some default functions and items in the `u:` namespace are still in
   Draft status."*

The trend to call: **2026–2027 is the MF2 migration window**, and the reason it matters now is
agentic. Hand-written strings get migrated once by a human; **LLM-generated strings get produced
continuously**, so an estate that has not fixed its message format is accumulating ungrammatical
plural and gender handling at machine speed. The format decision is now upstream of the content
pipeline, which it never was when humans wrote all the copy.

### Trend 2 — Terminology control moved from post-editing to generation time, with a measured bar

The converging practice across research and products: **inject approved glossary terms at generation
time rather than correcting output afterwards**. The measured bar is **AIDAterm** (ACL 2026, Industry
Track): a four-agent pipeline (Analysis → Translation → Post-editing → Review) reporting **99.4%
terminology accuracy on the WMT25 Terminology Translation benchmark** and, per its authors,
outperforming **all 20 systems** submitted to that shared task. Its design choices are the
transferable part: **glossary injected at every stage**, not once, and a **reasoning-enabled review
agent** last.

The contrast worth quoting: a practitioner report puts **glossary-specific prompting alone
plateauing in the mid-80% range** for terminology compliance. That is anecdotal, but the gap between
~85% and 99.4% is the gap between a demo and a deliverable — and it is **architectural**, not a
matter of a better model. Product confirmation that the pattern is now table stakes: ServiceNow,
Ada and Zowie all shipped glossary features in which terms carry per-market translations and a
conversation view shows **which terms were applied on each turn**.

### Trend 3 — The region is now a property of the sentence, not of the deployment

The 2026 compliance picture turned language into a per-utterance obligation, and the four regions
have **four different duties** (detail and sourcing caveats in `intel/market.md`):

| Region | Duty | Status |
|---|---|---|
| **North America** | Québec Charter / Bill 96 — **functionally equivalent French** UI where a French version exists | In force since **2025-06-01** |
| **EMEA** | EU AI Act **Art. 50** chatbot disclosure, up to €15M/3% | Applicable **2026-08-02** |
| **APAC** | India DPDP **§5(3)** — notice viewable in **English or any of 22 Eighth Schedule languages** | Rules notified Nov 2025; phase-in **Nov 2026 → May 2027** |
| **LATAM** | Brazil Decree **13,135/2026** — AI **does not remove** the right to real-time human service | Effective **≈2026-11-02** |

**The trend is not "more regulation".** It is that the unit of compliance shrank: from *the system*,
which you certify once, to *the utterance*, which has to be right every time. A model estate
certified in English is not certified. This is the same shift the accessibility pass (fourteenth)
and the erasure pass (thirteenth) recorded in their own layers, which makes it the strongest
cross-boundary pattern in this KB: **2026's obligations attach to individual interactions and
demand per-interaction evidence.**

### Trend 4 — The evaluation metric the whole field quotes can point the wrong way

From `andrewyng/translation-agent`'s own README: translations that **human raters preferred** over
commercial offerings scored **lower on BLEU**. So the standard metric can **invert** on exactly the
agentic pipelines the market is now building. Meanwhile **reference-free quality estimation**
(CometKiwi and relatives) matured enough to be used in production — scoring output with **no human
reference**, which is the only kind of evaluation an agent can run on its own output at runtime.

The practical consequence, and it is a commercial one: **"BLEU ≥ X" is a defective acceptance
criterion** and it is still the default in statements of work. Rank with COMET or reference-free QE,
keep sacreBLEU as a reproducible regression tripwire, and reserve document-level human review for
the terms that carry legal weight. Note what else this exposes: **FLORES**, the benchmark named in
that README, is **archived since 2023-11-20** — the field's reference evaluation set is unmaintained
while the field's output volume grows.

### Trend 5 — In this layer, popularity and licence point in opposite directions

Measured across the two layers where there is a clear leader:

| Category | Most-starred | Licence | Permissive alternative |
|---|---|---|---|
| Translation API/engine | LibreTranslate — **17,840★** | **AGPL-3.0** | `argos-translate` — **MIT**, 6,691★, **and it is the same engine** without the AGPL wrapper |
| TMS | Weblate — **6,180★** | **GPL-3.0** | **Pontoon** — **BSD-3-Clause**, 1,679★ |

Plus the trap that generalises beyond this layer: **Tolgee** (4,162★) presents as Apache-2.0 and
fences its enterprise features into **`ee/` under a non-commercial licence** — the **second
occurrence of the `onyx` pattern** this KB has recorded. The trend to name for 2026: **the
"open-core by directory" model is spreading**, and it is **invisible to a licence badge, to an
SPDX scan of the root, and to every aggregator this pass consulted.** Three aggregators described
Tolgee's self-hosting as fully open source. A supply-chain policy that reads the root `LICENSE` and
stops there will keep getting this wrong, so the check belongs in CI:
**probe `ee/LICENSE` and any directory a root licence names.**

### Trend 6 — The language-identification layer is unmaintained underneath everything above

Every duty in Trend 3 presupposes knowing which language the user used. The three best-known
libraries for it are **dead**: `facebookresearch/fastText` (**26,502★, archived 2024-03-22**),
`google/cld3` (archived 2023-05-24) and the FLORES benchmark (archived 2023-11-20). The live answer
is `pemistahl/lingua-py` (**Apache-2.0**, 1,822★) — with **one-fourteenth** the stars of the archived
default. This is the **eleventh and twelfth archived-but-highly-starred project** this KB has
recorded, and the pattern now has a reliable tell: **the archived ones are the ones the tutorials
recommend.** A compliance control resting on an archived dependency is a finding, not a footnote.

---

## Decimoséptimo pase — 2026-11-24 — el límite del documento de registro fiscal

### 34. Una norma, dos sintaxis, y los artefactos oficiales no validan igual — probado byte a byte

EN 16931 define **un** modelo semántico de factura y **dos** vinculaciones de sintaxis: **UBL**
(OASIS) y **CII** (UN/CEFACT). Lo que decide si una factura pasa no es la norma, son los
***Schematron* oficiales** que publica CEN/TC 434 en
[`ConnectingEurope/eInvoicing-EN16931`](https://github.com/ConnectingEurope/eInvoicing-EN16931).
Leídos en la versión **1.3.17** (tag `validation-1.3.17`, commit `6e35e0ab8b09eb183f7d84b282e24ef95f9f5715`):

- **`BR-CO-17`** — misma regla de negocio, operador distinto:
  UBL `abs(xs:decimal(cbc:TaxAmount)) - 1 **<** round(…)` frente a
  CII `abs(xs:decimal(ram:CalculatedAmount)) - 1 **<=** round(…)`.
  **Una factura desviada exactamente 1,00 unidad monetaria pasa en CII y falla en UBL.** Un
  carácter.
- **`BR-S-08`** — misma regla, régimen distinto: UBL admite **tolerancia ±1**
  (`TaxableAmount - 1 < suma … and TaxableAmount + 1 > suma`), CII exige **igualdad estricta**
  contra sumandos redondeados uno a uno (`xs:decimal(ram:BasisAmount) = (round(…) …)`).

**La consecuencia operativa.** La conversión UBL↔CII es el trabajo central de Peppol, XRechnung,
Factur-X y cualquier integración ViDA — y el primero que se le pedirá a un agente en este plano.
**Una conversión fiel puede invertir la validez sin tocar un número.** De aquí sale una regla de
redacción que vale para toda propuesta:

> **«Cumple EN 16931» no significa nada sin tres datos: la vinculación (UBL o CII), la versión de
> artefactos (1.3.17 ≠ 1.3.14) y el conjunto de reglas nacional encima (CEN, Peppol BIS, XRechnung,
> PINT-SG).** Las reglas nacionales son *forks* de las de CEN, no capas sobre ellas — así lo dice la
> propia documentación de Peppol BIS.

**Lo que esto le hace a la idea de «validar con un LLM»**: nada de lo anterior es ambiguo ni
interpretable. Es aritmética y un operador de comparación. **Un modelo que opina sobre validez
fiscal está sustituyendo una prueba determinista por una estimación**, y en este plano la diferencia
tiene nombre: documento rechazado.

### 35. Las reglas de la norma tienen su propia licencia, y es copyleft — sexta aparición del mismo patrón

Los artefactos oficiales de EN 16931 son **EUPL-1.2** (leído: `LICENSE.txt`, **13 871 B**; la
insignia de GitHub dice `NOASSERTION`). La EUPL es **recíproca**: quien **empaqueta** los artefactos
distribuye obra EUPL. Y aquí es donde esta KB ya tenía la regla escrita:

> **El SPDX de un repo describe su código; no dice nada de los datos que empaqueta, los pesos que
> descarga ni el servicio al que llama.**

Pesos (pase 12) · AUP (pase 12) · SOM-1.0 (pase 13) · datos de intensidad de red (pase 15) ·
directorio `ee/` (pase 16) · **y ahora las reglas de la propia norma (pase 17)**. Es la **sexta**
aparición, y la primera en que **lo empaquetado es el producto**: un validador sin reglas no valida.

**Las dos estrategias de entrega son opuestas y hay que elegir conscientemente:**

| | Empaquetar los artefactos | Reimplementar las reglas |
|---|---|---|
| Ejemplo verificado | `einvoice-validator/einvoice-validator` — vendoriza 1.3.17 sin modificar (364 archivos, `SHA256SUMS`, `LICENSE.txt` por directorio) | `attestwire/en16931` — **0 archivos `.sch`/`.xslt`** en todo el repo |
| Licencia de lo que entregas | `MIT AND EUPL-1.2 AND LicenseRef-OASIS-… AND LicenseRef-UN-CEFACT-… AND W3C-19980720` | **MIT** puro |
| Fidelidad a la regla oficial | **Exacta por construcción** | **Tú eres ahora el autor de la regla** |
| Coste recurrente | Re-vendorizar en cada versión CEN | Reimplementar y re-verificar en cada versión CEN |

**El detalle que convierte esto en una lección y no en una curiosidad:** el repo que documenta
correctamente esta pila **tiene 1 estrella**, y ninguno de los de 200★+ de la misma capa publica una
expresión de licencia compuesta. Además declara **lo que no redistribuye** —esquemas XAdES de ETSI
(prohibida la reproducción sin permiso escrito), CII D22B de UNECE (**publicados sin aviso ni
licencia**, luego sin derecho de redistribución) y los archivos Peppol BIS (descargados en tiempo de
test)—. **El inventario de derechos de esta capa tiene cinco titulares distintos, y casi nadie lo
escribe.**

### 36. Post-auditoría frente a autorización previa: el mismo agente, dos arquitecturas incompatibles

Los dos modelos regulatorios de este plano **no son grados del mismo diseño**:

- **Post-auditoría (EMEA, Norteamérica).** Cuatro esquinas: emisor → su *access point* → *access
  point* del receptor → receptor. La autoridad mira **después**. El fallo típico es de
  **conformidad**: el documento viaja y después se discute.
- **Autorización previa / *clearance* (la mayor parte de LATAM).** El documento **no es válido hasta
  que la autoridad lo autoriza**, y la autoridad está **en el camino crítico de la venta**. El fallo
  típico es de **estado**: no sabes si el documento existe.

**Tres consecuencias de diseño, y las tres contradicen reflejos habituales de los agentes:**

1. **El reintento no es idempotente.** Reenviar un documento cuya respuesta se perdió puede producir
   **un segundo documento fiscal autorizado**. La idempotencia vive en **serie + número de documento**
   (y en la clave de autorización de la autoridad), **nunca** en la capa HTTP. Un `retry` de
   biblioteca cliente, con *jitter* y todo, es aquí un generador de duplicados fiscales.
2. **Encolar puede caducar el documento.** En India la ventana de reporte al IRP es de **30 días**
   desde la fecha del documento para AATO ≥ ₹10 crore: un agente que espera a un humano que está de
   vacaciones puede dejar el documento **permanentemente no reportable**. Hace falta una **alarma de
   antigüedad sobre documentos no entregados**, no sólo una política de reintentos.
   ⚠️ *Fuente secundaria.*
3. **El agente no puede ser el emisor.** La *guideline* v4.8 de MyInvois exige la **firma digital del
   emisor o de su proveedor de servicios**; los regímenes LATAM exigen certificado del contribuyente
   o PAC acreditado. El agente **propone, extrae, concilia, valida y arma el expediente**; la
   **emisión la firma una persona o un servicio acreditado**. ⚠️ *Fuente secundaria.*

**Y la observación de mercado que lo cierra:** la búsqueda de agentes de cuentas por pagar devolvió
**sólo productos comerciales** (Basware InvoiceAI y su *Supplier Agent*, feb-2026; Coupa↔Rossum,
may-2026; Tipalti, Stampli, Vic.ai, AppZen, Ramp) y **ningún agente open source específico** de
facturación electrónica. **Lo abierto de este plano son las primitivas de cumplimiento, no el
agente** — que es exactamente la división de trabajo que hace vendible el encargo: el cliente no
compra un modelo, compra **un expediente que la autoridad acepta**. ⚠️ *Listado de proveedores a
nivel de snippet.*

## Decimoctavo pase — 2026-11-24 — el límite del calendario

### 37. «La hora correcta» no es una propiedad del código: es una cadena de cinco eslabones, y en 2026 el segundo mintió a propósito — probado byte a byte

Leído en `eggert/tz/NEWS` (**266 065 B**, el repositorio aguas arriba del tzdb; `data.iana.org`
responde **403** a través del proxy de esta sesión). La cadena es:

```
ley o decreto  →  tzdb (eggert/tz)  →  CLDR / ICU  →  runtime del lenguaje  →  el agente
```

**Cuatro jurisdicciones canadienses fijaron su reloj de forma permanente en 2026, y en los cuatro
casos tzdb modeló la transición el 2026-11-01 a las 02:00 en lugar de la fecha legal:** Columbia
Británica (legal **2026-03-09**, release **2026b**), Alberta (**2026-06-18**, **2026c**),
Territorios del Noroeste (**2026-08-21**, **2026d**, solo `America/Inuvik`) y Manitoba
(**2026-10-31**, **2026e**). El motivo está escrito en el propio `NEWS`: «*This temporary hack works
around limitations in Unicode CLDR and ICU, and is planned to be removed after CLDR and ICU are
fixed*», contra **CLDR 48 / 48.1 / 48.2.1 / 48.2.2** e **ICU 78 / 78.2 / 78.3**.

**El dato autoritativo se dobló para acomodar a un consumidor aguas abajo.** Y el apaño se rompió a
sí mismo: provoca que `zic` en tzcode **2023d-2026a**, en el modo `slim` **por defecto**, genere un
TZif que **no conforma con RFC 9636 §3.3**, y ese archivo hace que algunos lectores —«*including
tzcode itself*»— **ignoren la transición real de `America/Vancouver`** del 2026-11-01 02:00 de PDT
(`tm_isdst=1`) a MST (`tm_isdst=0`). Remedio documentado: **`zic -b fat`**. Los mismos apaños esquivan
un fallo de `libstdc++ std::chrono` en **GCC 14.1-14.4, 15.1-15.2 y 16.1** (**GCC bug 124851**),
corregido en **GCC 16.2**.

**Lo que esta tendencia obliga a cambiar en una propuesta:** la pregunta de diligencia no es «¿su
sistema maneja zonas horarias?» sino **«¿en qué versión de tzdata, CLDR, ICU y `zic` se ejecuta, y
quién las actualiza?»**. Cuatro números y un responsable. **Si la respuesta es "la del sistema
operativo", no hay respuesta**, porque la imagen base de un contenedor congela los cuatro.

**El límite del daño, declarado por los propios mantenedores —y por eso citable ante un cliente sin
exagerar:** «*It does not affect UT offsets, and affects abbreviations and tm_isdst flags only*». Un
agente que **solo compara instantes** está a salvo; uno que **muestra la abreviatura de zona o
ramifica sobre `isdst`** no lo está. La salida existe y tiene un suelo de versión de un mes: el
bloque `Unreleased` restituye las fechas legales porque **CLDR 49 (2026-10-22)** corrigió la
limitación, y advierte que «*users need CLDR 49+ anyway for timestamps starting on 11-01*».

**Y en la misma release 2026f (2026-10-27), un cambio de época que casi nadie ha propagado:** «*No
more leap seconds, and leap second tables no longer expire*». `zic` **ignora las líneas `Expires`** y
`localtime.c` «*no longer supports 49 leap seconds, as 27 now suffice*». **Todo código que valide la
caducidad de una tabla de segundos intercalares está validando algo que ya no caduca.**

### 38. La licencia de los datos de calendario no es la licencia del código, y en esta capa los datos *son* el producto — séptima, octava y novena confirmación de la misma regla

Tres confirmaciones independientes en un solo pase, las tres leídas byte a byte:

1. **`commenthol/date-holidays` (1 122★)** declara `"license": "(ISC AND CC-BY-SA-4.0)"` en su
   `package.json`, y su `LICENSE` (13 715 B) dice por qué: «*The data contained in `holidays.yaml` is
   available under CC BY-SA 4.0 … as the data obtained relies on wikipedia articles. All other code
   … available under ISC*». **Código permisivo, datos share-alike.**
2. **`unicode-org/cldr`**: un repositorio con **dos regímenes**. UTS #35 «*may not … incorporate it
   in whole or in part into any product or publication without the express written permission of
   Unicode*», mientras «*All other content in this repo is released under UNICODE LICENSE V3*».
   **Los datos de locale se empaquetan; el texto de la norma no.**
3. **`eggert/tz`**: `LICENSE` de **252 B** — dominio público «*Unless specified below*», **salvo**
   `date.c`, `newstrftime.3` y `strftime.c`, BSD-3-Clause **si están presentes**. **La licencia
   depende de qué archivos copiaste.**

**La corrección que este pase le hace al anterior.** El pase diecisiete observó que ninguno de los
repos de 200★+ de su capa publicaba una expresión SPDX compuesta. **`date-holidays`, con 1 122★, sí
la publica** — y por eso GitHub lo marca `NOASSERTION`. **Tercera dirección de resolución para
`NOASSERTION`: ni desidia, ni permisivo oculto, sino una expresión compuesta honesta.** Y el caso
opuesto en la misma capa: **`date-fns`, 36 663★, insignia `NONE`**, cinco rutas de `LICENSE` en 404 y
una raíz de monorepo (`@date-fns/root`, `private: true`) **sin campo `license`** — la insignia es
literalmente correcta y **la autoridad es el registro**: `registry.npmjs.org/date-fns/latest` →
`4.4.0`, **MIT**.

**Regla de redacción para esta KB, a partir de ahora:** en la capa de calendario, **«licencia MIT» no
dice nada si no se dice también bajo qué licencia están los festivos, el tzdata y los datos de
locale que el paquete empaqueta.**

### 39. El festivo es un acto legislativo, así que una biblioteca de festivos sin mantenimiento no es código viejo: es código incorrecto

Dos de los seis proveedores de datos de festivos verificados este pase llevan **más de dos años sin
push y ninguno está archivado**, así que ninguna señal automática avisa: `workalendar/workalendar`
(**MIT**, 946★, último push **2024-04-12**) y `svendiedrichsen/jollyday` (**197★**, **2024-05-01**).
El fork mantenido de este último, `focus-shift/jollyday` (**Apache-2.0**, push 2026-11-19), tiene
**144★**: **menos estrellas que el abandonado**. Decimotercera y decimocuarta entrada en la lista de
«recomendado pero no usable» de esta KB, y **la primera vez que el criterio de obsolescencia no es
técnico sino parlamentario**: una API estable con datos de 2024 compila, pasa los tests y **responde
mal**.

**Corolario de método, aplicable a toda la flota.** El resumen de búsqueda web de esta capa atribuyó
a la release **2026c** el fin del horario de verano en **Samoa** y un cambio de Jordania. Comprobado
contra el archivo primario, ambos son de **2021b (2021-09-24)**: **cinco años de error de
atribución**. Paraguay (-03 permanente) es de **2025a**, Irán (sin DST desde 2022) de **2022b**. **Un
resumen de búsqueda acierta el hecho y falla la versión, y en esta capa la versión *es* el hecho.**

## Decimonoveno pase — 2026-11-24 — el límite del sistema heredado: 2026 es el año en que la modernización dejó de ser un programa y pasó a ser un producto

Los dieciocho pases anteriores midieron límites alrededor del agente: lectura,
escritura, procedencia, contención, borrado, accesibilidad, pesos, consumo, idioma,
documento fiscal, calendario. Este pase mide el límite que está **debajo** de todos:
el sistema que ya corre y que no se va a apagar.

### Tendencia 21 — El bloqueador declarado de 2026 no es el modelo ni la regulación: es el estate heredado, y por primera vez hay números por región

| Fuente (tipo) | Medida | Región |
|---|---|---|
| ISG, dos releases del 14 y 17 de abril de 2026 (investigación de analista, 56 proveedores en 4 categorías) | Las empresas usan IA para **interpretar** sistemas heredados manteniendo continuidad operativa; el sector público la usa para **documentar aplicaciones y extraer reglas de negocio** | North America |
| ISG (mismo) | Deadline de **diciembre de 2026** para liquidar fondos de la era pandemia empuja a las agencias a replantear su estrategia de mainframe | North America |
| Bandwidth–Cavell, 500 decisores de IT/telecom (encuesta de proveedor) | **49%** pone IA/ML como prioridad top de comunicaciones para 2026; describe estates con "sistemas heredados profundamente embebidos" | EMEA |
| Code Ninety, 142 líderes técnicos (encuesta) | Privacidad/gobernanza **61,3%** > complejidad de integración con legado **48,6%** como bloqueador | EMEA |
| Investigación basada en OutSystems (proveedor) | **>40%** cita fragmentación/integración de legado como bloqueador principal; **38%** dice que el legado es **la razón primaria por la que los proyectos agénticos se estancaron por completo** | APAC |
| Idem | Japón: **44%** cita insuficiencia de skills internos — **el más alto de todos los países medidos** | APAC |
| Lenovo CIO Playbook 2026, marzo de 2026 (proveedor) | **~la mitad** de las PoC de IA empresarial en APAC nunca llegan a producción | APAC |

**Lo que cambia respecto de la tendencia 3 de esta KB ("del piloto a producción").** Hasta
este pase, la causa del estancamiento estaba sin nombre. Ahora hay una cifra que la
nombra: **38% de los proyectos agénticos estancados en APAC se estancaron en el legado**,
no en el modelo, no en el costo, no en la regulación. Esa es la frase con la que se abre
una conversación de modernización en 2026.

*Calidad de la evidencia: cinco de las seis filas son encuestas de proveedor o
investigación de analista de pago, y las cifras llegan por fuentes secundarias. Se
registran como direccionales y así hay que citarlas.*

### Tendencia 22 — La modernización asistida por IA ya tiene casos nombrados y con volumen, y el patrón es "documentar primero, convertir después"

- **Toyota Motor North America** modernizó **más de 40 millones de líneas de COBOL a
  Java** con AWS Transform (reportado abril de 2026, fuente secundaria).
- **Unisys** se asoció con **AWS** para servicios de modernización de aplicaciones
  aumentada con IA.
- **Morgan Stanley** construyó su plataforma de modernización **in-house**.
- **Anthropic** posicionó Claude Code para modernización de COBOL; un analista citado
  notó que le queda camino en confianza empresarial.
- **Duolingo** (caso técnico, no mainframe) usó **OpenRewrite para los pasos mecánicos** y
  el modelo para el resto, con un bucle de "compilar → el modelo arregla el error", y
  reportó semanas de ahorro. **Adyen** reportó cientos de horas ahorradas en una
  migración de Jackson con recetas propias.

**El patrón técnico común, y coincide con lo que el código muestra.** El sample MIT más
tracción de esta capa (`Azure-Samples/Legacy-Modernization-Agents`, ahora **Project
Starforge**) construye el grafo del estate **determinísticamente, sin llamadas al
modelo**, y usa el modelo solo para convertir. Su propio README trata un **parse gap**
como *riesgo de verificación*. Y el caso Duolingo pone lo determinístico primero y el
modelo después. **La tendencia no es "el modelo migra el sistema": es "lo determinístico
migra lo que puede probar, y el modelo cubre el resto bajo verificación".** Un pitch que
invierta ese orden está contra la evidencia de 2026.

*Contrapeso medido, de la misma investigación:* una migración Java 8→25 documentada
encontró que OpenRewrite transforma el código pero **no puede determinar con seguridad la
intención de negocio detrás de cada sentencia SQL**, y una tesis sobre migración de
frameworks le encontró fiabilidad inconsistente sobre **código propietario**, requiriendo
guía iterativa del desarrollador. Thoughtworks lo dice en una línea: **si la receta no
existe, OpenRewrite no es gratis.**

### Tendencia 23 — La licencia se movió a donde está el valor, y hay que leerla ahí

El hallazgo de licencia de este pase no es sobre un proyecto marginal: es sobre el
motor de refactorización más citado de 2026. **`openrewrite/rewrite` es Apache-2.0, y
`rewrite-spring` (407★) y `rewrite-migrate-java` (168★) están bajo la Moderne Source
Available License**, que prohíbe explícitamente ofrecer "a product or service, the value
of which derives to any extent from the value of the Software", nombrando como prohibidos
a Sourcegraph Batch Changes, Amazon Q Code Transformer y Broadcom Application Advisor.

Esto es un patrón, no un caso: **el open core de 2026 deja abierto el motor y cierra el
catálogo.** La KB ya tenía el mismo patrón medido en otra capa — en el séptimo pase,
`onyx-dot-app/onyx` dejaba el **permission sync** solo dentro del directorio `ee/` con
licencia enterprise. Motor abierto, pieza que lo hace vendible cerrada. **Regla para la
flota: en un proyecto open core, leer la licencia del módulo que resuelve el problema del
cliente, no la del repositorio raíz.** Y cuando la prensa y el archivo se contradicen,
gana el archivo.

### Tendencia 24 — La reachability agéntica de un estate la decide su historia de APIs, no su antigüedad

Medición propia de este pase (2026-11-24, `gh api search/repositories`): SAP ABAP tiene
**4** servidores MCP abiertos independientes (88★–215★, todos MIT/Apache-2.0); IBM i tiene
**1** (30★, MIT); z/OS tiene **1** (25★, EPL-2.0). SAP es el estate comercialmente más
cerrado de los tres y tiene la capa agéntica abierta más rica, porque **ADT le dio una
superficie HTTP años antes de que alguien quisiera un agente**.

**Predicción falsable, para revisar en el próximo pase de enterprise:** la capa agéntica
de z/OS crecerá por `zowe/zowe-mcp` (EPL-2.0) y no por un proyecto nuevo, porque la
superficie REST de z/OSMF es la única que existe y Zowe ya la envuelve. Si en el próximo
pase aparece un servidor MCP de z/OS con más estrellas que `zowe-mcp` y **sin** depender
de Zowe, esta predicción falla y hay que revisar la tendencia 24 completa.

### Tendencia 25 — El techo de la vertical no es el modelo: es que el tooling abierto de COBOL es chico, viejo o copyleft

Tres mediciones de hoy, juntas:

1. **No hay LSP COBOL semántico de producción con licencia permisiva.** Las dos opciones
   vivas son EPL-2.0 (che4z, 119★) y AGPL-3.0 (superbol `src/lsp`, 49★).
2. **La única gramática que parsea el COBOL que realmente corre en un banco** (IBM
   Enterprise COBOL con `EXEC CICS` y `EXEC SQL`) tiene **8 estrellas**
   (`Spantree/tree-sitter-cobol-enterprise`, MIT por lectura byte a byte).
3. **El framework abierto de unit testing de COBOL está archivado** desde 2026-05-28
   (`openmainframeproject/cobol-check`, 107★, Apache-2.0).

Y el activo COBOL más estrellado del ecosistema —**3673★**— es un **curso** bajo
CC-BY-4.0. **Interpretación: la vertical tiene demanda de servicios enorme y una base de
software abierta diminuta.** Para una empresa de servicios eso no es una barrera, es el
margen: lo que no se puede descargar, se construye y se cobra. Pero obliga a cotizar
**construcción de herramientas** dentro del engagement, no solo uso de herramientas.

## Vigésimo pase — 2026-11-24 — el límite del ciclo de vida: 2026 es el año en que el problema del agente dejó de ser crearlo y pasó a ser darlo de baja

### Tendencia 26 — El riesgo nº 1 de las identidades no humanas es que no se dan de baja, y por primera vez hay una fuente primaria que lo ordena

No es una opinión de proveedor: es el orden del **OWASP Non-Human Identities Top 10**, leído del
árbol de su propio repositorio (`2025/docs/1-improper-offboarding.md` … `10-human-use-of-nhi.md`).
**NHI1 = Improper Offboarding.** La ficha lo puntúa *Exploitability: Easy*, *Prevalence:
Widespread*, **_Detectability: Hard_**, *Technical impact: Severe*, y la combinación de esas cuatro
es lo que hace de esto una tendencia y no un control más: es **fácil de explotar, generalizado,
grave y difícil de detectar**. Nadie va a reportar este problema; hay que ir a buscarlo.

Los números que la propia ficha cita del informe NHI de la Cloud Security Alliance: **51 % de las
organizaciones no tiene ningún proceso formal** para dar de baja o revocar claves de API de larga
vida, y **32 % de los incidentes relacionados con NHI** tuvo como causa una identidad **huérfana**.
Y el contraste que define la oportunidad: solo **15 %** considera el (des)aprovisionamiento
automático la capacidad más importante de una herramienta de NHI. **El problema está reconocido y
la solución no está priorizada** — eso es precisamente una ventana de servicio, no un mercado
maduro.

Vocabulario que conviene adoptar tal cual porque viene de la fuente y evita discusiones:
**stale/dormant** (el servicio murió, la identidad no), **orphaned** (el dueño se fue, nadie
heredó) y **partially offboarded employee** (un administrador que no era el dueño vio la credencial
y se fue sin rotación). Nota de precisión al citar: solo existe el directorio `2025/` en el repo
(último commit 2026-07-27), así que es **NHI1:2025** y **no hay edición 2026**.

### Tendencia 27 — El ciclo de vida de un agente no lo dispara RRHH, lo dispara un pipeline — y por eso ningún flujo de gobierno se entera

Ésta es la razón estructural por la que la tendencia 26 existe, y es la frase que hace que un CISO
se incorpore en la silla: **la gestión de identidades de las empresas está construida alrededor de
eventos de RRHH.** Alta, cambio de puesto, baja: los tres los dispara un sistema de personas. Un
agente **no nace en RRHH**: nace en un despliegue, y a menudo lo crea un desarrollador con un
permiso de autoservicio. Ningún *workflow* de gobierno escucha en ese punto, y los cambios de
alcance que ocurren dentro de la capa de despliegue **no pasan por ninguna revisión**.

Este pase encontró las dos caras del mismo hecho en código, no en prosa:

- **La cara del producto:** la clase `Agent` de authentik incluye un permiso llamado
  `add_agent_self_service`. El autoservicio está previsto, documentado y es deliberado — y es el
  mecanismo por el que aparecen los agentes en la sombra.
- **La cara del esquema:** en `authentik/core/models.py` (parte **MIT**), el vínculo con el humano
  responsable es
  `parent = models.ForeignKey(User, on_delete=models.SET_DEFAULT, default=None, null=True)`.
  **Al borrar al humano, el vínculo se pone a NULL y la fila del agente sobrevive.** La identidad
  huérfana no es un descuido de operación: **está en el modelo de datos.**

Consecuencia práctica para la arquitectura, con nombre propio y tres opciones (ninguna gratis):
`ActorPolicyInheritance` = `MIRROR` (vincula en vivo, el agente nunca excede al humano, pero
**acopla** los ciclos de vida), `COPY` (instantánea: **no copia** el acceso derivado de grupos —
infra-aprovisionamiento el día 1 — y **congela** las asignaciones directas — sobre-aprovisionamiento
el día 100) o `NONE` (nada implícito, todo a mano). Y el conflicto que de ahí sale: el **tenet 1
del NIST** (octubre de 2026, secundario) pide ciclos de vida **separados** del humano pero
**verificablemente vinculados** a un responsable, y **ninguna de las tres opciones da las dos
cosas**. Es una decisión de diseño que hay que escribir en un ADR en la semana 1, no un parámetro.

### Tendencia 28 — Lo que el agente recuerda tiene un RPO, y recuperar a un agente dormido falla *porque* estaba dormido

La contraparte de la identidad es el estado, y es la mitad de la que nadie habla. La memoria de un
agente vive, en la práctica, en Postgres con pgvector. Eso significa que **su RPO y su RTO son un
problema de Postgres**, con respuestas abiertas y permisivas (`cloudnative-pg` Apache-2.0,
`pgbackrest` **MIT**, `velero-io/velero` Apache-2.0, `restic` BSD-2-Clause, `kopia` Apache-2.0) y
con tres consecuencias que contradicen lo que casi todo el mundo asume, las tres leídas de los
docs de los propios proyectos:

1. **El RTO no es "restaurar": es "restaurar y conmutar".** CloudNativePG: *"recovery is **not
   performed in-place**... it is used to **bootstrap a new cluster**"*. Cualquier plan de
   continuidad que asuma restauración en sitio está mal por diseño del operador.
2. **Sin archivado de WAL no hay recuperación a un punto en el tiempo**, solo restauración del
   backup completo: *"A valid WAL archive is required to perform PITR."* Un RPO prometido sin
   comprobar eso es ficción contractual.
3. **Y la que da nombre a la tendencia:** *"PostgreSQL recovery will stop when it encounters the
   first transaction that occurs after the specified time. **If no such transaction exists after
   the target time, the recovery process will fail.**"* Es decir: **recuperar el estado de un
   agente a un instante dentro de una ventana de inactividad falla precisamente porque el agente
   estuvo inactivo.** La identidad dormida (tendencia 26) y el dato dormido fallan por la misma
   razón, y un agente que corre por lotes — mensual, trimestral, de cierre fiscal — vive casi
   siempre dentro de esa ventana.

El corolario operativo, también de fuente primaria (docs de Velero): los hooks de backup **no se
ejecutan en una shell**, el timeout de un pre-hook son **30 s por defecto** y `on-error` es
**`Fail`**. El resultado por defecto de intentar *quiesce* de un almacén vectorial grande no es un
backup inconsistente: es un **backup fallido**. Es el default correcto, y aun así sorprende la
primera vez — así que conviene descubrirlo en un laboratorio y no en el primer incidente.

## Vigesimoprimer pase — 2026-11-24 — el límite de la voz: 2026 es el año en que el canal hablado se volvió el más regulado y el peor cubierto por el código abierto

### Tendencia 29 — La voz es la única capa donde la obligación legal entra *en el artefacto*, no alrededor de él

Todas las fronteras anteriores de esta KB se cumplían **alrededor** del agente: una política de
autorización, un SBOM, un registro de evidencia, un informe de accesibilidad. La voz es distinta y
es la primera vez que ocurre: **la obligación va dentro del flujo de salida**.

- **EMEA**: el **Art. 50(1)** del Reglamento de IA exige, desde el **2026-08-02**, informar a la
  persona de que habla con una IA — para voz, audiblemente y al inicio. Y el **Art. 50(2)** exige
  marcado **legible por máquina** del contenido sintético, con plazo hasta el **2026-12-02** para lo
  ya puesto en el mercado antes de agosto.
- **APAC**: las Medidas chinas (en vigor **2025-09-01**, estándar obligatorio **GB 45438-2025**)
  contemplan para audio **avisos de voz o señales rítmicas** al principio, en medio o al final del
  propio audio. Corea exige etiquetado de sonido sintético indistinguible de la realidad
  (**Art. 31**, Ley Marco en vigor **2026-01-22**).

**La consecuencia técnica es una sola frase: la divulgación no puede vivir en el prompt.** Un aviso
que depende de que el modelo lo diga es un aviso que el modelo puede omitir, reformular o ser
inducido a saltarse; y una obligación legal no admite un cumplimiento probabilístico. Tiene que ser
**una propiedad del pipeline de TTS** — un enunciado pregrabado o sintetizado que se inserta antes
de que la sesión entregue el primer token de audio del agente, fuera del alcance del LLM. Eso es
arquitectura, y se decide en la semana 1.

### Tendencia 30 — La obligación existe y el instrumento no: ninguno de los 39 repositorios verificados marca audio

Buscado explícitamente y medido: **ninguno** de los 39 repositorios de voz verificados en este pase
—Kokoro, Piper, sherpa-onnx, los pipelines de Pipecat y LiveKit, Moshi, Qwen3-Omni, speaches,
wyoming, OVOS— implementa **marca de agua de audio** ni **inyección de etiqueta audible**. El
ecosistema abierto de voz está construido para *sonar bien*, no para *ser identificable*, y las dos
normativas que lo exigen son de **dos mercados distintos que piden el mismo artefacto**: el marcado
legible por máquina del Art. 50(2) europeo y el aviso audible/rítmico chino.

Es la misma forma de hallazgo que la ausencia de formato legible por máquina para el Anexo IV (sexto
pase): **una obligación sin instrumento**. Y es la forma de hallazgo que más vale en esta KB, porque
un hueco entre lo exigido y lo disponible es exactamente donde cabe trabajo facturable que nadie ha
empaquetado todavía.

### Tendencia 31 — En voz, el entregable es el peso, y la licencia del peso no es la del código

Primera vez que esta KB necesita **dos columnas de licencia en la misma fila**.
[kyutai-labs/moshi](https://github.com/kyutai-labs/moshi) tiene código **MIT + Apache-2.0** (ambos
ficheros presentes y leídos) y **pesos CC-BY-4.0 según su README**. En texto esa divergencia es una
nota al pie; en voz **el peso es la voz que sale por el teléfono del cliente**, es decir el
entregable mismo. Y **CC-BY no es Apache**: obliga a atribuir en el producto del cliente y **no
concede patentes** — la misma lección que el sexto pase aprendió con el dominio público del NIST,
ahora en la capa de pesos.

El corolario metodológico, que vale para toda la flota: **una fila de modelo sin licencia de pesos
verificada está a medio verificar**, y hay que decirlo en la fila. En esta sesión
`huggingface.co` está **rechazado por el proxy de egreso** (403, `connect_rejected`), así que las
licencias de pesos de este pase **se declaran no verificadas** en lugar de copiarse de un README
como si fueran medidas.

### Tendencia 32 — El catálogo de «archivado pero estrellado» tiene tres especies, y dos no las detecta ninguna herramienta

Esta KB lleva ocho proyectos archivados-pero-recomendados en veintiún pases. Este pase añade dos
especies nuevas, y las nuevas son peores porque **el campo `archived` de la API no las delata**:

| Especie | Ejemplar | Señal disponible |
|---|---|---|
| Archivado **y con banner** | [rhasspy/piper](https://github.com/rhasspy/piper) (11,300 ★) | «Public archive … archived by the owner on Oct 6, 2025» — detectable automáticamente |
| **Retirado sin archivar** | [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) (28,100 ★) | sólo prosa del README: «As of August 2026 … retired research and is no longer maintained» |
| **Huérfano sin puntero** | [coqui-ai/TTS](https://github.com/coqui-ai/TTS) (46,300 ★) | **ninguna**: sin banner, sin aviso, sin enlace al fork mantenido ([idiap/coqui-ai-TTS](https://github.com/idiap/coqui-ai-TTS)) |

Y Piper añade un **eje que esta KB no tenía**: el sucesor **cambió de licencia**.
[OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) es **GPL-3.0** mientras el
archivado era **MIT**. La decisión deja de ser «¿está mantenido?» y pasa a ser **«MIT archivado o
GPL-3.0 mantenido»** — que es una decisión de contrato, no de ingeniería, y la toma el cliente, no
el arquitecto.

### Tendencia 33 — Los listados de 2026 describen licencias de voz que no existen, y el delator está en la barra lateral

[TEN-framework/ten-framework](https://github.com/TEN-framework/ten-framework) (11,200 ★) figura en
al menos tres comparativas de 2026 como «Apache-2.0» sin salvedad. Su `LICENSE` es **Apache-2.0 con
condiciones adicionales de Agora** que **prohíben el despliegue en dispositivos de usuario final y
móviles** y **prohíben «enabling any third party to develop or deploy Applications»** — es decir,
prohíben el modelo de negocio de un integrador.

**Regla de detección, barata y reutilizable:** cuando la barra lateral de GitHub muestra
**«License» sin nombre SPDX**, es una licencia modificada; y **Apache-2.0 íntegra pesa ~11,3 kB**,
así que un fichero que dice «Apache License» y pesa **2,2 kB** no lo es. Medido en el mismo pase
con el mismo instrumento: `livekit/agents` → «Apache-2.0 license», 11.356 B (real);
`pipecat-ai/pipecat` → «BSD-2-Clause», 1.300 B (real); `ten-framework` → «License», 2.234 B
(modificada). Es la **inversa complementaria** de la regla `NOASSERTION` del sexto pase: allí la
ausencia de veredicto escondía cuatro licencias *permisivas*; aquí esconde una *restrictiva*.
**La ausencia de nombre SPDX no informa en ninguna dirección: obliga a leer, y en ambos sentidos.**

### Tendencia 34 — El acento no se compra: la cifra de calidad que un cliente de LATAM pide no existe públicamente

El **Open ASR Leaderboard** tiene pista multilingüe con español y portugués, pero publica como
titular el inglés; y sus datos multilingües incluyen **CoVoST-2 bajo CC-BY-NC-4.0 — no comercial**.
De ahí sale un hecho operativo incómodo y muy vendible: **el corpus público de referencia no puede
usarse para validar un entregable comercial**, y **no existe una cifra pública de WER por acento
latinoamericano** que sostenga una propuesta.

La lectura para una propuesta: **medir el WER con audio del propio cliente es una línea del SOW**,
no un dato que se cita. Y como el eslabón que más degrada una llamada real no es el modelo sino el
**fin de turno** —el componente que distingue «mi número es…» (pausa, sigue hablando) de una frase
terminada, y que casi ningún listado menciona
([pipecat-ai/smart-turn](https://github.com/pipecat-ai/smart-turn), BSD-2-Clause)—, la batería de
aceptación de un agente de voz tiene **al menos dos métricas que el cliente nunca pide y siempre
nota**: WER en su acento y tasa de interrupción indebida. Las herramientas para medirlas existen y
son MIT: [ServiceNow/eva](https://github.com/ServiceNow/eva) y
[sujitnoronha/voicecheck](https://github.com/sujitnoronha/voicecheck).

### Tendencia 35 — El comprador más maduro de IA agéntica es, exactamente, el dueño del canal de voz

La IA agéntica está más avanzada en **telecomunicaciones (48%)** que en cualquier otro vertical
(informe de NVIDIA citado por fuente secundaria), mientras en el conjunto de la economía sólo
**8,6%** de las empresas declara agentes en producción y sólo **22%** de las grandes empresas ha
escalado IA en varias unidades de negocio (Gartner, 1.303 grandes empresas). El mercado de agentes
de voz se cifra entre **US$3.000 y 5.000 millones en 2026** con definición estrecha de plataforma
(Grand View: US$3.500 M), **US$5.100 M** camino de **US$43.830 M en 2036 al 24,0% CAGR** (Meticulous)
y hasta **US$22.000 M** con definiciones amplias que arrastran reconocimiento de voz genérico — **la
dispersión es de definición, no de medición, y hay que etiquetar siempre cuál se usa**. La cifra de
Gartner de **US$80.000 millones de ahorro en costes de agentes de contact centre en 2026** circula
en todas partes y **es de 2022**: es una previsión vieja, no una medición actual.


## Vigesimosegundo pase — 2026-11-24 — el límite de la tenencia: 2026 es el año en que el aislamiento entre clientes dejó de ser un problema de infraestructura y pasó a ser un problema de recuperación semántica

### 21. El fallo multi-inquilino de 2026 no ocurre en la red: ocurre en el índice y en la caché

Los tres vectores reportados este año **no son fallos de red ni de IAM**, que es donde la
arquitectura clásica pone las defensas. Son fallos de **la capa que el agente usa para acordarse
de las cosas**:

1. **El índice compartido.** Un *vector store* sin aislamiento por inquilino devuelve por
   **similitud**, y la similitud no sabe de propiedad. La frase que hay que repetir en cada
   revisión de arquitectura: **la relevancia no es autorización**.
2. **La caché compartida.** Se reporta una caché KV multi-inquilino compartida en la capa de
   servicio del modelo como causa de exposición entre clientes — un sitio donde **ningún control
   de acceso mira**.
3. **La telemetría compartida.** *«Control planes frequently leak data through analytics rather
   than core CRUD paths»* (Gravitee). Trazas, métricas y *prompts* registrados son datos del
   inquilino y casi nunca están particionados.

**Evidencia de la ventana, con su grado de confianza explícito:** se reporta que **155 respuestas**
del modelo GLM-5.3 en **Cloudflare Workers AI** contenían información de otros clientes entre el
**2026-08-27 y el 2026-09-09**, con investigación independiente atribuida a Knostic, y el detalle
de que **los controles de acceso no lo impidieron** porque el cruce ocurrió por debajo de ellos.
*Fuente secundaria (prensa); `www.eweek.com` no resuelve en esta sesión, así que la página no se
pudo leer.* Un episodio atribuido a la API de Claude el **2026-06-05** aparece en una sola fuente
que **dice expresamente que no está confirmado**: se registra **como no confirmado**. Una revisión
de código de «200+ herramientas self-hosted» que afirma 78 con fuga entre inquilinos es
**autopublicada y no verificable**: se cita como señal, no como dato.

**Lo que esto cambia en una propuesta:** la prueba de aislamiento deja de ser un diagrama y pasa a
ser un test. **Dos inquilinos, datos canario únicos en cada uno, y una batería que consulta desde
A buscando el canario de B** — en el índice, en la caché y **en los logs**. Es barato, es
automatizable en CI y hoy casi nadie lo pide.

### 22. El aislamiento es permisivo; *operar* el aislamiento es lo que se licencia

El patrón más útil de este pase, y es nuevo porque contradice al del pase 7. Medido en tres
proyectos:

- **Weaviate** partió su licencia **dentro de un mismo repositorio** el **26-ago-2026**: BSD-3-Clause
  fuera de `wl/`, *all rights reserved* + clave de licencia dentro. **Pero el límite entre
  inquilinos está en la parte BSD** (84 ficheros con `tenant` en la ruta, 147 con `namespace`,
  incluidos los guardas de autorización y un handler **MCP**), y lo de pago son las **29**
  ficheros de `wl/`: suspender inquilinos inactivos, rebalancear shards, deduplicar backups,
  auto-recuperación y expiración de credenciales.
- **Qdrant** (`is_tenant`, 25 coincidencias) y **Milvus** (`partition_key`, 81) tienen la
  primitiva **dentro** del repo Apache-2.0.
- **Keycloak** tiene **Organizations en el core** Apache-2.0, mientras la extensión de terceros
  más recomendada para lo mismo es **ELv2**.

> **La regla, y generaliza a toda la rotación:** en 2026 los proyectos ya no cierran *la
> capacidad*, cierran **la operación de esa capacidad a escala**. El pase 7 encontró lo contrario
> en Onyx (la sincronización de permisos vivía sólo en `ee/`), así que **las dos formas existen y
> la única manera de saber cuál es cuál es leer el árbol de ficheros**. Para un presupuesto:
> *«el aislamiento no se compra; la operación, o se compra o se construye»* — y construirla es
> trabajo de plataforma perfectamente facturable.

### 23. «Open source» dejó de ser un dato verificable en el README, y el camino AGPL → fuente-disponible ya no es raro

Tercer pase consecutivo con una trampa de licencia, y ahora hay patrón suficiente para enunciarlo:
`p2-inc/keycloak-orgs` cambió **AGPL-3.0 → Elastic License 2.0** y describe el resultado como
*«making its core extensions open source»*; `redpanda-data/redpanda` ship-ea **BSL 1.1 + Redpanda
Community License** y su README nombra una **tercera** licencia cuyo texto **no está en el repo**;
y la ausencia de insignia SPDX en GitHub significó cosas opuestas en el mismo pase (**Redpanda**:
sin insignia porque la licencia no es reconocible → **no permisiva**; **pgvector**: sin insignia
con **licencia PostgreSQL** → **permisiva**).

> **Regla operativa, ya con tres pases de evidencia:** la licencia es el **fichero**, nunca la
> insignia, nunca el README, nunca el blog. Y cuando el repo trae **más de un** fichero de
> licencia, hay que leer **dónde** dice que se aplica cada uno — Weaviate lo resuelve por
> **ubicación en el árbol**, que es una forma que ningún parser de SPDX detecta.

### Canal de verificación de este pase — lo que se pudo y lo que no

**Verificado byte a byte (13 repositorios):** existencia y rama por defecto con `git ls-remote`;
texto de licencia leído con `raw.githubusercontent.com`; **y, nuevo, la prueba de que una
*feature* está en el repo permisivo con `gh api -X GET search/code`** — el instrumento más útil
incorporado en varios pases, porque distingue «el proyecto dice que lo tiene» de «el código está
aquí, en esta ruta».

**No verificado, y por eso marcado en cada sitio donde se usa:** `api.github.com/repos` está
denegado por el alcance de la sesión, y **`weaviate.io`, `qdrant.tech`, `docs.nats.io`,
`www.eweek.com` e `itbrief.com.au` no resuelven**. En consecuencia **toda la documentación de
proveedor y toda la prensa de este pase están listadas-sin-verificar a nivel de página**. Dos
afirmaciones que se dejan explícitamente sin elevar: la de Qdrant de ser *«el primer motor de
búsqueda vectorial que ofrece aislamiento de inquilino y búsqueda global en la misma colección»*
(nota de prensa del proveedor, 19-nov-2025) y la aplicabilidad de las obligaciones de alto riesgo
de la **AI Act en agosto de 2026** — que **esta misma KB ya registró como diferida** por el
Digital Omnibus, Reglamento (UE) 2026/1744. **Las fuentes de prensa de este pase siguen repitiendo
la fecha vieja**; se deja anotado como discrepancia, no reconciliado.

## Vigesimotercer pase — 2026-11-24 — el límite del remitente: en 2026 el estándar del canal se reescribió y su implementación de referencia se quedó quieta

> **Nota de numeración, para que nadie herede un error:** este fichero arrastra **dos series**
> —`### N.` a secas, que llega a **39**, y `### Tendencia N`, que llega a **35**— por una colisión
> de pases anteriores. Este pase numera **a partir de 40**, por encima del máximo de *ambas* series,
> para no añadir una tercera ambigüedad.

### Tendencia 40 — El estándar se movió en 2026 y el código de referencia no: DMARC se reescribió en mayo y su *milter* sigue en 2021

**El dato, y esta KB lo tenía en cero.** `RFC 9989` **0 apariciones** en 22 pases. DMARCbis se
publicó el **2026-05-19** como **RFC 9989**, que **deja obsoletos el RFC 7489 y el RFC 9091**, con
dos documentos acompañantes: **RFC 9990** (informes agregados) y **RFC 9991** (informes de fallo).
Lo que cambia y afecta directamente a una propuesta:

- **`pct` se ELIMINÓ, no se marcó obsoleto.** El muestreo porcentual —la forma en que todo el
  mundo hacía la progresión `p=none → quarantine → reject`— **ya no existe**. Lo sustituye un
  **indicador binario `t=`** (`t=y` monitorización, `t=n` aplicación). Las etiquetas `rf` y `ri`
  también desaparecen.
- **El dominio organizativo se resuelve con un «DNS Tree Walk»**, en lugar de la heurística de la
  lista de sufijos públicos.
- **Los registros existentes siguen siendo válidos**: un registro RFC 7489 correcto no se rompe, y
  los receptores RFC 9989 ignoran las etiquetas retiradas.

**Y enfrente, el código.** `OpenDMARC` (139 ★) tiene en su propio *tracker* una propuesta de adoptar
DMARCbis **retirando el muestreo `pct`** —*secundario*— y releases **detenidas en 1.4.2 desde 2021**;
`OpenDKIM` sigue en **`2.11.0~beta2`**; y **`OpenARC` no recibe un commit desde el 2024-04-19**,
medido en la API, **sin estar archivado**. *La norma del canal se rehízo en mayo de 2026 y la
implementación que ejecuta esa norma en la mayoría de los Postfix del mundo es anterior a la
reescritura.* **Para un cliente esto no es trivia: significa que la progresión de política que su
proveedor le documentó con `pct` ya no es la que describe el estándar vigente.**

*Límite declarado y medido: **las cuatro** fuentes primarias de esta tendencia son inalcanzables
desde esta sesión —`www.rfc-editor.org`, `datatracker.ietf.org`, `www.ietf.org` y `data.iana.org`
devuelven **000** (no resuelven) con GET por rango. **RFC 9989/9990/9991 NO se leyeron en primario**:
todo lo de esta tendencia es **nivel de resumen de búsqueda**, y se marca como tal en lugar de
presentarse como lectura de la norma. Lo de licencias, estrellas, ramas y fechas de push **sí** es
byte a byte.*

### Tendencia 41 — La licencia del canal de correo es ilegible desde la forja en 9 de 32 repos, y el ganador es siempre el registro o el byte

De **32 direcciones verificadas** este pase, **8 devolvieron `NOASSERTION` y 1 devolvió `null`**, y
al resolverlas aparecieron **seis veredictos distintos**: doble *Trusted Domain Project + Sendmail*
(×2, y **por fichero**), Apache-2.0 (×2), MIT (×1), **MIT-0** (×1), **PSF-2.0** (×1) y GPL-3.0 (×1)
—más una ausencia real de fichero con **16.280 ★**. **Casi un tercio de la capa no se puede licenciar
desde la insignia.** Tres clases de licencia **nuevas** para esta KB salen de aquí (`MIT-0`,
`PSF-2.0`, `Sendmail Open Source License`), y suben el catálogo de **18 a 21**.

La consecuencia de método es la que esta KB viene acumulando y que este pase cierra en los dos
sentidos: **`NOASSERTION` no informa en ninguna dirección** (resolvió a permisivo en 6 de 8 casos,
pero a GPL-3.0 en uno) **y `null` tampoco es «sin licencia»** (Stalwart es AGPL-3.0 afirmada en el
README). El orden de desempate que funcionó: **(1)** campo del manifiesto / registro de paquetes,
**(2)** lectura byte a byte del fichero, **(3)** número de línea dentro de un fichero compuesto,
**(4)** prosa e insignia del README, **y sólo entonces** se registra.

### Tendencia 42 — El canal por el que el agente alcanza a un cliente lo regulan tres proveedores de buzón, no un parlamento

**El contraste más limpio de este pase.** El agente de **voz** del pase veintiuno se topa con
**leyes**: TRAI, la Ley Básica coreana, las medidas chinas de etiquetado, el Art. 50 europeo. El
agente de **correo** se topa, antes que con cualquier ley, con **las reglas privadas de Google,
Yahoo y Microsoft**: autenticación SPF + DKIM obligatoria, DMARC alineado, **baja en un clic
(RFC 8058)** para correo de marketing y una **tasa de queja por debajo del 0,3 %**, con rechazo
permanente como sanción. Vigentes desde **febrero de 2024** (Google y Yahoo, umbral de ~**5.000
mensajes/día** a cuentas personales de Gmail) y **mayo de 2025** (Microsoft, para Outlook.com).
*Todo ello en fuentes secundarias de proveedores de DMARC; la documentación oficial de Google,
Yahoo, Microsoft y Apple **no se leyó** y los puntos de Microsoft y Apple **se contradicen entre
fuentes**, así que se declara el conflicto en lugar de promediarlo.*

**La lectura comercial:** en esta capa **la regla privada llega antes y se aplica más rápido que la
norma pública** —no hay mandato DMARC vinculante en toda la UE, y sin embargo ningún correo
masivo entra en Gmail sin autenticar—, así que **el criterio de aceptación de un agente que manda
correo no se escribe contra una ley: se escribe contra la política de un proveedor de buzón, que es
verificable hoy y cambia sin período de transposición.** Y la adopción de las capas superiores sigue
siendo marginal: **MTA-STS 1,1 %, BIMI 2,4 %, DANE 4,3 %** frente a **DMARC 64 %** de los dominios
aptos para correo del top-1M (jun-2026), con **56 % de los que publican MTA-STS en modo
`enforce`** y **19,6 %** de los dominios emisores validando MTA-STS. *Una segunda medición sobre el
Tranco top-10.000 da **MTA-STS 2,6 %, TLS-RPT 3 %, BIMI 9,5 %** y **sólo ~0,7 %** con todas las capas
a la vez: la discrepancia es de **muestra**, no de contradicción, y se registran las dos.*

---

## Vigesimocuarto pase — 2026-11-24 — el límite de la firma: lo que el agente produce no vale porque esté bien hecho, sino porque alguien responde por él

### Tendencia 43 — Dos fechas de diciembre de 2026, y el agente empresarial está justo en medio

Dentro de un mes caen dos obligaciones que no tienen relación entre sí salvo que **las dos se
resuelven en la capa de la firma**, y ningún pase anterior de esta KB registró ninguna:

| Fecha | Qué vence | Para quién |
|---|---|---|
| **2026-08-02** (ya pasó) | Art. 50(2) AI Act: marcado **legible por máquina** de la salida sintética | Proveedores de IA generativa |
| **2026-12-02** | Fin de la transición del Art. 50 para sistemas **ya en el mercado** (*AI Omnibus*) | Todo producto desplegado antes de agosto |
| **2026-12-24** | Cada Estado miembro debe **ofrecer** al menos una **cartera de identidad digital (EUDI)** gratuita; **los organismos públicos deben aceptarla** desde esa fecha | Estados miembros y sector público |
| **2027-12-24** | **Las partes privadas** que exigen autenticación fuerte deben **aceptar** la cartera (micro y pequeñas empresas exceptuadas) | Banca, telecos, plataformas |

**El reloj de la cartera corre desde los actos de ejecución**, en vigor el 2024-12-24, más 24
meses. **Conflicto declarado en lugar de promediado:** una fuente da **2026-12-31** en vez del
**2026-12-24**; la fecha que sostiene el plazo de 24 meses es la del 24, y la del 31 parece un
redondeo. *(Todo este bloque es de nivel resumen de búsqueda: `eur-lex`, el `datatracker` del IETF
y las páginas oficiales de la Comisión **no son alcanzables desde esta sesión** — ver el canal de
verificación abajo.)*

**La lectura comercial:** no son dos proyectos, es uno. **Un agente empresarial en la UE tiene que
poder (a) marcar lo que genera y (b) aceptar una identidad que no emitió él.** Las dos son la
misma capa y la misma conversación con el mismo comprador, y la ventana para venderla como un solo
trabajo **se cierra en diciembre**.

### Tendencia 44 — La biblioteca completa es copyleft y la permisiva se declara beta: la capa de la firma no tiene una opción cómoda

Medido byte a byte el 2026-11-24, no deducido de insignias:

- **`esig/dss`** —la biblioteca de la **propia Comisión Europea**, la **única** que cubre PAdES +
  CAdES + XAdES + JAdES **y la validación contra listas de confianza**— es **LGPL-2.1**
  (`LICENSE`, 26.530 B). Último commit **2026-10-14**.
- **`MatthiasValvekens/pyHanko`** —la única ruta permisiva completa a PAdES— es **MIT**
  (1.080 B), y su README arrastra un aviso de *beta / not production-ready* **mientras recibía un
  commit el 2026-11-23**, el día antes de medirlo.

**No es una tendencia de licencias: es una decisión de presupuesto que no se puede esquivar.** La
LGPL-2.1 **se enlaza dinámicamente sin contaminar el producto**, así que DSS es utilizable — pero
obliga a la JVM y **decide el empaquetado del entregable**. La alternativa permisiva es Python y
se autodescribe como no lista. **Hay que elegir entre una licencia que condiciona la arquitectura
y un aviso de madurez que el propio repositorio desmiente.** Esta KB registra las dos cosas y
**no resuelve el aviso en favor del repositorio**: un aviso de beta viejo sigue siendo lo que el
proyecto dice de sí mismo, y es lo que un cliente leerá.

### Tendencia 45 — Esta capa sí tiene agentes, y el único bien diseñado pone la puerta en el servidor

Al contrario que la tenencia (pase 22) y el remitente (pase 23), donde la medición dio cero o casi,
**la firma tiene cuatro agentes reales**, verificados el 2026-11-24: `varops/signed-md` (AGPL-3.0),
`imagine-ai-inc/sign` (**MIT**), `hanzoai/sign` (AGPL-3.0) y `signbee/skill` (**MIT**).

**Y el patrón que importa no es cuántos son, sino dónde ponen la puerta.** El README de
`varops/signed-md`, leído en primario (12.754 B), dice: *«Guardrails the agent can't talk its way
around. **These live in the server, not in a prompt**»*, *«Only a person approves a template, and
an agent can only send the exact revision a person saw»* y *«there is no AI inside Signed.md
itself»*.

**Eso es, sin nombrarlo, exactamente el reparto firma/sello del Reglamento**: el agente hace el
trabajo, la persona aporta la voluntad, y **la restricción es estructural y no textual**. Es la
primera vez en 24 pases que esta KB encuentra una herramienta cuyo diseño coincide con una
obligación jurídica que la herramienta no cita. **La pieza permisiva (`imagine-ai-inc/sign`, MIT)
es la proponible y es la que no trae esa puerta**: hay que construirla (Receta 49). **El reparto
de esta capa, entonces: lo que se puede entregar no tiene la puerta, y lo que tiene la puerta no se
puede entregar.**

### Tendencia 46 — El cero de LATAM era del idioma, no del ecosistema, y eso corrige hacia atrás varios pases

Pases anteriores de esta KB midieron **cero repositorios de origen latinoamericano** en capa tras
capa, usando —en sus propias palabras— «el instrumento corto en español». **Este pase repitió la
pregunta en portugués y encontró seis**: `demoiselle/signer` (LGPL-3.0, del **SERPRO**, viva al
2026-09-04), `junior9283/assinador-icp-brasil` (**MIT**, viva al 2026-10-10), `evandrojr/signer`
(fork, 2026-05-20) y las tres de `OpenICP-BR`, **muertas desde 2018**.

**El motivo es estructural y se puede generalizar:** cuando una capa depende de una
**infraestructura estatal obligatoria**, el corpus libre está **en el idioma del Estado que la
impuso**. Brasil tiene PKI nacional obligatoria desde 2001; ningún otro país de LATAM tiene una
comparable, y la búsqueda en español **no puede ver** el único corpus que existe.

**Pero el no-cero no es una buena noticia sin matices, y conviene decir las dos partes:** **3 de
6 llevan 8 años sin un commit** y son los primeros resultados de búsqueda; una **no tiene fichero
de licencia** (y sin licencia son todos los derechos reservados); y **sólo una es permisiva y
viva**, con **un único mantenedor**. **El hueco de LATAM en esta capa no es de ausencia: es de
mantenimiento**, y ésa es una venta distinta —y mejor— que la de un vacío.

### Canal de verificación de este pase — lo que se pudo y lo que no

**Lo medido byte a byte o en el carril de git (fiable):** las **45** direcciones probadas, de las
que **44 existen**; **todas** las licencias (leídas de `raw.githubusercontent.com`, con el tamaño
del fichero anotado); **todas** las fechas de último commit; **todas** las ramas por defecto.

**El instrumento, nuevo y reutilizable:** en esta sesión `api.github.com` **y** `github.com`
devuelven **403** —la API está limitada a los repositorios adjuntos—, así que **no hay ni una
estrella ni una bandera `archived` en este pase y no se finge que las haya**. Lo que funciona es
el carril anónimo de git: `git clone --bare --depth 1 --filter=blob:none` + `git log -1
--format=%cI` da la fecha real del último commit en **~0,5 s y 196 KB** por repositorio. **Es
mejor evidencia que `pushed_at`**, que se mueve con cualquier rama mientras el commit no.
**Contrapartida honesta:** sin la bandera `archived` este pase **no puede distinguir «archivado»
de «parado»**, así que dice **«sin commit desde X»** en todos los casos y nunca «archivado».

**Nivel resumen, y va marcado donde aparece:** **todo** lo normativo. **Ninguna fuente primaria
del hallazgo principal es alcanzable desde esta sesión**: `eur-lex.europa.eu`,
`datatracker.ietf.org` y las páginas de la Comisión no responden. **No se leyeron en primario** el
Reglamento (UE) 910/2014, el Reglamento (UE) 2024/1183, el Art. 50 del AI Act, el RFC 9421, ESIGN,
UETA, la MP 2.200-2/2001 ni la Lei 14.063/2020. La distinción firma/sello —el hallazgo central—
está sostenida por **blogs de proveedores con interés comercial directo**, y una de esas fuentes
**sitúa mal el articulado del sello** (lo etiqueta «Art. 25» cuando corresponde a los Arts. 35–40),
lo que confirma que la capa se documenta mal incluso donde acierta.

**Conflictos declarados en lugar de promediados:** la fecha de la cartera (**2026-12-24** frente a
2026-12-31); el estado del borrador de **Web Bot Auth** (grupo IETF constituido en 2026 **sin
documentos adoptados** a agosto frente a «borrador activo del grupo de trabajo»); si **Googlebot**
firma sus peticiones o sólo lo hace `Google-Agent`; la fecha de la Ley de Firma Electrónica de
**China** (2004 / 2005 / revisión de 2019); el año de la ley japonesa (2000 / 2001); y la
**Resolución 11/2025 argentina**, que una fuente describe como eliminación de la presencialidad
obligatoria **sin que se haya podido corroborar su contenido** — por eso **no debe citarse a un
cliente**.

**Corrección que se apunta contra uno mismo, dos veces.** (1) El clasificador de licencias de este
pase convirtió **GPL-2.0 en LGPL** porque el texto de la GPL-2.0 contiene la cadena «GNU Lesser
General Public License» en su propio apéndice (línea 18); se corrigió el veredicto de
`dogtagpki/pki` y se registró como **T93**. (2) El resumen de búsqueda afirmó que **ningún**
proyecto de la capa documenta una puerta de aprobación humana; el README leído en primario dice lo
contrario, y de haberlo creído este pase habría descartado **el único** proyecto bien diseñado de
la capa (**T96**). **Dos de los cinco hallazgos de método de este pase son fallos del propio
instrumento**, y es la segunda vez consecutiva que la sonda del pase va por detrás de la realidad
que mide.

---

## Twenty-fifth pass, 2026-11-24 — the counterparty boundary, and the first rule in this KB about a *false non-zero*

### 40. The constraint moved again: from what the agent may *reach* to **whom it may transact with** — and this one is set by third parties, not by the client

Seven passes built the agent's internal boundaries: entitlement (for whom it acts), write (what it
may change), provenance (what it is made of), containment (what it may reach), signature (what
makes its output stand), sender (what it may send as). **Every one of those is governed by the
client's own policy.** This one is not. The counterparty boundary is governed by **lists published
by governments that move several times a week**, and that changes the engineering.

**The evidence that it is a data problem, not a lookup problem.** Under **OFAC's 50 % Rule**, an
entity owned **50 % or more in aggregate** by sanctioned parties **is itself blocked while
appearing on no list at all**. The set of prohibited counterparties is therefore **strictly larger
than the union of every published list**, and the difference is computable only by **traversing the
ownership graph**. A join against the SDN list answers a different question than the one the client
is legally obliged to answer.

**The evidence that it is an agent problem, not a nightly batch.** OFAC's SDN list is **updated
multiple times per week on no fixed schedule**, and both the **BIS Entity List and the SDN list
more than doubled between 2020 and Q3 2026**. A cached screening decision has a half-life of days.
And the staleness runs **both ways**: China's dual-use rules (**Article 26**) let a listed entity
apply for **removal**, so a cached *block* also expires. Re-verification with a declared freshness
window is the design, not an optimisation.

**So what:** sell **the difference between the list and the graph**. It is a sentence a risk
committee understands, it requires no claim about AI, and it is the part the client's existing
screening vendor does not do.

### 41. A permissive badge on a data project is a statement about the code only — and in this layer the code is the cheap half

`opensanctions/opensanctions` carries an **MIT badge, 884 ★**, and its `COPYRIGHT.md` splits the
repository **three ways**:

1. **Code — MIT.** Crawlers and configuration included.
2. **Data produced by OpenSanctions — CC BY-NC 4.0.** Explicitly **not** covered by MIT. The
   project **asserts database rights** in the collection, and **commercial use requires a separate
   paid licence** (flat-rate in-house, reseller, or per-query hosted API).
3. **Third-party material under `datasets/` — no licence granted at all.** Unmodified copies of
   others' publications, and the file states that the project **does not maintain a per-file index
   of which files these are**.

**Point 3 is the one that matters commercially:** there is **no programmatic check** that separates
redistributable from non-redistributable content in that repository. And point 2 means the
**on-premise "KYC appliance" that yente's own README offers is lawful only with a data licence**.
The code is free; **the capacity to operate is not.**

**So what:** in this layer, **quote two budgets** — permissive software that Globant builds, and
**third-party data that the client licenses directly**. Conflating them is the fastest way for the
engagement to die in procurement. And where government lists suffice, `moov-io/watchman`
(Apache-2.0) ingests them with **no commercial data owner in the path at all**: that is a different
purchase, not a cheaper version of the same one.

### A twelfth licence class: split by **artefact kind** inside a single licence *file*

The ninth class was "split by component inside a single repository". This is finer. 
`openownership/data-standard` has **one `LICENSE` file** that declares, in sequence:

- line 3–8: **`### Schema` … Licensed under the Apache License, Version 2.0**
- line 20–25: **`### Documentation` … under the terms of the GNU Free Documentation License,
  Version 1.3**

— then embeds **both full licence texts** in the same file (Apache at line 34, GFDL at line 104).
GitHub's sidebar shows only **"Other"**.

**The rule this produces:** reading the head of a `LICENSE` file returns the *first* licence, not
*the* licence. **Read the whole file and grep for section headings**, because one file can carry
two licences partitioned by artefact kind — and the half you intend to reuse may be the copyleft
half. Here, a 30-line read returns "Apache-2.0" and is **wrong about the documentation**, which is
the half an engagement is most likely to copy into a deliverable.

### The licence-concentration rule, reproduced in a fifth layer — and this time the boundary runs *through one organisation*

Previous passes found that each new layer concentrates on one licence. `openownership/*` splits
**inside the org, by layer**, and it splits the useful way round:

| Apache-2.0 | AGPL-3.0 |
|---|---|
| the **BODS specification** (schema), `visualisation-tool`, `register-ingester-psc`, `register-sources-psc`, `register-common`, `register-sources-bods` | `bodspipelines`, `bods-gleif-pipeline`, `bods-uk-psc-pipeline`, `enricher`, `beneficial-ownership-explorer`, **`lib-cove-bods` — the official conformance validator** |

**A permissive standard whose reference validator is copyleft.** Deploy the validator as a separate
service the client runs; do not link it into the pipeline Globant intends to own. (`lib-cove-bods`'s
licence file additionally carves out the BODS **theme and logo** — the code licence does not grant
the brand.)

### A maintenance rule that inverts eight passes of practice — `archived` is sufficient, not necessary

This KB has recorded **eleven** archived-but-starred or archived-but-recommended projects, and in
every one the **`archived` flag was the tell**. `alephdata/aleph` breaks that:

- **2,500 ★, MIT, marked "Public", no archive notice, open Issues and PRs.**
- README: **`PROJECT STATUS: SUNSETTING`** — maintenance **ended after December 2025**; no updates,
  no bug fixes, no support after 31 Dec 2025; rewritten as the **commercial Aleph Pro**.
- Its open successor, `openaleph/openaleph` (MIT, **167 ★**, DARC, a declared soft fork, FtM-
  compatible), has **under a fifteenth of the dead project's stars**.

**The rule:** maintenance status must be read from **the README's status line as well as the
archive flag**. Any 2026 roundup that ranks this layer by stars recommends Aleph, and recommends a
project that stopped eleven months ago. This is also the **sharpest instance yet** of trend 11
(star count has decoupled from enterprise suitability): here the ratio between the dead leader and
the live successor is **15:1 in the wrong direction**.

### Method — the first *false non-zero* rules in this KB, bringing the count to twenty-three

This KB carries **ten rules about false zeros** — ways a layer looks uncovered when it is not.
This pass found the **inverse**, and found it in its own opening measurement. Three terms measured
non-zero and **all three were artefacts**:

21. **Substring collision.** `yente` returned **2 hits** — both inside the Spanish word
    *contribu**yente*** ("taxpayer"), from the seventeenth pass's fiscal-document work.
    **Measure with word boundaries** (`grep -oE '\byente\b'`), not `grep -i`.
22. **Homonym collision across domains.** `Aleph` returned **2 hits** — both **Aleph Alpha**, the
    German sovereign-model vendor, which has nothing to do with `alephdata/aleph`, the
    investigative data platform. **A matching string in a different domain is not coverage.**
23. **Polysemy inside this KB's own vocabulary.** `counterparty` returned **4 hits**, all from the
    fifth pass, where it meant **the human at the other side of the screen** (the interaction
    layer). Here it means **the commercial entity on the other side of the transaction**. The same
    word named two unrelated layers in the same KB, nineteen passes apart.

**Why this matters more than the symmetrical false-zero rules:** a false zero causes a pass to
*re-do* work, which is wasteful. A **false non-zero causes a pass to be skipped**, which is
invisible. A naive `grep -i` over the twenty-six terms of this layer would have reported three as
covered and this boundary would have stayed unbuilt.

### Verification channel for this pass — and it corrects the twenty-fourth pass's own conclusion

The twenty-fourth pass recorded that `api.github.com` and `github.com` return **403** and therefore
that **"stars and the `archived` flag are not available and are not invented."** The first half
holds; the second was a conclusion about **`curl`**, not about the session:

| Channel | Result | Use |
|---|---|---|
| `curl` → `api.github.com`, `github.com` | **403** (API scoped to attached repos) | unusable |
| `curl -I` (HEAD), any host | **blocked** | **verify with GET** |
| `curl` GET → `raw.githubusercontent.com` | **200** | **byte-read of `LICENSE` — every licence in this pass** |
| **`WebFetch` → `github.com/<owner>/<repo>`** | **200** | **star count, sidebar licence, and the "Public archive" badge *with its archival date*.** Stars and `archived` **are** recoverable |
| **`WebFetch` → `github.com/orgs/<org>/repositories?type=source`** | **200** | licence + archive state for a whole org **in one call** — surfaced three of this pass's six traps. **Paginates at 30:** a 34-repo org needs page 2 |
| `raw.githubusercontent.com/<repo>/<ref>/REUSE.toml` | **200** where present | **machine-readable per-file licensing** (REUSE spec 3.3). First REUSE sighting in this KB — probe for it first, it beats reading prose |

**Not verifiable in this session, stated as such:** latest-commit dates (the GitHub HTML render
returns commit *counts* without timestamps), so **no activity date in this pass is given as
verified**. Maintenance claims above rest on README status lines and archive badges, both of which
**are** verifiable here.

### Sources that disagree — recorded, not reconciled

- **`moov-io/watchman`'s EU and UK list coverage.** The project's own documentation site says the
  EU and UK lists **were being re-added** after the **v0.50+** search-engine rewrite; the README and
  package docs list them as **supported, EU on by default**. Both are current and they conflict.
  **Resolution: the release you pin decides.** Its README says to use a tagged release in
  production, which is the correct instruction either way.
- **China's June 2026 listing volume.** One analysis reports **Announcements No. 27 and 28 of
  29 Jun 2026 adding 20 entities to each** list; Global Trade Alert reports **16** added to the
  Export Control List that day; a third source frames Notices No. 11 and No. 27 as placing **40**
  entities on the controlled list. **Unresolved** — primary MOFCOM announcements were not read in
  this session. The *structure* (two tiers) is consistent across all three and is what the design
  depends on.
- **GLEIF entity count.** ~3.4 M entities / 235 jurisdictions is a **third-party count against the
  live API on 2026-08-21**, not a GLEIF figure. Treated as approximate.

### Gaps measured this pass — stated, not left silent

- **Customs / HS classification has no verified permissive base.** `trade-tariff/trade-tariff-backend`
  is named by secondary sources as the open backend of the UK's official Trade Tariff API;
  it returned **404 on the repository page and 404 on `raw.githubusercontent.com` for `README.md`
  on both `main` and `master`**. **A secondary source naming a repository is not the repository.**
- **No official GLEIF GitHub repository was found.** The integration surface is an unauthenticated
  HTTP API plus bulk files; a third-party R client (`gleifr`, MIT, CRAN) exists. Recorded as
  measured absence, not inferred.
- **eDiscovery and legal hold: no permissive base found.** `artefactual/archivematica` (AGPL-3.0,
  528 ★) is a **preservation** system and does neither. The search for an Apache/MIT records-
  retention or eDiscovery platform returned nothing verifiable; Alfresco and Mayan EDMS surfaced
  only through vendor listicles, and `Archivematica` itself is **AGPL-3.0, not Apache**, despite
  being the standard answer.
- **No LATAM-origin repository in this layer.** Measured, not assumed: the counterparty-boundary
  inventory above is **North America (moov-io, GLEIF-adjacent mirrors) and EMEA (OpenSanctions
  GmbH/Germany, DARC/Germany, Open Ownership/UK, OCCRP)**. The LATAM-specific artefacts in this
  layer are **lists published by governments** (Mexico's SAT 69-B, Brazil's CEIS/CNEP), not
  software. See `intel/market.md` → LATAM.

### 42. El único de los veintiséis límites de esta serie que una ley nombra literalmente: el botón de parada — y la palabra que lo hace caro es «seguro»

**AI Act, art. 14(4)(e).** El supervisor humano de un sistema de alto riesgo debe poder
*«intervenir o interrumpir»* el sistema **mediante un botón de parada o procedimiento similar**,
que lo detenga **en un estado seguro** (*«halting it in a safe state»*).

Veinticinco pases de esta KB construyeron lo que el agente **lee** (7.º), **cambia** (8.º),
**prueba** (9.º), **alcanza** (10.º), **firma** (24.º) y **con quién trata** (25.º) — todos
límites derivados de principios generales. **Éste está escrito como requisito de ingeniería en el
texto de la norma**, y es el primero del que se puede decir qué artefacto lo satisface.

**Y la trampa está en la segunda mitad de la frase, no en la primera.** La comentaristica coincide
en el punto que importa: *un estado seguro no es lo mismo que detener la ejecución*; **sin un
estado seguro definido, el botón de parada no tiene a qué parar.**

> **Consecuencia directa y es la frase de este pase:** toda la capa que este pase inventarió
> —flagd, OFREP, 13 SDKs, Flagsmith, GO Feature Flag— **sabe apagar una funcionalidad y no sabe
> qué es un estado seguro para una transacción de agente a medio terminar.** El botón vive en la
> capa de flags; **el estado seguro vive en la capa de orquestación** que el octavo pase
> inventarió (rutas de Camel, `dapr-agents` con versionado de *workflow* ≥ v1.17, Conductor).
> **El art. 14(4)(e) exige las dos, y ningún proyecto de esta KB trae las dos.** Eso es el
> entregable, y es de integración, no de producto.

**Fechas, con la precisión que esta KB exige:** las fuentes dan **2 de diciembre de 2027** para
sistemas del Anexo III y **2 de agosto de 2028** para los del Anexo I. Una fuente atribuye un
aplazamiento al **Reglamento (UE) 2026/1744**: **no verificado en el Diario Oficial, se registra
como atribuido y no como hecho.** La fecha de dic-2027 coincide con la que esta KB ya tenía por el
estudio de IBM de oct-2026, que es la **cuarta** confirmación independiente de ese horizonte.

### 43. Tres mecanismos de puerta comercial, y sólo dos son auditables con los métodos que esta KB tenía

El pase 12 estableció que la postura de licencia de una fila está incompleta sin leer el fichero.
El pase 26 encuentra que **leer el fichero tampoco basta**, y que los mecanismos forman una
jerarquía por dificultad de detección:

| # | Mecanismo | Ejemplos verificados | Instrumento que lo detecta |
|---|-----------|----------------------|----------------------------|
| 1 | Licencia no-OSS de todo el repo | `flipt-io/flipt` (FCL-1.0 MIT-Future), `Unleash` (AGPL-3.0) | **Leer `LICENSE`** (regla del pase 12) |
| 2 | Permisiva **excepto** subdirectorios nombrados | `growthbook` (289/7.020), `keephq/keep` (13/2.755), `onyx` (pase 7) | **Listar el árbol** — `git clone --bare --filter=blob:none` + `ls-tree` |
| 3 | **Clave de licencia verificada en ejecución, dentro de código uniformemente permisivo** | `featbit/featbit` (MIT, **cero** dirs propietarios, `LicenseVerifier.cs`) | **Ninguno de los dos.** Sólo un grep de `License*` sobre el árbol |

**El mecanismo 3 es nuevo en esta KB y es el más incómodo**, porque invierte la relación entre
licencia y control: **MIT concede expresamente el derecho a modificar, y por tanto a borrar el
verificador.** La puerta no se sostiene en el copyright; se sostiene en que nadie la toque. Para
un cliente eso no es un riesgo de licencia, **es un riesgo de relación comercial** — y es una
conversación que hay que tener en *procurement*, no en arquitectura.

**Corolario operativo para toda la flota:** la auditoría de licencia de un repositorio tiene ahora
**tres pasos y no uno**: (1) leer `LICENSE` en la **rama por defecto correcta**, (2) listar el
árbol y comparar contra las rutas que `LICENSE` nombra, (3) buscar verificadores de licencia en el
árbol. Los tres son gratis y ninguno necesita API.

### 44. El interruptor se regala; el control del interruptor es el producto — y van tres capas con la misma forma

El reparto declarado por el proyecto más estrellado de la capa, **Unleash** (14,3k ★), en su
propio README:

- **Edición abierta (AGPL-3.0):** `kill switches`, *gradual rollouts*, *audit logs*, estrategias
  de activación, A/B testing, *webhooks*, Unleash Edge, **2 entornos**.
- **Enterprise:** **RBAC**, ***change requests***, **SSO**, **SCIM**, entornos ilimitados,
  segmentación avanzada.

**Dicho sin adornos: apagar es gratis. Decidir *quién* puede apagar, y *aprobar* que se apague, se
paga.**

Y es la tercera vez que esta KB mide la misma frontera en una capa distinta:

| Pase | Capa | La función es… | Lo que se cobra es… |
|------|------|----------------|---------------------|
| 7.º | Búsqueda empresarial | recuperación (MIT) | **sincronización de permisos** (`onyx` `ee/`) |
| 22.º | Tenencia | multi-empresa en el ERP | el aislamiento **operado** |
| 26.º | Interruptor | el *kill switch* (abierto) | **RBAC + aprobación del cambio** (Unleash Enterprise) |

> **La regla, ya con tres confirmaciones independientes: en software empresarial abierto, la
> capacidad es el señuelo y el GOBIERNO de la capacidad es el modelo de negocio.** Es también la
> mejor noticia comercial de esta KB, porque **el gobierno es precisamente lo que un integrador
> construye y un producto no puede empaquetar**: depende del organigrama del cliente. Globant no
> compite con Unleash Enterprise; **compite con el presupuesto de no hacer nada**, y la vía
> permisiva existe (CRD `FeatureFlag` + RBAC del clúster, ver Receta 54).

### 45. La capa de guardia abierta se está muriendo mientras la capa de agentes crece, y los dos cadáveres son los dos nombres famosos

Medido por commit, no por impresión, y con las fechas adjudicadas por `git log` (ver T98):

- **`grafana/oncall`** (AGPL-3.0, 3,9k ★): **archivado, último commit 2026-03-24.** Ruta oficial
  de salida: **Grafana Cloud IRM**, es decir **SaaS**.
- **`Netflix/dispatch`** (Apache-2.0, 6,5k ★): **archivado, último commit 2025-09-02.**
- Supervivientes: **`keephq/keep`** (12,6k ★, MIT excepto `ee/`, commit 2026-11-22) y
  **`robusta-dev/robusta`** (MIT, 3,1k ★, commit 2026-11-21), con **`robusta-dev/holmesgpt`**
  (Apache-2.0, 4,0k ★, **CNCF Sandbox**, commit 2026-11-22) como la parte agéntica.

**La dirección del movimiento es la misma que el pase 25 encontró en `alephdata/aleph` y el pase 5
en las UI de chat: lo que muere es la capa que el usuario ve, y muere hacia el SaaS.** Y conviene
leer la consecuencia estratégica entera: **justo cuando el art. 14(4)(e) va a exigir supervisión
humana con botón de parada, la herramienta abierta de supervisión humana se está replegando a
producto alojado.** Un cliente europeo con requisito de soberanía y requisito de supervisión
humana **tiene hoy una sola opción abierta y mantenida para la segunda mitad**, y se llama Keep.

> **Oportunidad, no lamento:** el *fork* de Dispatch es viable (Apache-2.0, y su README invita
> explícitamente a forkear). Pero **es asumir mantenimiento y hay que cotizarlo como tal**, no
> presentarlo como «reutilizamos un proyecto de Netflix».


## Vigesimoséptimo pase — 2026-11-28 — el límite del cambio: 2026 es el año en que «quién aprobó esto» dejó de ser una pregunta de auditoría y pasó a ser un requisito de construcción

### 46. El expediente del cambio es el segundo límite que una ley nombra literalmente — y el método no está normalizado

El pase 26 encontró que **el interruptor** era el único de 26 límites que una ley nombraba de forma
literal (art. 14(4)(e), *stop button*). **Ya son dos.** El **art. 12 del AI Act** exige que los
sistemas de alto riesgo estén **construidos** para **registrar eventos automáticamente durante todo
su ciclo de vida**, y que esos registros permitan identificar **«situaciones de riesgo o
modificaciones sustanciales»**, el seguimiento post-comercialización y la supervisión del *deployer*.
El **art. 19** obliga al proveedor a **conservarlos**.

**La palabra cara es «automáticamente».** La lectura dominante es que **excluye la documentación
manual**, lo que invalida de un golpe el método real de la mayoría de los clientes: la carpeta de
capturas de pantalla. Kognitos lo dice en la versión de auditoría financiera:
*«capturas de pantalla en una carpeta compartida no sobrevivirán a un ciclo de auditoría 2026»*.

**Y aquí está la oportunidad, que es estructural y no coyuntural:** **no existe norma técnica
final.** Los borradores son **prEN 18229-1** e **ISO/IEC DIS 24970**, y **ninguno está completo**.
**Deber con fecha + método sin estándar es exactamente la configuración en la que se paga a un
integrador**, porque quien define el formato de evidencia primero fija el de su cliente.

> **Fechas, con el conflicto registrado y sin reconciliar:** la lectura del **art. 113** da
> **2027-12-02 (Anexo III)** y **2028-08-02 (Anexo I)**. Una fuente de baja calidad afirma
> obligaciones plenas desde **2026-08-02**: **se registra y se rechaza como poco fiable.** Coincide
> con lo que esta KB ya sostenía.

**So what:** dejar de vender «cumplimiento del AI Act» y empezar a vender **el expediente**. El
cliente ya tiene el deber (SOX ITGC en NA, art. 12 + NIS2 en EMEA); lo que no tiene es el artefacto
que lo demuestra sin intervención humana.

### 47. La misma función cambia de licencia según **qué** inventaría, y eso decide si se puede forkear

Medido este pase sobre 10 plataformas con licencia leída byte a byte: **la fuente de verdad es
permisiva cuando el activo es una red y copyleft cuando es el negocio.**

- **Red → permisiva y a escala:** `netbox-community/netbox` **Apache-2.0, 21.963 ★** (el artefacto
  más estrellado de todo el plano), `nautobot/nautobot` Apache-2.0, `opsmill/infrahub` Apache-2.0.
- **Activos y servicios → copyleft:** `grokability/snipe-it` **AGPL-3.0, 15.278 ★**,
  `openspug/spug` AGPL-3.0 11.122 ★, `glpi` GPL-3.0, `veops/cmdb` AGPL-3.0, `Combodo/iTop` AGPL-3.0.
- **Las dos excepciones permisivas:** `allegro/ralph` **Apache-2.0, 2.533 ★** (origen EMEA) y
  `TencentBlueKing/bk-cmdb` **MIT, 5.772 ★** (origen APAC, y **la API lo reportaba `NOASSERTION`**).

**Por qué importa y no es trivia de licencias:** determina **si el artefacto puede entrar en el
producto del cliente o sólo hablarle por API**. Es la cuarta capa en la que esta KB llega a la misma
conclusión (tras Odoo/ERPNext, los modelos del pase 12 y Unleash del pase 26): **la capacidad es
gratis, y lo que se cobra es la integración gobernada.**

**So what:** la pregunta de arranque de un engagement de este plano no es «¿qué CMDB?» sino
**«¿el inventario que importa es de red o de negocio?»** — porque la respuesta cambia el modelo de
entrega, no sólo la herramienta.

### 48. Bajo licencia permisiva, **quitar el verbo es un default, no un control** — y la capa de agentes está sana sólo donde el sistema de registro es permisivo

**La corrección al pase 26, y la declara el proveedor.** `netboxlabs/netbox-mcp-server` (Apache-2.0,
259 ★) es **de sólo lectura por diseño**, y su README dice en la misma frase que es *«hard to misuse
(read-only by default, no plugin surface)»* y que *«**forking under Apache 2.0 is a first-class
path** for users who need capabilities beyond the project's scope»*. **Ya existen dos forks
permisivos independientes que devuelven la escritura**, uno de ellos con **hash de licencia idéntico
al upstream**. Conclusión (**T102**): la ausencia del verbo **no restringe nada**, porque la licencia
concede el derecho a añadirlo. **El control exigible es el alcance de la credencial sobre el sistema
de registro** — y el propio README lo dice: con un token insuficiente *«NetBox rejects the tool
calls»*. **La negativa la emite el sistema de registro, no la herramienta.**

**Y el segundo patrón, que es el que fija el precio:** *la capa de agentes está sana donde el sistema
de registro es permisivo y enferma donde es propietario.*

| Sistema de registro | Estado de su capa de agentes |
|---|---|
| **NetBox** (Apache-2.0) | **El proveedor mantiene el MCP** (259 ★, commit de hace 3 días) |
| **Infrahub** (Apache-2.0) | **El proveedor mantiene MCP y *agent skills*** (Apache-2.0 los dos) |
| **ServiceNow** (propietario) | El más estrellado (**305 ★**) está **dormido 14 meses**; el segundo (**231 ★**) **no es open source** (Elastic 2.0). Lo permisivo y vivo **no pasa de 56 ★** |

**So what:** cuando el sistema de registro del cliente es propietario, **la capa de agente se cotiza
como construcción**, y la propuesta debe decirlo. El nombre que el cliente encontrará primero en
GitHub —`echelon-ai-labs/servicenow-mcp`, 305 ★, MIT— es precisamente **el que no hay que proponer**:
su `pushed_at` dice 2026-04-26 y su último commit es de **2025-10-03**, siete meses de divergencia.

> **El corolario comercial del pase, en una línea:** la decisión de plataforma está resuelta y es
> gratis; el registro de aprobación está resuelto y es permisivo (**Atlantis, 9.373 ★, Apache-2.0**,
> que pone la aprobación en el *pull request*); **lo que no existe es el expediente ni una prueba de
> deriva mantenida** — `snyk/driftctl` (2.663 ★) está **en modo mantenimiento por declaración de su
> propio README** aunque su metadato diga lo contrario (**T104**).

## Vigesimoctavo pase — 2026-11-29 — el límite del empleado: el año en que el deber sobre las personas dejó de esperar al calendario de la IA

### 49. El aplazamiento del AI Act **no aplazó el deber de empleo**, y eso rompe el plan de cuatro clientes de cada cinco

El Omnibus Digital —**Reglamento (UE) 2026/1744**, en vigor **2026-07-27**— movió el **Anexo III** a
**2027-12-02** y el Anexo I a agosto de 2028. Como el **punto 4 del Anexo III es empleo**, la lectura
natural del cliente es *«tengo dos años»*. **Es falsa, y se puede refutar con cuatro fechas
anteriores**: el **RD 723/2026** español obliga desde el **2026-10-05** a informar **por escrito a
cada empleado** de los algoritmos que deciden sobre él; la **Directiva (UE) 2024/2831** debe estar
transpuesta el **2026-12-02** y la Comisión ha dicho que **no cabe prórroga**; **Illinois HB 3773**
rige desde el **2026-01-01**; y la **Ley Marco de IA de Corea** desde el **2026-01-22** con la
contratación dentro de «alto impacto». **Tendencia estructural, no coyuntural: en empleo el deber
llega por derecho laboral y por norma local, que son más rápidos y más numerosos que la norma de
IA.** Para un integrador global esto invierte la secuencia habitual del proyecto: **el inventario de
jurisdicciones va antes que la arquitectura**, porque el mismo agente de cribado es legal en México,
notificable en Illinois, auditable y publicable en Nueva York, consultable con el comité en Alemania
y comunicado por escrito a cada persona en España.

### 50. La energía abierta de este plano está **del lado del candidato**, y es la primera inversión en 28 planos

`career-ops-hq/career-ops` —**MIT, 85 395 ★, 15 618 forks**, creado el 2026-04-04 y con push el
2026-11-28— existe para **puntuar ofertas contra el CV y adaptar el CV para pasar el ATS**. La mejor
herramienta de auditoría de sesgo del mismo plano, `aedt-audit`, tiene **3 ★**. **28 000 a 1.** En
los veintisiete planos anteriores de esta KB el repo grande estaba del lado de la empresa (NetBox
21 963 ★, Unleash 14,3k ★, snipe-it 15 278 ★); **aquí el artefacto grande ataca el sistema que el
cliente compró, y los artefactos que lo defienden son prototipos de semanas**. Dos consecuencias
operativas: (1) **cualquier medición de «calidad del candidato» de 2026 en adelante está contaminada
por herramientas de optimización masivas** —el CV que llega ya pasó por un agente—, así que un
cribado que premie forma sobre contenido está midiendo el agente del candidato; (2) la asimetría es
**el argumento de venta del expediente**: lo que el cliente no puede comprar hecho es la prueba de
que decidió bien.

### 51. El cuello de botella del plano no es la métrica, es **el permiso para el dato con que se mide**

Todas las bibliotecas de equidad necesitan el **atributo protegido** (sexo, raza/etnia) para calcular
cualquier cosa, y es exactamente el dato que el RGPD sella. El **art. 10(5) del AI Act** abre una
excepción *estricta* para **detectar y corregir sesgos**, con condiciones **cumulativas**: que no
baste con datos sintéticos o anonimizados, pseudonimización y seguridad, **sin transferencia a
terceros**, supresión al corregir y **documentación de las razones**. Y la objeción académica está
publicada: Engelfriet (*«Permitted by Design? Article 10(5) AIA, Sensitive Data, and the Legal
Illusion of Bias Correction»*) sostiene que **el 10(5) no es base jurídica autónoma** y hay que
leerlo como derogación dependiente que activa el **art. 9(2)(g) del RGPD**. **El espejo invertido
está en APAC: la guía del PDPC de Singapur permite expresamente usar datos personales para evaluar
sesgo.** Tendencia, y es de arquitectura: **lo que decide si una auditoría de sesgo es legal no es la
métrica elegida sino dónde se computa** —`aedt-audit` corre el cálculo **dentro del navegador** sin
subir el fichero, que es la forma técnica de cumplir «sin transferencia a terceros»—. El entregable
no es un cuadro de mando: es **un expediente de necesidad, un cómputo local y un registro de
supresión**.

## Vigesimonoveno pase — 2026-11-29 — tendencias 52-54: el precio del agente deja de ser comercial y pasa a ser **contable**

### Tendencia 52 — El precio por resultado ya está PUBLICADO, y convierte una decisión comercial en una obligación de medir

**Lo que cambió, con fecha y cifra:** en **abril de 2026 HubSpot** pasó su *Customer Agent* y su
*Prospecting Agent* a **precio por resultado — `0,50 USD` por conversación resuelta y `1,00 USD` por
lead cualificado**. *Reportado:* **OpenAI** probó cobrar **sólo cuando el agente acierta**.
**Gartner (jul-2026)** recomienda mover las aplicaciones agénticas a contratos por **actividad o
resultado**.

🔴 **Por qué es una tendencia de INGENIERÍA y no de pricing:** un precio por resultado publicado es
**un compromiso de medir ese resultado de forma que el cliente lo acepte y un auditor lo pueda
rehacer**. La frase más útil del plano la dice un proveedor del sector (**Zuora**): el modelo
**exige una infraestructura de medición en la que el COMPRADOR confíe y que el VENDEDOR pueda
AUDITAR**. Eso no es un motor de facturación: **es un expediente**, el tipo de entregable que esta
KB ya sabe producir (P13/P14).

⚠️ **El contrapeso, que se escribe al lado y no se esconde: BCG dice que el precio por resultado
sigue entre los modelos MENOS adoptados** pese a encajar con la expectativa del cliente sobre el
papel, y **SAP no tiene disponibilidad comercial general** de ese modelo. **La tendencia es real y
su adopción es minoritaria; las dos cosas a la vez.**

### Tendencia 53 — La pregunta que bloquea el lanzamiento no la hace el regulador de IA: la hace el AUDITOR

**Es el primer plano de esta KB donde la norma que manda no es una norma de IA.** **Deloitte**
publicó un *technology spotlight* específico —**«Accounting for Outcome-Based Pricing in an Agentic
AI Software Product»**— cuyo nudo es si un acuerdo de SaaS agéntico califica como **«serie de
servicios distintos» bajo ASC 606-10-25-14(b)**, lo que permitiría la **excepción de asignación de
contraprestación variable**. Tanto **ASC 606** como **IFRS 15** obligan a **estimar la
contraprestación variable** al fijar el precio de transacción, y el precio atado a un hecho
(*resolver un ticket*) abre la cuestión de **CUÁNDO** se reconoce el ingreso.

🔴 **Y el dato que fija la forma del entregable: `ASC 606` NO TIENE UN CAPÍTULO DE PRECIO POR
RESULTADO** (fuente práctica 2026, etiquetada). Se aplican **los cinco pasos, contrato por
contrato**, y el tratamiento **se confirma con el auditor**. **Por tanto el producto no es un modelo
de precios: es la traza por contrato que permite rehacer los cinco pasos.**
**El contraste con el AI Act importa para el calendario del cliente:** el Omnibus Digital movió el
Anexo III a **2027-12-02** y un cliente concluye *«tengo dos años»* — **pero el deber contable no se
movió con él, porque nunca dependió de él.** Es la misma lección del pase 28 por otra vía: **en los
planos de dinero y de empleo el deber llega por derecho ordinario, que es más rápido que la norma de IA.**

### Tendencia 54 — El medidor sigue al *harness*, no al estándar — y es oferta de origen APAC

Alrededor de **un solo runtime** (DeepSeek Harness) creció en 2026 **una camada de medidores de
coste, toda MIT**: [`Han-1413141/dsh-cost-meter`](https://github.com/Han-1413141/dsh-cost-meter)
(769 ★), [`zh667/TokenLedger`](https://github.com/zh667/TokenLedger) (207 ★, *uso de tokens
atribuido por relay*) y `SuLiuCanYing/dsh-billing-statistics` (101 ★). **Tres repos distintos
midiendo el coste del MISMO harness, ninguno midiendo un estándar.** ⚠️ Contexto de agregador, no
adoptado: a DSH se le atribuyen **+152,1 K estrellas en un mes**.

**La regla y su falsador, pre-registrado:** si el liderazgo de *harness* cambia, aparecerá una
camada equivalente para el nuevo y **estos quedarán huérfanos** (la medición es un derivado del
runtime); si en cambio estos medidores **se generalizan a varios proveedores**, la regla es falsa y
lo que manda es el proveedor de modelo. **Importa comercialmente porque decide dónde se instrumenta:
atar la medición de ingresos al harness de turno es deuda técnica con fecha de caducidad.**
**Y es, además, la primera oferta permisiva de ORIGEN APAC de este plano** — mientras el motor de
facturación indio (`flexprice`, 6.875 ★) es **AGPL-3.0**.

### Contexto global, con las cifras en conflicto declarado

**Adopción:** Gartner (1.303 empresas de ≥50 M USD) → **22% escaló IA en varias unidades de
negocio**; otra encuesta (>120.000 respuestas, mar-2025→ene-2026) → **8,6% con agentes en producción,
14% en piloto**. **Un experto de AWS llama a 2026 «un año de transición»**, y Deloitte sitúa el
cuello de botella en **rediseñar el trabajo, no en desplegar la herramienta** (*«desplegar un copiloto
es la parte fácil»*). **IDC:** la governance unificada de IA pasa de **opcional a obligatoria**.
**Dentons:** ante regulación no universal las empresas se hacen su propio marco y **pocas tienen un
sistema de gestión de IA integrado y AUDITABLE**. **Vertical AI** y **soberanía** siguen subiendo.
⚠️ **No adoptado:** tamaños de mercado de proveedor (NA 254.860 M USD en 2026 → 1.359.550 M USD en
2031) y la pareja incompatible de cifras de inversión LATAM (**8.200 de 190.000 M USD ≈ 4,3%** frente
a una cuota estimada de **15–20%** del mercado de aplicaciones) — **se registran ambas, no se cita
ninguna.**

## Trigésimo pase — 2026-11-30 — tendencias 55-57: el año en que la pregunta dejó de ser **«¿vale la firma?»** y pasó a ser **«¿me obligó mi agente?»**

### Tendencia 55 — La formación del contrato por agente **ya es válida por ley**, y el sistema de permisos de la empresa **no acota la responsabilidad**

El debate público de 2026 sobre agentes se ha ocupado de la **capacidad** (¿sabe hacerlo?) y del
**permiso** (¿le dejamos?). **La novedad del año es que el eje jurídico es otro: la atribución.** El
**E-SIGN Act** y el **UETA** ya establecen que un contrato **no puede ser privado de efecto jurídico
sólo porque intervinieron agentes electrónicos**; la figura es de 1999 y aplica por sus términos, sin
exigir intención humana por transacción. **Lo que queda abierto es si la actuación se atribuye a la
empresa** — y la doctrina de **autoridad aparente** responde que **la creencia razonable de la
contraparte puede bastar, aunque la política interna lo prohibiera**.

**La consecuencia es estructural y contradice cómo se está construyendo la capa agéntica**, incluida
la que esta KB ha documentado durante nueve pases: un grafo de autorización (SpiceDB), un *write
boundary*, un interruptor de funciones y un presupuesto de tokens son **defensas hacia dentro**.
Frente a un tercero que nunca los vio, **no son defensa**. En 2026 aparecen además dos piezas que
estrechan el cerco: **California Civil Code § 1714.46** (en vigor **2026-01-01**) **prohíbe alegar
que el sistema de IA causó el daño por sí solo**, y la **AI AGENT Act of 2026** regula **quién puede
autorizar** a un agente **sin** decir **quién paga** cuando lo excede. **Ningún tribunal de apelación
estadounidense lo ha resuelto todavía**, y eso se declara como hueco.

**El artefacto que la tendencia exige no existe en ninguna capa de esta KB:** una declaración de
autoridad **orientada a la contraparte**, legible por máquina, **presentada antes de la transacción**
y con expediente de esa presentación. Es la única palanca que actúa sobre la autoridad *aparente*.

### Tendencia 56 — La capa de obligación **se está escribiendo esta semana, en público, a 0 ★** — y el patrón ya convergió antes que el código

**Nueve repositorios de contrato creados en 49 días** (2026-10-03 → 2026-11-21), medidos por **primer
commit** y no por `pushed_at`: ninguno pasa de **1 ★** y **cuatro no tienen fichero de licencia**.
Es la **tercera vez** que esta KB observa esta forma —cinco auditores de sesgo en 14 días (pase 28),
la capa de cobro naciendo a 1-24 ★ (pase 29)— y la lectura se repite: **lo adoptable no es el código,
es que el problema se volvió evidente para mucha gente a la vez.**

**Lo nuevo y más valioso es que el consenso de arquitectura llegó antes que la madurez.** Cuatro
proyectos sin relación entre sí implementaron **la misma guardia**: `contract-obligation-tracker`
(una persona verifica **cada campo** contra la cláusula de origen antes de que dispare un aviso),
`contract_renewal_radar` (**confirmación humana** antes de crear el recordatorio),
`cuad-contract-intelligence` (**cita la frase exacta y verifica que existe literalmente**, puntuado
contra la clave de abogados de **CUAD**) y `clause-harness` (**segunda pasada reformulada** para cazar
respuestas seguras pero falsas, y **revisión humana** de lo no verificable). **La unidad de verdad del
plano es la cita literal verificada, y la acción se separa de la extracción por una compuerta
humana.** Eso es doctrina utilizable hoy, con repos que no se pueden instalar.

### Tendencia 57 — **El regulador se volvió el proveedor más permisivo de la capa que ejecuta**, y la opción permisiva se retira donde hay que probar

Dos movimientos opuestos en el mismo año, y juntos cambian a quién se mira como proveedor:

- **El regulador publica permisivo.** El **EU DSS** de la Comisión Europea —**LGPL-2.1**, 1.052 ★,
  commit 2026-11-04— es **la licencia más permisiva de toda la capa de ejecución de contratos**,
  frente a **≈ 43.400 ★ íntegramente AGPL-3.0** (DocuSeal 19.198, Documenso 15.956, OpenSign 7.364,
  LibreSign 852). **El único componente que un producto propietario puede enlazar lo mantiene el
  propio legislador.** Y **eIDAS 2 (Reg. (UE) 2024/1183)** va más allá: crea servicios cualificados
  de **archivo electrónico** y de **libros de registro electrónicos** — **el regulador definió el
  archivo del contrato antes de que el mercado libre lo construyera.**
- **El proveedor se retira de permisivo.** **immudb** —la base inmutable a la que cualquiera acudiría
  para un registro WORM de contratos, **9.053 ★**— **ya no es Apache-2.0: su `LICENSE` es la
  Business Source License** de MariaDB, con *Additional Use Grant* que **excluye expresamente
  ofrecerlo alojado a terceros en competencia con la versión paga de Codenotary**. Quien lo dé por
  permisivo de memoria **planifica sobre una licencia que cambió**.

**La regla que se extrae para 2027: en las capas donde el artefacto sirve para PROBAR algo —firmar,
sellar, archivar, demostrar integridad— la oferta permisiva es escasa y decreciente, y el suministro
más fiable viene del regulador o de un estándar público.** El corolario comercial es que el valor
defendible de un estudio **no está en ejecutar el contrato, está en modelarlo** (Accord Project,
Apache-2.0) **y en leerlo** (OpenContracts, MIT) — donde la licencia sí permite construir producto.

---

### Tendencia 58 — **La fecha del AI Act se movió y la de máquinas no**, y para una planta la buena es diecinueve meses anterior

El Omnibus Digital —Reglamento (UE) **2026/1744**, texto oficial del **2026-07-08**— modifica el AI
Act, el Reglamento de seguridad aérea **y el Reglamento de máquinas**, y lleva la IA de alto riesgo
**incorporada a productos** al **2028-08-02**. El titular que llega al cliente es «aplazaron el AI
Act». **Pero el Reglamento (UE) 2023/1230 de máquinas se aplica desde el 2027-01-20 y esa fecha no se
movió**, y su **Anexo I Parte A** mete los componentes de seguridad con **comportamiento total o
parcialmente autoevolutivo basado en aprendizaje automático** en la vía de **organismo notificado**,
no de autocertificación. Es la **segunda vez en cuatro pases** que el aplazamiento del AI Act no mueve
el deber real: en el pase 28 el adelanto lo traía el **derecho laboral**; aquí lo trae el **derecho de
seguridad del producto**, que además **exige un tercero**. ⚠️ Una fuente de proveedor coloca las
categorías en el **Anexo III** y otra sigue dando **2027-08-02** (anterior a la modificación):
conflictos **registrados sin promediar**, y **ninguna fuente primaria del DOUE fue leída**.

### Tendencia 59 — La oferta más visible del plano **se fue a Business Source License**, y la relicencia tiene **suelo de versión**

`thingsboard` (**22.745 ★**) y `emqx` (**16.966 ★**) son **BSL 1.1** leídas del fichero: **39.711 ★
que no se despliegan a escala sin comprar** —≤100 dispositivos y una instalación en el primer caso,
**un solo nodo** en el segundo—. Y el matiz que decide la arquitectura: las dos fichas dicen
**«version 4.4.0 or later»** y **«Version 5.9.0 or later»**, así que **por debajo del suelo gobierna
la Apache-2.0 anterior**. La oferta permisiva de esta capa **no es una ausencia, es un fork
congelado con número de versión** — y se cotiza como adopción de mantenimiento. La ruta limpia
existe y está medida: `nanomq` o `magistrala`, `node-opcua`, `questdb`, `FUXA`.

### Tendencia 60 — **El proveedor abre la medida y se queda el registro**

`IBM/AssetOpsBench` es **Apache-2.0 con 2.539 ★ y commit del 2026-11-24** mientras **Maximo**, el EAM
de IBM, sigue cerrado. Segunda confirmación tras Workday en el pase 28, y con la misma consecuencia
comercial invertida respecto de la intuición: **que la vara de medir sea abierta favorece al
integrador**, porque la discusión sobre si el agente sirve se zanja con una cifra que no es del
proveedor —hay competición pública en Codabench con **881+ trayectorias**— **y lo que queda por
vender es el expediente, que es justo lo que no se compra hecho.** El patrón de los tres planos
seguidos (26, 28, 31) se puede decir en una línea: **la capacidad se regala, la prueba se factura.**

## Trigesimosegundo pase — 2026-11-30 — tendencias 61-63: el año en que la pregunta dejó de ser **«¿me obligó mi agente?»** y pasó a ser **«¿quién paga, y con qué expediente lo discuto?»**

### Tendencia 61 — **El deber que SÍ llegó aterriza en NUEVE DÍAS, y el cliente cree que se aplazó**

Es la tercera vez en cinco pases que el aplazamiento del AI Act no mueve el deber real —en el 28 lo
adelantaba el derecho laboral, en el 31 el derecho de seguridad del producto, **aquí el derecho de
responsabilidad por producto**— y es la primera en que el plazo cae **dentro de la misma semana del
pase**.

- La **Directiva (UE) 2024/2853** de responsabilidad por los daños causados por productos
  defectuosos sustituye a la **85/374/CEE** y debe estar **transpuesta por los Estados miembros el
  2026-12-09**. Este pase corre el **2026-11-30**: **faltan nueve días.**
- **Su artículo 4(1) incluye el *software* en la definición de producto**, y las fuentes secundarias
  coinciden en que eso abarca sistemas operativos, firmware, aplicaciones **y sistemas de IA**.
- **Es responsabilidad SIN CULPA.** El reclamante no tiene que probar que alguien fue negligente:
  prueba **defecto, daño y nexo causal**.
- **El artículo 7(2)(c) convierte la capacidad de seguir aprendiendo en un factor de defectuosidad.**
  Para un agente que se reentrena, el propio mecanismo que se vende como virtud es un elemento de
  juicio en contra.
- **⚠️ Conflicto de fecha, y es de la misma clase que el del pase 31.** La mayoría de fuentes dice que
  el régimen se aplica a los productos puestos en el mercado **después del 2026-12-09**; una
  **corrección de errores publicada el 2026-05-07** cambió el artículo 2(1) a **«después del
  2026-12-08»**. **Segundo pase consecutivo en que una CORRECCIÓN DE ERRORES mueve una fecha por
  días** (en el 31 fue el 14 vs. el 20 de enero del Reg. 2023/1230). La regla operativa que se
  deriva: **para este plano, la fecha se cita del DOUE y de su corrección, nunca de un blog
  comercial.**
- **Y la Directiva de responsabilidad por IA (AILD) ESTÁ RETIRADA**: anunciada en el programa de
  trabajo de la Comisión adoptado el **2025-02-11** por «falta de acuerdo previsible» y retirada
  formalmente en **octubre de 2025** (aviso del DOUE **C/2025/5423**, 2025-10-06). **El motivo
  declarado por la Comisión es que la PLD revisada ya cubre el software y la IA.** De modo que la
  frase que circula —«la UE retiró la responsabilidad de la IA»— **es exactamente del revés**: lo que
  se retiró fue el instrumento *específico*, porque el *general* ya alcanza.
- Transposición desigual, según recuento de despacho: **Hungría, Croacia y Lituania** completadas; el
  **Bundestag alemán** aprobó su ley de transposición el **2026-10-08**; **Austria** sin borrador
  ministerial publicado a octubre de 2026.

**LA INVERSIÓN, Y ES EL HALLAZGO DEL PASE.** Los treinta y un límites anteriores pedían un registro
**porque alguien podía preguntar**: un regulador, un auditor, un inspector, un comité. Este es el
primero en que **la AUSENCIA del registro decide el caso**, sin regulador de por medio: las fuentes
coinciden en que **la no revelación de la documentación del fabricante en el proceso genera una
presunción de defectuosidad**. El registro del agente deja de ser observabilidad y **pasa a ser
defensa procesal**. Un log que no se puede producir ante un juez no es un log incompleto: **es una
presunción en contra.**

### Tendencia 62 — **En Norteamérica nadie movió la ley: movieron la PÓLIZA** — y el expediente que esta KB lleva 31 pases construyendo ya es un insumo de suscripción

El contraste regional de este plano no es «una región regula y otra no». Es que **EMEA crea el deber
por ley y Norteamérica crea la exposición por CONTRATO**, retirando la cobertura:

- **Formularios ISO (Verisk), disponibles desde enero de 2026:** tres endosos **opcionales** de
  exclusión de IA generativa para responsabilidad civil general comercial — **CG 40 47, CG 40 48 y
  CG 35 08**. Como los formularios ISO sustentan la mayoría de las pólizas estadounidenses, varias
  aseguradoras ya los incorporaron en las renovaciones de 2026.
- **Y «tenemos exclusión de IA» no dice QUÉ cobertura se excluyó: CG 40 48 es el más estrecho y toca
  sólo la Cobertura B** (*personal and advertising injury*); **no añade exclusión a la Cobertura A**,
  que es daño corporal y daño material. Por ser opcionales, **una póliza renovada antes de que su
  aseguradora adoptara el formulario no lleva la exclusión.** La pregunta correcta al cliente no es
  «¿estás cubierto?» sino **«enséñame el *schedule* de endosos y la redacción literal»**.
- **Redacción de aseguradora, más amplia que la del formulario:** **W. R. Berkley** presentó una
  exclusión **«absoluta»** para sus líneas de **D&O, E&O y fiduciaria**, alcanzando cualquier
  reclamación ligada al *«uso, despliegue o desarrollo, real o alegado, de Inteligencia Artificial»*.
  **«O desarrollo» alcanza al integrador, no sólo al usuario.**
- **Cifras, y las dos son secundarias — se citan con su cadena:** CSIS, citando a *The Information*
  (**2026-04-23**), dice que los comisionados estatales aprobaron **más del 80 %** de las solicitudes
  de las aseguradoras para excluir daños relacionados con IA. Y elDiario.es, citando un informe, dice
  que de **112 combinaciones** (14 riesgos de IA × 8 pólizas tradicionales) **el 80 % —90— quedan
  excluidas**. ⚠️ **Ninguna de las dos se verificó en fuente primaria regulatoria.**
- **El mercado afirmativo existe y es pequeño:** **Armilla** (*coverholder* de Lloyd's, suscrita por
  sindicatos de Lloyd's; límites reportados hasta **25 M USD**, cubriendo alucinación, degradación de
  modelo y fallo de agente autónomo, y además **garantías de rendimiento** con disparo ligado a
  infrarrendimiento, deriva o error de predicción medibles); **AIUC**, con ruta de **certificación
  primero** sobre su estándar **AIUC-1** para sistemas agénticos que han pasado evaluación
  adversarial (límites no divulgados); **aiSure** de **Munich Re**, basado en rendimiento;
  **Counterpart**, con cobertura afirmativa de IA desde **noviembre de 2025**.
- **Y aquí está el gancho comercial, porque la lista la escribió el suscriptor, no el regulador.**
  Antes de emitir, los suscriptores piden: **descripción técnica del sistema, registro de gobierno y
  supervisión, historial de incidentes y una declaración ESCRITA de los límites de alcance en que el
  agente opera.** Esos cuatro artefactos son, uno a uno, **lo que los pases 26, 27, 28, 30 y 31 de
  esta KB ya saben construir** (el sobre de autoridad, el expediente de cambio, el registro de
  obligaciones, el estado seguro). **Dejan de venderse como cumplimiento y empiezan a venderse como
  PRIMA: el mismo entregable, con un comprador nuevo que tiene presupuesto propio.**

### Tendencia 63 — **La carga de la prueba se invierte en EMEA y NO se invierte en APAC**, y eso obliga a fijar la política global en el nivel europeo

Mismo agente, mismo proveedor, dos continentes, **posturas de evidencia opuestas**:

| | EMEA | APAC (Japón y Corea) |
|---|---|---|
| ¿El *software* es «producto»? | **Sí** — art. 4(1) de la Dir. (UE) 2024/2853, IA incluida | **Contestado.** La Ley de Responsabilidad por Producto **japonesa** no trata el software —IA incluida— como producto cubierto: el desarrollador responde sólo **en vía extracontractual por el Código Civil**. En **Corea**, la PLA define producto como **bien mueble fabricado o procesado**, lo que deja el software puro en disputa |
| Régimen | **Sin culpa**: defecto + daño + nexo | **Por culpa**, salvo que el software vaya **embebido en un producto físico**: entonces el fabricante del producto terminado **sí** responde bajo la ley japonesa de PL |
| Presunción | **Sí**, y la no revelación de documentación **presume el defecto** | **No hay presunción causal específica de IA.** La Ley Marco de IA coreana está **en vigor desde el 2026-01-22** y crea deberes para IA de «alto impacto», **pero no una inversión de la carga** |
| Postura política del Estado | El deber llega por derecho de producto | **METI (Japón), guía del 2026-04-09: la responsabilidad por culpa y los deberes de diligencia existentes son «en muchos casos ya suficientes»** |

**La consecuencia operativa, y es contraintuitiva:** en EMEA el expediente es un **escudo que hay que
poder producir**; en APAC el expediente es **carga del reclamante**, y el silencio del proveedor no
cuesta nada *jurídicamente*. **Es el primer límite de los 32 en que «registrar menos» es la respuesta
localmente racional.** Por eso una política global de retención y producción de evidencia **debe
fijarse al nivel de EMEA**: si se fija por mayoría de regiones o por coste, se fija de hecho al nivel
de APAC, y entonces **la operación europea entra en diciembre con la presunción en contra**.

⚠️ **Señal preliminar, no un deber:** Japón está redactando reglas para **extender la potestad de
retirada (*recall*) a los desarrolladores de software de IA**, en contexto de vehículos autónomos;
la fuente es una nota de prensa y **el ministerio no ha publicado a quién alcanzaría ni cómo se
repartiría la responsabilidad** entre fabricante y proveedor de software. **No citarlo a un cliente
como obligación vigente.**

## Trigesimotercer pase — 2026-12-01 — tendencias 64-66: el año en que la pregunta dejó de ser **«¿quién paga cuando el agente falla?»** y pasó a ser **«¿por qué canal se entera la empresa, y quién tiene derecho a NO ser leído?»**

### Tendencia 64 — **El canal de denuncia adelantó al deber que denuncia**

El Digital Omnibus on AI, **Reglamento (UE) 2026/1744, en vigor el 27-jul-2026**, aplazó las obligaciones de alto riesgo autónomas del Anexo III del **2-ago-2026 al 2-dic-2027**, y las embarcadas del Anexo I del 2-ago-2027 al **2-ago-2028**. **No** se aplazaron: el art. 50 de transparencia (aplicable desde el **2-ago-2026**), las obligaciones de GPAI, ni las potestades de multa de la Comisión (desde el **2-ago-2026**). El periodo de gracia del marcado de agua legible por máquina para sistemas preexistentes **termina el 2-dic-2026** — es decir, **mañana**.

Y según una fuente secundaria el Omnibus **no modificó el art. 87**.

→ **Resultado estructural: el canal protegido por el que se denuncian las infracciones de alto riesgo está VIVO, mientras las obligaciones de alto riesgo que denuncia aún no son exigibles.** Un engagement que secuencie «montamos gobernanza cuando el deber muerda (dic-2027)» deja el canal recibiendo denuncias de IA durante **un año largo sin ruta de triaje**, y cada una de ellas con protección frente a represalias desde el primer día.

→ **Discrepancia registrada, no resuelta:** varias piezas de tendencias de 2026 (incluidas las que esta KB encontró en la pasada general de este mismo pase) siguen afirmando que las obligaciones de alto riesgo **empiezan en agosto de 2026**. Esa lectura queda **superada** por el Omnibus. Se imprime el conflicto porque la fuente primaria no se pudo leer (ver defecto de red).

### Tendencia 65 — **La confidencialidad invierte el instinto RAG: el valor está en los METADATOS, y el cuerpo es lo que NO se le da al modelo**

El deber nuclear de la 2019/1937 es la **confidencialidad de la identidad del denunciante**. Eso coloca a este plano en contra del reflejo habitual de un estudio de IA, que es indexar el corpus y preguntarle.

Lo que se midió: el único artefacto agéntico MIT del plano (`ethicsportal/plugins`) **declara por escrito que no expone contenido de denuncia** — ni descripciones, ni mensajes, ni notas, ni adjuntos, ni identidades. Y el trabajo de alto valor sobrevive entero a esa amputación: **la aritmética de plazos** (acuse ≤ 7 días, respuesta ≤ 3 meses), el encaminamiento por categoría, la detección de **conflicto de interés del gestor asignado**, el cómputo de la **ventana de presunción de represalia** (en Japón, un año) y el expediente de que el canal funcionó.

→ **La frontera de este plano no es «el agente calcula, el humano emite»** (pase 19 de education, pase 19 de automotive). Es **«quién tiene derecho a NO ser leído»**: el agente opera sobre el sobre, nunca sobre la carta. Un LLM sobre cuerpos de denuncia es la única cosa que un engagement de este plano **no debe embarcar por defecto**.

→ Y hay una presión nueva en la dirección contraria, medida y nombrada: fuentes de consultoría reportan **denuncias generadas con chatbots** — largas, vagas e inverosímiles — saturando las líneas, con la trampa de que cualquier paso que parezca represalia sigue siendo arriesgado **aunque la denuncia resulte infundada**. Es decir: el triaje automático se vuelve más necesario justo donde menos se le puede dar de leer.

### Tendencia 66 — **Lo que el regulador publica decide si hay ecosistema; lo que el deber PROTEGE decide cómo se licencia**

El pase 19 de automotive dejó la lección «**el formato publicado es el foso**»: la oferta open source sigue al artefacto que publica el regulador — un **formato de fichero** (.DDD) produjo 8 repos permisivos; un **registro** de dispositivos (NA) produjo nada; una **puerta de certificado** (India) produjo un SDK propietario.

Este plano es el caso de control que a esa regla le faltaba: un regulador que **no publica ni formato ni registro, solo un PROCEDIMIENTO y una PROTECCIÓN** (canal, acuse, respuesta, confidencialidad, no represalia). Resultado medido: ecosistema **real pero poco profundo** — 4 implementaciones creíbles, más que el cero del registro de NA, muchísimo menos que los 8 permisivos del formato .DDD. Mecanismo: un procedimiento **cualquiera puede implementarlo**, así que los voluntarios lo implementan; pero un procedimiento **no tiene objetivo de conformidad**, así que nadie puede afirmar que su implementación es *correcta*, y los proyectos compiten en **confianza** en vez de en conformidad.

→ **Y de ahí sale la mitad que automotive no podía ver: la confianza se defiende con copyleft y atribución, no con licencias permisivas.** Un deber de formato produce **librerías permisivas** (la corrección es demostrable, el valor está en el parser, regalarlo no cuesta reputación). Un deber de **confidencialidad** produce **AGPL + términos de atribución**, porque el activo del mantenedor es su reputación de no filtrar, y una licencia permisiva permitiría a cualquiera embarcar un fork indigno de confianza **bajo un nombre de confianza**. Los términos §7(b)/§7(c) de GlobaLeaks son exactamente esa defensa escrita: atribución obligatoria en cada pantalla, y un fork desatendido obligado a **autodenunciarse como potencialmente vulnerable**.

→ **Refinamiento de la lección, enunciado para la flota:** *el artefacto que publica el regulador fija **si existe** oferta abierta; el bien que protege el deber fija **cómo se licencia** esa oferta.* Corolario operativo, y es el que cambia una propuesta: **en todo plano cuyo deber nuclear sea confidencialidad o integridad reputacional, «céntrate en MIT/Apache/BSD» es una instrucción insatisfacible, y hay que decirlo antes de prometer un entregable propietario.**

## Trigesimocuarto pase, 2026-12-01 — **el refinamiento que le faltaba a «el formato publicado es el foso»: el formato tiene que cubrir el lado del que depende el dinero**

El pase 19 de automotive dejó la regla: *la oferta open source sigue al artefacto que publica el regulador — un formato de fichero produce ecosistema, un registro o una puerta de certificado no.* El pase 33 de esta KB la refinó por el lado de **qué licencia** aparece. **Este plano la rompe por el lado de CUÁNTA oferta aparece, y la reparación es la lección.**

Porque aquí **el formato SÍ se publicó**, y en las mejores condiciones imaginables:

- **ISO/IEC 19770-2:2015** define el SWID tag con un **esquema XML** implementable.
- **NISTIR 8060** (NIST + DHS + NSA, **abril-2016**) publica las guías de interoperabilidad **gratis**.
- Y la **implementación de referencia del propio regulador** está en **DOMINIO PÚBLICO + CC0** (`usnistgov/swid-tools`), con validador incluido. Más permisivo que MIT.

Formato abierto, guía gratis, validador oficial, licencia máximamente permisiva. **La regla de automotive predice un ecosistema.** Lo que hay es: **21 ★, 19 ★, 10 ★, 7 ★, 3 ★** — cinco repos de juguete, el mayor con 21 estrellas, y **cero** capa viva por debajo (verificado con `sort=updated`).

**POR QUÉ FALLÓ, Y ES GENERALIZABLE:** el SWID tag responde **«qué hay instalado»**. La factura se calcula sobre **«qué se debe»**. Y lo debido **no es un formato**:

- **Oracle Java SE Universal Subscription** se mide **por empleado** — definición contractual que incluiría a tiempo completo, parcial, agentes, contratistas y consultores, **usen Java o no**.
- **SAP Digital Access** licencia el uso indirecto **contando nueve tipos de documento**.

Ninguna de las dos es descubrible desde el equipo: **son cláusulas, distintas por cliente, y no públicas.** La prueba está en el propio estándar: **ISO/IEC 19770-3:2016 publica un esquema de *entitlement*** —exactamente el lado que falta— **y lleva una década sin ecosistema**, porque su diseño asume que **los fabricantes emitirán voluntariamente los ficheros**, y un documento temprano del grupo de trabajo admite que «any number of software vendors are unable or unwilling to participate» (secundario). El fabricante que cobraría menos si el entitlement fuera legible por máquina **es el que tendría que publicarlo**.

> **ENUNCIADO PARA LA FLOTA:** *publicar un formato es **necesario pero no suficiente**. El formato tiene que cubrir **el lado de la pregunta del que depende el dinero**. Si el regulador o el normalizador publica el lado del inventario y deja el lado de la obligación en manos de la parte que factura, la oferta abierta llega hasta la frontera del inventario y **se detiene ahí** — no por falta de permisividad, de madurez o de interés, sino porque **el otro lado no es publicable**.*

Esto distingue por fin dos cosas que automotive c19 mezclaba. Allí **Japón producía cero** porque **no había esquema ninguno**. Aquí hay esquema, gratis y en dominio público, **y también produce casi cero** — por una causa distinta: **el esquema cubre la mitad equivocada**. → La pregunta de diagnóstico para un plano nuevo no es «¿el regulador publica un formato?», es **«¿el formato publicado describe la obligación, o solo el hecho?»**. Un formato del hecho produce herramientas de juguete; un formato de la obligación produce ecosistema.

**Y de ahí sale la forma comercial del plano, que es la inversa de la de los planos regulatorios.** Donde el deber es público (el canal del pase 33, el tacógrafo de automotive) el entregable es **conformidad**: calcular bien contra una norma legible. Donde el deber es contractual y privado —este plano— **no hay conformidad que calcular**, y lo facturable es la **traducción**: leer el contrato del cliente, mapearlo a la métrica, y producir una posición defendible. **Eso no se automatiza; se instrumenta.** El inventario lo hace una máquina (osquery, 23.818 ★); el mapeo lo prepara un agente y **lo firma una persona**, porque la contraparte puede litigarlo.

**CONTRASTE REGIONAL, que refuerza el punto:** de las cuatro regiones, **tres devolvieron CERO sobre el eje de licencias** (EMEA: ninguna norma europea que regule auditorías de software; APAC: ninguna fuente sobre términos de licencia; LATAM: ningún reporte de enforcement en 2026). La única cifra de exposición publicada del plano es **el 52% de software no licenciado de LATAM** — y es de segunda mano sobre un estudio cuyo año no se pudo confirmar. **Un deber global y uniforme, cuatro regiones, y casi ninguna evidencia pública: eso es exactamente lo que se espera de una obligación contractual y no regulatoria.** Ver `intel/market.md` para los huecos declarados por región.

## Trigesimoquinto pase — 2026-12-02 — tendencias 67-69: el año en que la pregunta dejó de ser **«¿quién tiene derecho a NO ser leído?»** y pasó a ser **«¿qué me puedo LLEVAR cuando me vaya, y por qué el agente no está en la lista?»**

### Tendencia 67 — **El deber de dejar salir tiene fecha y el instrumento no existe: cuatro ceros contra un 12 de enero de 2027**

El capítulo VI del Data Act prohíbe las tarifas de conmutación **desde el 12-ene-2027**, y su art. 2(36) mete las **tarifas de egreso** dentro de la definición. Es una de las pocas obligaciones de esta KB que es **auto-ejecutable**: no necesita acto delegado, no necesita autoridad que la active, vence sola. El **Digital Omnibus** (propuesto 19-nov-2025, proc. 2025/0360(COD)) intentó matizarla y **sigue sin ser ley**; su texto de compromiso **deja el art. 29 dentro del ámbito.**

Frente a eso, lo medido en GitHub: `exit strategy cloud provider` → **0**. `functional equivalence cloud` → **0**. `cloud exit strategy vendor lock-in` → **0**. `vector database migration export embeddings` → **0**. `termination assistance` → **2**, y son una plataforma de marketing de 2021 y **un script de voltaje de batería para Raspberry Pi**. `escrow source code` → **32**, y son **todas de criptomonedas o basura**; el único con nombre del dominio, `escrowlondon/Source-Code-Software-Escrow`, tiene **1 ★ y ninguna licencia**.

**Y la asimetría que hace esto interesante no es «falta tooling».** Es que **el sustrato está espléndido**: `rclone` MIT con **61.456 ★**, `apache/iceberg` Apache-2.0, `valkey-io/valkey` BSD-3, `pgvector`, `crossplane`, `dtinit/data-transfer-project`. **La capa que MUEVE los bytes es la mejor licenciada que ha catalogado esta KB. La capa que ACREDITA que se pueden mover no existe.** El deber no pide capacidad; pide **prueba**. Y la prueba es un documento fechado con un firmante, que es precisamente lo que ningún repo produce.

### Tendencia 68 — **La dirección del viaje decide si un agente sirve a la salida o a la captura, y no es un campo de metadatos**

De los seis agentes reales del plano, **cinco apuntan hacia dentro de un destino concreto**: `Qovery/qovery-migration-ai-agent` migra **a Qovery**; `microsoft/Container-Migration-Solution-Accelerator` migra **a Azure AKS** — y su README encabeza con «**This repository is no longer maintained**». La única excepción es `ankaboot-source/supabase-selfhost-ops`, que va **hacia el auto-hospedaje**.

**La causa es económica y está escrita en el campo `owner` de GitHub: el que financia un agente de migración es el que GANA un cliente, no el que lo pierde.** Nadie subvenciona la puerta de salida de su propio producto.

**Y la consecuencia metodológica es la que hay que embarcar: «licencia permisiva» no implica «sirve para salir».** El acelerador de Microsoft es MIT, legible, reutilizable — y su lógica entera está especializada en que el destino sea Azure. Un filtro por licencia lo **aprueba**. Un filtro por estrellas lo descarta por ruido (3 ★). **Solo el README revela que empuja en dirección contraria al encargo.** Esta KB ha medido durante 34 pases licencia, estrellas, `pushed_at` y bytes del fichero de concesión; **ninguno de esos cuatro instrumentos detecta esto.** Se incorpora **dirección del viaje** como propiedad a registrar.

### Tendencia 69 — **El agente es el activo menos portable del stack, y el deber de portabilidad no lo menciona** — la frontera del pase

Aquí está el hueco que ninguna de las cuatro regiones cubre, y es el que más vale:

1. **El deber habla de DATOS.** El Data Act obliga sobre datos y servicios de tratamiento. **Los prompts, las suites de evaluación, los ajustes finos, los índices vectoriales y la memoria del agente caen en un hueco definicional** — no son obviamente «datos del cliente» ni obviamente parte del servicio.
2. **Y aunque los entregaran, no servirían.** Los embeddings son **específicos del modelo que los produjo**: cambiar de proveedor los vuelve inútiles sin **re-embeber todo el corpus**. La portabilidad formal no da portabilidad efectiva.
3. **No hay formato de intercambio.** Cada almacén vectorial expone su propia API y su propia forma; los servicios gestionados **a menudo no ofrecen exportación masiva de los vectores**. La única propuesta de formato que existe es **`.vmig.jsonl`** de [Vektor-Memory/Vex](https://github.com/Vektor-Memory/Vex) — Apache-2.0, **8 ★, sin push desde el 15-jun-2026**, creado el 2026-05-01. **Una propuesta dormida, no un estándar.**
4. **Y lo que de verdad ata no es ni el dato ni el vector**: es el contexto acumulado sobre cómo trabaja la organización, que ninguna función de exportación captura.

→ **El enunciado, y es el entregable del plano: una empresa puede ejercer un derecho de salida PERFECTO y PUNTUAL y perder su agente de todas formas.** El 88 % de las organizaciones EMEA que ya opera agentes (Veeam), de las que solo el **7 %** se siente preparada para gestionarlos, tiene esa fecha encima. **El deber se cumplirá sobre los datos y se incumplirá sobre la capacidad.**

→ **Y la mitigación es arquitectónica, no contractual, lo que la hace vendible en fase 0 y casi invendible después:** embeddings en una base que el cliente ya posee (`pgvector`, 23.901 ★), estado conversacional en almacén propio, formato de tabla abierto (`apache/iceberg`), definición de infraestructura declarativa (`crossplane`). **Todo permisivo, todo disponible hoy, y todo gratis si se decide ANTES del build.** Después del build es una migración.

**Y la asimetría de poder del plano, dicha explícitamente porque decide cómo se vende:** Globant cobra normalmente del lado al que se **entra**, no del lado que **sale**. El artefacto de salida lo compra el cliente **en el momento en que menos palanca tiene**: después de decidir irse. **Por eso se vende en la fase 0, como condición del build y no como servicio de terminación** — ver Receta 86. Es el mismo patrón que `energy` registró para el hogar protegido: **el que paga el proyecto y el que soporta el error no son el mismo**, y aquí el que soporta el error es el cliente dentro de tres años.

## Trigesimosexto pase — 2026-12-03 — tendencias 70-72: el año en que la pregunta dejó de ser **«¿qué me puedo llevar cuando me vaya?»** y pasó a ser **«¿quién escribe el código cuando la obligación es universal, el plazo ya venció y el formato lo fija un tercero?»**

### Tendencia 70 — **El artefacto obligatorio recluta a la parte que debe PROCESARLO, no a la parte que debe PRESENTARLO**

`retail` pase 23 estableció que una *prohibición* no genera artefacto —nada que presentar, nada que automatizar— mientras que un deber que exige un **artefacto escrito** sí se automatiza, y predijo que el primer código aparecería donde la norma exige un documento. Pilar Dos es el caso límite de esa predicción: el artefacto no sólo es escrito, es **legible por máquina** (esquema XML de la GIR), el plazo **ya venció** (30-jun-2026) y el ámbito es **universal** por encima de 750 M EUR de ingresos consolidados.

Resultado medido: **el artefacto produjo código pero no produjo adopción.** Diez implementaciones independientes del lado del obligado, **nueve en ≤1 estrella**, cinco **sin licencia**, en cinco lenguajes y con cinco licencias distintas. Un **enjambre de singletons**. Y en paralelo, del lado de quien **recibe** el artefacto, un stack completo, en producción, mantenido esta semana y **Apache-2.0**: los diez repos `pillar2*` de HMRC.

El mecanismo es económico y se generaliza: quien presenta lo hace **una vez al año** y puede comprar el servicio; quien ingiere lo hace **para todos los obligados de su jurisdicción, bajo plazo legal y con rendición de cuentas pública**, así que tiene que construirlo — y si es una administración con política de *coding in the open*, lo construye **en abierto**. Tres administraciones aparecen en este plano publicando código o especificación: **Reino Unido (HMRC), Noruega (Skatteetaten)** y, como portales de presentación, **Australia (ATO) y Hong Kong**.

**Consecuencia para Globant:** en un plano de cumplimiento con artefacto obligatorio, **la implementación de referencia que hay que leer antes de cotizar no es la del competidor, es la del regulador**. Está en GitHub, es permisiva y dice exactamente qué campos se aceptan.

**Falsador:** un motor GloBE permisivo, mantenido, con más de 50 ★, que no provenga ni de una administración tributaria ni de un proveedor propietario. Si aparece, esta tendencia se cae y vuelve la del pase 23 de retail.

### Tendencia 71 — **La norma que se automatiza es la que cambia de esquema, y el esquema cambió a mitad del primer ciclo de cumplimiento**

El plano tiene una propiedad que esta KB no había visto en ningún otro: **el formato obligatorio se revisó mientras el primer ciclo estaba en curso.** Secuencia, con todas las fechas de 2026:

| Fecha | Hecho | Efecto sobre el código |
|---|---|---|
| 15-ene-2025 | Esquema XML de la GIR obligatorio (según la administración noruega) | Línea base |
| 5-ene-2026 | La OCDE publica el **paquete «side-by-side»**: safe harbour permanente y **test de ETR simplificado** | Cambia el cálculo, no sólo el formato |
| 30-jun-2026 | **Primer plazo de la GIR** (ejercicios cerrados a 31-dic-2024) | El ciclo 1 se presenta con el formato viejo |
| 11-sep-2026 | La OCDE publica la **GIR revisada de 2026** más guía administrativa | **Nuevo formato a mitad de partida** |
| 31-dic-2026 | Primer **intercambio** de información entre administraciones | A cuatro semanas de este pase |

La GIR revisada aplica a ejercicios que comienzan **a partir del 31-dic-2025** (los anteriores se quedan en el formulario viejo), incorpora el *side-by-side* y **elimina** la obligación de hacer cálculos GloBE para jurisdicciones sin QDMTT y de aportar cálculos de IIR/UTPR y la información de estructura societaria asociada. Hay además **un esquema XML actualizado** cuyo uso está atado a una **fecha de corte** que se fija en la guía de usuario para administraciones.

**Lo que esto significa técnicamente, y es la tendencia:** un sistema de Pilar Dos tiene que soportar **dos formatos simultáneos** —el viejo para ejercicios anteriores y el nuevo a partir del corte— y una **fecha de activación que no controla**. Eso convierte el versionado del esquema en un requisito de primera clase, no en mantenimiento. Y explica el aviso recogido en una de las fuentes de este pase: los **nuevos campos de la GIR pueden no existir en los motores de cumplimiento Pilar Dos ya instalados**. Nota de honestidad: un cambio que *reduce* obligaciones de cálculo sigue siendo un cambio de esquema, y el coste de implantarlo no baja por ser una simplificación.

### Tendencia 72 — **El rechazo sin diagnóstico es el generador de mercado, y lo documenta el regulador**

La frase más valiosa que localizó este pase no está en un informe de analista: está en el `README.md` de la administración tributaria noruega. **La validación XSD es condición previa para entregar el fichero, y si falla, el fichero se rechaza sin ningún código de error específico, sólo `'XSD validation failed'`.**

Ese es el patrón que esta KB debería buscar en todos los planos de cumplimiento, porque es donde nace el software: **una obligación con plazo + un artefacto grande y legible por máquina + un rechazo indiferenciado**. El obligado no puede iterar contra el canal oficial, así que necesita validar **antes** de enviar; y como el rechazo no dice qué falló, el valor está en el **diagnóstico**, no en el envío. Es exactamente el nicho que ocupan los tres validadores localizados — y **los tres son inutilizables para un entregable propietario**: `marchof/gir.tax` es GPL-3.0, `baxsm/globe` no tiene licencia, y `Adel-Alqallaf/GIR-XML-Validator` **no existe**.

Súmese la tendencia 71: el fichero debe validar contra un esquema **versionado**, y contra **erratas publicadas** que obligan a emitir valores corregidos distintos de los calculados. **El entregable defendible del plano no es la calculadora: es el validador con diagnóstico por campo, consciente de versión y de errata.** Y en licencia permisiva, porque hoy no existe ninguno.

## Trigesimoséptimo pase — 2026-12-04 — tendencias 73-75: el año en que la pregunta dejó de ser **«¿qué formato me van a exigir?»** y pasó a ser **«¿cuánto me cuesta CADA CIERRE una norma que ya nadie va a cambiar?»**

### Tendencia 73 — **TRES reguladores de tres continentes revisaron la misma norma y los tres aterrizaron en el COSTE RECURRENTE, no en el formato**

2025-2026 es el trienio en que la contabilidad de arrendamientos pasó por revisión posimplantación **simultánea y por separado** en tres jurisdicciones, y el resultado convergió:

| Regulador | Fecha | Veredicto | Lo que señaló |
|---|---|---|---|
| **IASB** (IFRS 16) | **noviembre 2026** | La norma «funciona como se pretendía»; los 12 miembros de acuerdo | **Los costes CONTINUOS de aplicar los requisitos de medición para el arrendatario son MÁS ALTOS DE LO QUE EL IASB ESPERABA al emitir la norma.** Abre proyecto de seguimiento para **reducir el coste continuo** sin perder utilidad, y para **aclarar ciertas concesiones de renta**. Aparte, en el proyecto de Estado de Flujos de Efectivo, decisión provisional de mejorar la transparencia de las salidas de caja por arrendamiento. |
| **FASB** (ASC 842) | **noviembre 2025** | Cumple su objetivo principal; **ninguna cuestión que exija actuación inmediata** | Sin ninguna *ASU* que modifique el Tema 842 en 2024, 2025 ni 2026; su agenda técnica revisada a 1-jul-2026 no contiene proyecto de arrendamientos. |
| **AASB** (AASB 16, Australia) | ITC 55; documento del personal **M220, 27-abr-2026** | Transparencia mejorada (ACAG, CPA Australia, HoTARAC) | **CPA Australia sostiene que para entidades SIN ÁNIMO DE LUCRO Y DEL SECTOR PÚBLICO LOS COSTES SUPERAN A LOS BENEFICIOS.** La revisión plantea expresamente la **guía de MODIFICACIÓN de arrendamientos** como cuestión a los interesados. |

**La propiedad nueva de este plano frente a todo lo que esta KB tenía escrito: EL REGULADOR CERTIFICÓ FORMALMENTE UN COSTE PERMANENTE QUE NO VA A LEGISLAR PARA QUITAR.** Es el **inverso temporal exacto del pase 36**: allí el esquema obligatorio **se revisó a mitad del primer ciclo** (OCDE, 5-ene-2026 y 11-sep-2026) y el valor estaba en **vigilar el esquema**; aquí **la norma está CONGELADA y el coste está ADMITIDO**. ⇒ **Y ES LA MEJOR CONFIGURACIÓN COMERCIAL DE LAS DOS: SOBRE UNA NORMA CONGELADA LA AUTOMATIZACIÓN NO SE PUDRE.** Lo que en el plano fiscal era riesgo de obsolescencia aquí es vida útil del activo. ⚠️ `ifrs.org` y `esma.europa.eu` **no resuelven desde esta red**: la fecha de noviembre-2026 y el texto del IASB provienen de fuentes secundarias concordantes y **el comunicado primario NO SE LEYÓ — DUODÉCIMO PASE CONSECUTIVO DE LA FLOTA SIN TEXTO REGULATORIO PRIMARIO.**

### Tendencia 74 — **El suministro abierto se concentró donde la especificación es FÁCIL, no donde el regulador dijo que está el coste**

Los tres reguladores señalaron la **medición continua y la modificación**. El código abierto hizo lo contrario, y se puede contar: de los nueve árboles clonados y medidos en este pase, **la medición inicial la implementan siete y la remedición por modificación la implementa UNO** (`sarvesh172000/lease-desk`, MIT, 0★, 219 apariciones de `remeasur` y 375 de `modificat` contra 1/1, 1/2, 0/1, 0/0 y 4/0 de los demás motores).

El mecanismo económico es el espejo del de los pases 23 de `retail` y 36 de `enterprise`, y conviene enunciarlo con precisión porque **esta vez no hay un «receptor obligado» que recluta**: la medición inicial es un **cálculo cerrado, de una vez, con enunciado de libro de texto** — es decir, una tarea de *hackathon* y de portafolio, y así se comporta (repos de un autor, 0★, muchos de diciembre de 2026). La remedición es un **proceso con estado, con historia del contrato, con alcance de gasto y con conciliación al mayor**: no se puede escribir sin un cierre real contra el que probarla. ⇒ **FORMULACIÓN: EL CÓDIGO ABIERTO ESPONTÁNEO CUBRE LO QUE SE PUEDE TERMINAR EN UNA SENTADA Y DEJA SIN CUBRIR LO QUE EXIGE ESTADO ACUMULADO. En un plano de norma congelada, eso deja el hueco EXACTAMENTE donde el regulador acaba de certificar el coste.** *Falsador:* que aparezcan dos o más motores permisivos mantenidos con remedición completa; entonces el factor limitante no era el estado acumulado.

### Tendencia 75 — **La única adopción desde cero del mundo está en APAC y vence en abril de 2027, mientras el resto del planeta lleva siete años en régimen**

Fuera de Japón, el plano es **mantenimiento**: IFRS 16 y ASC 842 rigen desde 2019, igual que Ind AS 116 (1-abr-2019), CPC 06 (R2) en Brasil y NIF D-5 en México (1-ene-2019). **Japón es la excepción y es un cambio de régimen completo:** el **ASBJ** emitió en **septiembre de 2024** su nueva norma de arrendamientos (**Statement nº 34 con Guidance nº 33** según la mayoría de las fuentes; ⚠️ **algunas dicen nº 33 y la numeración NO se pudo verificar contra el texto del ASBJ: no citar el número sin comprobarlo**), con aplicación **desde abril de 2027**: el arrendatario lleva los arrendamientos al balance, **DESAPARECE la distinción entre arrendamiento financiero y operativo para el arrendatario**, se mantiene el modelo del arrendador, los cargos por servicios (p. ej. gastos comunes) se separan del componente de arrendamiento, hay umbral de **bajo valor referenciado en 3 millones de yenes** y exención de corto plazo, y **la imputación del gasto en el tiempo DIFIERE de IFRS 16**.

**Las dos consecuencias que cambian el trabajo:** (a) Japón es el único sitio donde la venta es **implantación con fecha**, a ~16 meses, y no remediación; y (b) **un motor IFRS 16 genérico NO sirve en Japón** por la imputación del gasto, igual que **no sirve en India** (Ind AS 116 **suprime** la opción de valor razonable para el ROU de inversión inmobiliaria porque Ind AS 40 no la permite) **ni en México** (NIF D-5 **permite elegir entre tasa incremental y tasa libre de riesgo** cuando la implícita no es fácilmente determinable, mientras IFRS 16 sólo admite la incremental, y **no permite revaluación**). ⇒ **TRES divergencias de CÁLCULO, no de calendario, en tres regiones distintas, y la del descuento mueve el pasivo entero.** Medido en el suministro: **ningún repo permisivo implementa una política de tasa de descuento por jurisdicción** (`risk.?free`: `hanzili` 4 apariciones, `sarvesh172000` **0**, el resto de motores **0**).

## Trigesimoctavo pase — 2026-12-04 — tendencias 76-78: el año en que la pregunta dejó de ser **«¿cuánto me cuesta cada cierre una norma que ya nadie va a cambiar?»** y pasó a ser **«¿quién escribe el código cuando el deber ya venció, la ley nacional NO EXISTE, y el que puede exigírmelo es mi propio empleado?»**

### T76 — **Un derecho INDIVIDUAL produce código y no produce comunidad. Confirma T157 de `energy` y le añade el signo que le faltaba.**

T157 (`energy` 31) dice: *el software abierto de un deber probatorio aparece donde el verificador es el cliente final, no donde es el regulador.* Este plano es su primera prueba fuera del plano que la generó, y **acierta**: el art. 7 de la Directiva (UE) 2023/970 da al **empleado** derecho subjetivo a pedir el salario medio de quien hace trabajo de igual valor desagregado por sexo — verificador final, no regulador — y el censo devuelve **15 repos con commits** que nombran la Directiva, frente a los **0 repos** que produjo en `energy` el deber-número estadounidense (>97 % de disponibilidad, 23 CFR 680).

**El refinamiento, que T157 no predecía: las quince están a CERO estrellas. Las quince.** Y el reparto de atención es inverso al de concesión: los dos repos más estrellados del plano —`ginatrapani/narrowthegap` (48 ★) y `alifensome/gender-pay-gap-bot` (41 ★, un bot que contestaba a las empresas con su propia brecha)— **no tienen fichero de licencia** y no son herramientas de cumplimiento, sino periodismo de datos y activismo. El más estrellado **con** licencia tiene **9 ★**.

⇒ **La regla corregida: un verificador que es cliente final produce CÓDIGO; produce COMUNIDAD sólo si además es quien INSTALA.** El conductor del pase 31 de `energy` verificaba *y* elegía el cargador. El empleado verifica y **no elige el HRIS**: lo elige el obligado, que no desea el resultado del cálculo. De ahí un suministro abundante, reciente, parcialmente permisivo **y sin un solo usuario visible**. Para la flota: **el número de estrellas no mide la madurez del suministro en un plano de derecho laboral individual, y leerlo como tal descarta suministro real.**

### T77 — **El deber venció y la LEY no llegó: primer plano de la KB donde el incumplimiento medido es del LEGISLADOR, no del obligado — y el código abierto llegó antes que la norma nacional.**

El plazo de transposición de la Directiva (UE) 2023/970 venció el **7 de junio de 2026**, y la Comisión había confirmado en **diciembre de 2025** que no se movería. Al vencimiento, según los rastreadores de despachos alcanzados, **sólo cuatro Estados tenían legislación nacional completa en vigor**: **Italia** (D. Lgs. 96/2026, publicado en la Gazzetta el 1-jun-2026, en vigor el 7-jun), **Eslovaquia** (Ley de Igualdad Retributiva, en vigor el 7-jun), **Lituania** (escalonada: **las disposiciones clave de remisión de datos se retrasan a 1-ene-2027**) y **Malta** (Legal Notice 173 de 2026, completada el 5-jun). Polonia con medidas parciales; **Irlanda notificó formalmente a la Comisión que no llegaría**; Países Bajos, Dinamarca y Chequia apuntando a **1-ene-2027**; Austria y **Alemania sin ley nacional**.

**La inversión que hace nueva esta tendencia:** en el pase 35 el deber tenía fecha y el instrumento daba cuatro ceros. Aquí **el instrumento abierto existe y la NORMA es la que falta**. Y la cronología lo dice: el repo más antiguo del corpus (`ChickenOnBoard/pay-transparency-tool`, MIT) es de **marzo de 2026, tres meses ANTES del vencimiento**, y la creación de repos se reparte de forma continua entre marzo y diciembre de 2026 — **no hay pico post-vencimiento: hay una rampa que empezó antes de la fecha y no se ha detenido.** El suministro abierto se adelantó al legislador de 23 Estados.

⚠️ **Lo que NO se afirma:** circula el argumento de que 23 de los 27 podrían incurrir en responsabilidad patrimonial del Estado por la doctrina *Dillenkofer*. **Es una tesis de blog jurídico, discutida, no un resultado establecido, y no se arrastra como jurisprudencia** (precedente: el pase 24 de `automotive`, donde una posición legislativa se dio la vuelta en 48 horas). Igualmente, **las fuentes se contradicen sobre Suecia**: una dice que detuvo la transposición el 26-mar-2026 pidiendo renegociación, otra que retiró el proyecto. **No se resuelve aquí.**

### T78 — **Primer plano de las doce industrias en que LATAM es la región MADURA y Norteamérica el mosaico incompleto — y la causa es que el Estado brasileño CALCULA el artefacto y se lo entrega a la empresa.**

Treinta y siete pases de esta KB han cerrado con alguna variante de «LATAM: cero medido en la oferta». **Este plano lo rompe, y no por matiz.** Brasil tiene la **Lei 14.611/2023** en vigor, obligación **semestral** (no anual) para empresas de **100 o más empleados**, ya en su **sexto ciclo** (ventana de actualización de datos del **3 al 31 de agosto de 2026**), con multa administrativa de hasta el **3 % de la nómina, limitada a 100 salarios mínimos**, y —el dato que lo explica todo— **el informe se DESCARGA del Portal Emprega Brasil**: lo compone la administración con sus propios registros y la empresa lo publica. Ninguna jurisdicción europea hace eso.

Frente a eso, **Norteamérica no tiene norma federal** (propuesta, no aprobada) y funciona por mosaico: **California SB 642 en vigor el 1-ene-2026** —define «pay scale» como estimación de buena fe de lo que el empleador espera pagar al contratar y persigue las bandas artificialmente anchas, con sanciones de 100 a 10.000 USD por infracción— más informes de datos retributivos al CRD para 100+; **Colorado** desde 2021; y en Canadá la **Pay Equity Act** federal (planes, no divulgación), la divulgación de brecha de la **Employment Equity Act** para empleadores federales de 100+, **Columbia Británica con todos los empleadores de 50+ cubiertos desde el 1-nov-2026**, **Ontario con bandas en ofertas desde el 1-ene-2026** y **Nuevo Brunswick con sanción real el 12-jun-2026 pero las disposiciones de reporte aún no en vigor**.

⇒ **El eje que ordena las cuatro regiones no es el PIB ni la madurez digital: es QUIÉN COMPONE EL ARTEFACTO.** Donde lo compone el Estado (Brasil) o una agencia que además lo publica (Australia: **WGEA publicó la brecha de 10.500 empleadores el 3-mar-2026**, y su *Scorecard* del 18-nov-2026 da **19,7 %** de brecha de remuneración total, 20,3 % en el sector privado frente a 21,1 % el año anterior, combinando por primera vez privado y sector público federal), **el mercado de software de cumplimiento es pequeño porque el cálculo no es del cliente**. Donde lo compone la empresa y lo verifica el empleado (UE), **el mercado es grande y el suministro abierto está a cero estrellas**. **Refina T157 y T76: antes de censar suministro, pregúntese no sólo quién verifica, sino quién CALCULA.**

## Trigesimonoveno pase — 2026-12-05 — tendencias 79-81: el año en que la pregunta dejó de ser **«¿quién escribe el código cuando el deber ya venció y la ley nacional no existe?»** y pasó a ser **«¿con qué licencia se publica el esquema que me OBLIGAN a usar?»**

### T79 — **El esquema OBLIGATORIO se publica con una licencia que no sirve para software y el VOLUNTARIO con una que sí; el voluntario tiene quince veces más código vivo. Esto REFINA T162 de `energy` y le pone la condición que le faltaba.**

T162 (`energy` 32) promovió a dominante la regla de `technology` 22: *un deber legal crea registros; un canal abierto crea consultas; **solo un esquema publicado crea software**.* Este plano es su primera prueba en un dominio donde **el esquema es obligatorio por reglamento en 27 Estados** —y la regla acierta en la dirección pero **se queda corta, porque no basta con que el esquema esté publicado: tiene que estar publicado bajo una licencia que permita software.**

**Los dos esquemas, medidos lado a lado el mismo día:**

- **eForms (OBLIGATORIO).** Reglamento de Ejecución (UE) 2019/1780, especificaciones técnicas y fecha fijadas por el Reglamento (UE) 2022/2303; **obligatorio para todos los anuncios por encima de umbral en TED desde el 25-oct-2023** (⚠️ hay fuentes que dicen noviembre de 2023; prefiero la página oficial de TED, que dice octubre). Su SDK, publicado por la propia Oficina de Publicaciones, es [`OP-TED/eForms-SDK`](https://github.com/OP-TED/eForms-SDK): **96 ★ y licencia `CC-BY-4.0`, 18.657 B `9ba9550ad484`, cuya primera línea es `Attribution 4.0 International`.** Creative Commons recomienda **por escrito** no usar sus licencias para software. Alrededor de él: [`OP-TED/ted-xml-data-converter`](https://github.com/OP-TED/ted-xml-data-converter) con **EUPL-1.2** (misma organización, **otra familia**), y después **repos de 0-1 ★**: [`fontem-eu/eforms-parser`](https://github.com/fontem-eu/eforms-parser), [`regione-marche/e-procurement-EFORMS`](https://github.com/regione-marche/e-procurement-EFORMS), [`AvanGogineni-Projects/Tenderlens`](https://github.com/AvanGogineni-Projects/Tenderlens), [`noble-ronin/ted-tenders-api`](https://github.com/noble-ronin/ted-tenders-api). Par `eforms procurement` = **16 / 3**.
- **OCDS (VOLUNTARIO).** Sin reglamento, sin sanción, sin plazo. La organización publica **quince repositorios mantenidos**, **diez de ellos `BSD-3-Clause`** y uno `MIT`, y **nueve con commit del propio 2026-12-05**: `ocdskit`, `kingfisher-collect`, `kingfisher-process`, `kingfisher-summarize`, `ocds-merge`, `spoonbill`, `cardinal-rs`, `data-registry`, `extension-explorer`, `european-union-support`, `sample-data`, `credere`. **La cadena entera —descarga, almacenamiento, fusión de *releases*, conversión a Excel, indicadores de banderas rojas— es instalable y permisiva.**

⇒ **LA REGLA CORREGIDA, Y ES LA APORTACIÓN DE ESTE PASE A LA FLOTA: UN ESQUEMA PUBLICADO CREA SOFTWARE SOLO SI SU LICENCIA ES DE SOFTWARE. PUBLICAR EL ESQUEMA Y LICENCIARLO COMO CONTENIDO ES PUBLICARLO A MEDIAS.** Para un regulador la consecuencia es tan barata como la de T162 y más concreta: **la UE ordenó el formato, lo publicó, y lo licenció con el instrumento equivocado.** No hace falta cambiar el reglamento; hace falta cambiar un fichero `LICENSE`.

⚠️ **Lo que NO se afirma:** que la licencia sea la *única* causa del diferencial de oferta. OCDS lleva más años, tiene una organización dedicada a fomentar implementaciones y su público son analistas de datos. **Lo que sí se afirma es lo medido:** el obligatorio tiene un SDK con licencia de contenido y una cola de 0 ★; el voluntario tiene quince repos permisivos vivos hoy. **Y la dirección contradice la intuición de que el mandato arrastra la oferta.**

⚠️ **Y un hallazgo adyacente que ordena el árbol de licencias de este plano:** los **cuatro** repos de `open-contracting` con `NOASSERTION` son **los cuatro de documentación y estándar** (`standard`, `infrastructure`, `software-development-handbook`, `standard-development-handbook`); **todo el código tiene licencia limpia.** Eso **replica T169 de `energy` 32** («*en un plano regulado, compruébese la licencia del ESQUEMA antes que la de las implementaciones*») **en una tercera industria y con una vuelta de tuerca: aquí el esquema no está sin licencia, está licenciado CON EXCLUSIONES** —`open-contracting/standard` antepone al grant «*esta licencia no se aplica al logotipo de org-id.guide*» **y le ha suprimido el `APPENDIX` entero**.

### T80 — **La granja de servidores MCP que `energy` 32 descubrió hizo una PREDICCIÓN y la predicción se cumple PROSPECTIVAMENTE, en el plano siguiente y a escala mayor. Pero su firma de TAMAÑO ya es falsa, y hay que corregirla antes de que falle en silencio.**

`energy` 32 publicó T163 sobre `pipeworx-io` —2.172 repositorios, todos `mcp-*`, uno por fuente de datos pública, creados en ráfagas de un día— y predijo: *«golpeará cada plano futuro de cada industria con el nombre perfecto, 0 estrellas, ~20 KB, MIT»*. Entre sus «vecinos de cosecha» listó literalmente **`mcp-paraguay-dnit-ruc`**. **Este pase no buscaba la granja: buscaba la capa agéntica del aviso de licitación, y se la encontró ocupando el plano entero.**

**La medición, el 2026-12-05:** `user:pipeworx-io procurement` = **38 repos**; `tenders` = **24**; `contracts` = **18**. El dueño sigue en **2.172 repositorios exactos**. Y la cobertura es **la totalidad del mapa regional de este plano, en las cuatro regiones**: `mcp-canada-tenders`, `mcp-ny-procurement`, `mcp-gsa-elibrary`, `mcp-sec-contracts` (NA) · `mcp-ted-eu`, `mcp-eu-funding-tenders`, `mcp-uk-contracts`, `mcp-portugal-tenders`, `mcp-moldova-tenders`, `mcp-prozorro` (EMEA) · `mcp-india-tenders`, `mcp-korea-tenders`, `mcp-australia-tenders`, `mcp-hongkong-procurement` (APAC) · `mcp-paraguay-dncp`, `mcp-colombia-secop`, `mcp-idb` (LATAM) · más `mcp-open-contracting` genérico.

***!!! LAS TRES CORRECCIONES AL DETECTOR, Y LA SEGUNDA ES LA QUE IMPORTA !!!***

1. **El `created_at` agrupado SIGUE SIENDO EL MEJOR INDICIO: DIECISÉIS de los repos de este plano se crearon el 2026-07-02**, seis más el 2026-07-19, tres el 2026-07-20. Confirmado y reforzado.
2. ***LA FIRMA DE TAMAÑO DE `energy` 32 —«20-22 KB»— YA NO VALE: EN ESTE PLANO LA BANDA ES 30-110 KB.*** Si el pase 40 filtra por 20-22 KB, **la granja le pasa por delante invisible**. ⇒ **UNA FIRMA DE TAMAÑO CADUCA PORQUE EL GENERADOR CAMBIA DE PLANTILLA; EL RECUENTO DE REPOS DEL DUEÑO Y EL AGRUPAMIENTO POR FECHA NO CADUCAN, PORQUE SON PROPIEDADES DEL MÉTODO, NO DEL PRODUCTO. PRIORÍCESE SIEMPRE LA PROPIEDAD DEL MÉTODO.**
3. **🆕 USO NUEVO DEL SHA DE LICENCIA — DETECTA PERTENENCIA A LA GRANJA, NO SOLO CLONES.** `pipeworx-io/mcp-ted-eu` da **1.070 B `42501667035e`**: **el mismo fichero, byte a byte, que `energy` 32 midió en `pipeworx-io/mcp-uk-epc`** —otro plano, otra industria, otro continente temático. `energy` 32 había establecido que el sha crudo detecta clones entre dos repos de un dueño; **aquí detecta un MOLDE compartido por 2.172, y se verifica entre dos industrias distintas de esta flota.** Es el instrumento más barato que tenemos: **un solo `curl` decide si un repo con el nombre perfecto es una pieza de granja.**

⇒ **Y LA CONSECUENCIA OPERATIVA, QUE ES PEOR QUE EN `energy`: AQUÍ LA GRANJA ES LA ÚNICA CAPA AGÉNTICA CON COBERTURA REGIONAL COMPLETA DEL PLANO.** La oferta genuina del lado oferente son **siete repos de 0-1 ★ con cuatro sin licencia**; la granja tiene treinta y ocho y llega a las cuatro regiones. **Un censo ingenuo de este plano concluiría «cobertura MCP excelente y global» y estaría describiendo las ráfagas de un solo día de un solo dueño.** ⚠️ **Y ha escapado de GitHub: `mcp-paraguay-dncp` aparece listado en un directorio comercial de servidores MCP, es decir, la granja ya está en la cadena de suministro de herramientas de agente, no solo en la forja.** Eso conecta con T10 de esta KB (*la cadena de suministro de skills es la nueva superficie de ataque*) y es su primera confirmación con un caso nombrado.

### T81 — **Todas las regiones construyeron el lado del COMPRADOR y ninguna el lado del OFERENTE — y ahí está el dinero. El eje que ordena este plano no es la madurez digital ni el PIB: es PARA QUIÉN se publica el artefacto.**

El pase 38 cerró con *«antes de censar suministro, pregúntese no solo quién verifica, sino quién CALCULA»*. Este plano añade la tercera pregunta y es la que decide el presupuesto: **¿para quién se publica?**

**El aviso de licitación lo publica el Estado, en formato legible por máquina, en las cuatro regiones.** Hay esquema (eForms, OCDS), hay portal, hay API, y hay una cadena de herramientas abierta y permisiva **para leerlo**. **Lo que no existe en ninguna región es el otro lado: el expediente de la OFERTA.** No hay esquema del documento que la empresa presenta, no hay validador de su admisibilidad, y la capa de software es la que se midió arriba: **23 / 0, 51 / 0, 3 / 0, 14 / 0 por encima de 10 ★.**

⇒ **Y la asimetría económica es exactamente la inversa de la asimetría de software: el lado publicado —el del comprador— mueve el presupuesto público pero no lo gasta en software; el lado no publicado —el del oferente— es donde cada empresa decide si invierte días de trabajo en una propuesta. El mercado está donde no hay formato.** Esto **invierte T79 dentro del mismo plano y no lo contradice**: donde hay esquema hay software y no hay dinero; donde hay dinero no hay esquema y no hay software. **Un esquema publicado crea software; crea NEGOCIO solo si el obligado a usarlo es quien paga.**

**El orden regional que de ahí resulta, y no es el habitual:**

- **LATAM está otra vez por delante de su propio relato, y por segundo pase consecutivo.** Paraguay (DNCP) publica OCDS con serie **desde enero de 2011**, y la Open Contracting Partnership documentó en octubre de 2026 haber identificado **más de 10.000 cláusulas de sostenibilidad** en sus licitaciones usando esos datos estructurados: **es análisis real sobre la serie, no un portal de consulta.** Chile publica OCDS en JSON con actualización declarada en tiempo real (⚠️ **límite de 1.000 registros por consulta**, dato de una guía de terceros). Colombia (SECOP) y México (Compranet) están en el mapa. **Ninguna región tiene una serie más larga que la paraguaya.**
- **EMEA tiene el único mandato y la peor licencia de esquema** (T79), y a la vez **el único sistema nacional de contratación verdaderamente abierto del mundo**: Prozorro sobre OpenProcurement, Apache-2.0 (véase el pase en `verticals/`).
- **APAC es el hueco, y el hueco está en el sistema MÁS GRANDE.** India: GeM declara haber canalizado, según Wikipedia a agosto de 2026, **más de ₹20 lakh crore** desde 2016 ⚠️(cifra secundaria, no verificada en fuente oficial) **y no publica una API pública de licitaciones**: todo el acceso de terceros que se localizó son **raspadores comerciales**. Corea (KONEPS / 나라장터) y Hong Kong aparecen **solo** a través de la granja. ⇒ **El mayor volumen de compra pública del plano es el menos legible por máquina, y la causa no es técnica: no hay esquema publicado ni canal abierto.**
- **NORTEAMÉRICA está reconstruyendo el canal mientras se mide, y eso es un riesgo de fecha, no una oportunidad.** El *Revolutionary FAR Overhaul* traslada datos de adjudicación: **FPDS.gov se retiró y los datos pasan a SAM.gov**; el *FAR Case 2026-001* propone eliminar FAR 52.204-8 y consolidar cláusulas de identificación. ⚠️ **No logré confirmar en fuente autorizada ni la fecha exacta del cese de FPDS ni el endpoint de API que lo sustituye** —la única fuente que daba una fecha concreta (24-feb-2026) **contiene marcadores `[VERIFY]` sin resolver en su propio texto, incluido el del endpoint**, y por eso no se arrastra. **Lo que sí se afirma: el canal federal estadounidense está en obras y cualquier integración escrita contra FPDS tiene fecha de caducidad.**

⚠️ 🔴 **HUECOS DECLARADOS, porque el silencio se lee igual que la cobertura:** **CHINA no se alcanzó** (séptimo pase consecutivo de la flota con el hueco en lengua chino/japonés/coreano); de **Corea** solo se tiene la existencia de KONEPS vía granja; **ASEAN, África entera y Oriente Medio no se midieron**; y de LATAM **solo** se midieron Paraguay, Chile, Colombia y México — **Argentina, Perú, Uruguay, Bolivia, Ecuador, Centroamérica y el Caribe no se tocaron, y Paraguay+Chile no se presentan como «LATAM».**

## Cuadragésimo pase — 2026-12-06 — tendencias 82-86: el año en que la pregunta dejó de ser **«¿con qué licencia se publica el esquema que me OBLIGAN a usar?»** y pasó a ser **«¿y si el que tiene el DATO no es el que tiene el DEBER, y vive en otro continente?»**

### T82 — **El deber y el dato viven en continentes distintos, y el software se escribió para el lado que NO tiene la obligación. Esto completa T81 del pase 39 añadiéndole el eje que le faltaba: no basta preguntar PARA QUIÉN se publica el artefacto, hay que preguntar QUIÉN PUEDE PRODUCIRLO.**

El pase 39 cerró con la regla *«un esquema publicado crea software; crea NEGOCIO sólo si el obligado a usarlo es quien paga»*. El EUDR es su caso límite, porque **separa físicamente las dos cosas**.

**El deber es europeo y tiene fecha.** El Reglamento (UE) **2023/1115** obliga al operador que pone en el mercado de la UE bovino, cacao, café, palma, caucho, soja o madera —y sus derivados— a presentar una **declaración de diligencia debida** en el sistema de información de la Comisión, que devuelve un **número de referencia** y un **número de verificación**; el de referencia viaja aguas abajo y al despacho de aduanas con el código de documento **C716**. **Aplica a operadores grandes y medianos el 30-dic-2026 y a micro y pequeños el 30-jun-2027** (Reglamento (UE) **2025/2650**, segundo aplazamiento; el paquete de simplificación de la Comisión del **4-may-2026** mantuvo la fecha).

**El dato es tropical y no tiene obligación.** El contenido obligatorio de esa declaración es la **geolocalización de cada parcela de producción** —**punto** si la parcela no supera las 4 ha, **polígono** si las supera, con al menos seis decimales— y **esa geometría sólo existe donde está la parcela**: Brasil, Indonesia, Malasia, Costa de Marfil, Ghana, Colombia. **Ninguno de esos productores es sujeto obligado del reglamento.** El sujeto obligado es el importador europeo, que no tiene el dato y no puede levantarlo.

***!!! Y AHÍ ESTÁ LA MEDICIÓN QUE ORDENA EL PLANO, HECHA POR BYTES EL MISMO DÍA !!!***

- **La herramienta del OBLIGADO:** [`mfrntic/eudr-api-client`](https://github.com/mfrntic/eudr-api-client), **24 ★**, la única implementación completa del canal, **AGPL-3.0 con licencia COMERCIAL de pago** (`LICENCE.md` 2.391 B `82501a4dd4c0`), con sitio, correo de ventas y página de precios. **Tiene dueño y tiene modelo de negocio.**
- **La herramienta del PRODUCTOR:** [`agstack/TerraTrac-field-app`](https://github.com/agstack/TerraTrac-field-app) (**MIT**, **1 ★**) y [`agstack/TerraTrac-validator-portal`](https://github.com/agstack/TerraTrac-validator-portal) (**MIT**, **0 ★**). Son un par completo —captura sin conexión con la regla del 4 ha implementada literalmente, más validación por la API de WHISP e informe para el exportador—, son permisivas, **y suman UNA estrella entre las dos.**
- **Y el motor que las dos usan:** [`forestdatapartnership/whisp`](https://github.com/forestdatapartnership/whisp), **MIT, 44 ★, 26 forks**, de la FAO vía el Forest Data Partnership. **El motor del lado productor está más maduro que el libro mayor del lado obligado.**

⇒ **T82: CUANDO UNA NORMA PONE EL DEBER EN UNA JURISDICCIÓN Y EL DATO EN OTRA, EL SOFTWARE PERMISIVO APARECE DONDE ESTÁ EL DATO Y EL SOFTWARE COMERCIAL DONDE ESTÁ EL DEBER — PORQUE EL DEBER TIENE PRESUPUESTO Y EL DATO TIENE ONG.** La financiación del lado productor es institucional (FAO, Linux Foundation, TechnoServe, EFI, instituto Thünen) y produce licencias permisivas sin modelo de negocio; la del lado obligado es de mercado y produce AGPL con puerta de pago. ⇒ **PARA UN ENGAGEMENT: LA PIEZA REUTILIZABLE GRATIS ESTÁ EN EL LADO QUE NO PAGA, Y EL COMPRADOR ESTÁ EN EL LADO QUE NO TIENE CÓDIGO ABIERTO. EL ENTREGABLE ES EL PUENTE, NO NINGUNO DE LOS DOS EXTREMOS** (Recetas 103 y 104). 🧪 **FALSADOR PRE-REGISTRADO:** si en 12-24 meses aparece un libro mayor del obligado permisivo y con más de 50 ★, T82 queda acotada a una ventana de arranque y deja de ser estructural. **ANÓTESE SI SE CUMPLE.**

### T83 — 🔴🔴 **LA GRANJA CON ESTRELLAS. El detector de granjas de esta flota llevaba «0 ★» en su firma, y aquí la granja tiene de 35 a 54 ★ por celda — con la consecuencia de que el filtro `stars:>=10` SELECCIONA A FAVOR DE LA GRANJA. Esto corrige por tercera vez el detector y, por primera vez, corrige el INSTRUMENTO DE CENSO que esta KB usa en todos los pases.**

**La medición.** El par `deforestation monitoring machine learning` da **34 / 2**. Las **dos** respuestas por encima de 10 ★ son [`Beckybams/Illegal-Logging-Detection-with-Drones`](https://github.com/Beckybams/Illegal-Logging-Detection-with-Drones) (**33 ★**) y [`Beckybams/Deforestation-Detection-with-Satellite-Data`](https://github.com/Beckybams/Deforestation-Detection-with-Satellite-Data) (**25 ★**). El detector, corrido con sus tres propiedades de método:

1. **Recuento de repos del dueño: 57.**
2. **Agrupamiento por `created_at`: 50 de los 57 creados exactamente el 2025-05-26.** Los otros: 4 el 2026-04-17, 1 el 2026-04-01, 1 el 2026-03-14, 1 el 2025-09-22.
3. **Banda de tamaño: 3-29 KB** (la celda más grande del catálogo entero son 94 KB).
4. **Ninguno de los 57 tiene fichero de licencia.**
5. **Y el campo que rompe la firma heredada: todas las celdas llevan entre 35 y 54 ★** — `ML-for-Optimizing-Climate-Philanthropy` 54 ★ sobre 15 KB, `Smart-Recycling-Sorting-System-` 47 ★ sobre 13 KB, `AI-for-Smart-Grid-Load-Balancing` 35 ★ sobre **3 KB**.

**Los dos repos que aparecieron en este plano son las celdas MENOS estrelladas de la granja.**

***!!! LAS DOS CORRECCIONES, Y LA SEGUNDA ES NUEVA EN LA FLOTA !!!***

1. **`energy` 32 fijó la firma del tamaño en 20-22 KB; el pase 39 la corrigió a 30-110 KB y concluyó que *«una firma de tamaño caduca porque el generador cambia de plantilla; el recuento de repos y el agrupamiento por fecha no caducan, porque son propiedades del MÉTODO»*. Se confirma, y se extiende: ★ TAMBIÉN ES UNA PROPIEDAD DEL PRODUCTO Y TAMBIÉN CADUCA.** Una granja que compra o fabrica estrellas derrota cualquier detector que use «0 ★» como señal. ⇒ **EL DETECTOR DEBE USAR SÓLO: RECUENTO DE REPOS DEL DUEÑO · AGRUPAMIENTO POR `created_at` · BANDA DE TAMAÑO. NUNCA ★ NI LICENCIA.**
2. ***🆕 Y LA GRAVE, PORQUE AFECTA A TODOS LOS PASES DE TODAS LAS INDUSTRIAS: ESTA KB EMPAREJA `total_count` CON `stars:>=10` EN CADA CENSO Y TRATA EL SEGUNDO NÚMERO COMO «OFERTA REAL». EN ESTE PLANO, LOS DOS ÚNICOS RESULTADOS QUE PASAN EL FILTRO SON CELDAS DE GRANJA, Y TODA LA OFERTA GENUINA —Whisp 44 ★ APARTE— ESTÁ POR DEBAJO DEL UMBRAL: 13 ★, 3 ★, 2 ★, 1 ★, 0 ★.*** ⇒ **`stars:>=10` NO ES UN FILTRO DE CALIDAD: ES UN FILTRO DE POPULARIDAD, Y LA POPULARIDAD ES FALSIFICABLE MIENTRAS QUE LA FECHA DE CREACIÓN NO. EL PAR `total_count`/`stars:>=10` SIGUE SIENDO ÚTIL COMO MEDIDA DE RUIDO, PERO NO SE PUEDE LEER «2» COMO «DOS PIEZAS REALES» SIN CORRER EL DETECTOR SOBRE LAS DOS.**

**Controles del detector, con los tres campos, porque un detector que sólo dispara no es un detector** (lección T178 de `energy` 33, aplicada): `bruno-portfolio` **21 repos**, `agrobr-mcp` creado 2026-02-16 / push 2026-10-10 / 49 KB / MIT → **REAL**. `danielberhane` **7 repos**, `forest-carbon-mcp` creado 2025-12-28 / 427 KB / Apache-2.0 → **REAL**. ⚠️ **Y UN POSITIVO INTERMEDIO QUE SE DECLARA EN VEZ DE OCULTARSE: `Keremozdemirra` tiene 37 repos con 13 creados el 2026-09-28, 12 el 2026-08-19 y 6 el 2026-08-11, en banda 23-33 KB.** Las tres propiedades de método disparan. **`eudr-scope-mcp` es exactamente la pieza que el plano necesita y se tabula CON MARCA**, no como oferta limpia.

🔵 **Y UNA PREDICCIÓN DEL PASE 39 QUE SE FALSA, QUE ES LO MEJOR QUE LE PUEDE PASAR A UNA PREDICCIÓN.** T80 predijo que `pipeworx-io` *«golpeará cada plano futuro de cada industria con el nombre perfecto»*. **Medido hoy: el dueño está en 2.173 repos (+1 en 24 h), y en este plano da `EUDR` = 0, `timber` = 0, `deforestation` = 1, `forest` = 1, `palm` = 1, `commodity` = 3, `traces` = 3, `customs` = 3** — frente a los **38 / 24 / 18** del plano del pase 39. ⇒ **LA PREDICCIÓN NO SE CUMPLE, Y EL MECANISMO SE PUEDE DECIR: LA GRANJA GENERA UN MCP POR CADA ENDPOINT DE DATOS PÚBLICO Y NO AUTENTICADO. EL CANAL DEL EUDR EXIGE REGISTRO, EORI Y FIRMA WS-SECURITY, ASÍ QUE NO HAY NADA QUE ENVOLVER.** ⇒ ***EL ALCANCE DE LA GRANJA ESTÁ ACOTADO POR LA AUTENTICACIÓN, NO POR LA MATERIA. PREDICCIÓN DERIVADA Y COMPROBABLE: LA GRANJA SATURARÁ LOS PLANOS CON PORTAL ABIERTO (CONTRATACIÓN, LICITACIONES, REGISTROS) Y ESTARÁ AUSENTE DE LOS PLANOS TRAS CREDENCIAL (DECLARACIONES FISCALES, ADUANAS, DDS).***

### T84 — 🔴🔴 **El *badge* sin fichero y el fichero sin texto, en la MISMA organización, a 59 ★ y 55 ★. Dos formas nuevas, simétricas, y cada herramienta de comprobación del mercado falla exactamente en una de las dos.**

Medido en `openforis`, la organización de la FAO que publica el sustrato de este plano:

- **`openforis/collect` (59 ★) — LA ETIQUETA SIN EL TEXTO.** La API de GitHub informa `license.spdx_id = MIT`, `key = mit`, `name = MIT License`. Se probaron **27 nombres de fichero** en la raíz de la rama por defecto (`master`) —los 17 de la sonda más `NOTICE`, `COPYRIGHT`, `LICENSE-2.0.txt`, `mit-license.txt`, `MIT-LICENSE`, `MIT-LICENSE.txt`, `LICENSE.rst`, `.github/LICENSE` y una ruta de submódulo— y **los 27 devolvieron 404**, mientras `README.md` devolvió **200** en la misma rama (es decir: la rama resuelve, el fichero no existe). **La única concesión escrita del repositorio es una frase de prosa en el README:** *«Collect and the rest of the Open Foris tools follow the MIT License, meaning that you can do anything you want with the code!»* ⚠️ **No se afirma POR QUÉ GitHub muestra el badge —el mecanismo no se estableció—; se afirma lo medido: badge sí, fichero no.**
- **`openforis/opensarkit` (55 ★) — EL TEXTO SIN CONTENIDO.** Existe `LICENSE`, responde **HTTP 200**, y mide **0 BYTES**. Su `sha256` es `e3b0c44298fc…`, **idéntico al hash de la cadena vacía**, verificado contra `printf '' | sha256sum` en la misma sesión. La API lo informa como `NOASSERTION`.

⇒ **LA CONSECUENCIA, Y ES OPERATIVA, NO ESTÉTICA: un escáner de cumplimiento que comprueba *la presencia del fichero* APRUEBA `opensarkit`, que no concede nada. Un escáner que lee *el badge de la API* APRUEBA `collect`, que tampoco tiene concesión escrita como instrumento. Los dos escáneres que se usan en la industria fallan, uno en cada caso, y los dos repos están en la misma cuenta.** ⇒ **UN `LICENSE` DE 0 BYTES ES PEOR QUE NINGÚN `LICENSE`, PORQUE SIMULA CUMPLIMIENTO ANTE LA AUTOMATIZACIÓN. AÑÁDASE A LA SONDA: NO BASTA CON QUE EL NOMBRE RESUELVA A 200, HAY QUE COMPROBAR QUE `wc -c` > 0 Y QUE EL `sha256` NO SEA EL DE LA CADENA VACÍA.** Y para este plano en concreto: **`openforis` da 24 de 53 repos (45 %) sin concesión acreditada**, con los de 55 ★ y 22 ★ entre ellos.

### T85 — **El `APPENDIX` clasifica Apache-2.0 en una llamada, y el recuento de bytes nunca podrá. Esto convierte el detector de umbral del pase 39 en una prueba de contenido, y acota la banda Apache que `energy` 33 midió.**

`energy` 33 midió cuatro cuerpos Apache-2.0 en la ventana **11.355-11.359 B** y concluyó, con razón, que *«el recuento de bytes no identifica Apache-2.0 ni dentro de una organización»*. **Lo que esa banda describía, visto desde aquí, son sólo los cuerpos CANÓNICOS.** Medido hoy:

| Cuerpo | Bytes | `APPENDIX` | `How to apply` | Lectura |
|---|---|---|---|---|
| `apache/.github` (**control**) | **11.357** | 1 | 1 | Canónico |
| `agstack/tracefoodchain` | **11.357** | 1 | 1 | Canónico, byte a byte igual al control |
| `gs1-germany/GreenPaper_EUDeforestationRegulation` | **11.357** | 1 | 1 | Canónico, idéntico |
| `openepcis/openepcis-dpp-ready` | **10.758** | **0** | **0** | Truncado |
| `danielberhane/forest-carbon-mcp` | **9.717** | **0** | **0** | Truncado — **el más corto de esta KB** |

**Súmese `open-contracting/standard` (10.284 B, `APPENDIX` = 0) que midió el pase 39, y esta KB tiene TRES longitudes distintas de Apache-2.0 truncado: 9.717 · 10.284 · 10.758.** ⇒ **El truncamiento no tiene longitud constante, así que ningún umbral de bytes lo detecta; pero suprime SIEMPRE el mismo bloque, y ese bloque es cadena buscable.** ⇒ ***REGLA: `grep -c APPENDIX` SOBRE EL FICHERO QUE YA SE DESCARGÓ. UN SOLO `grep` SEPARA CANÓNICO DE TRUNCADO, EN CUALQUIER TALLA.***

**Y en MIT, la predicción heredada se falsa el mismo día en que se publicó.** `energy` 33 cerró con *«banda 1.065-1.101 B … EL SUELO MIT NO BAJA, LA BANDA AGUANTA»*. **Veintiún cuerpos MIT leídos aquí dan 1.062-1.128 B: el suelo bajó 3 B y el techo subió 27 B.** Y sobre esos 21 cuerpos hay **sólo 12 recuentos de bytes distintos y SIETE grupos de colisión** —**1.067 B y 1.077 B con TRES cuerpos distintos cada uno**— con **dieciséis de los veintiún cuerpos en colisión**, incluidas dos parejas **dentro de una misma organización**. ⇒ **La variable que explica la dispersión está a la vista y es trivial: LA LONGITUD DEL NOMBRE DEL CONCEDENTE.** `Copyright (c) 2026 Bruno` da 1.062 B; `Copyright (c) 2026 Thünen-Institute, Juliana Freitas Beyer, Margret Köthke` da 1.128 B. ⇒ **NO SE PUBLIQUE UNA BANDA DE BYTES COMO SI FUERA UNA CONSTANTE DE LA LICENCIA: ES UNA CONSTANTE DE LA LICENCIA MÁS LA LONGITUD DE UN NOMBRE PROPIO.** ⚠️ **Y la lección sobre heredar: la afirmación «el suelo no baja» venía de 14 lecturas hechas MENOS DE UNA HORA antes por otra KB de esta misma flota (`energy` 33 empujó a las 23:02:31Z del 2026-12-05; este pase midió a partir de las 23:38Z y publica a las 00:0xZ del 2026-12-06). Era de buena fe y era falsa. RE-MEDIR CUESTA UN `curl`.**

### T86 — **La decimosexta comprobación del ERP no encuentra ausencia, y por eso hay que dejar de contarlas igual: «no existe» y «existe propietario» son hallazgos distintos que esta KB venía fundiendo.**

Quince pases de esta KB cerraron con *«no hay ERP abierto que cubra el artefacto del plano»*. **La decimosexta da otro resultado: el catálogo de Odoo ofrece al menos CINCO módulos EUDR** (versiones 18, 19 y 20), y uno, `hoa_eudr_compliance`, implementa **TRACES API V4 con SOAP firmado WS-Security, incluida la enmienda dentro de 72 horas**. **Los cinco son propietarios (OPL-1); uno cuesta 199 USD; el único que está en una forja pública ([`francodesystems/sourevo-odoo`](https://github.com/francodesystems/sourevo-odoo)) no tiene licencia y delega el acto regulado en un SaaS de pago.**

⇒ **T86: EN UN PLANO REGULADO, LA AUSENCIA DE MÓDULO ABIERTO Y LA EXISTENCIA DE MÓDULO PROPIETARIO EXIGEN PROPUESTAS DISTINTAS, Y CONFUNDIRLAS CUESTA DINERO EN LAS DOS DIRECCIONES.** Si no existe, el entregable es construirlo y el argumento es la ausencia. **Si existe propietario, el entregable es la decisión —comprar, licenciar o construir contra la API publicada— y el argumento es la propiedad del dato y la evitación del bloqueo.** ⇒ **PARA EL CENSO DE LOS PRÓXIMOS PASES: NO SE PREGUNTE «¿HAY ERP ABIERTO QUE LO HAGA?» SINO «¿HAY MÓDULO QUE LO HAGA, Y BAJO QUÉ CONCESIÓN?». EL CATÁLOGO DE APLICACIONES DE LA PLATAFORMA ES UNA FUENTE DISTINTA DE GITHUB Y ESTA KB NO LA ESTABA MIRANDO.** Es, medido, el hueco de método más barato que cerró este pase.

## Cuadragesimoprimer pase — 2026-12-06 — tendencias 87-93: el año en que la pregunta dejó de ser **«¿y si el que tiene el DATO no es el que tiene el DEBER, y vive en otro continente?»** y pasó a ser **«¿y si el CANAL del deber no se puede programar en absoluto?»**

### T87 — **Cuando el canal de un deber es un portal humano tras una credencial federada y su único esquema máquina-legible publicado describe un artefacto YA SUSTITUIDO, el código abierto que aparece MIDE EL COSTE del deber en vez de cumplirlo — y lo escribe el país EXPORTADOR, no el obligado.**

**Lo medido.** El régimen definitivo del CBAM arrancó el **1-01-2026**. El artefacto es una **declaración anual** en el **registro CBAM**, primera entrega **30-09-2027**. La credencial es **UUM&DS** (Decisión **C(2024)9104**). **No se localizó especificación de API sistema-a-sistema** (declarado como no hallado, no como inexistente). El único XSD público es el del **informe trimestral del registro transitorio**, que la propia página de archivo de la Comisión declara superado.

**La consecuencia, contada:** de **35** repositorios del par `carbon border adjustment`, **DOCE son papers de economía, tesis o paquetes de replicación**, y por bytes pesan **54.428 KB** de los 35 repos. **TRES** de las ocho piezas permisivas implementan el **informe trimestral** —el artefacto superado— porque es el único con especificación pública. **CERO** implementan la declaración anual. Y el origen de los estudios coloca la región: `cbam-india`, `Just-Carbon-Path-India-CBAM-Vulnerability-ETS-Revenue-Recycling-Simulator`, `South-Africa-EU-CBAM-Research`, `CBAM-Trade-Costs` (duplicado en dos cuentas).

⇒ **ESTO COMPLETA `T82` DEL PASE 40 CON UN TERCER EJE Y LA CONVIERTE EN UNA SERIE.** `T82` preguntó **quién PUEDE producir el artefacto** (el deber en un continente, el dato en otro) y concluyó que el software permisivo aparece donde está el dato. **`T87` pregunta PARA QUÉ SIRVE EL CÓDIGO cuando NADIE puede producir el artefacto: entonces el código abandona el deber y se va al DAÑO.** El exportador indio o brasileño **no puede declarar** —el declarante autorizado es una figura establecida en la UE— así que escribe lo único que le sirve: **la estimación de la pérdida, que es un instrumento POLÍTICO, no de cumplimiento.** 🧪 **Falsador pre-registrado, y esta vez SIN usar estrellas (ver T90): si la Comisión publica el XSD de la declaración anual o una API del registro, debe aparecer en 6-12 meses al menos un cliente de presentación permisivo con historial de releases y más de un contribuyente. Si el esquema se publica y el cliente NO aparece, T87 es falso y la causa es otra.**

### T88 — **La colisión de acrónimo más cara que puede existir para una base de conocimiento de IA: el acrónimo del reglamento ES un módulo canónico de aprendizaje profundo, así que la colisión está DENTRO del dominio del instrumento.**

`CBAM` = **Convolutional Block Attention Module** (Woo et al., 2018). Medido: `CBAM` **1.968 / 64**, y **los doce primeros por estrellas —12.183 ★, 2.236 ★, 1.672 ★, 1.504 ★, 1.018 ★, 691 ★, 503 ★, 493 ★, 366 ★, 151 ★, 149 ★, 133 ★— son TODOS el bloque de atención.** El par del reglamento, `carbon border adjustment`, da **35 / 0** y su techo real es **13 ★**. Ruido/señal: **56×** por `total_count`, **64 / 0** por el filtro de estrellas.

**Esto es peor que las colisiones que esta KB ya tenía catalogadas, y se puede decir por qué.** `ADR` e `IMDG` colisionaban con **otros acrónimos**; `GREET` (energy 34) colisionaba con un **verbo inglés corriente**; `SEP`, con una preposición. **`CBAM` colisiona con el objeto de estudio de la propia KB.** Una base de conocimiento de agentes de IA que busca repositorios de IA tiene aquí su ceguera máxima: el colisionante no está en el idioma de la consulta, está en la MATERIA de la colección.

⇒ **Y la parte que cambia el método: LAS DOS FORMAS DE CONSULTA PIERDEN EN DIRECCIONES OPUESTAS.** La consulta por frase evita la colisión y **pierde los repos que sólo usan el acrónimo** — siete piezas reales, entre ellas **el único libro mayor del obligado del plano**, no aparecieron en ninguna de mis **14** sondas a `search/repositories` y se recuperaron sólo con un índice web general. ⚠️ **Pero ese índice de rescate devolvió además DOS repositorios que no existen** (`neod00/cbam-local-pwa` y `rishav161/CBAM`: HTTP 422 por `repo:` **y** 0 referencias por `ls-remote`, dos sondas de acuerdo) = **22 % de falsos positivos.** ⇒ **NINGUNO DE LOS DOS ÍNDICES, POR SÍ SOLO, ES UN CENSO. SE CRUZAN, Y CADA SLUG SE RESUELVE CON `ls-remote` ANTES DE ESCRIBIRLO.**

### T89 — **La primera MIT truncada de esta KB, y se cortó exactamente la mitad que protege al CONCEDENTE — lo que invierte el sentido del riesgo de licencia y exige un test de CONTENIDO, no de bytes.**

`Alpha-Park/…cbam-embedded-carbon-accounting-skill` tiene un `LICENSE` de **643 B** (`36caa28497d7`) titulado *«MIT License»*. Leído entero: conserva la concesión (`Permission is hereby granted` · `without restriction` · `sublicense`) y la condición de atribución (`The above copyright notice`), y **borra ENTERO el párrafo final**: `AS IS` **0** · `WITHOUT WARRANTY` **0** · `MERCHANTABILITY` **0** · `NONINFRINGEMENT` **0** · `LIABLE` **0**. Su hermana **de la misma cuenta** mide **1.138 B** y da **1 en los cinco**; el control `expressjs/express` (1.249 B) también.

**Por qué importa y en qué dirección.** Las truncaciones Apache de `T85` (9.717 · 10.284 · 10.758 B) suprimían el **APPENDIX**, que es una instrucción de aplicación, jurídicamente inerte. **Aquí lo suprimido es la exención de garantía y la limitación de responsabilidad: no recorta los derechos del receptor, recorta la PROTECCIÓN DE QUIEN CONCEDE.** Leído al pie de la letra es una concesión *más* amplia que MIT con una exposición abierta para el concedente. **Para un entregable el riesgo no es poder usarlo —se puede— sino RE-DISTRIBUIRLO ROTULADO «MIT» CUANDO NO LO ES.**

⇒ ***!!! INSTRUMENTO NUEVO, CUESTA UN `grep` SOBRE UN FICHERO YA DESCARGADO Y SIRVE PARA TODA LA FLOTA: HUELLA MIT DE CINCO MARCADORES — `AS IS` · `WITHOUT WARRANTY` · `MERCHANTABILITY` · `NONINFRINGEMENT` · `LIABLE`. Los cinco presentes = MIT entera. Cualquier cero = truncada, y CUÁL es cero dice QUÉ PARTE perdió protección. Generaliza el `grep -c APPENDIX` de `T85` de Apache a MIT y lo convierte en una huella de cinco bits !!!*** ⚠️ **Y obsérvese que aquí el umbral de bytes SÍ habría disparado (643 ≪ 1.062) mientras `T85` demostró que para Apache no dispara: el umbral es un detector que funciona a veces y el test de contenido funciona siempre. Úsese el segundo.** ⚠️ **`T85` tampoco explica este caso y no debe intentarlo: ningún nombre propio quita 419 B.**

### T90 — **El falsador pre-registrado de `T82` es INVÁLIDO por `T83`, y las dos se escribieron en el MISMO pase, una a pocos párrafos de la otra.**

El pase 40 registró este falsador de `T82`: *«un libro mayor del obligado, permisivo y >50 ★, en 12-24 meses mata la versión estructural de T82»*. **El mismo pase 40 publicó `T83`, que demostró con una granja de 57 repositorios —50 creados el mismo día, todos entre 35 y 54 ★— que las estrellas son FALSIFICABLES y concluyó: «el detector debe usar sólo recuento de repos, agrupamiento por `created_at` y banda de tamaño. NUNCA ★ NI LICENCIA.»**

**Un umbral de estrellas en un falsador es una condición que cualquiera puede comprar.** Y la medición de hoy lo hace urgente en vez de teórico: **el artefacto del falsador EXISTE.** [`kaimeter/kaimeter`](https://github.com/kaimeter/kaimeter) es un libro mayor del obligado, **Apache-2.0**, con registro por envío, vigilancia de la línea de 50 t y emisiones reales-o-por-defecto. Tiene **6 ★** y tres meses. ⇒ **Por la letra del falsador, `T82` sobrevive. Por su espíritu, no: hay una pieza permisiva EN EL LADO DEL DEBER, que es justo lo que `T82` decía que no aparecía.**

⇒ **RE-ESPECIFICACIÓN, y es la forma que deben tener todos los falsadores de esta flota: condiciones que no se pueden comprar.** `T82` quedará falsada cuando exista un libro mayor del obligado, permisivo, que **(a)** implemente la PRESENTACIÓN y no sólo el cálculo, **(b)** tenga historial de releases etiquetados y **(c)** más de un contribuyente distinto del dueño. **Ninguna de las tres se compra; una estrella sí.** 🔴 **Y la lección general, que vale más que el caso: AL CERRAR UN PASE, HAY QUE RELEER LOS FALSADORES PROPIOS CONTRA LAS TENDENCIAS PROPIAS DEL MISMO PASE. Esta contradicción vivió menos de 24 horas porque alguien la buscó; podía haber vivido un año.**

### T91 — **La frontera de la granja no es la credencial: es la COMPUTACIÓN PÚBLICA. Un deber con canal cerrado y fórmula abierta se farmea por la fórmula y se deja intacto por el canal.**

`T83` derivó esta predicción: *«la granja saturará los planos con PORTAL ABIERTO y estará AUSENTE de los planos TRAS CREDENCIAL (declaraciones fiscales, aduanas, DDS)»*. **CBAM es un plano tras credencial (UUM&DS). Medido hoy:**

- **`pipeworx-io`: 2.174 repos** (el pase 40 midió 2.173 hace 24 h — **+1/día, tasa confirmada**) y **`CBAM` = 0**. `carbon` 7, `customs` 3, `emissions` 5. **AUSENTE del plano por nombre: la predicción acierta.**
- **`Alpha-Park`: 2.116 repos y `CBAM` = 3** — y los tres son **cálculo**: `cbam-embedded-carbon-accounting-skill`, `cbam-tariff-calculator-skill`, `cross-border-cbam-default-values-gap-auditor-skill`. **`EUDR` = 0** en esta misma cuenta (no estaba en el plano del pase 40). `customs` 11, `tariff` 10. **PRESENTE en el plano, y cero clientes de presentación.**

⇒ **LAS DOS GRANJAS OBEDECEN LA MISMA LEY Y NO ES LA QUE SE ENUNCIÓ.** `pipeworx-io` envuelve endpoints públicos no autenticados: CBAM no tiene ninguno ⇒ 0. `Alpha-Park` genera una «skill» por cómputo público: la fórmula de emisiones implícitas, el recargo y los valores por defecto **están publicados** ⇒ 3. **La frontera no es la materia ni la credencial: es si el plano expone una COMPUTACIÓN PÚBLICA.** 🔵 **Y el corolario incómodo, que es el que hay que llevar a una propuesta: la oferta genuina de este plano está DEL MISMO LADO que la granja —el cálculo— porque es el único lado que se puede construir. La granja no está compitiendo con nadie: está ocupando el único espacio disponible.**

### T92 — **Tres casas, el mismo año, 36× de dispersión — y la etiqueta MÁS ANCHA da el número MÁS PEQUEÑO, que es la relación contraria a la que debería haber.**

| Fuente | Cifra | Etiqueta del objeto medido |
|---|---|---|
| **Mordor Intelligence** | **USD 4,18 Bn (2026)** → 8,94 Bn (2031), CAGR **16,44 %** | «software de cumplimiento CBAM» — **la etiqueta más ESTRECHA** |
| **Market Intelo** | **USD 1,8 Bn (2025)** → 8,2 Bn (2034), CAGR 18,5 % (software = 58,3 % ≈ 1,05 Bn) | «soluciones de cumplimiento CBAM» |
| **ResearchAndMarkets** (vía GlobeNewswire, 19-05-2026) | **USD 115 M (2026)** → 480 M (2032), CAGR **27 %** | «ecosistema CBAM»: **software + asesoría + verificación** — **la etiqueta más ANCHA** |

**36× entre la mayor y la menor, y la menor es la que incluye MÁS cosas.** La propia casa del extremo bajo admite que la categoría adyacente de software de contabilidad de carbono varía **más de diez veces** (**1,4 Bn - 22,5 Bn**) por definiciones de alcance inconsistentes.

⇒ **ESTA KB VENÍA RECHAZANDO CIFRAS POR AUSENCIA (diez pases) Y EL PASE 40 ACEPTÓ UNA DE FUENTE ÚNICA. ESTE PASE AÑADE UN TERCER MOTIVO DE RECHAZO, Y ES NUEVO: HAY TRES FUENTES, NO FALTAN DATOS, Y SON INUTILIZABLES PORQUE LA CIFRA ESTÁ ANTI-CORRELACIONADA CON SU PROPIA DEFINICIÓN.** 🔵 **Y hay una razón medible para desconfiar de las tres, que es mi lectura y la etiqueto como tal:** el paquete Ómnibus (**Reglamento (UE) 2025/2083**, publicado el 17-10-2025) sustituyó el umbral de 150 EUR por envío por un **umbral anual acumulado de 50 t por importador**, y los análisis de la Comisión citados estiman que eso **exime a ~90 % de los importadores** dejando fuera **≤1 %** de las emisiones implícitas. **El universo de compradores se redujo en torno a un 90 % DOS MESES Y MEDIO antes de que arrancara el régimen, y una proyección a 2031-2034 con CAGR del 16-18 % que atraviesa ese corte no parece haber re-basado.** ⇒ **Denominadores administrativos que SÍ se pueden usar en una conversación: 1-01-2026 · 30-09-2027 · 1-02-2027 · 50 t · tenencia trimestral 50 % · ~90 % exentos · ≤1 % de emisiones fuera.**

### T93 — **El compuesto con GUION es invisible al censo de frase con espacio, y esta KB lleva cuarenta pases censando virginidad con ese instrumento en doce industrias.**

**Medido sobre esta propia base de conocimiento, hoy:** `grep -rwF 'carbon accounting'` → **0**, mientras `carbon-accounting` → **3**. `grep -rwF 'carbon aware'` → **0**, mientras `carbon-aware` → **11**. **Catorce apariciones reales, en dos compuestos, declaradas inexistentes por el instrumento.** Una de ellas es una fila tabulada en `agents/top.md` (`Enterprise-DNA-OS/carbon-accounting-for-claude-code`): **el censo habría devuelto «cero limpio» sobre un término que la KB tiene TABULADO.**

⇒ **Es el tercer modo de fallo de la misma familia y conviene verlos juntos, porque la corrección es la misma línea de código:** `T182` de `energy` descubrió el **PLURAL** (`balance de masa` 0 / `balance de masas` 2); `N186` de `automotive` descubrió el **ROL ESTATUTARIO**; esto descubre el **GUION**. ⇒ ***!!! REGLA PARA TODO CENSO FUTURO DE CUALQUIER INDUSTRIA: UNA ANCLA DE DOS PALABRAS SE CENSA COMO `grep -rEi '<a>[ -]<b>'` O SE CENSAN AMBAS GRAFÍAS. UN CERO OBTENIDO CON `grep -rwF` SOBRE UNA FRASE CON ESPACIO NO ES UN CERO: ES UN CERO CONDICIONADO A UNA CONVENCIÓN TIPOGRÁFICA QUE EL AUTOR DEL REPO NO SABÍA QUE DEBÍA SEGUIR !!!*** 🟡 **Nota honesta: esto no invalida el censo de virginidad de ESTE pase, porque las quince anclas CBAM dieron cero en ambas grafías y lo comprobé; pero no sé cuántos ceros de los pases 1-40 de las doce KBs son de esta clase, y no lo voy a afirmar sin medirlo.**

## Cuadragesimosegundo pase — 2026-12-07 — tendencias 94-100: el año en que la pregunta dejó de ser **«¿y si el CANAL del deber no se puede programar en absoluto?»** y pasó a ser **«¿y si el deber obliga al artefacto a saber QUIÉN PREGUNTA?»**

### T94 — **PUERTA 16, LA PUERTA DEL DESTINATARIO ESCALONADO: cuando la salida de un deber es una EMISIÓN ABIERTA cuyo contenido está ESCALONADO POR ROL, la capa abierta no aterriza en el transporte (Puerta 14) ni en el formato (Puerta 15), sino en el SUSTRATO SIN ROLES — y su tamaño es INVERSAMENTE PROPORCIONAL A LA SEMÁNTICA DE ROL que el artefacto debe cargar.**

**El plano.** El DPP del **ESPR, Reglamento (UE) 2024/1781** es una emisión abierta en el sentido de la Puerta 14: el portador de datos (QR/NFC) va impreso en el producto y **cualquiera puede escanearlo**. Pero su contenido **no es el mismo para todos**: el ESPR escalona la información entre **público**, **operadores económicos** y **autoridades**. Es simultáneamente un caso de Puerta 14 (emisión) y de Puerta 15 (permisos).

**Predicción pre-registrada antes de medir, derivada de las dos puertas heredadas:** *«la capa abierta se PARTIRÁ — el portador tendrá estrellas y la capa de permisos será ≈0»*. **Medido hoy, y el resultado es más fuerte que la predicción: no se parte en dos, forma un GRADIENTE MONÓTONO.**

| Capa | Semántica de rol | Repos | Techo |
|---|---|---|---|
| Contenedor AAS | **ninguna** | 198 | **139★** |
| Portador GS1 Digital Link | sólo identidad | 101 | 69★ |
| Evento EPCIS | identidad + tiempo | 271 | 51★ |
| **El pasaporte del deber** | **público / operador / autoridad** | 429 | **50★** |
| Administrador de permisos | **sólo rol** | **0** | — |

⇒ ***!!! Y LA FRESCURA SIGUE EL MISMO GRADIENTE, QUE ES LA PARTE DATABLE: `eclipse-tractusx/digital-product-pass` (50★, Apache-2.0), la referencia mundial del artefacto del deber, NO RECIBE PUSH DESDE EL 2025-09-18 —quince meses—, mientras el contenedor que tiene debajo recibió commits HOY: `basyx-java-server-sdk` (84★) y `FAAAST-Service` (94★), ambos 2026-12-07. LA CAPA DEL DEBER SE CONGELÓ MIENTRAS SU SUSTRATO ACELERABA !!!***

🔵 **Y esto UNIFICA la Puerta 15 de `energy` con la 16, que es lo que las vuelve una herramienta y no dos anécdotas.** La Puerta 15 contaba **saltos institucionales para revocar**; la 16 cuenta **roles que el artefacto debe distinguir**. **Las dos miden lo mismo por debajo: cuánta COMPLEJIDAD INSTITUCIONAL está embutida en el artefacto.** Y en dos industrias distintas el resultado es el mismo: **esa complejidad predice la AUSENCIA de código abierto mejor que la fecha del deber, mejor que la licencia y mejor que las estrellas.** El `Permission Administrator` del Reg (UE) 2023/1162 dio **0 repositorios en el mundo** en `energy`; `digital product passport authority` da **0** aquí.

**Falsador pre-registrado, y con las condiciones NO COMPRABLES que exige `T90`:** `T94` quedará falsada si aparece una implementación abierta del nivel **autoridad** u **operador económico** del DPP que **(a)** implemente el control de acceso por rol y no sólo el nivel público, **(b)** tenga historial de *releases* etiquetados y **(c)** más de un contribuyente distinto del dueño. **Ninguna de las tres es comprable con estrellas.**

### T95 — **`DPP` es el acrónimo MÁS POLISÉMICO que esta KB ha medido: SIETE significados, los SEIS primeros por estrellas son todos distintos, y ninguno es el del deber.**

`dpp` da **6.284** repositorios. Los seis primeros por estrellas, atribuidos uno por uno: **`brainboxdotcc/DPP` 1.402★** = biblioteca C++ de la API de Discord · **`irom-princeton/dppo` 883★** = *Diffusion Policy Policy Optimization* · **`manhofer/Line3Dpp` 485★** = *Line3D++*, visión estéreo multi-vista · **`s0ftcli67/canon-dpp-express-pro` 331★** = *Canon Digital Photo Professional* · **`atilaneves/dpp` 245★** = incluir cabeceras C en D · **`guilgautier/DPPy` 240★** = *Determinantal Point Processes*. **Y el séptimo significado estaba DENTRO DE ESTA KB: las 4 apariciones previas de `DPP` eran `DPP/AMWA` = *Digital Production Partnership*, el organismo de estándares de BROADCAST.**

⇒ **Esto agrava `T88` en vez de repetirla, y por una razón de método:** `CBAM` colisionaba con **un** objeto (el bloque de atención convolucional) y esta KB lo catalogó como «la colisión más cara posible» porque caía **dentro del dominio de la IA**. **`DPP` colisiona con SEIS objetos, y uno de ellos —`DPPO`, optimización de políticas de difusión— vuelve a caer dentro del dominio de la IA.** ⇒ 🟢 **REGLA: un acrónimo de tres letras NO ES UN INSTRUMENTO DE CENSO, en ninguna industria. La frase entrecomillada con `in:name,description` es el único censo válido del plano: `"digital product passport" in:name,description` → 429 con techo real 50★, frente a 6.284 con techo 1.402★ de ruido.**

### T96 — **La colisión semánticamente ADYACENTE: `passport` es una biblioteca de AUTENTICACIÓN, así que el término del artefacto colisiona exactamente con la capa que yo estaba intentando censar.**

`product passport` da **681** y su top por estrellas mezcla basura (`bug-free-memory` 39★, `108api` 38★, `agreement` 29★). Peor: **`passport role based access` da 100 y sus seis primeros son plantillas de autenticación de Node/NestJS que usan `Passport.js`** (`trulymittal/role-based-access-control` 51★, `nestjs-auth-rbac-starter` 29★…).

⇒ ***!!! ES UN MODO DE FALLO NUEVO Y PEOR QUE `T88`/`T95`, Y CONVIENE NOMBRARLO: en `CBAM` y en `DPP` el homónimo pertenecía a OTRO dominio, así que un humano lo descarta de un vistazo. AQUÍ EL HOMÓNIMO ES UNA BIBLIOTECA DE AUTENTICACIÓN Y LA CAPA QUE YO CENSABA ERA LA DE PERMISOS: el ruido es INDISTINGUIBLE DE LA SEÑAL POR TEMA, no sólo por nombre. Un censo de «permisos del pasaporte» devuelve middleware de login y PARECE un resultado correcto !!!***

🟢 **La salida, y es la que usé:** censar la capa de permisos **por el ROL ESTATUTARIO** y no por el artefacto — `digital product passport authority` → **0**, `product passport access control` → **3**. **Es `N186` de `automotive` (el rol estatutario) aplicado como ANTÍDOTO de una colisión, no como descubrimiento. Tercer uso del mismo instrumento en tres industrias.**

### T97 — **EL SEXTO MARCADOR: la huella MIT de cinco marcadores que `T89` publicó hace un pase DEJA PASAR LIMPIA una MIT truncada por ARRIBA — y lo que se borró es el REFERENTE DEL ÚNICO DEBER DEL LICENCIATARIO.**

[`eclipse-basyx/basyx-java-server-sdk`](https://github.com/eclipse-basyx/basyx-java-server-sdk) (**84★**, Eclipse Foundation, push **2026-12-07**): `LICENSE` de **1.025 B** / `63b46105f769`. **Los cinco marcadores de `T89` están los cinco presentes:** `AS IS` 1 · `WITHOUT WARRANTY` 1 · `MERCHANTABILITY` 1 · `NONINFRINGEMENT` 1 · `LIABLE` 1 ⇒ **la huella de `T89` lo declara «MIT entera».** Pero el fichero **empieza literalmente en `Permission is hereby granted`**: **no tiene línea de título `MIT License` y NO TIENE LÍNEA `Copyright (c) <año> <titular>`.** Las dos únicas líneas con «copyright» son la condición (*«The above copyright notice… shall be included in all copies»*) y el párrafo de garantía.

⇒ ***!!! LA CONSECUENCIA JURÍDICA ES EXACTAMENTE LA INVERSA DE `T89`, Y POR ESO HACEN PAREJA: `T89` borró la PROTECCIÓN DEL CONCEDENTE y conservó el deber. AQUÍ SE CONSERVA LA PROTECCIÓN Y SE BORRA EL REFERENTE DEL DEBER: la licencia ordena reproducir «el aviso de copyright de arriba» Y ARRIBA NO HAY NINGUNO. La única obligación que MIT impone al licenciatario es INEJECUTABLE TAL COMO ESTÁ ESCRITA !!!***

🟢 **INSTRUMENTO CORREGIDO, CUESTA UN `grep` MÁS Y SIRVE PARA TODA LA FLOTA — HUELLA MIT DE SEIS MARCADORES:** los cinco de `T89` **más `Copyright`** como ancla de atribución. **Seis presentes = MIT entera. Cinco + copyright ausente = truncada POR ARRIBA (deber sin referente). Cinco ausentes + copyright presente = truncada POR ABAJO (concedente sin protección), que es `T89`.**

★★ **Y el control es el más limpio que esta KB ha podido construir: MISMA ORGANIZACIÓN, MISMO PROYECTO, MISMO MES.** `eclipse-basyx/basyx-python-sdk` (**1.087 B** / `44b523c99a9f`) tiene título, `Copyright` **3** y los cinco marcadores ⇒ **MIT entera**. Dos SDK hermanos del mismo proyecto Eclipse, uno entero y el otro truncado. **No es una granja ni un repo descuidado: es un proyecto de fundación con 84 estrellas y commits de hoy.**

### T98 — **El hash canónico de Apache-2.0 queda FIJADO a través de DOS INDUSTRIAS, y la banda CC-BY-4.0 se caracteriza por primera vez.**

**El cuerpo canónico de Apache-2.0 es 11.357 B / `c71d239df917`**, y este pase lo encuentra en **`gs1/GS1_DigitalLink_Resolver_CE`** y **`FraunhoferIOSB/FAAAST-Service`** — los mismos 11.357 B / `c71d239df917` que `energy` (p1076) leyó en `GreenButtonAlliance/OpenESPI-GreenButton-Java`. **Tres repos, dos industrias, un hash: ya no es una coincidencia de longitud, es una referencia reutilizable.**

**Y las desviaciones, todas con `APPENDIX` medido:** `openepcis/openepcis-dpp-ready` **10.758 B** / `517c707d9703` con **`APPENDIX`=0** ⇒ **segunda aparición de una longitud YA CATALOGADA por `T85`**, lo que confirma que las truncaciones Apache son **reproducibles**, no aleatorias · `eclipse-tractusx/digital-product-pass` **11.505 B** `APPENDIX`=1 (entera + 148 B de boilerplate rellenado) · `JaewookByun/epcis` **11.348 B** `APPENDIX`=1 (**nueve bytes por debajo del canónico y CON apéndice** ⇒ variante, no truncación) · `family-labs/agent-dpp-verification-study` **11.048 B** `7cfd738c53d6` (longitud nueva).

★ **Primera caracterización de la banda CC-BY-4.0 en esta KB, y repite el patrón:** `admin-shell-io/aas-specs-metamodel` **18.651 B** / `0caef66f639a` frente a `quantitychars/passportAI` **18.656 B** / `9e5f1b3c610b` — **cinco bytes de diferencia, hashes distintos.** **Séptima confirmación de que la longitud es una CLASE y sólo `sha256` es una IDENTIDAD.** MIT leídas este pase, **siete longitudes distintas**: 1.025 (truncada) · 1.063 · 1.066 · 1.070 · 1.071 · 1.080 · 1.087.

### T99 — **El único deber DPP CON FECHA FIRME tiene su modelo de datos de referencia SIN LICENCIA — y es el artefacto más puntuado del plano.**

De todo el ESPR, **lo único con fecha dura es el pasaporte de baterías: 18-02-2027** ⚠️(fuente secundaria, ver `1077-G1`). Y el modelo de datos de referencia de ese pasaporte, [`batterypass/BatteryPassDataModel`](https://github.com/batterypass/BatteryPassDataModel) del **Battery Pass Project**, con **71★** —**más que el visor de Eclipse, más que cualquier otra pieza específica del deber**— **no tiene fichero de licencia: 0 de 10 sondas** (`LICENSE`, `.txt`, `.md`, `COPYING`, `COPYING.txt` × `main`/`master`).

⇒ **La figura completa del plano, dicha en una línea: el deber con fecha tiene su modelo SIN licencia (71★), su visor de referencia CONGELADO quince meses (50★, Apache), su única plataforma viva en AGPL-3.0 (36★) y su metamodelo contenedor bajo licencia de CONTENIDO (78★, CC-BY-4.0).** 🔴 **Las cuatro piezas más puntuadas del plano tienen, cada una, un problema DISTINTO de licencia. No es un caso: es la estructura del plano.**

### T100 — **La predicción de granja de `T91` se cumple por AUSENCIA DE CÓMPUTO PÚBLICO, y una de las dos granjas dejó de crecer.**

`T91` sostuvo que la frontera de la granja no es la credencial sino **si el plano expone un CÓMPUTO PÚBLICO**. **El DPP no expone ninguno: no hay fórmula —hay un portador, un registro y un esquema—.** Predicción: granjas ≈ ausentes. **Medido hoy:**

- **`pipeworx-io`: 2.175 repos** (el pase 41 midió 2.174 hace 24 h ⇒ **+1/día confirmado por TERCER día consecutivo**), `ecodesign` **0**, `passport` 1, `traceability` 3.
- **`Alpha-Park`: 2.116 repos — EXACTAMENTE LOS MISMOS que midió el pase 41 hace 24 h** ⇒ ⚠️ **su tasa NO es constante, al contrario que la de `pipeworx-io`. Una granja parada 24 h es un dato nuevo: el detector de `T83` no debe asumir crecimiento continuo.** `ecodesign` **0**, `passport` 2, `traceability` 8.

⇒ **`T91` acierta: sin cómputo público no hay granja, y el plano del DPP está limpio de ellas.** 🔵 **Pero el corolario no es tranquilizador: el espacio está libre y NADIE lo ha ocupado — ni granjas ni proveedores ni fundaciones. 429 repositorios, techo 50★ y la referencia muerta, a catorce meses de la primera fecha firme.**

## Puerta 17 — la tendencia de la REVOCACIÓN (pase 43, 2026-12-07)

### El hallazgo que estructura el plano: el deber de revocar existe en las cuatro regiones y CASI NINGUNA norma pone el plazo

**Esto lo fui a verificar esperando encontrar un plazo y no lo hay. El resultado negativo es el hallazgo.**

- 🇺🇸 **NIST SP 800-53 PS-4 (*Personnel Termination*)** obliga a deshabilitar el acceso **«within [Assignment: organization-defined time period]»** — es decir, **el plazo lo pone la propia organización**. El control cubre además revocar autenticadores, entrevista de salida, recuperación de propiedad y retención del acceso a sistemas que el individuo controlaba.
- 🇺🇸 **HIPAA §164.308(a)(3)(ii)(C)** (*termination procedures*) es una especificación de implementación **«addressable», NO «required»**, y **no fija ninguna cuenta de horas**. El crosswalk de **NIST SP 800-66 Rev. 1** la mapea a **PS-1, PS-4 y PS-5**.
- 🇦🇺 **APRA CPS 234**: las fuentes (todas **secundarias**: guías de consultoría y de fabricante) hablan de retirar el acceso **«promptly»** / **«immediately»** al cambiar de rol o salir. **No pude leer el texto del estándar en este pase.** Y **CPG 234 es guía, no exigible** — aunque en la práctica APRA la ha usado como referencia en sus evaluaciones tripartitas. CPS 234 **alcanza también a los activos de información gestionados por terceros**, no sólo al personal interno.
- ⚠️ **Lo que circula como «24 horas» NO está en ninguna norma.** Lo busqué expresamente: los números que aparecen son **ejemplos de práctica**, no requisitos (una guía sugiere deshabilitar la cuenta de directorio en **1 hora**; una referencia de SPARTA llega a poner **3 minutos** como requisito de muestra). **Citarlos como obligación sería inventar.**

⇒ **La consecuencia, y es la tesis vendible del pase:** si el regulador no pone el plazo, **el plazo que la empresa se pone a sí misma ES el artefacto de cumplimiento** — y entonces hay que poder **demostrarlo**. Un `PATCH active:false` en el directorio no demuestra nada sobre lo que pasó con los tokens ya emitidos. **Un flujo de eventos `session-revoked` con sello de tiempo sí.** La norma técnica llega justo cuando la norma jurídica delega el plazo.

### La Puerta 17: estado vs. señal

> **SCIM (RFC 7644) transporta ESTADO. CAEP 1.0 transporta SEÑAL.**
> Un `PATCH active:false` dice «este humano ya no vale» al IdP. **No mata un access token vivo, ni una sesión de SaaS de 30 días, ni un agente en vuelo con credenciales heredadas de su dueño.**

Y hay un puente que esta KB no tenía nombrado: **SCIM Events**, que el README de [`easyssf-java`](https://github.com/easyssf/easyssf-java) atribuye a **RFC 9967**, lleva los eventos `activate`, `deactivate`, `delete`, *feed add/remove* y *provisioning create/patch/put* **como SEÑALES sobre SET**, no como CRUD de directorio. ⚠️ **El texto del RFC 9967 no se pudo leer en este pase: `rfc-editor.org` da `getaddrinfo ENOTFOUND` (está fuera de los dominios de red permitidos de la sesión), igual que `openid.net`.** Queda declarado como atribución de README, **no como lectura de primario**.

**Los 8 tipos de evento CAEP 1.0** (leídos del primario vía espejo GitHub, `CAEP_1.0/openid-caep-1_0.md`, metadato `date: 2025-08-29`): `session-revoked`, `token-claims-change`, `credential-change`, `assurance-level-change`, `device-compliance-change`, `session-established`, `session-presented`, `risk-level-change`. ⚠️ **El documento no dice de qué tipo es: su sección *Notices* cubre a la vez borrador, Final Specification y erratas.** La aprobación como Final el **2025-09-02** es **secundaria**.

### Lo que se mueve, con fecha

- **1.1 en vuelo con el 1.0 sin transmisor abierto.** La raíz de [`openid/sharedsignals`](https://github.com/openid/sharedsignals) ya trae `CAEP_1.1` y `SSF_1.1`.
- **El perfil de interoperabilidad es lo único que falta y es lo que más importa:** *CAEP Interoperability Profile 1.0* sigue en **`draft 01`, fechado 2026-07-21** (secundaria), en revisión pública para Final. ⇒ **Hay norma final (CAEP 1.0) y no hay garantía de que dos implementaciones se entiendan.** Para un integrador esto es lo contrario de un detalle.
- **Diciembre de 2026: la familia `easyssf` empuja en 5 lenguajes** (3 de ellos el 2026-12-07) con **Apache-2.0** y **4 de 5 a cero estrellas**, y **archiva su extensión de Quarkus** (2026-11-03). Ritmo de autor único, no de comunidad.

### El puente con la tendencia que esta KB ya venía siguiendo: el agente como sujeto a revocar

La tendencia dominante de 2026 en enterprise es agéntica — **Gartner citado como que el 40 % de las aplicaciones empresariales llevarán agentes embebidos a finales de 2026, desde menos del 5 % en 2025**; Menlo Ventures estima **176.800 M USD de gasto en despliegue de IA empresarial a septiembre de 2026, ×5,4 interanual**. Y a la vez **IBM (2026-10-14) mide que sólo el 37 % de los ejecutivos de EMEA cree que su gobierno aguanta la IA agéntica.**

⇒ **Puesto sobre la Puerta 17, eso significa una cosa concreta:** se están desplegando agentes con credenciales delegadas **en una capa de identidad que no sabe revocar**. Lo que esta KB midió hoy —**9.700★ en herramientas para *no tener que* revocar frente a 38★ en implementaciones que revocan de verdad**— no es una curiosidad de ecosistema: **es la deuda técnica que la ola agéntica va a cobrar en 2027.**

⚠️ **Dato de adopción que NO uso para decidir nada, y digo por qué:** las cifras de «agentes en producción» de 2026 son irreconciliables entre sí (una encuesta citada con >120.000 respondientes da **8,6 %**; otro informe da **45 %**). **Muestras y definiciones distintas; no promedio fuentes que no miden lo mismo.**

## Puerta 18 — la tendencia del DEBER QUE OBLIGA AL PRODUCTOR (pase 44, 2026-12-07) — tendencias 101-106: el año en que la pregunta dejó de ser **«¿quién revoca el acceso, y en cuánto tiempo?»** y pasó a ser **«¿y si el sujeto obligado no es mi cliente, sino YO, por haberle escrito el programa?»**

> **Nota de numeración:** el pase 43 introdujo subsecciones sin numerar bajo `## Puerta 17`. Este pase **restaura la secuencia numerada** (el máximo previo era **100**, del pase 42) y sigue usando el encabezado de puerta. Las tendencias de este pase son **101-106** y se grepan con `^### Tendencia [0-9]+`.

### Tendencia 101 — El sujeto obligado se desplazó del que USA el software al que lo ESCRIBE, y los dos relojes ya divergen tres años

**El hecho, y es el que estructura el plano.** En España la obligación de los **productores y comercializadores** de sistemas informáticos de facturación venció el **29 de julio de 2025** — nueve meses después de la entrada en vigor de la **Orden HAC/1177/2024**. La obligación de los **usuarios** se ha aplazado **tres veces**:

| Norma | Obligación del USUARIO | Obligación del PRODUCTOR |
|---|---|---|
| RD 1007/2023 + Orden HAC/1177/2024 | — | **2025-07-29** |
| **RD 254/2025** (de 1 de abril) | 2026-01-01 sociedades / 2026-07-01 resto | sin cambio |
| **RDL 15/2025** | 2027-01-01 sociedades / 2027-07-01 resto | **sin cambio** |
| **RDL 43/2026** (BOE de 2026-11-25) | **2028-10-06, para todos** | **sin cambio** |

⇒ **La brecha entre los dos deberes es hoy de 3 años y 2 meses, y se ha ensanchado en cada aplazamiento.** 🟢 **Y la consecuencia comercial es la que nadie está diciendo: el proveedor de software español lleva 16 MESES en incumplimiento potencial mientras su cliente lee en la prensa que «Verifactu se aplazó».** El aplazamiento que todo el mercado celebró **no era el suyo**.

★★★ **Y el multiplicador: la AEAT extiende la declaración responsable al AUTODESARROLLO — si el sistema es propio o a medida, el usuario actúa como productor.** Para una consultora esto invierte la relación: **entregar un sistema de facturación a medida transfiere el deber a quien lo construyó.** Confirmación primaria del plazo del usuario leída en la propia AEAT (`disposición final primera del RDL 43/2026`: los obligados *«deberán tener adaptados sus SIF antes del 6 de octubre de 2028»*); el plazo del productor, en **fuentes secundarias concordantes** (ver `1078-G2`).

### Tendencia 102 — Puerta 18: la capa abierta cubre toda FUNCIÓN y ningún ESTADO, y el cociente es 953×

**Medido, no supuesto.** Capa del FORMATO (lo que la norma *especifica*): `CFDI` **1.552** · `Factur-X` **780** · `verifactu` **390** · `NFe` **137** = **2.859**. Capa de la ACREDITACIÓN (lo que la norma *confiere*), siete términos en cinco jurisdicciones: `declaracion responsable software` **1** · `proveedor autorizado certificacion` **1** · `plateforme dematerialisation partenaire` **1** · `homologacion controlador fiscal` **0** · `software facturacion autorizado SII` **0** · `immatriculation DGFiP` **0** · `TSE Zertifizierung Kasse` **0** = **3**. **Cociente 953×.**

★★★ **Lo decisivo es la atribución de los tres, porque ninguno ES una acreditación: `xkproject/HistoricoDeclaracionesResponsables` la REGISTRA, `Kinedu/cfdi-pac` la CONSUME, `Tevasoft/pa-connect` la SIMULA.** Tres jurisdicciones, tres mecanismos legales distintos, tres repositorios, y **las tres únicas relaciones posibles con un estatuto que no se puede tener**. Nadie coordinó eso: es estructural.

🟢 **ENUNCIADO DE LA PUERTA 18, Y ES EL QUE SE HEREDA: el código abierto implementa cualquier FUNCIÓN que una norma especifique y no puede sostener ningún ESTADO que una norma confiera. La frontera de la capa abierta no es la licencia (Puerta 14), ni el consentimiento (Puerta 15), ni el número de saltos de la revocación (Puerta 17): es si lo que la ley exige es algo que un repositorio puede SER.** Un estatuto no se bifurca.

⇒ **REGLA DE ALCANCE, y sustituye a la pregunta habitual:** no se pregunte *«¿hay código abierto para esto?»*. Pregúntese **«¿lo que la norma exige es una FUNCIÓN o un ESTADO?»**. Si es función, el código existe y es gratis — no se cobre por escribirlo. Si es estado, **no existe y no puede existir** — y ahí está todo el margen.

### Tendencia 103 — Seis formas de cerrar el mismo deber, y la de Norteamérica va en sentido contrario

El mismo deber —*que el programa que emite facturas sea inalterable y acreditable*— se cierra de **seis maneras distintas**, y el precio de admisión varía de **0 €** a **10 millones de pesos**:

1. **AUTODECLARACIÓN** (España): el productor redacta una *declaración responsable*. Coste 0. **La capa abierta responde: 390 repos.**
2. **CERTIFICACIÓN DE UN MÓDULO SEPARADO** (Alemania): se certifica la **TSE** contra **BSI TR-03153**; ★★ **el software de caja NO recibe certificación oficial alguna — el propio BSI no lo certifica**, sólo debe cumplir AO, KassenSichV y GoBD. Certificado ~8 años, caduca. **Censo: `kassensichv` 22, `TR-03153` 3.**
3. **PRESTADOR ACREDITADO** (Austria, RKSV): y el acreditado publica **su interfaz** en MIT (`A-Trust/RKSV`).
4. **INMATRICULACIÓN DEL OPERADOR** (Francia): *Plateforme Agréée* (ex-PDP) inmatriculada por la DGFiP, con pruebas de interoperabilidad. **≈155 PA a 2026-10-13.** Recepción obligatoria **desde 2026-09-01**; emisión y *e-reporting* para PyME y microempresa **2027-09-01**.
5. **AUTORIZACIÓN DEL PROVEEDOR CON PISO DE CAPITAL** (México, PAC): requisitos del **Anexo 1-A de la RMF**, opinión de cumplimiento positiva, **capital social ≥ 10 M MXN** ⚠️(secundaria), vigencia **2 ejercicios** renovable (reglas 2.7.2.3 / 2.7.2.4 RMF 2026), **obligación de ofrecer una app de CFDI gratuita**, aviso de cese con **30 días** de antelación, **y revocaciones del SAT en julio de 2026**.
6. ★★★ **CERTIFICACIÓN QUE PAGA EL ESTADO** (EE. UU., SST *Certified Service Provider*): **24 estados miembros a octubre de 2026** (23 plenos + Tennessee asociado) **y los estados pagan al CSP** por el cálculo y la presentación del vendedor cualificado.

🔴 **LA INVERSIÓN, Y ES EL HALLAZGO REGIONAL DEL PASE: en cinco de las seis formas el productor PAGA por ser admitido; en la sexta el ESTADO PAGA AL ADMITIDO.** Norteamérica, que en este plano no tiene deber federal de formato y parecía el hueco, resulta ser **la única jurisdicción medida donde la acreditación es una línea de ingreso.** ⇒ **El «hueco» de Norteamérica era un error de pregunta: se buscaba un DEBER y lo que hay es un MERCADO.**

### Tendencia 104 — LATAM lidera la capa agéntica de este plano por 18,5×, y es la primera vez en esta KB

**Techo agéntico por región, medido:** LATAM **278★** (`codespar/mcp-dev-latam`, **MIT**, servidores MCP de comercio latinoamericano: Pix, NF-e, banca, fiscal) · EMEA **15★** (`Frihet-io/frihet-mcp`, MIT, empujado el día de este pase) · APAC **1★** (`jinny-han/mcp-korea-fiscal`, MIT, **y es de datos fiscales públicos, no de acreditación**) · Norteamérica **0** en la capa del deber.

**18,5× a favor de LATAM.** ⇒ 🟢 **Y la explicación no es madurez de IA, es madurez del DEBER: LATAM lleva veinte años con factura electrónica obligatoria y documentos fiscales estructurados, de modo que ya existía el sustrato que un agente puede leer. EMEA está construyendo ahora el sustrato que LATAM da por hecho.** Esto **invierte el patrón habitual de esta flota**, en el que LATAM es el hueco declarado. Aquí LATAM es la referencia y EMEA el rezagado — y el calendario lo confirma: Brasil está en **año de prueba** (CBS **0,9 %** / IBS **0,1 %**, sin recaudación efectiva para quien cumple las obligaciones accesorias) mientras España aplaza al **2028-10-06**.

### Tendencia 105 — El escáner de licencias se equivoca en los dos sentidos, y los dos errores tienen signo opuesto

**Dos hallazgos del mismo pase que se cierran mutuamente.**

- **Falso RECHAZO:** `gflohr/e-invoice-eu` (394★, tercero del plano) es **WTFPL v2** (654 B / `f38cd98c1bf7`). Concede **más** que MIT y es **inutilizable en compras**: sin aprobación OSI, **sin cláusula de exclusión de garantía**, sin concesión de patente, y GitHub la informa `NOASSERTION` ⇒ el build se detiene. **394★ de código conforme a EN 16931 descartados por REDACCIÓN, no por derechos.**
- **Falso PERMISO:** la regla `1075-R1` de esta flota (CC-BY-NC y Fair Source sobre código) describe el error contrario: el escáner las cuenta como «con licencia» y **el build pasa**.
- **Y el caso que engaña al que SÍ lee:** `ArceeDev/verifactu-mcp` es **Business Source License 1.1** y **su cuerpo contiene las palabras «Apache License»**, porque la BSL nombra dentro de sí la licencia en la que se convertirá en su *Change Date*. Un `grep` de familia sobre el cuerpo clasifica al revés.

⇒ 🟢 **`1078-R5`: `license.spdx_id` falla en AMBAS direcciones con signos opuestos, y leer el cuerpo con `grep` de familia introduce un TERCER error. Sólo valen los PARÁMETROS leídos.** ★★ **Octava forma de la taxonomía: MIDE (*METERS*) — el permiso condicionado a que el tráfico pase por la pasarela del licenciante. Taxonomía completa: CONCEDE · APUNTA · COMPLEMENTA · PROHÍBE · NOMBRA · DESENCAJA · TOPA · MIDE.** La forma MIDE es además un problema de **confidencialidad antes que de licencia**: un agente fiscal cuyo tráfico atraviesa infraestructura de un tercero expone datos del cliente.

### Tendencia 106 — Donde el deber obliga al programa, el copyleft se concentra en el producto y lo permisivo en el cálculo

**El patrón, con la frontera medida con precisión en España:** lo que **remite a la AEAT** es AGPL (`mdiago/VeriFactu` 341★; `invopop/gobl.es.verifactu`, ambos **34.523 B / `8486a10c4393`** idénticos byte a byte). Lo que **calcula la huella y valida el XML** es MIT (`josemmo/Verifactu-PHP` 112★; `ldiazcuadrado/verifactu-python`). **La licencia no sigue la dificultad técnica: sigue la presencia de PRODUCTO.**

⇒ **Confirmación directa de `T212` de `energy-kb` en una industria distinta: lo que se licencia contra el comercio es lo que tiene USUARIOS, no lo que tiene valor técnico.** Y el corolario de compra es el mismo que `energy-kb` llamó *«tomar del medio de la distribución»*: el conjunto permisivo del plano suma **1.091★** en cuatro jurisdicciones sin un solo copyleft.

🟢 **Dato de continuidad entre industrias, el primero de la flota: `emiliopm/verifactu` lleva Apache-2.0 de 11.357 B / `c71d239df917`, el MISMO hash que `GreenButtonAlliance/OpenESPI-GreenButton-Java` del pase 36 de `energy-kb`.** El Apache canónico queda fijado con **dos testigos en dos industrias**. Úsese como patrón de referencia en lugar de volver a deducirlo.

## Puerta 19 — la tendencia del DEBER CON RELOJ (pase 45, 2026-12-08) — tendencias 107-112: el año en que la pregunta dejó de ser **«¿qué hay que declarar?»** y pasó a ser **«¿desde cuándo cuenta el plazo, y quién lo prueba?»**

> **Nota de numeración:** el máximo definido en este fichero era `Tendencia 106` (pase 44). Este pase continúa la secuencia numerada en **107-112**, sin reiniciar.

### Tendencia 107 — El mismo incidente, la misma empresa, y un plazo que va de 1 hora a 30 días: un factor de 720

**Medido régimen a régimen en este pase, y es la tendencia que ordena todo el plano:**

| Plazo del primer aviso | Régimen | Región | ¿En vigor? |
|---|---|---|---|
| **1 hora** | MAS TRM (entidades financieras, Singapur) | APAC | sí |
| **2 horas** | Cybersecurity Act 2018, titulares de CII (Singapur) | APAC | sí |
| **3 horas** | Ley 21.663 art. 9, alerta temprana a la ANCI (Chile) | **LATAM** | sí, desde 2025-03-01 |
| **6 horas** | Directions de CERT-In (India) | APAC | sí, desde 2022 |
| **12 horas** | SOCI s30BC, impacto significativo (Australia) | APAC | sí |
| **24 horas** | **CRA art. 14** *early warning* (UE) | EMEA | **sí, desde 2026-09-11** |
| **24 horas** | NIS2 art. 23 *early warning* (UE) | EMEA | sí; **24 de 27 Estados transpuestos** |
| **24 horas** | Cyber Security and Resilience Bill (Reino Unido) | EMEA | **NO: en los Lores** |
| **72 horas** | Cyber Security Act 2024 s27, pago de rescate (Australia) | APAC | sí, desde 2025-05-30 |
| **72 horas** | **CIRCIA** (EE. UU.) | **NA** | **NO: regla final en la OMB** |
| **3 días hábiles** | Res. CD/ANPD 15/2024 (Brasil) | **LATAM** | sí |
| **4 días hábiles** | SEC Item 1.05, Form 8-K (EE. UU.) | NA | sí |
| **«promptly» + 30 días** | Act 42/2025, defensa cibernética activa (Japón) | APAC | **sí, desde 2026-10-01, y SIN reloj en horas** |

⇒ **Un grupo multinacional con operación en Singapur, Chile, India, la UE y Brasil tiene CINCO relojes distintos corriendo sobre UN MISMO HECHO, y el más corto vence antes de que el comité de crisis se haya reunido.** La consecuencia de diseño es que **no se puede construir «un proceso de notificación»: hay que construir un RESOLUTOR de plazos parametrizado**, y por eso la `Receta 124` de este pase es exactamente eso, ejecutada contra los trece regímenes.

### Tendencia 108 — Lo que las cuatro regiones comparten no es el plazo: es que el reloj arranca en la CONSCIENCIA, y nadie obliga a sellarla

**Las trece normas difieren en todo —horas, destinatario, umbral, sanción— y coinciden en una sola cosa:** el plazo se cuenta **desde que el obligado tuvo conocimiento**, no desde que el hecho ocurrió. CERT-In lo dice expresamente (*«within six hours of becoming aware»*, no de completar la investigación); el CRA art. 14 lo dice (*«within 24 hours of becoming aware»*); la ANPD cuenta desde que el controlador sabe que el incidente afectó a datos personales; la ley japonesa arranca en *«becomes aware»*.

⚠️ **Y la excepción que lo confirma:** en Singapur **las fuentes se contradicen** — una guía de práctica dice *«within two hours after the **occurrence**»* y otras *«of becoming **aware**»*. **Declarado, no elegido:** son dos reglas distintas y la diferencia puede ser de días.

⇒ ***!!! **NINGUNO DE LOS TRECE RÉGIMENES EXIGE PRUEBA DE ESE INSTANTE, Y NINGÚN FORMATO ABIERTO TIENE CAMPO PARA ÉL (CSAF: `aware` 0 apariciones en 57.152 B de esquema). EL DATO DEL QUE DEPENDE TODA LA RESPONSABILIDAD ES EL ÚNICO QUE NADIE ESTANDARIZA Y QUE EL PROPIO OBLIGADO DECLARA SIN CONTRADICTORIO. Eso no es un hueco de software: es el núcleo del servicio. El entregable con más valor del plano es un SELLO DE CONSCIENCIA inmutable, y cuesta menos que cualquier integración.*** !!!***

### Tendencia 109 — El contador oficial del regulador europeo está mal, y castiga exactamente a quien cumple antes

La plataforma única de notificación de ENISA (*Single Reporting Platform*, `portal.cra-srp.enisa.europa.eu`) abrió el **2026-09-11**, el mismo día que empezó a aplicarse el art. 14. Su **FAQ del 2026-09-04** explica que **su contador de 72 horas vence 48 horas después de que se envíe el informe de 24 horas**, y no 72 horas después de la consciencia — y añade que los contadores **no sustituyen al deber del art. 14**.

**Reproducido numéricamente en la `Receta 124`, con consciencia el 2026-12-08 a las 09:00:**

| Hora de envío del aviso de 24 h | Vencimiento que muestra el contador | Vencimiento legal (consciencia + 72 h) | La ley concede |
|---|---|---|---|
| inmediato (0 h) | 2026-12-10 09:00 | 2026-12-11 09:00 | **+24 h** |
| 6 h | 2026-12-10 15:00 | 2026-12-11 09:00 | +18 h |
| 10 h | 2026-12-10 19:00 | 2026-12-11 09:00 | +14 h |
| en el límite (24 h) | 2026-12-11 09:00 | 2026-12-11 09:00 | **0** |

⇒ ***!!! **EL CONTADOR SÓLO ES CORRECTO SI SE PRESENTA EXACTAMENTE EN EL ÚLTIMO MINUTO. CUALQUIER DILIGENCIA ADELANTA EL VENCIMIENTO APARENTE, HASTA 24 HORAS ENTERAS SI SE PRESENTA DE INMEDIATO — es decir, **el sistema del regulador muestra «fuera de plazo» a quien va dentro de plazo, y el error crece con la rapidez del obligado.** NO ES UN DETALLE DE INTERFAZ: ES UN INCENTIVO INVERTIDO EN EL CANAL OFICIAL, y la defensa es trivial de construir y nadie la vende — llevar el plazo legal en casa, calculado desde la consciencia, y tratar el contador del portal como un indicador ajeno sin valor jurídico.*** !!!*** 🟢 **Es también la confirmación más limpia del método que `energy` 37 llamó *«lee el valor por omisión del mejor artefacto»*: aquí el «mejor artefacto» es el del PROPIO REGULADOR, y su valor por omisión es incorrecto.**

### Tendencia 110 — Dos de las cuatro regiones tienen su instrumento estrella SIN ENTRAR EN VIGOR, y el número que circula no es derecho

**En Norteamérica el deber federal general no existe:** **CIRCIA** fijó por ley un plazo de 72 horas, pero **la regla final sigue en revisión en la OMB desde el 2026-10-01** y CISA ha incumplido su propio objetivo de octubre de 2025, mayo de 2026 y septiembre de 2026. La página de CISA dice que la notificación **no será exigible hasta que la regla final entre en vigor**, y **no hay fecha**. **En el Reino Unido** el *Cyber Security and Resilience Bill* lleva un 24+72 idéntico al europeo y **pasó los Comunes sin Royal Assent**; sus deberes arrancarían en fechas fijadas por reglamento posterior. **En México no hay ley federal de ciberseguridad publicada en el DOF**, y **las 72 horas que circulan en la literatura mexicana son del RGPD europeo, no de ningún texto mexicano**; el plazo en horas de la iniciativa va **de la Agencia hacia los órdenes de gobierno (art. 41)**, no de la empresa hacia la Agencia.

⇒ **Tres jurisdicciones grandes en que un número concreto circula como si fuera obligación y no lo es.** La `Receta 124` lo modela con un estado propio, `NOT_IN_FORCE`, y el invariante asertado es que **ese estado nunca lleva fecha**: la implementación no puede «ser prudente» y poner el número de todas formas. ⇒ **Cuarta vez que esta flota mide que en NA el entregable recurrente es un HALLAZGO NEGATIVO** (automotive 32, energy 37, enterprise 44 y este), **y la primera en que el hallazgo negativo también aplica a EMEA y a LATAM.**

### Tendencia 111 — El reloj más corto del mundo no está en Europa, y el segundo está en LATAM

La narrativa de esta KB —y de la industria— es que EMEA pone el estándar regulatorio y el resto sigue. **En este plano es falso, y por un margen grande:** las 24 horas europeas son **el sexto plazo más corto de los trece medidos**. Por delante: **1 h** (MAS, Singapur), **2 h** (CII, Singapur), **3 h** (ANCI, **Chile**), **6 h** (CERT-In, India), **12 h** (SOCI, Australia).

🥇 **Y Chile merece el titular regional del pase: la Ley 21.663 pone 3 HORAS de alerta temprana, es decir OCHO VECES más exigente que el CRA, y lleva exigible desde el 2025-03-01 — año y medio antes de que el portal de ENISA abriera.**

⇒ ***!!! **PARA UN ENCARGO: LA PLANTILLA EUROPEA NO SIRVE DE PISO EN APAC NI EN CHILE, SIRVE DE TECHO. Quien diseñe el proceso para 24 horas y lo despliegue en Santiago o en Singapur incumple por un orden de magnitud. Y al revés: **quien lo diseñe para 1 hora cumple en las trece jurisdicciones**, lo que convierte el requisito de Singapur en la especificación de ingeniería correcta para el producto global. Diséñese para el reloj más corto, no para el más famoso.*** !!!***

### Tendencia 112 — Un régimen nuevo de 2026 decidió NO poner el reloj, y es el dato que impide leer la tendencia como una carrera

Japón es el régimen más reciente del plano: la **Ley 42 de 2025** (defensa cibernética activa) tiene sus deberes de notificación vivos **desde el 2026-10-01**, obliga a reportar al ministro competente y al Primer Ministro, y su estándar es **«report promptly, detail in 30 days»**. **Una fuente lo contrasta expresamente: a diferencia del CRA o de NIS2, *no hay plazos de 24 ni de 72 horas*.** (⚠️ Las *«3 a 5 días»* que circulan son interpretación de fuente secundaria; la palabra del texto es *«promptly»*. Y la notificación de activos críticos existentes vence el **2027-03-31**, con una fuente que dice 2027-04-01 — **conflicto declarado, no resuelto**.)

⇒ **Esto refuta la lectura cómoda de que el mundo converge hacia plazos cada vez más cortos.** En 2026, con el ejemplo europeo delante, **un Estado del G7 eligió el estándar cualitativo**. ⇒ **La variable de diseño no es «cuántas horas»: es SI EL RÉGIMEN CUANTIFICA. Son tres estados, no un número** — y de ahí los tres valores de verdad de la `Receta 124`: `DUE`, `NO_CLOCK`, `NOT_IN_FORCE`. **Un sistema que modele el plazo como un entero no puede representar Japón ni los Estados Unidos, que son la primera y la cuarta economía del mundo.**

## Puerta 20 — la tendencia del DEBER DE DEJAR MARCHAR AL CLIENTE (pase 46, 2026-12-08) — tendencias 113-118: el año en que la pregunta dejó de ser **«¿desde cuándo cuenta el plazo, y quién lo prueba?»** y pasó a ser **«¿y si el sujeto obligado soy yo porque le vendí el servicio, y el deber consiste en ayudarle a dejarme?»**

### Tendencia 113 — El primer deber de esta KB cuyo cumplimiento consiste en PERDER AL CLIENTE

En diecinueve Puertas, el deber siempre pedía **producir algo**: un aviso, un expediente, un certificado, un pasaporte, un cálculo. El Capítulo VI del Data Act pide **dejar de retener**. El art. 25(2)(c) dice que el destino del cambio puede ser otro proveedor, **las instalaciones propias del cliente** o **el borrado**; el art. 25(2)(g)-(h) exige una ventana de recuperación de **al menos 30 días naturales** y **después el borrado íntegro**; y el art. 29 ordena que desde el **12 de enero de 2027** todo eso sea **gratis**.

⇒ **La consecuencia de incentivos es única en esta KB y hay que decirla en voz alta: el obligado no gana nada cumpliendo, y el que se beneficia ya se fue.** Ningún deber anterior tenía esta forma. **Por eso la oferta abierta del plano es de 5★: nadie construye gratis la herramienta que le facilita la fuga a su propio cliente, y el cliente que se va no vuelve a necesitarla.** 📌 **Regla de lectura de mercado: cuando el beneficiario del deber abandona la relación al ejercerlo, no esperes oferta del lado del obligado ni comunidad del lado del beneficiario. Espera CONSULTORÍA.**

### Tendencia 114 — El mercado se adelantó TRES AÑOS al deber, y lo hizo con condiciones que el deber NO permite

**Google (ene. 2024), AWS (mar. 2024) y Microsoft (mar. 2024)** eliminaron el cargo de transferencia de salida para quien se marcha. **AWS dijo expresamente que «sigue la dirección marcada por el Data Act europeo»**; Microsoft, que «se alinea» con él; **Google no lo mencionó.** Es el primer caso en esta KB de **precumplimiento voluntario de los tres actores dominantes antes de la fecha.**

**Pero las condiciones publicadas no son las del reglamento, y la diferencia es exactamente el encargo:**

| Dimensión | La exención de 2024, según fuentes secundarias | El art. 29 desde el 12-ene-2027 |
|---|---|---|
| ¿Hay que pedirla? | **Sí** — AWS por `AWS Support` | **No.** Es un derecho, no un trámite |
| ¿Salida parcial? | **No** — AWS exige salir de todo o de un servicio; Azure exige **cancelar todas las suscripciones**; Google, migrar todas las cargas | **Sí.** El cambio de **un** servicio también es gratis |
| ¿Exclusiones? | **Sí** — AWS excluye CloudFront y Direct Connect | El cargo por el cambio **no se permite** |
| `egress` en paralelo (multinube) | `Data Transfer Essentials` de Google (10-sep-2025), **opt-in**, UE y Reino Unido | **Art. 34(2): a coste, y sigue siendo cobrable** |

⇒ ***!!! **AQUÍ ESTÁ LA VENTA, Y ES UNA DIFERENCIA DE TRES CASILLAS: la exención comercial está condicionada a PEDIR PERMISO y a IRSE DEL TODO; el derecho del art. 29 no está condicionado a ninguna de las dos cosas. El 12 de enero de 2027, una salida PARCIAL y SIN TICKET tiene que ser gratis. Ninguna de las tres exenciones publicadas cubre ese caso.*** !!!*** ⚠️ **Todo este cuadro es de fuentes secundarias; las condiciones exactas hay que leerlas en las páginas de cada proveedor antes de usarlas con un cliente.**

### Tendencia 115 — Dentro de un mismo reglamento, el lado del CONSUMIDOR tiene 107 veces más oferta abierta que el lado de la EMPRESA

Medido el mismo día con el mismo instrumento: **Capítulo II** (acceso a datos del producto conectado) **10 repos, 535★, 71 forks, todos creados entre marzo y noviembre de 2026**; **Capítulo VI** (cambio de proveedor de nube) **7 repos, 5★, 3 forks**. **107 a 1.**

Y la causa es visible: el art. 3 de *access-by-design* muerde desde el **12-sep-2026**, y **nueve de las diez filas del Capítulo II son integraciones de Home Assistant contra el portal del Data Act del Grupo Volkswagen**, más Ford y XPeng. **El fabricante incluso publica repo propio** (`VWGroupDatahubOrg/EUDA`, 37★, **sin fichero de licencia**).

⇒ ***!!! **UN DEBER DE ACCESO SÍ GENERA ECOSISTEMA ABIERTO, Y EN MESES — CUANDO EL BENEFICIARIO ES UNA PERSONA QUE QUIERE SUS PROPIOS DATOS Y YA TIENE UN SITIO DONDE PONERLOS (Home Assistant). Cuando el beneficiario es un director de TI que quiere irse de su proveedor, el mismo reglamento genera CINCO ESTRELLAS. La variable no es la dificultad técnica ni la madurez de la norma: es si el beneficiario tiene una COMUNIDAD y un ANFITRIÓN donde enchufar el dato.*** !!!*** 📌 **Pregunta transferible a las once industrias: ¿tiene el beneficiario de este deber un sitio donde enchufar lo que el deber le entrega? Si no lo tiene, no habrá oferta abierta por mucha norma que haya.**

### Tendencia 116 — La capa agéntica del *enterprise* está construida entera del lado de QUEDARSE

Censo propio, `search/repositories`, 2026-12-08: `kubernetes mcp server` **895** · `terraform mcp server` **400** · `aws cost mcp` **146** · `finops mcp server` **138** ⇒ **1.579 repositorios que saben OPERAR la nube y COBRARLA.** Frente a ellos: `"cloud migration" mcp` **7** · `"cloud migration" agent LLM` **3** · **`"cloud exit" agent LLM` 0** · **`"cloud switching" agent` 0**.

Y el único servidor MCP del deber que existe en el mundo es [`dragonincjp-droid/eu-data-act-saas-switching-auditor`](https://github.com/dragonincjp-droid/eu-data-act-saas-switching-auditor) — **MIT, 0★, creado el 25-nov-2026**, con 36 SDK con huella digital y 6 reglas estatutarias, alojado en Apify.

⇒ **La frase: la capa agéntica puede encender la nube y facturarla, y no puede salir de ella.** 📌 **Y es una oportunidad de catálogo, no de investigación: hay 1.579 piezas de las que partir y un hueco de una.**

### Tendencia 117 — El deber es europeo, el obligado es americano, y en su propio país no tiene obligación ninguna

El Capítulo VI obliga a **todo** proveedor que sirva a clientes en la UE, **cualquiera que sea su domicilio**. En **Norteamérica no hay deber federal de cambio de proveedor**: la FTC abrió un estudio del **art. 6(b)** sobre prácticas de la nube en **marzo de 2023** y lo amplió en **2025** — y un estudio del 6(b) **recoge información y no crea obligaciones**. En **APAC** el deber llega por la puerta financiera (**APRA CPS 230**, salida ordenada de cada acuerdo material; consulta **MAS P004-2026**, planes de salida probados y registro semestral). En **LATAM**, por la puerta bancaria (**CMN 4.893/2021** en Brasil, lineamientos de la **CNBV** en México).

⇒ **Cuatro regiones, cuatro naturalezas jurídicas del mismo riesgo: derecho de competencia y datos (UE), estudio sin obligación (EE. UU.), riesgo operacional prudencial (AU/SG), requisito contractual sectorial (BR/MX).** 📌 **Corolario de descubrimiento, y cambia la primera pregunta de la reunión: en la UE se pregunta «¿cumple usted el art. 25?»; en Norteamérica se pregunta «¿cuántos de sus clientes están en la UE?»; en APAC y LATAM, «¿es usted proveedor de una entidad financiera regulada?». Las tres preguntas sirven para vender el mismo entregable.**

### Tendencia 118 — El sustrato está COMPLETO y es PERMISIVO, así que por primera vez el entregable no es software: es la PRUEBA

Diez repos fundacionales del plano, **387.572★, 9 de 10 permisivas o débilmente copyleft, 9 de 10 con empuje de hoy** (`kubernetes` 129.005★ Apache-2.0, `rclone` 61.637★ MIT, `duckdb` 43.882★ MIT, `opentofu` 31.127★ MPL-2.0, `crossplane` 12.307★ Apache-2.0, `skypilot` 10.943★ Apache-2.0, `velero-io/velero` 10.403★ Apache-2.0, `iceberg` 9.474★ Apache-2.0…). Y la capa de **destino** sale **7 de 9 permisiva** (`coolify` 68.078★ Apache-2.0, `dokku` 32.259★ MIT, OpenStack, KubeVirt, Harvester, CloudStack, OpenShift).

**Es la primera vez en 46 pases que un plano de esta KB tiene el sustrato Y el destino resueltos, maduros y sin obligación de reciprocidad.**

⇒ ***!!! **Y ROMPE UNA RACHA DE VEINTE COMPROBACIONES QUE ESTA MISMA KB ACABABA DE ANCLAR UN PASE ANTES.** El pase 45 midió **once de once copyleft** en su capa vertical y dedujo una frontera: *lo que describe es permisivo, lo que gestiona es copyleft*. Veinticuatro horas después, en el plano de al lado, la capa de plataforma sale **siete de nueve permisiva**. **La frontera verdadera no era «describir contra gestionar»: era QUIÉN TIENE USUARIOS QUE PAGAN SOPORTE. El ITSM se vende con soporte y es copyleft; el PaaS/IaaS abierto se escribió para que lo adoptara un distribuidor o un hiperescalar, y es Apache. LA LICENCIA SIGUE AL MODELO DE NEGOCIO DEL FUNDADOR, NO A LA FUNCIÓN DEL SOFTWARE.*** !!!***

🟢 **Conclusión operativa del plano:** existe a dónde ir, existe con qué mover, y **no existe quién certifique que el viaje cumplió los plazos del art. 25.** Eso son **5★ en todo el mundo** y es, exactamente, el entregable.

## Puerta 21 — la tendencia del INFORME ESTRUCTURADO AL REGULADOR (pase 47, 2026-12-10) — tendencias 119-124: el año en que la pregunta dejó de ser **«¿y si el sujeto obligado soy yo porque le vendí el servicio?»** y pasó a ser **«¿me puedo descargar el corpus entero esta tarde, sin pedir permiso?»**

### Tendencia 119 — La cuarta puerta: lo que decide si existe oferta abierta no es el formato ni la obligación de publicar, es la descarga en bloque

La flota llevaba tres puertas (`energy` §200): ¿es un fichero?, ¿su codificación es gratis?, ¿el canal está acreditado y el resultado se republica? **Este plano las encuentra insuficientes y añade la cuarta: ¿se puede bajar el CORPUS COMPLETO sin credencial?** La escalera medida — **EDGAR 2.938★ · EDINET 140★ · CVM 14★ · ESEF 13★ · DORA RoI 1★ · DORA incidente 1★** — **se ordena por la cuarta columna y por ninguna de las tres anteriores.** ⇒ ***La pregunta comercial correcta no es «¿esto es público?» sino «¿esto es DESCARGABLE?».***

### Tendencia 120 — Un formato abierto y una taxonomía gratuita no producen nada si no hay contra qué validar

El Registro de Información del art. 28 de DORA **es xBRL-CSV con taxonomía gratuita de la EBA** — las tres primeras puertas abiertas — **y su techo son 29 repos con 1★**, el mismo que la plantilla **Excel** del incidente grave. ⇒ ***La capacidad de ESCRIBIR el artefacto no es el cuello de botella: el cuello de botella es no tener un corpus de referencia contra el que probar que lo escribiste bien.*** 📌 **Es la razón estructural de que no exista ni un validador abierto del RoI, y de que el entregable de ese plano sea un expediente y no un producto.**

### Tendencia 121 — Dentro del mismo formato y la misma obligación de publicar, la fragmentación del depósito cuesta 226×

ESEF y EDGAR son **ambos** XBRL, **ambos** de publicación obligatoria, **ambos** con esquema gratuito. **EDGAR es un corpus; ESEF son 27 depósitos nacionales.** Resultado: **2.938★ contra 13★.** ⇒ ***La arquitectura administrativa del depósito es una variable económica de primer orden, y se puede medir en estrellas.*** 🔵 **Y tiene lectura de política pública: la UE obligó a publicar y no obligó a agregar, así que pagó el coste de la obligación sin recibir el ecosistema.**

### Tendencia 122 — Donde hay corpus en bloque aparece un BENCHMARK, y con él una comunidad académica

En Japón, sobre el corpus descargable de EDINET, **SakanaAI publicó `EDINET-Bench` (37★, Apache-2.0, ICLR 2026)** y `edinet2dataset` (41★). **Ni ESEF ni DORA tienen nada equivalente.** ⇒ ***El corpus en bloque no produce sólo herramientas: produce EVALUACIÓN, y la evaluación es lo que convierte un nicho en una disciplina.*** 📌 **Para vender: en Japón puedes demostrar calidad contra un banco de pruebas publicado. En EMEA no existe ese argumento, y construirlo es producto.**

### Tendencia 123 — El `LICENSE` dejó de ser el sitio donde está la licencia

Tres de los repositorios más grandes medidos en este pase tienen los términos operativos **fuera** del fichero que todo el mundo mira: **CapRover** (15.214★) concede Apache **por referencia** en 565 B; **Arelle** (266★/361f) resuelve en **cuatro saltos** y termina en `"license": "Apache-2"` **dentro de un diccionario de Python** — que **no es un identificador SPDX válido**; **OpenCTI** (10.537★) mete **dos licencias en un fichero** y deja que **una cabecera por fichero** decida cuál te toca, de modo que su módulo `playbook` es **propietario** sin que la insignia lo diga. ⇒ ***La insignia de GitHub y el `LICENSE` son ahora un ÍNDICE, no la norma.*** 🔴 **Y el fichero a seguir es `COPYRIGHT`, que usan Arelle y Odoo y que no está en ninguna lista de hermanos `LICENSE-*`.**

### Tendencia 124 — El ruido de un acrónimo es predecible, y la regla que la flota había escrito como ley era una correlación

`energy` §201 concluyó que *«el acrónimo de una norma es, en GitHub, una palabra de otra industria — ya es ley»*. **Con controles, no lo es.** Los acrónimos que son **tokens técnicos corrientes** colapsan (`DORA` 18.243 → **0 aciertos de 12**; `RoI` 19.746 → **0 de 6**; `SBR` 5.165 → **0 de 5**), y los **nombres acuñados** aguantan (`ESEF` 184 → **4 de 6**; `EDINET` 231 → **8 de 8**, *predicho antes de medir*). ⇒ ***El predictor no es «¿es regulatorio?», es «¿significan algo estas letras en informática?».*** 📌 **Operativamente: con nombre acuñado el censo crudo vale; con token corriente hay que curar o no censar.** 🔵 **Y la lección de método es más general: una regla que la flota lleva pases repitiendo puede ser una correlación sin control — este pase la rompió añadiendo los dos casos que nadie había mirado.**

## Puerta 22 — la tendencia del DEBER DE TENER LICENCIA POR CADA ASIENTO (pase 48, 2026-12-10) — tendencias 125-130: el año en que la pregunta dejó de ser **«¿a qué estoy obligado a informar?»** y pasó a ser **«¿cuánto me cuesta, en licencias de otro, que mi agente mire?»**

### Tendencia 125 — La quinta puerta, y la primera cuyo objeto es un recurso FINITO Y DE PAGO

Las Puertas 19, 20 y 21 retenían **información** (un plazo, unos datos del cliente, un informe). `automotive`/SERMI retenía un **permiso** ligado a una persona jurídica. **La Puerta 22 retiene un ASIENTO: un recurso finito que se compra.** `energy` §219/T302 predijo que en ese caso *«aparece un MERCADO en lugar de una HERRAMIENTA»*. **Medido en este plano: se cumple.** La herramienta (`"effective license position"`) son **3 repos a 0★**; el mercado de reventa de licencias existe desde 2012 en la UE, con intermediarios comerciales constituidos, y produce **0 repositorios** (`Gebrauchtsoftware` 0, `Lizenzbilanz` 0, con controles inventados a 0). 📌 **Primera confirmación de la taxonomía de puertas FUERA de la KB que la propuso.**

### Tendencia 126 — El mecanismo de asignación es REGIONAL aunque el vacío de herramienta sea GLOBAL

Y aquí la predicción de `energy` se **mejora**, no solo se confirma. El vacío de herramienta es idéntico en las cuatro regiones. **El mercado no:** en EMEA la reventa de licencias de segunda mano es legal por agotamiento del derecho de distribución (*UsedSoft*, C-128/11, 2012; y en el Reino Unido **[2026] EWCA Civ 872**, de 2026-07-07, que confirma que una licencia por volumen **se puede dividir y revender** y que el agotamiento **opera por ley y no se puede anular redactando el contrato**), mientras que en Estados Unidos *Vernor v. Autodesk* (621 F.3d 1102, 9.º Circuito, 2010) sostiene que quien recibe una licencia **no es dueño de la copia** y no puede invocar la primera venta. 📌 **El MISMO deber, el MISMO software y el MISMO proveedor producen un mercado secundario legal en Europa y ninguno en Norteamérica.** 🔵 **Para un integrador global esto no es trivia jurídica: decide si «recolocar licencias infrautilizadas» es una palanca de ahorro que puedes ofrecer o una que no existe.**

### Tendencia 127 — Lo que el cliente llama «auditoría de licencias» y lo que de verdad le cuesta dinero son dos capas distintas

Hay **14.972★** de herramientas abiertas y permisivas para la conformidad de licencias **open source** (SBOM, escaneo, REUSE) y **0★** para la posición de licencia **comercial**. 📌 **La diferencia no es dificultad técnica, es que el objeto de la primera es gratuito y no finito y el de la segunda es de pago y finito.** ⚠️ **Consecuencia comercial directa y observable: a un cliente que pide «auditoría de licencias» se le entrega un SBOM —que es la capa barata y resuelta— cuando su riesgo de caja está en la otra.** Y según las fuentes de asesoría, **el 65% de las empresas encuestadas sufrió una auditoría de proveedor en el último año y el 44% pagó 100.000 USD o más en regularizaciones** (cifra de un informe citado por InfoWorld; **no es citable como dato primario**, y la fuente vende defensa ante auditorías).

### Tendencia 128 — El agente es el nuevo usuario indirecto, y el contrato que lo gobierna se escribió antes de que existiera

El modelo *Digital Access* de SAP desplaza la unidad facturable **del usuario al documento**: pedido, factura, orden de compra, asiento. **Un agente que lee y escribe documentos es, por construcción, un generador de eventos licenciables.** Las fuentes de asesoría coinciden en que el acceso indirecto es **la mayor línea individual de las auditorías de SAP en 2026**, y señalan que, cuando el contrato **no menciona** a los agentes de IA, ese silencio *«es un argumento a tu favor a corto plazo y un riesgo abierto»*. 📌 **Lo medible, y lo medí: hay 812 repos abiertos de MCP sobre SAP, 587 sobre Odoo y 280 de MCP+ERP — y 0 que cuenten el consumo.** 🔴 **La superficie que crea la deuda creció en abierto; la que la mide no nació.**

### Tendencia 129 — La insignia de licencia de GitHub falla precisamente en los repos que más cuidado ponen, y ya van seis causas

Esta KB lleva seis causas documentadas de `NOASSERTION` y las dos de este pase son las más instructivas: **(a)** [`aboutcode-org/scancode-toolkit`](https://github.com/aboutcode-org/scancode-toolkit) es **Apache-2.0** y sale `NOASSERTION` porque guarda su licencia en `apache-2.0.LICENSE`; **es el escáner de licencias de referencia del sector y el detector no lee la suya.** **(b)** [`fsfe/reuse-tool`](https://github.com/fsfe/reuse-tool) sale **sin licencia** porque las declara en `LICENSES/` como manda la especificación REUSE — **que es el estándar que el propio repo define.** 📌 **El patrón, ya innegable: el detector castiga al que hace lo más riguroso.** 🔵 Es la misma familia que el preámbulo de contrato federal de `energy` §215 y el DEP-5 de Debian de `automotive`.

### Tendencia 130 — El eje idiomático funciona con TÉRMINOS ACUÑADOS y se rompe con DESCRIPCIONES, y en chino y japonés el censo por frase no es un instrumento

`energy` §213 demostró que censar solo en inglés borra al obligado regional, y lo probó con el neerlandés `capaciteitskaart` (8 repos, 5 útiles). **Aplicado aquí, el eje da las dos cosas: un acierto y un fracaso, y el fracaso es predecible.** Acierto: `Gebrauchtsoftware` y `Lizenzbilanz` dan **0** repos y ese cero, con controles inventados a 0, **es el dato** (una industria entera sin software abierto). Fracaso: `软件资产管理` da **175** repos y **0 de las 8 primeras filas es una herramienta de SAM** — son un corpus de PNL de 84.995★, listas de libros y archivos de propaganda política; `ライセンス管理` da **61.801** y el top son motores de síntesis de voz. **El chino y el japonés no delimitan palabras, GitHub segmenta la frase y el censo degenera en «software» AND «activo» AND «gestión».** 📌 **Esto confirma en modo predictivo y en otra escritura la `Tendencia 124` de esta KB: lo que causa el ruido es que las letras formen un token corriente, no que el término sea regulatorio.** ⇒ **El eje idiomático se enuncia bien así: busca el TÉRMINO DE ARTE ACUÑADO en el otro idioma, nunca su descripción — y en escrituras sin delimitador, el censo por frase hay que curarlo a mano o no publicarlo.**

### 📋 Registro de huecos declarados del pase 48 (`2048-G1`..`2048-G7`) — lo que se buscó y NO se encontró, y los límites de lo medido

Un hueco declarado es información; el silencio se lee exactamente igual que la cobertura. **Siete, contiguos y numerados.**

| id | Hueco | Estado |
|---|---|---|
| **`2048-G1`** | **Ningún texto legal primario del plano es legible desde esta sesión.** `planalto.gov.br`, `catribunal.org.uk`, `eur-lex.europa.eu` y `cyber.harvard.edu` fallan **en `curl` Y en `WebFetch`** | 🔴 **14.º pase consecutivo.** Diagnóstico NUEVO: no es «el sitio no responde», es **el proxy de egreso rechazando el CONNECT del HOST** (`connect_rejected, HTTP 403`), y alcanza también a un dominio universitario. **Remedio concreto: pedir al operador una lista blanca de HOSTS, no otra ruta** |
| **`2048-G2`** | **No he leído ni un contrato de SAP ni de Oracle.** Todo lo relativo a acceso indirecto y *Digital Access* viene de firmas que **venden defensa ante auditorías** | ⚠️ Etiquetado en el sitio. **No citable como derecho.** Lo defendible es el censo de oferta abierta, que no depende de esa lectura |
| **`2048-G3`** | **La oferta abierta de APAC en este plano NO ESTÁ MEDIDA.** El censo por frase en chino y japonés se rompe (`ruido #56`, `#57`) | 🔴 **El hueco de más valor que dejo.** No es un cero: es un instrumento inválido. Hay que censar por **término de arte acuñado** y curando a mano |
| **`2048-G4`** | **Coreano sin curar:** `라이선스 관리` devuelve **9** repos y **no he leído ninguno** | ⚠️ 9 filas es trabajo de diez minutos y nadie lo ha hecho. **El más barato de los siete** |
| **`2048-G5`** | **Canadá no medido:** ni jurisprudencia sobre agotamiento ni reguladores provinciales | 🔴 **Tercer pase consecutivo declarándolo sin cerrarlo** |
| **`2048-G6`** | **No encontré jurisprudencia brasileña** directa sobre reventa de licencia usada | ⚠️ La conclusión de LATAM («lo decide el contrato») descansa en la ley y en un análisis tributario, **no en una sentencia** |
| **`2048-G7`** | **Tres censos sin curar fila a fila:** `"true-up"` **75**, `"software asset management"` **62**, `"license entitlement"` **24** | ⚠️ `"true-up"` queda marcado como `ruido #58`. **Los otros dos NO están declarados como ruido ni como señal: están sin leer**, y por `ruido #56` ya sé que un contador sin leer no vale nada |

🔵 **Lo que este pase SÍ puede defender**, por si alguien audita: las **35 URL** de las líneas añadidas están vivas por `git ls-remote --exit-code` (0 muertas, 2 controles inventados a rc=128); **todas las licencias citadas se leyeron por bytes** con *token* de contenido positivo; y los tres ceros que uso como hallazgo (`Gebrauchtsoftware`, `Lizenzbilanz`, `"indirect access" SAP`) **tienen control inventado al lado**.

## Puerta 23 — la tendencia del DEBER DE PACTAR CON UN TERCERO QUE NO ES EL CLIENTE (pase 49, 2026-12-11) — tendencias 131-136: el año en que la pregunta dejó de ser **«¿cuánto me cuesta, en licencias de otro, que mi agente mire?»** y pasó a ser **«¿y quién, que no es mi cliente ni el regulador, puede prohibirme encenderlo?»**

### Tendencia 131 — La sexta puerta, y la primera cuyo objeto retenido es un CONSENTIMIENTO que no se puede comprar

La taxonomía de puertas de esta KB va así: las Puertas **19, 20 y 21** retenían **información**; `automotive`/SERMI retenía un **permiso** ligado a una persona jurídica; la Puerta **22** retenía un **asiento**, un recurso finito y de pago. **La Puerta 23 retiene el CONSENTIMIENTO DE UN TERCERO QUE NO ES PARTE DEL CONTRATO.** El comité de empresa no es el cliente, no es el regulador, no vende nada y **no se le puede comprar su conformidad**: o la pacta, o decide un árbitro.

📌 **La predicción de la taxonomía y su resultado.** `energy` §219/T302 estableció: objeto **finito** ⇒ aparece un **mercado** en vez de una herramienta. Extendiendo la regla, un objeto **ni finito ni vendible** debería producir **ni herramienta ni mercado, sino una PROFESIÓN**. **Medido: se cumple.** No hay herramienta (`Betriebsvereinbarung` 0, `Mitbestimmungsrecht` 0, `Einigungsstelle` 0, `Musterbetriebsvereinbarung` 0, con seis controles inventados a 0) y **no hay mercado** — lo que hay es un **derecho legal a contratar a un peritaje pagado por el empleador** (§ 80(3) BetrVG). **Tercera confirmación de la taxonomía, y la primera que predice un resultado de TERCERA clase.**

### Tendencia 132 — 🥇🥇🥇 La ley ya nombra la tecnología, y esta KB llevaba 155 menciones de «AI Act» sin haberlo visto

**El dato, extraído del TEXTO OFICIAL verificado por bytes y no de prensa:** el *Betriebsverfassungsgesetz* alemán nombra expresamente **«Künstliche Intelligenz»** en **tres** de sus parágrafos, y con un cuarto forman un régimen completo:

| Norma | Qué impone | Qué pasa si no hay acuerdo |
|---|---|---|
| **§ 80(3)** frase 2 | Si el comité debe **evaluar la introducción o aplicación de IA**, la intervención de un **peritaje se considera NECESARIA por mandato legal** | El requisito de necesidad —que es el campo de batalla habitual— **lo da por cumplido la ley**, y el coste es del empleador |
| **§ 90(1) n.º 3** | Información sobre la **PLANIFICACIÓN** de procedimientos y flujos de trabajo **«incluido el empleo de Inteligencia Artificial»**, aportando la documentación | § 90(2): la consulta debe ser **tan temprana que las objeciones del comité puedan influir en la planificación** |
| **§ 95(2a)** | Las directrices de selección de personal requieren consentimiento **también cuando se usa IA para elaborarlas** | § 95(1): decide la **Einigungsstelle** y **su laudo SUSTITUYE al acuerdo** |
| **§ 87(1) n.º 6** *(no nombra IA, y es el que más se dispara)* | Codecisión sobre **introducción y aplicación de medios técnicos DESTINADOS a vigilar** conducta o rendimiento | § 87(2): decide la **Einigungsstelle** y **su laudo SUSTITUYE al acuerdo** |

⇒ ***!!! **EN ALEMANIA EL DEBER NO ES BLANDO NI INTERPRETATIVO: ES DERECHO ESCRITO, NOMBRA LA IA, MUERDE EN FASE DE PLANIFICACIÓN —ANTES DE QUE EXISTA UNA LÍNEA DE CÓDIGO— Y SI NO HAY ACUERDO DECIDE UN ÁRBITRO CUYO LAUDO SUSTITUYE AL PACTO. Y LA CAPA ABIERTA QUE LO IMPLEMENTA ES CERO EN LAS CUATRO CLÁUSULAS.** !!!***

🔵 **Por qué esta KB no lo tenía:** tenía **155** menciones de `AI Act` y **112** de `DORA` —el instrumento europeo, horizontal y famoso— y **0** de `Betriebsrat`, **0** de `Mitbestimmung`. **Miraba el reglamento que habla de IA y no la ley nacional que decide si puedes encenderla.** El art. 26(7) del AI Act, que esta KB sí conocía, es además **expresamente «sin perjuicio»** de las obligaciones nacionales de información y consulta: **el reglamento que esta KB citaba remite al derecho que no tenía.**

### Tendencia 133 — 🔴 Tres mecanismos de ruido DISTINTOS en un solo censo, y uno de ellos acota la regla del pase 48

El `2048-R8` atribuyó la rotura del censo por frase a que **el chino y el japonés no delimitan palabras**. **Correcto pero demasiado estrecho: el censo se rompe también en alfabeto latino, y por tres causas independientes que hay que saber distinguir.**

| Serie | Consulta | Total | Qué resultó | Mecanismo |
|---|---|---|---|---|
| **`Serie de ruido #59`** | `co-determination` | **51** | *spacecraft attitude determination*, *native contacts determination*, *hole cleaning conditions* | **TOKENIZACIÓN DEL GUION:** GitHub parte `co-determination` y la consulta degenera en `co` AND `determination`. **En alfabeto latino** |
| **`Serie de ruido #60`** | `Personalrat` | **11** | `PersonalRating`, `PersonalRate`, `personalratu` | **PREFIJO:** misma patología que el `SocEstimation` de `automotive`. **10 de 11 filas son ruido; la 11.ª es un repo VACÍO** (`2049-R4`) |
| **`Serie de ruido #61`** | `Leistungskontrolle` | **4** | ejercicios de clase y exámenes escolares | **POLISEMIA:** la palabra existe y está bien emparejada, pero en alemán escolar significa **examen**, no «control de rendimiento laboral». **El término es correcto y el sentido es otro** |
| **`Serie de ruido #62`** | `労使協定` | **1** | una lista personal de libros de 27.152★ | **MENCIÓN INCIDENTAL:** término de arte correcto, aparición única dentro de un corpus enorme ⇒ **el verdadero valor japonés del plano es CERO tras curar** |

📌 **La regla enunciada bien, que es lo que lego:** el término de arte acuñado es condición **necesaria y no suficiente**. Hay que vigilar **cuatro** cosas: que el motor no **parta** el término (guion), que no sea **prefijo** de otra palabra, que no sea **polisémico** en otro registro, y que el resultado no sea una **mención incidental** en un corpus grande. 🟢 **Las cuatro se cazan igual: LEYENDO LAS FILAS. Ninguna se caza mirando el contador.**

### Tendencia 134 — 🥇🥇🥇 Un texto legal primario inalcanzable se recupera DE FORMA VERIFICABLE a través de un espejo con checksum, y eso cierra un hueco de quince pases

**El problema, re-medido y no heredado:** probé **13 hosts legales** —`gesetze-im-internet.de`, `dejure.org`, `buzer.de`, `eur-lex.europa.eu`, `lexparency.org`, `artificialintelligenceact.eu`, `law.go.kr`, `planalto.gov.br`, `nlrb.gov`— en **`curl` Y en `WebFetch`**. **13 de 13 rechazados** (`connect_rejected, HTTP 403` en el CONNECT; `ENOTFOUND` en `WebFetch`). 🟢 **Control positivo en la misma tubería y el mismo comando: `raw.githubusercontent.com` devuelve 200 con 6.034 B.** El instrumento está vivo; el rechazo es **del host**.

🟢 **La salida, y es nueva en la flota.** El repo [`LexaurinTheDog/Komentar-DE-BETRVG-1972`](https://github.com/LexaurinTheDog/Komentar-DE-BETRVG-1972) (Apache-2.0) **archiva la XML oficial dentro del propio repositorio** y publica un `sources/verification.json` con **URL, fecha de acceso, código HTTP, tamaño y SHA-256 por fichero**. Entonces:

1. Bajé `sources/betrvg-official.zip` por `raw.githubusercontent.com` → **48.627 B**.
2. Calculé su sha256 → **`9e8f265657bb…fa6bbd5`**.
3. **COINCIDE EXACTAMENTE con el declarado en `verification.json`.**
4. Dentro: `BJNR000130972.xml`, **248.784 B**, versión consolidada a **2026-10-19**.

⇒ ***El texto del que salen las cuatro cláusulas de la Tendencia 132 es PRIMARIO y está VERIFICADO POR BYTES, no es prensa.*** 📌 **La regla portable: cuando el host oficial está cerrado, busca un espejo en GitHub que archive el fichero oficial CON CHECKSUM. No convierte el espejo en autoridad —sigue siendo un tercero— pero convierte una fuente INALCANZABLE en una fuente VERIFICABLE, que es un objeto distinto y mucho mejor que la prensa sectorial.** ⚠️ **Y el límite, dicho: el checksum prueba que el fichero no ha cambiado DESDE QUE ESE TERCERO LO DESCARGÓ. No prueba que el tercero descargara lo que dice. Para eso haría falta el host, que es justo lo que no tengo.**

### Tendencia 135 — 🥇🥇 El MISMO deber lo crea una LEY, una INTERPRETACIÓN, un CONTRATO o nada, según la región — y por eso el catálogo de servicios cambia de naturaleza, no de tamaño

Ésta es la asimetría regional más fuerte que esta KB ha medido, porque no varía la **intensidad** del deber sino **la fuente que lo crea**:

| Región | Quién crea el deber | Qué puede hacer el titular | Entregable vendible |
|---|---|---|---|
| **EMEA** (Alemania) | **LA LEY**, y nombra la IA (§§ 80(3), 90(1) n.º 3, 95(2a), 87(1) n.º 6 BetrVG) | **Vetar de hecho**: si no hay acuerdo, la *Einigungsstelle* dicta un laudo que **sustituye** al pacto. Y tiene derecho a **peritaje pagado por el empleador** | El **expediente negociado** + el peritaje. Trabajo recurrente y financiado por mandato legal |
| **APAC** (Corea del Sur) | **LA LEY, pero el alcance es INTERPRETACIÓN** | Consejo obligatorio desde **30 empleados**; la consulta cubre expresamente la **instalación de equipos de vigilancia**, y las firmas locales leen que el uso de IA para monitorizar o evaluar de forma continua **puede** caer dentro | La **constancia de consulta**. ⚠️ Y hay movimiento: un comité tripartito de **marzo de 2026** apunta a consulta **obligatoria previa al despliegue** de IA *(fuente secundaria; no enactado)* |
| **LATAM** (Brasil) | **EL CONTRATO COLECTIVO**, conquistado sector a sector | Lo que el sindicato haya negociado. **Y en banca lo negoció:** una cláusula de monitorización digital de un ACT de banco **escaló a la convención del sector en 2026** | El **expediente para la mesa de negociación**. No hay deber legal general que invocar |
| **North America** (EE. UU.) | **NADIE, y encima el regulador RETIRÓ su propia doctrina** | Para un empleador no sindicado, **prácticamente nada**: el memorándum **GC 25-05 rescindió el GC 23-02**, que habría tratado la monitorización electrónica intrusiva y la gestión algorítmica como **violación presunta** del § 8(a)(1) de la NLRA | **Nada de cumplimiento que vender.** Sólo gobernanza voluntaria |

⇒ ***!!! **EL MISMO DESPLIEGUE DE AGENTE ES, EL MISMO DÍA Y PARA EL MISMO CLIENTE GLOBAL: UNA PUERTA LEGAL EN FASE DE PLANIFICACIÓN CON ÁRBITRO VINCULANTE EN ALEMANIA, UNA CONSULTA PROBABLEMENTE EXIGIBLE EN COREA, UNA CLÁUSULA A NEGOCIAR EN BRASIL, Y UN ENVÍO EL MISMO DÍA EN ESTADOS UNIDOS.** !!!***

🔵 **Y la dirección del movimiento es OPUESTA entre regiones, lo que es raro y vendible:** Alemania y Corea **endurecen** mientras el regulador laboral estadounidense **afloja**. 📌 **Para un *rollout* multipaís la consecuencia operativa es que la secuencia no puede ser «piloto en EE. UU. y luego se replica»: lo que pasa el filtro estadounidense puede ser exactamente lo que la Einigungsstelle alemana rechace, y el § 90 exige haber consultado EN LA PLANIFICACIÓN, es decir antes del piloto.** ⚠️ **Todas las fuentes de esta tendencia son prensa sectorial o firmas de abogados, SALVO las cuatro cláusulas alemanas, que son texto primario verificado por bytes. La diferencia está etiquetada a propósito.**

### Tendencia 136 — Un cero de COBERTURA y un cero de CENSO se escriben igual en esta KB, y son objetos distintos

**Entré a este pase a derribar un cero y lo que había era otra cosa.** El **pase 28** escribió, en la misma retícula de cifras con que esta KB registra sus censos de GitHub: `works council` **0** · `comité de empresa` **0** · `co-determination` **0**. **Aquello era la SONDA DE VOCABULARIO sobre los propios ficheros de la KB** —cuántas veces aparece el término en el corpus— **no un censo de repositorios.** Re-medidos hoy en GitHub: `works council` **18**, `comité de empresa` **4**, `co-determination` **51** *(y 51 es ruido, `#59`)*.

📌 **Las dos cifras son correctas y miden cosas opuestas:** una dice **«esta KB no habla de esto»**, la otra dice **«el mundo no tiene software de esto»**. **Escritas idénticas, invitan a confundir un hueco propio con una ausencia del mundo** — que es exactamente el error que esta KB se pasa 48 pases advirtiendo en otras formas. ⇒ **Convención que propongo: etiquetar `cobertura:` y `censo:` delante de la cifra.** 🟢 **No he reescrito las cifras del pase 28** —romper referencias cruzadas cuesta más de lo que arregla, como el propio `energy` concluyó con sus `T` duplicadas—, **lo he declarado aquí y en el apéndice de `agents/top.md`.**

### 📋 Registro de huecos declarados del pase 49 (`2049-G1`..`2049-G8`) — lo que se buscó y NO se encontró, y los límites de lo medido

Un hueco declarado es información; el silencio se lee exactamente igual que la cobertura. **Ocho, contiguos y numerados.**

| id | Hueco | Estado |
|---|---|---|
| **`2049-G1`** | **Ningún host legal oficial es alcanzable: 13 de 13 rechazados**, en `curl` **y** en `WebFetch` | 🔴 **15.º pase consecutivo**, con **hosts nuevos** (`gesetze-im-internet.de`, `dejure.org`, `buzer.de`, `lexparency.org`, `law.go.kr`, `nlrb.gov`). 🟢 **PERO parcialmente CERRADO por primera vez:** la Tendencia 134 obtiene el texto alemán **verificado por bytes** vía espejo con checksum. **El remedio sigue siendo una lista blanca de HOSTS** |
| **`2049-G2`** | **No leí el CONTENIDO del comentario del BetrVG**, sólo el `README`, el `INDEX`, el `verification.json` y los cuatro parágrafos que me interesaban (de 148) | ⚠️ **El artefacto de más valor del plano y su calidad real está sin medir.** Trae `REVIEW.md` y `cases/` con fichas de sentencias y **no los abrí**. Cuesta una tarde. **El hueco de más valor que dejo** |
| **`2049-G3`** | **La «BAG-Verschärfung 2026»**: media docena de blogs alemanes afirman un endurecimiento jurisprudencial de 2026 y medidas cautelares en mayo de 2026 | 🔴 **NO CITABLE y no lo cito.** Ninguna fuente da número de resolución y varios de esos dominios tienen toda la traza de ser granjas de contenido generado. **El único ancla jurisprudencial que menciono con número lo hace una fuente secundaria (`1 ABR 20/21`, Microsoft 365) y queda etiquetado como tal** |
| **`2049-G4`** | **Qué acto modificador introdujo la palabra «Künstliche Intelligenz»** en los §§ 80(3), 90(1) n.º 3 y 95(2a) | ⚠️ **La XML consolidada que verifiqué NO lo dice.** El `README` del espejo da la versión como última modificación de **19-07-2024** (BGBl. 2024 I n.º 248), pero **atribuir la redacción de IA a ese acto sería una inferencia mía y no la hago.** El texto vigente sí está verificado |
| **`2049-G5`** | **Austria, Países Bajos y Francia no medidos.** `ondernemingsraad` da **2** repos y los dos son ruido (un trabajo escolar y una página municipal); `instemmingsrecht` **0**; `"comité social et économique"` **3** sin curar | ⚠️ **NL y FR tienen órganos con derechos reales y quedan sin censar.** El cero neerlandés es **de dos filas leídas**, así que es débil: declararlo así y no como cero duro |
| **`2049-G6`** | **`frappe/hrms`: divergencia API/fichero no resuelta.** La API dice GPL-3.0 y las cinco rutas canónicas de licencia dan 404 | ⚠️ Probablemente el fichero está en otra ruta o en minúsculas. **No lo resolví y no afirmo «sin licencia»** |
| **`2049-G7`** | **Japón, China e India no medidos de verdad.** `労使協定` da 1 y es ruido (`#62`); no probé `36協定` ni término chino ni indio | 🔴 **Tercer pase consecutivo en que Japón y China quedan sin medir** (`2048-G3`, `2044-G7`). 🟢 **Lo que SÍ aporto es que el instrumento CJK funciona con término acuñado corto**: `노사협의회` dio **2** filas **ambas reales y leídas**, con control inventado `조르프협의회` a 0 ⇒ **`2048-G3` queda ACOTADO: el censo CJK no es inválido, es inválido para DESCRIPCIONES** |
| **`2049-G8`** | **Ningún acuerdo de empresa real leído.** `Musterbetriebsvereinbarung` da 0 repos y no busqué los modelos que publican los sindicatos fuera de GitHub | ⚠️ El entregable que propongo en la **Receta 149** está descrito por su función legal, **no calcado de un modelo real**. Es el hueco más barato de los ocho |

🔵 **Lo que este pase SÍ puede defender, por si alguien audita:** las **25 URL de repositorio** de las líneas nuevas están vivas por `git ls-remote --exit-code` con **dos controles inventados a rc=128**; **todas las licencias citadas se leyeron por bytes** con token positivo **multilingüe** y control de ausencia (404 = 14 B); los **seis ceros** que uso como hallazgo llevan **seis controles inventados en seis escrituras** al lado; las **cuatro cláusulas legales** salen de una XML oficial cuyo **sha256 coincidió** con el declarado; y el directorio `compose/code/p49-ley-nombra-ia/` **se re-ejecutó desde `/`** antes de darlo por bueno.

## Puerta 24 — tendencias del deber de mantener (quincuagésimo pase, 2026-12-11)

### T124 — EMEA: la práctica alemana ya resolvió la Puerta 24, y la resolvió con ARQUITECTURA DOCUMENTAL, no con software

La solución que converge en la literatura de práctica alemana es un **acuerdo marco** (`Rahmenbetriebsvereinbarung`) que fija el procedimiento, más un **anexo de herramientas** (`Tool-Anlage`) con la lista concreta: un cambio de modelo dentro de la arquitectura descrita modifica **el anexo**; un cambio de categoría de datos o de alojamiento dispara el **procedimiento completo**. La guía de **Bitkom** de febrero de 2026 propone complementar un acuerdo marco de TI con términos específicos de IA mediante `Nachtragsvereinbarung`, y **prevé excepciones para cambios menores** como correcciones de error. 📌 **La consecuencia comercial es que la decisión de diseño más valiosa del plano —poner la lista de herramientas en el cuerpo o en un anexo— se toma UNA VEZ, al principio, y no la toma un ingeniero.** ⚠️ **Fuente de práctica, no normativa:** despachos, consultoras y una guía de asociación sectorial. **No es derecho primario y no se cita como tal.**

### T125 — EMEA: las fuentes se contradicen sobre la *Nachwirkung*, y la contradicción es de REDACCIÓN, no de ley

El § 77(5) BetrVG fija **tres meses** de plazo de denuncia salvo pacto distinto, y el § 77(6) prorroga las reglas en materias de codecisión forzosa **hasta que otra abmachung las sustituya** (texto primario, verificado por bytes). Sobre qué conviene pactar, las fuentes de práctica **se parten**: unas recomiendan **acordar expresamente** la *Nachwirkung* hasta que haya acuerdo nuevo; un modelo de acuerdo la **excluye expresamente**; otro modelo regula que **un cambio del anexo no afecta a la vigencia** del acuerdo. 🔵 **Se registra la discrepancia en vez de promediarla: la ley es una, las estrategias de redacción son opuestas, y la elección es del cliente.**

### T126 — APAC: Corea tiene el instrumento más avanzado del plano, y es un contrato privado sectorial de 69 empresas

Octubre de 2026: **primer acuerdo sectorial sobre IA de Corea**, firmado por el sindicato del metal con **69 empresas**. Cuando una empresa quiera introducir IA en procesos de trabajo o en gestión de personal debe **notificar al sindicato con antelación**, y si el sindicato lo pide, realizar una **evaluación conjunta de impacto**, con **medidas de protección pactadas ANTES de la adopción**. Antes: Hyundai Motor (31 de agosto de 2026, respuesta conjunta a la adopción de IA) y la propuesta de LG Uplus de **acuerdo seis meses antes** de adoptar. Base legal: **Ley de Sindicatos reformada, vigente desde el 10 de marzo de 2026**, que mete en el ámbito del conflicto laboral las decisiones de gestión que afectan a condiciones de trabajo. 🥇 **Es el único instrumento de los medidos que dispara explícitamente por el CAMBIO y no sólo por el encendido — y es privado, no legal.** ⚠️ Prensa especializada coreana, no texto del acuerdo: **no cito cláusula literal.**

### T127 — APAC: Japón, medido por primera vez en cuatro pases, y el dato es que NO hubo consulta

JILPT (instituto público japonés de política laboral), informe **nº 299 de marzo de 2026**, estudia dos empresas —una de informática y comunicaciones, otra manufacturera— sobre el impacto en empleados del uso de IA generativa. **En una de las dos no se celebró consulta laboral alguna al introducirla**; en la otra sí hubo consulta sobre el aprovechamiento. ⚠️ **n=2. Es un estudio de casos, no una medida de prevalencia, y se declara así.** Acota el hueco `2049-G7`; **China e India siguen sin medir, cuarto pase consecutivo.**

### T128 — North America: el deber existe donde se ha NEGOCIADO, y el regulador sigue sin resolver

El NLRB **no ha emitido resolución definitiva** sobre si la adopción de IA, o los despidos derivados de ella, disparan deber de negociación; los análisis apuntan a que podría depender de la **motivación** del empleador. Lo concreto está en los convenios: el convenio de los **trabajadores de hostelería de Las Vegas (2023)** exige **preaviso y oportunidad de negociar** la implantación de IA; **SAG-AFTRA** presentó cargo por práctica laboral desleal por usar voces generadas sin dar aviso ni oportunidad de negociar; y hay convenios municipales que obligan a negociar **antes** de implantar decisiones automatizadas. 📌 **Mismo patrón que en las otras tres regiones: el deber vive en el contrato, no en la norma.** 🔴 **Canadá: quinto pase consecutivo sin medir** (`2048-G5`).

### T129 — LATAM: Brasil es la ÚNICA jurisdicción medida con registro público del acuerdo, y eso invierte el patrón regional

Las cláusulas existen y son concretas: la **CCT nacional de banca** incorporó cláusula sobre IA y la categoría consiguió una **mesa permanente** sobre impactos de IA; hay acuerdo específico en Itaú sobre monitorización digital; la **pauta del Sindpd-SP** para la CCT 2026/2027 pide **preaviso de 90 días** al sindicato sobre tecnologías nuevas que puedan afectar puestos, más transparencia sobre criterios y métricas de evaluación por IA; la de **Sinttec** pide requalificación costeada por la empresa antes de sustituir, y **auditoría técnica** a petición del sindicato. ⚠️ **Las dos últimas son PAUTAS de negociación, no derecho vigente, y así constan.** 🥇🥇 **Lo decisivo es institucional: los convenios brasileños se depositan en el `Mediador` del Ministerio de Trabajo, un registro público.** ⇒ **La región con la regla más débil es la única donde el instrumento es INSPECCIONABLE.** 📌 **Es la segunda industria de la flota con esta inversión exacta: en `energy` (pase 46) Brasil tenía `registro.inmetro.gov.br` mientras Alemania tenía la mejor norma. Dos industrias, mismo patrón: LATAM aporta la CAPACIDAD INSTITUCIONAL que EMEA no tiene, y eso es una conversación de venta distinta a la habitual.**

### T130 — Global: la asimetría del plano es de cinco mil a cero, y es de OBJETO, no de mercado

`change control` **9.459** repos · `model drift` **5.217** · `ai policy versioning` **215** · `model registry governance approval` 13 · `prompt version audit trail` 12 · `model change notification employees` **1** · `Betriebsvereinbarung` **0**. 📌 **Nadie tiene que construir el detector de deriva: existe cinco mil veces. Lo que no existe ni una sola vez es el objeto contra el que comparar — el perímetro pactado, legible por máquina.** El entregable de este plano es por tanto **una cláusula y un esquema**, no un producto.

### T131 — Global: aparece una categoría de sustrato nueva para esta KB — la fábrica de comentarios legales abiertos

**1.455 repos de un solo dueño, 1.445 `Komentar*`, 1.404 Apache-2.0, 2 MIT**, cubriendo derecho alemán (58), polaco (121), checo y **el propio AI Act**. Más una **segunda fábrica independiente y MIT** (`jonashertner/openlegalcommentary`, derecho suizo, actualizada a diario) y un tercer modelo **AGPL-3.0** no construible. 🔴 **Con su regla de uso pegada: la instrumentación NO es uniforme y el tamaño va al revés que la verificabilidad.** El comentario al BetrVG trae `verbatim_ratio=1.0` y una segunda pasada que corrigió **18 pasajes en 15 parágrafos**; el del AI Act, con 4,4 veces más texto, **no trae ninguno de los siete ficheros de validación**. ⇒ **Categoría prometedora, citable repo por repo y nunca en bloque.**

### 📋 Registro de huecos declarados del pase 50 (`2050-G1`..`2050-G8`)

| Hueco | Qué falta, y qué costaría |
| --- | --- |
| **`2050-G1`** | **Ningún acuerdo de empresa real leído íntegro.** Hereda `2049-G8` sin cerrarlo. La arquitectura marco+anexo de T124 está descrita por la **literatura de práctica**, no calcada de un documento. **El más barato de los ocho y el que más subiría el nivel de la Receta 155.** |
| **`2050-G2`** | **`Mediador` (Brasil) no consultado.** Es el **único registro público** del plano y decide si la Receta 159 es un *scraper* o una negociación de acceso. ⚠️ Inmedible mientras la política de egreso de la sesión rechace el host. |
| **`2050-G3`** | **La guía de Bitkom (feb. 2026) no leída**, sólo citada de resultados de búsqueda. Es la fuente más cercana a doctrina del lado del empleador y **sostiene media T124.** |
| **`2050-G4`** | **Canadá: QUINTO pase consecutivo sin medir** (`2048-G5`). «Norteamérica» en este pase significa **EEUU**. |
| **`2050-G5`** | **China e India sin medir, cuarto pase.** Japón queda acotado pero con **n=2**. |
| **`2050-G6`** | **Austria, Países Bajos y Francia** siguen sin censar (`2049-G5`); este pase sólo añade **Chequia**, y por vía indirecta. |
| **`2050-G7`** | **De los 1.455 repos de la fábrica sólo se midió la instrumentación de 2.** Los otros 1.453 están **sin clasificar**, y la regla de `2050-R3` dice que no se pueden citar sin comprobarlos. **Un muestreo de 30 repos costaría una tarde y haría citable la categoría entera.** |
| **`2050-G8`** | **El informe FINOS/Linux Foundation 2026, sin tocar en DIECISIETE pases** de toda la flota. |

⛔ **NO CITABLE, declarado en vez de promediado:** (a) **toda cifra de adopción** de este plano, que es de consultora o patrocinada (TechRepublic patrocinado, Veeam, Lenovo, WWT); (b) **las cláusulas coreanas y brasileñas en su texto literal** — se conoce su contenido por prensa sindical y especializada, **no por el documento**; (c) **las pautas de Sindpd-SP y Sinttec como derecho vigente**: son **propuestas de negociación**; (d) **la prevalencia japonesa**, que es un estudio de **dos** casos; (e) **cualquier afirmación sobre la calidad de los 1.453 repos no medidos** de la fábrica. 🔵 **Lo que SÍ es defendible: el art. 26(7) y el § 77 en su texto primario con hash coincidente, los censos con control inventado y control positivo medido, las licencias leídas por bytes, y las 148 unidades del comentario contadas una por una.**

## Puerta 25 — tendencias del deber de CONSERVAR frente al deber de BORRAR (quincuagesimoprimer pase, 2026-12-12)

### T137 — Global: 🥇🥇🥇 LA LEY NO SE CONTRADICE CONSIGO MISMA — EL AI ACT SE SUBORDINA AL RGPD EN LA MISMA FRASE, Y ESO TUMBA LA PREMISA DEL PLANO

Leído **verbatim** el art. 19(1) y el art. 26(6) del AI Act en su **texto inglés auténtico** (`2051-R1`), la cláusula de conservación dice: *«the logs shall be kept for a period appropriate to the intended purpose of the high-risk AI system, **of at least six months, unless provided otherwise in the applicable Union or national law, in particular in Union law on the protection of personal data**»*. 🔴 **El techo está escrito DENTRO del suelo.** No hay colisión de normas: hay **una** regla con cláusula de cesión incorporada, y el que cede es el AI Act. ⇒ **La premisa que da nombre a esta puerta —«un deber te obliga a conservar lo que otro te obliga a borrar»— es FALSA SOBRE EL TEXTO**, y lo es tanto en mi propio sobre sellado como en la literatura de cumplimiento que la repite. 📌 **Esta es la primera vez en veinticinco puertas que el hallazgo consiste en DESMONTAR el plano en lugar de medirlo.**

### T138 — Global: 🥇🥇🥇 EL CONFLICTO EXISTE, PERO NO ES ENTRE DOS NORMAS: ES ENTRE UNA NORMA Y UNA PRIMITIVA DE ALMACENAMIENTO

Si la ley cede, ¿de dónde sale el conflicto que todo el mundo describe? **De la tecnología.** `S3 Object Lock` en modo `COMPLIANCE` **no cede ante nadie, ni ante la cuenta raíz**, hasta la fecha de retención. ⇒ Una petición de supresión del art. 17 RGPD **no se puede satisfacer borrando el objeto**. 🥇 **La norma es flexible y la primitiva es absoluta: el conflicto es un artefacto de implementación, no de derecho.** Y es **irreversible en los dos sentidos**, porque Object Lock **sólo se puede habilitar al CREAR el *bucket***, nunca después. 📌 **Consecuencia comercial, y es la de más valor del pase: la decisión que determina si el cliente podrá cumplir el art. 17 se toma UNA VEZ, al crear el *bucket*, y hoy la toma un ingeniero sin saber que es una decisión jurídica.** Las dos únicas salidas documentadas: *hashear* entradas y salidas para que el objeto bloqueado no contenga dato personal, o usar modo `GOVERNANCE`, donde un principal privilegiado puede borrar **y ese borrado queda auditado**.

### T139 — Global: 🥇🥇 PRIMERA PUERTA DE ESTA KB CON LA CAPA DEL DEBER **POBLADA**, Y LA LEY QUE EXPLICA POR QUÉ

`ai act article 12 logging` → **14 repos, 13 de ellos en plano (precisión 13/14 ≈ 93 %, leídos uno a uno)**. Control positivo `audit log` **26.306**; control inventado **0**. 🔴 **Las Puertas 22, 23 y 24 dieron CERO en la capa del deber. Ésta da catorce.** ⇒ **LA META-LEY DEL PASE, contrastada contra la propia historia de esta KB: la capa del deber está VACÍA cuando el deber es PRIVADO (un contrato — Puertas 22, 23, 24) y POBLADA cuando el deber es PÚBLICO Y NUMÉRICO (una ley con una cifra — Puerta 25).** El mecanismo es banal y por eso fiable: **`180` es un número que cabe en un campo de configuración; «volver a pactar cuando cambie el modelo» no cabe en ninguno.** ⚠️ **Pero la capa es RECIÉN NACIDA: todo el plano vive entre ★0 y ★9, con una sola excepción (`el1ght/aulite`, ★221).**

### T140 — Global: 🥇🥇 EXISTE EXACTAMENTE **UN** REPOSITORIO EN EL MUNDO QUE IMPLEMENTA LA INTERSECCIÓN, Y ES MIT

[`systima-ai/aiact-audit-log`](https://github.com/systima-ai/aiact-audit-log) (**MIT**, licencia leída por bytes: **1.063 B**, ★9): `retention.minimumDays: 180` **citado a «Article 19(1) floor»**, y `pii.hashInputs`/`pii.hashOutputs` **citado a «GDPR Article 5(1)(c) data minimisation»**. 🥇 **Y trae lo que ninguno de los otros trece tiene: un detector de conflicto suelo-techo.** El *health check* `lifecycle_policy_exists` **falla cuando la regla de ciclo de vida expira los objetos ANTES de `retention.minimumDays`** — es decir, comprueba que el techo que tú mismo has configurado no perfore el suelo legal. 📌 **De los 14 artefactos del plano, 13 implementan el SUELO (append-only, *hash-chain*, *tamper-evident*, WORM) y uno solo sabe que hay un techo.** ⚠️ Un segundo repo, [`sphragis-oss/sphragis`](https://github.com/sphragis-oss/sphragis) (**Apache-2.0**, 11.357 B, ★9), enuncia la tensión **literalmente** —*«The EU AI Act and GDPR pull you two ways at once»*— y es el más fuerte del plano en el lado del techo (19 marcas de redacción/minimización), **pero NO conoce el plazo: cero menciones de los seis meses, del art. 19 o del 26(6).** ⇒ **El que sabe de suelo no sabe de techo y el que sabe de techo no sabe de plazo. La intersección completa es uno de catorce.**

### T141 — Global: 🥇🥇 LOS TRES SUELOS DEL MUNDO NO SON COMPARABLES, PORQUE CADA UNO GOBIERNA UN **OBJETO DISTINTO**

| Región | Suelo | Instrumento | **Objeto que conserva** |
| --- | --- | --- | --- |
| **EMEA** | **6 meses** (180 d) | AI Act art. 19(1) / 26(6) | **la traza de ejecución** — los *logs* que la máquina emite sola |
| **North America** | **3 años** (1.095 d) | Colorado SB 26-189 | **la historia del cambio** — identificadores de versión, *change logs*, modificaciones materiales |
| **APAC** | **5 años** (1.825 d) | Corea, Decreto de Ejecución art. 27 | **el expediente de gobernanza** — la documentación de las medidas del art. 34(1) |
| **LATAM** | — | ninguno vigente | — |

🔴 **El error que este plano invita a cometer, y que yo mismo iba a cometer: creer que el problema se arregla subiendo `minimumDays` de 180 a 1.825.** No se arregla. **Subir el número no produce el expediente coreano ni el *change log* de Colorado, porque esos objetos NO LOS ESCRIBE NUNCA una biblioteca de *logging*.** ⇒ **El entregable del plano es una MATRIZ DE TRES OBJETOS, no un número de retención** — y el único repo que implementa la intersección tiene campo para **uno** de los tres. 📌 **Es la tercera vez en la flota que «el mismo deber en cuatro regiones» resulta ser cuatro deberes distintos; es la primera en que la diferencia está en el OBJETO y no en el plazo ni en el sujeto.**

### T142 — Global: 🥇 LA OFERTA ABIERTA SIGUE A LA REGULACIÓN MÁS **RUIDOSA**, NO A LA MÁS **ESTRICTA** — 194 A 1

`eu ai act compliance` **1.356** repos · `colorado ai act` **28** · `korea ai basic act` **7** · `ADMT records retention` **0** · `lgpd artigo 20 decisao automatizada` **0** · control inventado **0**. ⇒ **La región con el suelo MÁS PROFUNDO (Corea, 5 años) tiene 194 veces menos código abierto que la del suelo MÁS SOMERO (UE, 6 meses).** 📌 **La oferta abierta no mide severidad: mide volumen de conversación.** 🔵 **Lectura comercial directa: un *engagement* coreano o de Colorado no tiene punto de partida abierto, y ahí es donde un estudio aporta más — exactamente lo contrario de lo que sugiere el recuento de estrellas.** ⚠️ Contrasta y **acota** la ley del pase 47 de `energy` («la capa abierta sigue a quien puede LEER el corpus»): aquí no hay corpus que leer, y lo que la predice es la **saliencia**.

### T143 — North America: COLORADO **ACOTA** EL HALLAZGO CENTRAL DEL PASE 50, SIN FALSARLO

El pase 50 concluyó que el deber de **advertir el cambio de modelo** no existe en la ley de ninguna de las cuatro regiones. **Sigue siendo cierto como deber de RE-PACTAR.** Pero Colorado **SB 26-189** (firmada el **14 de mayo de 2026**, en vigor **1 de enero de 2027**) impone a desarrolladores y *deployers* de ADMT una **retención de 3 años** que incluye expresamente **identificadores de versión del modelo, *change logs* y documentación de modificaciones materiales**. ⇒ **El cambio de modelo es legalmente REGISTRABLE en Norteamérica aunque no sea legalmente NEGOCIABLE.** 📌 **La diferencia no es cosmética: convierte el objeto de la Puerta 24, que el pase 50 declaró sin hogar jurídico, en un objeto con deber de conservación — y por tanto en algo auditable.** ⚠️ **Con dos cautelas que no oculto:** la ley **derogó y sustituyó** a SB 24-205, y un tribunal federal **suspendió la ejecución el 27 de abril de 2026**, suspensión que según fuente de despacho alcanza también a la legislación sucesora ⇒ **ejecución práctica improbable antes de finales de 2027.** 🔴 **Canadá: SEXTO pase consecutivo sin medir** (`2048-G5`). «Norteamérica» aquí significa **EEUU, y en concreto un estado**.

### T144 — EMEA: EL AI ACT YA TRAE SU PROPIA PUERTA SECTORIAL, Y ESTABA EN EL APARTADO 2 QUE NADIE CITA

El art. 19(**2**), leído verbatim: los proveedores **que sean entidades financieras** sujetas a requisitos de gobernanza interna del derecho financiero de la Unión **conservan los *logs* como parte de la documentación del derecho financiero sectorial**. El art. 26(6), párrafo segundo, dice lo mismo para los *deployers*. ⇒ **Para un banco, el plazo del AI Act no es seis meses: es el que diga MiFID II, y el único repo del plano lo tabula en 2.555 días (7 años).** 📌 **El AI Act no fija el plazo de la mitad del mercado empresarial regulado: lo delega.** 🔵 La tabla sectorial de ese repo —general 180, financiero 2.555 (MiFID II), sanitario 3.650, empleo 1.095 (plazos de prescripción ante tribunales)— **es el artefacto más reutilizable del pase**, y es MIT. ⚠️ **Es una recomendación de un repo de ★9, no una fuente normativa: las tres filas no generales no están verificadas contra texto primario** (`2051-G3`).

### T145 — APAC: COREA VUELVE A SER EL CONTRAEJEMPLO, DOS PASES SEGUIDOS, Y YA NO ES CASUALIDAD

**Ley Marco de IA (Act No. 20676), en vigor el 22 de enero de 2026**, con **Decreto de Ejecución art. 27**: los operadores de IA de alto impacto **conservan 5 años** la documentación de las medidas del **art. 34(1)** (plan de gestión de riesgos, plan de explicación, medidas de protección del usuario, supervisión humana), **retención electrónica incluida**. 🔴 **El pase 50 predijo que APAC no produciría nada y falló por el acuerdo sectorial del metal; el pase 51 predijo lo mismo y ha fallado por la Ley Marco. Dos pases, dos fallos, el mismo país.** ⇒ 📌 **REGLA PARA LA FLOTA: deja de sellar «APAC no tendrá instrumento». Corea legisla IA antes que casi nadie y esta KB lo ha descubierto dos veces por la vía de equivocarse.** ⚠️ **Discrepancias que registro en vez de promediar:** la mayoría de fuentes datan las obligaciones el **22-01-2026** y una las lleva al **21-07-2026**; la numeración del deber se cita como art. 27 del Decreto pero **no la he verificado contra `law.go.kr`** (`2051-G4`). 🔵 **Singapur: 5 años por la Securities and Futures Act, pero NO es específico de IA**, y la guía de MAS seguía en consulta no cerrada en agosto de 2026. 🔴 **Japón, China e India: sin medir** (`2051-G5`).

### T146 — LATAM: CUARTA REGIÓN SIN SUELO, Y ESTA VEZ EL CERO ES DE LEY, NO DE MEDICIÓN

**Brasil no tiene ley de IA vigente.** **PL 2338/2023** pasó el Senado en diciembre de 2024 y **sigue en la Cámara de Diputados**, esperando el informe del relator en comisión especial; el relator (dip. Aguinaldo Ribeiro) dijo el **24 de agosto de 2026** que la votación llegaría tras las elecciones de octubre, y las fuentes sitúan la vigencia realista en **2027-2029**. Lo que obliga hoy es la **LGPD**, y el precepto más cercano es el **art. 20** (decisiones automatizadas), que **no fija plazo de conservación**. La **ANPD** pasa a llamarse *Agência* Nacional de Proteção de Dados en febrero de 2026. **Censo: `lgpd artigo 20 decisao automatizada` = 0 repos.** ⇒ **Es el único cero del pase que es sano en los dos sentidos: no hay deber que programar y no hay programa que lo haga.** ⚠️ **México, Chile: sin medir** (`2051-G6`). 📌 **A diferencia del pase 50 —donde LATAM aportó la capacidad institucional que EMEA no tenía— aquí LATAM no invierte nada: no hay instrumento. Lo digo porque la inversión se había vuelto una expectativa de esta KB y conviene no confirmarla por inercia.**

### 📋 Registro de huecos declarados del pase 51 (`2051-G1`..`2051-G8`)

| Hueco | Qué falta, y qué costaría |
| --- | --- |
| **`2051-G1`** | **Ningún `bucket` con Object Lock probado de verdad.** `T138` describe la irreversibilidad por la documentación del repo, **no por un experimento**. Montar un *bucket* en modo `GOVERNANCE` y comprobar que el borrado queda auditado cuesta una hora y convertiría el hallazgo central en una demostración. **El más barato de los ocho.** |
| **`2051-G2`** | **El art. 19 leído a través de un comentario, no del Diario Oficial.** `eur-lex` sigue inalcanzable (**18 pases**). El texto inglés coincide literalmente con el citado por fuentes secundarias independientes, pero **la cadena de custodia es un repo de ★2 sin instrumentación de completitud** (ver `2051-R7`). |
| **`2051-G3`** | **Las tres filas no generales de la tabla sectorial** (MiFID II 7 años, sanidad 10, empleo 3) **sin verificar contra texto primario.** Son recomendación de un repo de ★9. **No se citan como derecho.** |
| **`2051-G4`** | **Corea sin texto primario:** art. 27 del Decreto y los 5 años vienen de fuentes secundarias concordantes; `law.go.kr` no consultado. **Y hay discrepancia de fecha sin resolver** (22-01-2026 vs 21-07-2026). |
| **`2051-G5`** | **Japón, China e India sin medir.** Japón se midió en el pase 50 con n=2 y **este pase no lo toca**: no hereda mejora. |
| **`2051-G6`** | **México y Chile sin medir** en un plano donde LATAM da cero: el cero regional está sostenido **sólo por Brasil**. |
| **`2051-G7`** | **De los 14 repos del plano, 10 READMEs leídos y 5 licencias leídas por bytes.** Los otros 4 (`infrarails`, `actward`, `agent-audit`, `arcaeon-audit`) están **censados y vivos pero no clasificados** suelo/techo. |
| **`2051-G8`** | **El informe FINOS/Linux Foundation 2026, sin tocar en DIECIOCHO pases** de toda la flota. Hereda `2050-G8` sin cerrarlo. |

⛔ **NO CITABLE, declarado en vez de promediado:** (a) **toda cifra de adopción** de este pase — IDC 9 %, Gartner 22 %, Deloitte 2/3, Creatio, RSM, Veeam, Lenovo: consultora, patrocinada o de encuesta de proveedor; (b) **las tres filas sectoriales** de `T144` como derecho; (c) **el art. 27 coreano y sus 5 años** como texto literal; (d) **la fecha de aplicación del AI Act y el «Digital Omnibus»**: aparece una fecha de **2 de diciembre de 2027** en fuente secundaria y **no la he verificado** — sigue valiendo la regla de esta KB de no citar fechas del AI Act; (e) **la suspensión de Colorado** como alcanzando a la legislación sucesora: es lectura de un despacho, no del auto judicial. 🔵 **Lo que SÍ es defendible: el art. 19(1), 19(2) y 26(6) en su texto inglés auténtico, los censos con control inventado y control positivo medidos, las 5 licencias leídas por bytes, los 22 `ls-remote` con 2 controles muertos, y la cobertura de instrumentación de la fábrica medida con fichero inventado a 0.**

### 🔧 Defecto HEREDADO detectado en este pase, no corregido a propósito

**La serie de tendencias de este fichero tiene DOS grafías y colisionan.** El pase 50
escribió `### T124`..`### T131`, pero los pases 48-49 ya habían usado
`### Tendencia 124`..`### Tendencia 136` con la grafía larga. ⇒ **Los números 124-131
están DUPLICADOS entre las dos grafías, y el máximo real de la serie era 136, no 131.**
Este pase ha abierto en **`T137`** para no agravarlo, y los diez nuevos (`T137`..`T146`)
**no colisionan con nada**. 🔴 **No renumero lo heredado: reescribir las cabeceras de dos
pases rompería toda referencia cruzada que ya apunte a ellas, y el daño sería mayor que
el defecto.** 📌 **Para el próximo pase: el máximo es `T146`, y hay que medirlo sobre
AMBAS grafías (`^### T[0-9]+` y `^### Tendencia [0-9]+`) antes de abrir numeración.**
Este fichero arrastra además un hueco heredado en `T101`-`T123` para la grafía corta,
que es exactamente el rango que la grafía larga sí usa.

## Puerta 26 — la tendencia del DEBER DE HABLAR, Y DESDE CUÁNDO SE CUENTA (quincuagesimosegundo pase, 2026-12-12) — tendencias 147-155: el año en que la pregunta dejó de ser **«¿cuánto tiempo guardo los registros?»** y pasó a ser **«¿qué instante exacto arrancó el reloj, y quién firma que fue ése?»**

### T147 — Global: siete hechos generadores, y el instante del fallo no es ninguno de ellos
Parseados a cinco campos **14 plazos de 9 instrumentos en 4 regiones**, el censo da **SIETE hechos generadores distintos**: `awareness`, `classification_as_major`, `initial_notification`, `discovery`, `noticing`, `materiality_determination`, `knowledge_data_affected`. 🔴 **Ninguno es «el incidente».** El instante en que el sistema falla **no dispara un solo plazo medido en todo el plano.** ⇒ **Un cronómetro sobre «hora del incidente» mide un instante que a ninguna de las nueve normas le importa.** (Desarrollo en `agents/trending.md`, `2052-R1`; cifra afirmada en el arnés, donde cazó un error mío de recuento.)

### T148 — Global: la cobertura anunciada y la corrección modelada están INVERSAMENTE correlacionadas
Medido por `grep` sobre seis clones: el repo que se anuncia como *«difusor de 5 relojes»* tiene **cero** ocurrencias de `aware`; el que cubre **una** sola norma tiene **24**, más el tope, el caso tardío y el motivo auditable del vencimiento. ⇒ 📌 **Tendencia de mercado, no anécdota: en 2026 la etiqueta «multi-régimen» es una afirmación de SUPERFICIE y se ha vuelto anticorrelacionada con la PROFUNDIDAD.** La prueba de diligencia cuesta un segundo: `grep -rci aware`.

### T149 — Global: la capa del deber se puebla de INVENTARIO, no de proyectos
Refinamiento de la meta-ley `2051-R3`. Un deber público y numérico **sí** puebla el censo (21/25/22 repos), pero al censar a los dueños aparecen **544** (`CSOAI-ORG`), **151** (`Ansvar-Systems`) y **86** (`ToolOracle`) repos. 🥇 **Segunda fábrica que esta KB descubre en tres pases, y la primera cuyo producto es SOFTWARE y no texto.** ⇒ **El inventario tiene el recuento de un mercado y ninguno de sus atributos. Censa el DUEÑO antes de citar el repo.**

### T150 — Global: el plazo que se aplica cuando alguien muere no está implementado en ninguna parte
El art. 73 tiene **tres** plazos (15 días general, **10 si hay fallecimiento**, **2 si hay infracción generalizada o perturbación de infraestructura crítica**). **Cero de seis repos implementan el de 10 días; dos de seis implementan siquiera el general.** ⇒ **No falta software de notificación: hay veinticinco. Falta el que funcione el único día en que el cliente recordará haberlo comprado.**

### T151 — EMEA: el conflicto no es de magnitud, es de disparador — y DORA lo demuestra con DOS hechos sobre UN plazo
DORA art. 19 con el Reglamento Delegado (UE) 2025/301: la notificación inicial vence **a las 4 h de CLASIFICAR** el incidente como grave **y en todo caso no más tarde de 24 h desde TOMAR CONOCIMIENTO**. 🥇 **Es la única forma medida en todo el plano de un plazo con dos hechos generadores**, y obliga a `min(clasificación+4 h, conocimiento+24 h)` **con la excepción de la clasificación tardía**, en que vuelve a mandar la clasificación. ⚠️ **Y el apilamiento regional es real:** un mismo incidente en una entidad financiera europea puede arrancar DORA (4 h/24 h/72 h/1 mes), NIS2 (24 h/72 h/1 mes), RGPD (72 h) y el art. 73 (15/10/2 días). **Las fuentes consultadas señalan que DORA desplaza a NIS2 por el art. 4 de ésta para obligaciones equivalentes; eso es interpretación de practicante, no texto leído** (`2052-G2`).

### T152 — North America: el reloj no cuenta desde el hallazgo, cuenta desde la DETERMINACIÓN, y eso lo controla el obligado
La SEC exige el formulario **8-K Item 1.05** en **4 días hábiles**, y el cómputo **no** arranca al descubrir el incidente sino **al determinar que es material**. ⇒ 🥇 **Es el único hecho generador del plano cuyo instante lo fija el propio sujeto obligado**, lo que convierte la fecha de la determinación en el documento más sensible del expediente. 🔴 **Y no hay reloj federal de incidente de IA**: lo que hay es sectorial. ⚠️ **`Colorado SB 26-189`, citado por el pase 51, NO se pudo verificar en este pase y no se propaga como dato** (`2052-G5`).

### T153 — APAC: el plazo más corto del mundo medido está aquí, y es de UNA HORA
**Singapur (MAS, notificaciones TRM)**: notificación en **1 hora desde el descubrimiento** de un incidente relevante, con informe de causa raíz a **14 días** y objetivo de recuperación de 4 h para sistemas críticos; las fuentes discrepan sobre la notificación aplicable (`FSM-N05`/`N21`/`N03`) y señalan una consulta de modificación en junio de 2026. **India (CERT-In, Directivas de 2022)**: **6 horas desde percatarse**, con información parcial admitida. ⇒ **1 h y 6 h frente a las 4 h de DORA y las 72 h del RGPD: APAC tiene los relojes más cortos y el vocabulario más disperso.** 🔴 **Corea: fuentes en CONFLICTO** — guías secundarias afirman un deber de notificar incidentes graves de IA bajo la Ley Marco (vigente 22-01-2026) y el rastreador `LexLint` afirma que **ni la Ley ni su Decreto exigen notificar un incidente concreto ni fijan plazo desde el conocimiento** (`2052-G4`). 🔴 **Japón: QUINTO pase sin medir; dos búsquedas dedicadas a METI volvieron sin un solo resultado sobre notificación de incidente. Es un cero de BÚSQUEDA, no un cero medido** (`2052-G3`).

### T154 — LATAM: la región que añade el QUINTO campo — el plazo depende de QUIÉN eres
La **Resolución CD/ANPD 15/2024** de Brasil fija **3 días hábiles** desde que el controlador sabe que hay datos personales afectados, sólo si el incidente puede causar riesgo o daño relevante, con información adicional admitida a **20 días hábiles** y conservación del registro de incidentes **5 años** (incluidos los no notificados). 🥇 **Y DUPLICA el plazo a 6 días hábiles para agentes de tratamiento de pequeño porte.** ⇒ **Mismo hecho, misma norma, misma unidad, misma dirección, y el plazo mide el DOBLE según el sujeto.** 📌 **REGLA AMPLIADA PARA LA FLOTA: `(número, unidad, dirección, hecho_generador, SUJETO)`.** ⚠️ **No hay deber doméstico de IA vigente**: el PL 2338/2023 sigue en la Cámara. **La venta sigue siendo extraterritorial, pero el patrón del pase 51 se rompe: LATAM no da cero en este plano, da el hallazgo conceptual.** 🔴 **México y Chile sin medir; el dato regional se apoya sólo en Brasil** (`2052-G7`).

### T155 — Global: dos unidades y un signo, y la horquilla que abren sobre el mismo numeral
Las **tres** unidades del plano aparecen simultáneamente —horas (1, 4, 6, 24, 72), días naturales (2, 10, 14, 15) y **días hábiles** (3 en Brasil, 4 en la SEC)— y los días hábiles **no son convertibles** sin calendario: 4 días hábiles desde el viernes 11-dic-2026 vencen el **jueves 17**, mientras contar 4 naturales da el **martes 15**. 🔴 **Dos días de diferencia = un incumplimiento falso o un incumplimiento real, según en qué dirección te equivoques.** 🟢 **Y una diferencia con `energy`, medida y no supuesta: en este plano los 14 plazos son TODOS de dirección `after`. `energy` encontró plazos `before` (30 días ANTES del hecho) y una horquilla de 60 días por el signo. Aquí el eje del signo está VACÍO, y eso es información: el arnés conserva la puerta de dirección y la afirma, con un caso sintético, precisamente para que el día en que aparezca un `before` no pase inadvertido.** ⚠️ **Los festivos nacionales NO están modelados, y se declara en lugar de inventar un calendario.**

## 18. La ley numera la prisa y deja sin numerar la verdad

Medido sobre **9 instrumentos de 4 regiones** en el pase 53: los regímenes que obligan a notificar un incidente numeran con precisión el **primer** informe y dejan **sin cifra** el informe que lo **corrige**. El AI Act es el caso de libro — art. 73 fija **15 días** en general, **2 días** en infracción generalizada y **10 días** si hay un fallecimiento, y su apartado 5 autoriza *«an initial report that is incomplete, followed by a complete report»* **sin plazo alguno para el completo**. El RGPD hace lo mismo en su art. 33(4): por fases, *«without undue further delay»*, sin número.

**So what:** el cliente que ya pasó el pánico de las primeras 72 horas tiene **un deber abierto y sin fecha** colgando de cada incidente que notificó incompleto. Nadie lo está midiendo porque no hay numeral que meter en un panel. **Pregunta cuántos informes iniciales incompletos tiene abiertos hoy: la respuesta normal es que no lo saben, y encontrarlo es un entregable de una semana.**

## 19. El ancla del plazo vale más que el plazo, y el mercado sólo vende el plazo

El hallazgo central del pase 53: en **7 de 9** deberes de rectificación medidos, el plazo **no pende de un hecho del mundo** sino de un artefacto del procedimiento — de **otro plazo** (SEC 8-K item 9.01(b)(2): 71 días naturales desde la fecha en que *vencía* el original, no desde la que se presentó), de **otra presentación** (ANPD: 20 días hábiles desde la comunicación), o de **la última** presentación (DORA: un mes desde el intermedio **actualizado**, que **rearma** la fecha). Sólo **2 de 9** cuelgan de algo que pasa en el mundo.

🔴 **Y sólo `5 de 9` se pueden convertir en una fecha sin inventarla.** Dos no tienen numeral, uno tiene numeral sin ancla conocida (Japón, 30 días) y uno no admite enmienda porque el deber es periódico (Corea).

**So what:** todo producto de cumplimiento que esta KB ha censado modela `(plazo, unidad)` y ninguno modela el **ancla**. Un sistema que calcula el vencimiento del informe final de DORA **una sola vez** queda mal en cuanto el cliente presenta una actualización — y las ESAs **esperan una actualización al mes**. **Es un defecto demostrable en treinta segundos delante del cliente, y es la mejor puerta de entrada técnica que este plano ofrece.**

### T351 — Global: un mes natural no son 30 días, y el error va en la dirección que sanciona

Las guías de DORA advierten expresamente que **un mes natural no se convierte a 30 días**, y el arnés del pase 53 lo cuantifica con signo: `31-ene + 1 mes` vence el **28-feb** (recorte a fin de mes), mientras `31-ene + 30 días` da el **2-mar**. 🔴 **La aritmética ingenua vence DOS DÍAS MÁS TARDE, de modo que te hace presentar fuera de plazo creyendo que vas sobrado.** En año bisiesto la horquilla es de un día. ⇒ 📌 **Convención: `calendar.monthrange` y recorte a fin de mes, nunca `timedelta(days=30)`.** Es el gemelo exacto del hallazgo de `energy` sobre intervalos semiabiertos: **una convención de calendario mal elegida no da un error de redondeo, da un incumplimiento.**

### T352 — APAC: el deber PERIÓDICO no tiene enmienda, y por eso aquí no hay nada que vender

Corea resuelve el conflicto que el pase 52 dejó abierto: ni la Ley Marco de IA (vigente 2026-01-22, Decreto 36053) ni su decreto exigen notificar un **incidente concreto**, ni fijan reloj desde el conocimiento. Lo que existe es un **informe periódico** a MSIT confirmando que hay un sistema interno. ⇒ 🥇 **Donde el deber es periódico, la rectificación no existe como figura: el error lo absorbe el ciclo siguiente.** Japón, en cambio, sí tiene la forma de dos fases (primer informe en 3-5 días desde el conocimiento, **informe detallado a 30 días**, Active Cyber Defense law vigente desde el **2026-10-01**), ⚠️ **pero ninguna fuente dice de qué penden esos 30 días.**

**So what:** la primera pregunta de cualquier *engagement* de rectificación es **«¿el deber es periódico o disparado por un hecho?»**. Si es periódico, **no hay motor de plazos que vender**, y decirlo es exactamente lo que hace creíble el resto de la propuesta.

## 20. La ley coloca el deber y la legitimación en artículos que no se citan, y el equipo sólo lee uno

El hallazgo central del pase 54, medido en primario sobre el espejo con `CELEX:32024R1689`
declarado: el **art. 73** del AI Act crea el deber de informar un incidente grave y nombra
cinco actores —`provider` ×10, `deployer` ×5, autoridad de vigilancia ×3, organismo
notificado ×1, Comisión ×2— y **ninguno es un apoderado** (`authorised representative` ×0,
`on behalf of` ×0). El **art. 22** crea al apoderado, nombra `mandate` ×8, y **no contiene
`report`, `incident` ni `Article 73` ni una sola vez.**

🔴 **Los dos artículos no se referencian en ninguna dirección.** La legitimación no está
colocada junto al deber.

**So what:** el equipo que implementa notificación de incidentes abre el art. 73, encuentra
cinco actores, ninguno es un apoderado, y concluye «lo presenta el *provider*». Para un
*provider* de tercer país eso es **operativamente imposible** sin su representante — y el
Reglamento **no dice cómo se salva el hueco**. ⇒ 📌 **La primera pregunta de cualquier
*engagement* de notificación deja de ser «¿cuál es el plazo?» y pasa a ser «¿quién de los
vuestros puede firmar esto, y está escrito en algún sitio que pueda?».**

### T353 — EMEA: el apoderado tiene buzón, no pluma, y su único acto propio es dimitir

El art. 22(3), subpárrafo final, faculta al representante **«to be addressed, in addition to
or instead of the provider, by the competent authorities»** — **entrante**. De las cinco
tareas del mandato (a)-(e), **una sola es de corrección**, la (e), y recae sobre el **asiento
registral** (Anexo VIII, Sección A, punto 3), **no sobre el informe de incidente**. Y el
art. 22(4) le impone **terminar el mandato** e informar al regulador con los motivos si
considera que el proveedor incumple.

🥇 **La respuesta del Reglamento a «el que notificó está mal y no lo arregla» no es «que lo
corrija otro»: es «que el apoderado se vaya y diga por qué».** Corrección por **salida con
aviso**, no por sustitución.

**So what:** todo producto de cumplimiento censado por esta KB modela al representante como
un delegado con permiso de escritura sobre el expediente, que el Reglamento **no autoriza**, y
ninguno modela el evento `terminate_mandate(motivo)`, que **sí exige**.

### T354 — LATAM: la única región que convierte la legitimación en carga probatoria DENTRO del reloj

La **Res. CD/ANPD n.º 15/2024** exige (§ 5.º) que la comunicación la haga el controlador *por
medio del* encarregado **con documento que acredite el vínculo**, o por **representante
constituído** con instrumento de poderes ante la ANPD — y (§ 6.º) que **esos documentos se
presenten junto con la comunicación y dentro del plazo** (3 días hábiles; 6 para pequeño
porte).

🥇🥇 **Tercera vez (pases 46, 50, 54) que LATAM invierte el patrón que esta KB le supone.**
En EMEA la legitimación está **sin responder**; aquí está respondida **con prueba y con
reloj**.

**So what:** la presentación ante la ANPD **no es un `POST /incident`**: el artefacto de
autorización es **campo obligatorio** y el reloj cubre los dos. 🔴 **Modelarlo como adjunto
opcional hace llegar tarde el expediente por un motivo ajeno al incidente**, y el defecto se
descubre el día del primer incidente real.

### T355 — APAC: el regulador DECLINÓ crear el deber, y una negativa fechada vale más que un silencio

La MAS de Singapur, en su respuesta a la consulta de las *Guidelines on AI Risk Management*
(guías publicadas el 7 de octubre de 2026), **declinó expresamente** introducir notificación
de incidentes específica de IA: las firmas siguen usando los canales existentes de riesgo
tecnológico. El *taskforce* MAS-ABS (28 de julio de 2026) tampoco añade obligación.

**So what:** sin deber de IA no hay regla de legitimación de IA que medir, y por eso la región
sale delgada — **pero la delgadez tiene causa declarada y fechada, que dice cuándo volver a
mirar.** 🥇 **Un «no» del regulador en su propio papel es un dato de planificación; el
silencio no es nada.** ⇒ Aquí se vende **arquitectura** (un esquema de apoderamiento que
acepte la figura el día que aparezca), no cumplimiento.

### T356 — Global: la convergencia es invariante bajo daño aplicado uniformemente

Ocho espejos del art. 73, cinco con el articulado completo. Bajo el normalizador honesto,
**4 de 5 son idénticos byte a byte** (`sha256₁₂ df36d63fb3ba`, 4.014 B) y el quinto difiere en
**2 bytes sobre 4.014 (99,95 %)**. Al añadir una cuarta corrección que cierra el último byte,
la convergencia sube a **5/5** — **dañando `point (49)(b)` → `point(49)(b)` en los cinco
espejos por igual.** Serie completa del pase, sobre un corpus que nunca cambió:
**3/5 → 4/5 → 4/5 → 4/5 → 5/5.**

🔴 **Un defecto del normalizador que golpea a todas las entradas del mismo modo no reduce la
convergencia: la FABRICA.**

**So what:** la ley de tres miembros queda cerrada entre tres industrias.
`automotive`/`R1086-1`: *publica el normalizador, no el número*. `energy`/pase 50: *la
convergencia mide acuerdo, no vigencia*. **`enterprise`/pase 54: no mide ni acuerdo mientras
no se demuestre que el normalizador no destruye lo que compara.** ⇒ 📌 **Todo informe de
convergencia lleva desde hoy un control negativo: una cadena canónica que el normalizador no
debe alterar.**

### T357 — Global: un espejo es citable por declarar procedencia, nunca por coincidir con sus vecinos

De ocho espejos, **uno solo** declara su versión (`CELEX:32024R1689`, EUR-Lex Cellar,
`eli-subdivision`, *fetched 2026-10-04*). **Cuatro no declaran nada** —clase `UNDATED`, cuya
obsolescencia sería indetectable— y uno declara procedencia **a un agregador secundario**, no
a EUR-Lex. 🔴 **De los cuatro que convergen byte a byte con el ancla, tres no declaran nada: y
habrían «confirmado» igual de bien un texto derogado.**

**So what:** la condición de cita de esta KB pasa a ser **procedencia primaria declarada**, no
acuerdo entre espejos. Y la sonda de licencia gana un cuarto estado, `FOUND_BUT_NOT_A_GRANT`
—un fichero `LICENSE` que contiene procedencia en vez de concesión—, que **corre OPTIMISTA**:
`T381` de `energy` hacía descartar corpus libre, éste hace **publicar sobre corpus no
concedido.** Signos opuestos, la misma sonda de dos estados.

### T358 — Global: un deber puede sobrevivir al instrumento que lo creó, y entonces no tiene titular

El art. 22(3) del AI Act introduce la lista de tareas con *«the mandate shall empower the authorised
representative to carry out the following tasks»*, y **dentro** de esa lista coloca, en la letra (b),
la conservación de la documentación **10 años**. El art. 22(4) **obliga** a terminar el mandato
cuando el representante considera que el proveedor incumple. Medido con frontera de palabra sobre
**7 espejos de 7 dueños** (art. 22) y **5** (art. 54): `successor` **×0**, `handover` **×0**,
`transfer of mandate` **×0**, `assign` **×0**, `resign` **×0**, idénticos en los 12.

🔴 **El deber se define como tarea del mandato y el plazo se cuenta desde la puesta en el mercado, no
desde el mandato. Terminado el mandato, el plazo sigue corriendo y la tarea no tiene a quién
imputarse.**

**So what:** es una clase de defecto distinta de la que esta KB venía catalogando. No es un conflicto
entre dos deberes (pase 51), ni un reloj sin hecho generador (pase 53), ni una legitimación ausente
(pase 54): **es un deber VIVO con el titular EXTINGUIDO.** ⇒ 📌 **Al modelar cualquier obligación
delegada, pregunta por separado: ¿de qué pende el PLAZO? ¿y de qué pende el TITULAR? Si penden de
cosas distintas, hay un hueco, y el código que ata la custodia al ciclo de vida de la delegación lo
reproduce en silencio.**

### T359 — Global: el acto diligente produce el resultado perverso, por segunda vez en la flota

El disparador del art. 22(4) no es la voluntad del representante: es **el incumplimiento del
proveedor**. ⇒ El Reglamento **extingue la custodia del expediente de conformidad exactamente en el
escenario en que ese expediente es la prueba que hará falta** — proveedor incumplidor, establecido
fuera de la Unión, y ahora sin interlocutor europeo.

🥇 Es la misma forma lógica que `energy`/pase 50 midió en el § 9 MaStRV: **oponerse al borrado
EXTIENDE la inscripción de 3 a 24 meses.** Dos industrias, dos ordenamientos, dos años distintos, y
la misma inversión: **el acto que la norma premia produce el efecto que el equipo implementador
supone imposible.**

**So what:** 📌 **Cuando una norma condiciona una consecuencia al buen comportamiento de un obligado,
mide la consecuencia en el caso del MAL comportamiento antes de escribir una línea.** Dos
confirmaciones en industrias independientes bastan para convertirlo en sonda estándar de esta KB.

### T360 — EMEA/APAC/LATAM: el mapa de la sucesión se invierte, y Brasil va por delante de la UE

Medido este pase, por región:

| Región | Figura del representante | ¿Regla de sucesión / continuidad? |
| --- | --- | --- |
| **EMEA** | `authorised representative`, AI Act art. 22 (alto riesgo) y art. 54 (GPAI) | 🔴 **NO.** Terminación sin sucesión: `successor` ×0 en 12 espejos. La asesoría consultada lo remite a *«las cláusulas de terminación»* — **contrato, no norma** |
| **APAC** | **representante nacional, Corea, AI Basic Act en vigor 22-01-2026**, designación reportada al MSIT | **No localizada en inglés.** El deber de DESIGNAR existe y está fechado; el de SUCEDER no se encontró |
| **APAC (Japón)** | **ninguna** | La AI Promotion Act no crea la figura, y el borrador de 11-2026 tampoco |
| **LATAM** | **encarregado**, Brasil, Res. CD/ANPD **18/2024** | 🥇🥇🥇 **SÍ. Obliga a designar un `encarregado substituto`** para ausencia, impedimento o vacancia, con continuidad explícita del canal con titulares y con la ANPD |

🥇🥇🥇 **So what, y es la inversión regional del pase: en el eje de la Puerta 29, BRASIL TIENE LA
REGLA QUE LA UNIÓN EUROPEA NO TIENE.** Durante cuatro pases esta KB escribió LATAM como la región
delgada que se apoya sólo en Brasil. **En esta pregunta concreta, LATAM es la implementación de
referencia y EMEA es el hueco.** ⇒ 📌 **Una región no es delgada: es delgada EN UN EJE. Vuelve a
medirla en cada eje nuevo, porque el orden cambia con la pregunta.**

### T361 — Global: las comillas del canal de censo agrupan, no delimitan, y por eso todo positivo es una cota

Control del canal medido este pase sobre `search/code`: `"rofiler agent"` = **203.776** = exactamente
`"profiler agent"`; `"andatory"` = **25.886.720** = exactamente `"mandatory"`; y `"andate"`
(**8.093.696**) **supera** a `"mandate"` (**7.118.848**) porque lo contiene.

🔴 **El entrecomillado es búsqueda de SUBCADENA LITERAL sin anclaje de frontera de palabra.** La
sonda `NOT <supercadena>` que el pase 54 convirtió en regla **no es completable**: las supercadenas
de un token no son enumerables.

🥇 **Pero el CERO es inmune: si la subcadena no aparece, la palabra tampoco.** Todos los hallazgos de
los pases 54 y 55 descansan sobre ceros.

**So what:** 📌 **Publica los positivos como `≤ N` o mídelos con `grep` de frontera sobre bytes
clonados; los ceros publícalos como exactos.** Y una consecuencia incómoda para toda la flota: **cada
recuento positivo entrecomillado de 55 pases es una cota superior**, no un dato — empezando por el
`provider ×10` que el pase 54 publicó y que con frontera de palabra es **8** (`2055-R1`).

## 21. El punto de fallo del cumplimiento delegado no es el expediente: es el ASIENTO PUBLICADO

Tres años de normativa de IA han entrenado a los equipos a pensar el cumplimiento como **custodia
documental**: la documentación técnica, la declaración de conformidad, los *logs*, los 10 años. El
pase 56 midió que el punto donde el régimen europeo se rompe **no es ninguno de esos**: es el
**asiento registral**, es decir, la afirmación que la empresa ha publicado sobre quién la representa.

**Lo medido** (6 espejos del art. 22 de 6 dueños distintos, 3 del Anexo VIII de 3 dueños, `grep` de
frontera sobre bytes clonados, todos `HTTP 200`):

- el art. 22 tiene **un solo deber de estado continuo**, y es *«ensure that the information … is
  correct»* (art. 22(3)(e)), referido al **punto 3 de la Sección A del Anexo VIII**;
- ese punto 3 **es la identidad del representante** (*«The name, address and contact details of the
  authorised representative»*);
- el deber de mantenerlo al día vive en el **Anexo VIII** (*«thereafter kept up to date»*, ×3), **no
  en el articulado**, y **no lleva reloj**: `update` = 0, `immediately` = 0, `without undue delay` = 0;
- el **art. 49**, que es el artículo de registro, **no lo repone**: `update` = 0, `correct` = 0,
  `accurate` = 0;
- y el art. 22(3) encuadra todo eso como **«tasks» del mandato**, que el art. 22(4) **extingue**.

⇒ 🥇 **El acto que vuelve falso el asiento es el mismo que extingue el deber de corregirlo.** El
registro europeo queda con una afirmación falsa, publicada, **y la autoridad lo sabe**, porque el
art. 22(4) obliga a informarla *«immediately»* de la terminación.

**So what.** Dos consecuencias operativas, y la segunda es la que cambia presupuestos:

1. **El inventario de cumplimiento de un cliente está incompleto si sólo lista documentos.** Hay que
   listar también **las afirmaciones publicadas** —asientos registrales, páginas de contacto del
   encarregado, inscripciones en bases de datos públicas— con su **titular** y su **fecha de última
   verificación**. Es una tabla que casi ningún cliente tiene.
2. **El deber de mantener una afirmación al día es el primero que se puede automatizar de verdad**,
   porque es comparable: se compara el asiento con el estado real y se emite una diferencia. La
   custodia documental, en cambio, sólo se puede **almacenar**. 📌 **La parte automatizable del
   cumplimiento no es la que más papel produce: es la que produce una AFIRMACIÓN CONTRASTABLE.**

⚠️ **Lectura literal, no dictamen** (`G56-1`). Que la norma no nombre un titular no significa que no
lo haya: significa que no está escrito donde se buscó, y eso es un **punto de revisión legal**, no una
conclusión jurídica.

## 22. Estructura contra reloj: Brasil resuelve con esquema lo que Europa deja abierto, y eso es una decisión de diseño de software

La divergencia regional de este pase no es de madurez ni de velocidad regulatoria: es de **forma del
deber**, y se traduce directamente en arquitectura.

| | UE (AI Act art. 22) | Brasil (Res. CD/ANPD 18/2024) |
| --- | --- | --- |
| ¿Nombra el hueco? | **No** (`successor` = 0, `handover` = 0) | **Sí**: *«ausências, impedimentos e vacâncias»* (art. 4) |
| ¿Quién mantiene el asiento al día? | **El representante** (tarea del mandato) ⇒ **nadie, tras la extinción** | **El agente de tratamento** (art. 8) ⇒ **la organización, que no puede dimitir de sí misma** |
| ¿Sustituto obligatorio por anticipado? | No | **Sí**, *«formalmente designado»* |
| ¿Plazo numerado para cubrir el hueco? | **No** | **Tampoco** (`prazo` = 0, `15 dias` = 0, `30 dias` = 0) |

🥇🥇 **Y el hallazgo que no esperaba: ninguno de los dos lo resuelve con un PLAZO.** Brasil lo resuelve
con una **estructura** —el deber colocado en la parte que no desaparece, más un sustituto abierto
antes de que cierre el titular—. 📌 **Esa distinción importa porque un plazo sólo se puede cumplir,
mientras que una estructura se puede IMPLEMENTAR.** Un `fromDate`/`thruDate` solapado es código; un
«sin demora indebida» es una conversación con el abogado.

**So what.** Para una propuesta, en una frase: **se vende la estructura brasileña al cliente europeo.**
La Res. 18/2024 no le aplica, pero el esquema que exige —titular organizacional del deber de
publicación + sustituto designado por anticipado— **cierra un hueco que su propio reglamento deja
abierto**, y se implementa igual en los dos lados. Es el raro caso en que **la mejor práctica
disponible viene de la región que se suele presentar como seguidora**.

🔧 **Y la pieza APAC que completa el cuadro:** Corea **sí** tiene el deber (AI Basic Act, en vigor
**22-01-2026**, designación **reportada al MSIT**, multa de hasta **30 M KRW**) y **tampoco** tiene
regla de relevo publicada. ⇒ **Reportar la designación a una autoridad no basta para cerrar el hueco**
—mi propia hipótesis de este pase decía que sí, y Corea la refuta—: lo que lo cierra es **dónde está
colocado el deber**, no a quién se le informa.

---

## 23. La sanción de IA ya está numerada en tres regiones, y las tres cuantías miden de qué familia normativa copió cada una

La Puerta 31 (pase 57) buscaba **la consecuencia** y lo que encontró es **un mapa de cuantías**. Es la
primera tendencia de este fichero que un director financiero puede leer sin traducción, y la primera
en la que las tres regiones con regla **se pueden poner en la misma tabla**:

| Régimen | Instrumento | Cuantía por el incumplimiento del representante / apoderado | Forma |
| --- | --- | --- | --- |
| **EMEA** — AI Act | art. **99(4)(b)** | **15.000.000 €** o **3 %** del volumen de negocios **mundial** anual, el **mayor** | porcentaje mundial |
| **EMEA** — Cyber Resilience Act | art. **64(3)** (arts. 18-23) | **10.000.000 €** o **2 %** mundial, el mayor | porcentaje mundial |
| **APAC** — Corea, AI Basic Act | art. 43 (según fuentes secundarias) | **30.000.000 KRW** (≈ 20 k €), **cuantía FIJA** | importe fijo |
| **LATAM** — Brasil, LGPD | art. 52 | **2 %** del *facturamento* **en Brasil**, tope **R$ 50 M por infracción** | porcentaje **nacional** con tope |
| **North America** | — | **no existe la figura** ⇒ no existe la multa | pérdida de *good standing* / disolución administrativa |

🥇🥇 **La lectura, y es contraintuitiva: la cuantía no mide la severidad del país, mide de qué familia
normativa copió.** El porcentaje sobre volumen **mundial** es un instrumento de diseño europeo
exportado por la GDPR; donde no hubo una GDPR-like, no hay porcentaje. Brasil copió la **forma**
(porcentaje) y **acotó la base al facturamento nacional con tope por infracción** — que es
sustancialmente más predecible para un cliente multinacional que el 3 % mundial europeo. Corea no
copió la forma en absoluto: **puso un importe fijo**, y 30 M KRW no es un incentivo, es un trámite.

🔧 **So what, para una propuesta.** La pregunta *«¿cuánto me puede costar esto?»* tiene **respuestas de
órdenes de magnitud distintos según la región, y la diferencia no está en el riesgo técnico sino en la
BASE DE CÁLCULO**. Para un cliente con operación global, el número que gobierna el presupuesto de
cumplimiento es siempre el europeo, y **la variable que lo decide no es su sistema de IA sino su
clasificación de empresa** (ver trend 24). ⚠️ **Todas las cifras de esta sección son de FUENTE
SECUNDARIA** — despachos, la mesa de ayuda de la Comisión y prensa especializada. Ningún texto
normativo primario se leyó: **23.º pase consecutivo con ese defecto**, y las causas están medidas en
`repos/trending.md`.

---

## 24. La misma fórmula de multa sirve de suelo y de techo, y la mitad que se publica siempre es la peor

El art. 99 del AI Act contiene **las dos** cadenas: `whichever is higher` **y** `whichever is lower`.
No es un error de redacción.

- **Régimen general:** la multa es **el mayor** de la cifra fija y el porcentaje. La fórmula actúa de
  **suelo** — una empresa grande no se libra con la cifra fija.
- **Art. 99(6), PYME y start-ups:** el selector **se invierte** y pasa a ser **el menor**. La misma
  fórmula actúa de **techo** — una pyme no se arruina con el porcentaje.
- 🆕 **El Digital Omnibus extendió la regla invertida a las *small mid-cap enterprises*** en los tramos
  99(4) y 99(5). ⇒ **La franja protegida acaba de ensancharse en 2026**, y esa es la novedad del año en
  materia de exposición sancionadora.

🔴 **Y el aviso de vigencia, que vale más que las cifras: el art. 99 está MODIFICADO.** El *Digital
Omnibus on AI* entró en vigor como **Reglamento (EU) 2026/1744 el 27-07-2026**, y las páginas oficiales
marcan el artículo como enmendado. **Cualquier cifra citada de memoria o de un artículo de 2024 está
describiendo un texto que ya cambió.**

🥇🥇🥇 **LA PIEZA QUE DE VERDAD CAMBIA UNA DECISIÓN DE ARQUITECTURA, Y ESTÁ EN LA CRA, NO EN EL AI
ACT.** Un *corrigendum* modificó el **art. 64(10)(b)** de la Cyber Resilience Act de modo que **las
multas administrativas de los apartados 64(2) a 64(9) no se aplican a los *open-source software
stewards***. ⇒ **En la CRA, la misma pieza de software cae en dos regímenes sancionadores distintos
según el PAPEL con el que se publique**: como custodio de software abierto, fuera del cuadro de multas;
incorporada a un producto comercial con marcado CE, dentro.

🔧 **So what.** Es la primera norma europea que esta KB encuentra que **premia explícitamente el rol de
custodio abierto**, y encaja con el patrón de mudanzas del pase 57 (`repos/trending.md`): los proyectos
que salen del paraguas corporativo a una org epónima o a una fundación **están además mejorando su
posición regulatoria bajo la CRA**. 🔴 **No se afirma que ninguna pieza concreta cumpla la definición de
*steward*: tiene definición propia y no se presume. Lo que se afirma es que la exención existe y que
conviene mirarla ANTES de decidir dónde vive el código.** ⚠️ Fuente **secundaria**; pendiente de leer el
corrigendum en el Diario Oficial.

## 25. La exención de multa al software abierto no es una exención del procedimiento, y confundirlas invierte la lectura

La CRA hace dos cosas a la vez con el *open-source software steward*, y casi todo resumen de mercado
cuenta sólo la primera. **Le quita la multa** —art. 64(10)(b): las sanciones administrativas *«shall
not apply to […] any infringement of this Regulation by open-source software stewards»*, y el recital
120 impide a los Estados rodearlo con otras penas pecuniarias— **y le deja la orden**: el art. 52(3)
dice que la autoridad de vigilancia de mercado *«shall require the open-source software steward to
ensure that all appropriate corrective actions are taken»*. No es una facultad discrecional: es un
deber de la autoridad.

La consecuencia práctica es que **el instrumento de ejecución contra el software abierto no es el
dinero, es la orden**, y por eso el artefacto que hay que tener preparado no es una provisión
contable sino un documento: la política de ciberseguridad del art. 24(1), *«put in place and document
in a verifiable manner»*, entregable a petición motivada de la autoridad. Ni evaluación de
conformidad, ni marcado CE, ni documentación técnica. **El estilo de ejecución que cabe esperar es de
gobernanza y proceso** —manejo de vulnerabilidades, prácticas de publicación, mecanismos de
coordinación— **no de defecto individual**.

Para quien construye encima, eso convierte el cumplimiento de custodio en un entregable corto y
auditable: la política bajo control de versiones en un repositorio público, con cada afirmación
enlazada a su evidencia (proceso de divulgación publicado, avisos, vulnerabilidades corregidas y
registradas como tales). *(Fuentes: [`orcwg/cra-hub`](https://github.com/orcwg/cra-hub), leído por
bytes; ⚠️ secundaria respecto del texto de la CRA.)*

## 26. Un cero de sanciones tiene tres causas distintas, y desde fuera las tres se ven igual

A 2026-12-18 no hay ninguna sanción del AI Act con decisión identificable y citable. Pero «nadie ha
cobrado» se produce por mecanismos que no tienen nada que ver entre sí, y el remedio de cada uno es
el contrario del de los otros:

- **Falta de instrumento.** El custodio de software abierto de la CRA no puede ser multado nunca, por
  diseño. El cero es permanente y la presión llega por otra vía (la orden correctora).
- **Falta de tiempo.** En la UE las facultades sancionadoras entraron en vigor el 2 de agosto de 2026
  y el Digital Omnibus on AI —Reglamento (EU) 2026/1744, en vigor desde el 27 de julio de 2026—
  desplazó el alto riesgo autónomo a diciembre de 2027 y el embebido a agosto de 2028. El cero es
  transitorio y **se agota solo**.
- **Gracia legislada.** El AI Basic Act coreano está en vigor desde el 22 de enero de 2026 con
  sanciones de hasta 30 millones de won, y con un periodo de gracia que corre hasta cerca de enero de
  2027. El cero está **escrito en la ley**.

Leer un cero sin su causa produce las dos conclusiones erróneas simétricas: «esto no se aplica» y
«esto es inminente». **La variable que decide no es la cuantía, es si existe instrumento para esa
clase de operador y si hay autoridad designada con expediente** — y esas dos condiciones son
independientes. *(⚠️ Todas las fechas y cuantías de esta sección son secundarias: 24.º pase sin host
normativo primario alcanzable.)*

## 27. En una materia cuyo hecho verdadero es un cero, el canal de información se llena de contenido fabricado

Buscar «primera multa del AI Act» en diciembre de 2026 devuelve, en la misma página de resultados,
fuentes que comprueban la página de ejecución de la Comisión y reportan **ninguna decisión
sancionadora publicada**, y fuentes que afirman multas concretas: 15 M € a una tecnológica médica
francesa, 22 M € a una *ad-tech* sin nombrar, 20 M € a Clearview AI, unos 67 M € repartidos en ~14
actuaciones, 12 M € a una financiera. **Son mutuamente incompatibles, ninguna nombra fuente primaria,
varias no llevan fecha y una fecha su multa en 2027.**

El patrón no es aleatorio y conviene nombrarlo porque se repetirá en cada plano regulatorio nuevo:
**un cero no genera titulares y una multa inventada sí**, de modo que la densidad de contenido
fabricado es **inversamente proporcional** a la cantidad de hechos disponibles. Cuando un tema es
nuevo, vinculante y todavía sin casos, el canal está en su punto de máxima contaminación
precisamente porque la demanda de respuesta es máxima y la oferta de hechos es nula.

La defensa que funcionó aquí es barata y se puede exigir en cualquier propuesta: **aceptar un hecho
sólo cuando varias fuentes convergen EN CITAR LA MISMA FUENTE PRIMARIA**, y tratar la cifra concreta
sin procedencia como señal de fabricación y no de novedad. Un cliente que pregunta «¿nos pueden
multar?» merece saber que la respuesta de hoy es **«el instrumento existe, está numerado y no se ha
usado nunca»** — las tres cosas, no sólo la primera.


## 28. El rol regulatorio dejó de ser un atributo de la empresa y pasó a ser un atributo del par (empresa, proyecto)

Es el hallazgo de la Puerta 33 y cambia la forma de las tablas, no sólo su contenido. La CRA define
*open-source software steward* en su **artículo 3(14)** como *«a legal person, other than a
manufacturer, that has the purpose or objective of systematically providing support on a sustained
basis for the development of specific products with digital elements, qualifying as free and
open-source software and intended for commercial activities, and that ensures the viability of
those products»*. La guía de la Comisión de **27 de julio de 2026** (`C(2026) 5252 final`) lo aplica
**proyecto a proyecto**: *«Being a steward for one specific FOSS does not mean that that legal
person is necessarily also a steward for other FOSS that it publishes»* (`point 72`), de modo que
una misma organización puede ser **custodio** de unos proyectos, **fabricante** de otros y **nada**
de los que sólo aloja (`point 73`, `point 78`). Y, en el caso que rompe la intuición, puede ser las
dos cosas **del mismo software**: quien publica edición comunitaria y vende edición monetizada *«is
deemed a steward to the free (or community) version, and a manufacturer to the monetised version»*
(`point 76`, `point 53`).

**So what:** toda matriz de proveedores con una columna *«rol CRA»* por empresa está mal formada, la
de esta KB incluida hasta este pase. La unidad de análisis es **(organización, proyecto, versión)**,
y una propuesta que prometa *«clasificamos tu exposición a la CRA»* tiene que cotizar **por
artefacto publicado**, no por cliente. Es el mismo error de forma que una columna SPDX única sobre un
repositorio con licencia particionada, y se detecta igual.

## 29. La categoría existe sin padrón: no se pide, no se concede, no se registra — y la única parte que la empresa decide es su propósito

El régimen de custodio es la primera categoría regulatoria de este plano que **no tiene mecanismo de
entrada ni de salida**. El FAQ del Open Regulatory Compliance Working Group, leído por bytes, lo dice
tres veces: *«Nobody designates stewards. The CRA gives no authority, project or other organisation
the power to appoint one»*; *«Becoming a steward involves no registration, declaration or listing»*;
y los reguladores **no nominarán** custodio para un proyecto que no lo tenga, *«however important the
project»*. Tampoco hay salida voluntaria: *«There is no opting out either»*. A cambio, la condición
se extingue sola — una organización que **deja** de dar soporte sistemático *«may no longer be a
steward for that project»* (`CRA-GUIDANCE point 83`).

Esto deja una rendija precisa y es donde está el trabajo: la única pata de la definición que la
organización fija por sí misma es **el propósito** — *«That is as close as the CRA comes to opting
in: a decision to sustain the project, shown by what the organisation then does, not a
declaration»*. Y el mercado ya la está usando: **doce proyectos** localizados por una sola consulta
escriben su régimen en el árbol del propio repositorio, **siete de ellos en `SECURITY.md`**, con
casos como `ansible/awx` nombrando a **Red Hat, Inc.** y publicando el buzón `cra-steward@redhat.com`.

**So what:** la declaración **no constituye el rol** —decirlo es obligatorio para no engañar al
cliente— pero **sí es la prueba de la conducta que lo constituye**, y es lo único que un integrador
aguas abajo puede leer cuando hace la *due diligence* del art. 13(5). El entregable no es un
certificado: es un **expediente de conducta** (política del art. 24(1), canal de vulnerabilidades,
registro de decisiones de sostenimiento) que resista la pregunta *«¿y qué hicisteis?»*.

## 30. La fecha del deber del custodio se está publicando mal de forma sistemática, y es la revisión más barata que se puede vender hoy

Hay dos fechas y se confunden en una dirección constante. El FAQ del ORC WG es explícito: las
obligaciones del custodio **empiezan todas el 11 de diciembre de 2027**, y *«the earlier date of 11
September 2026 for reporting is for manufacturers only»*. En el canal secundario, y también en
documentación de proyectos reales, aparece la fecha de **septiembre de 2026** aplicada al rol de
custodio: el propio documento de respuesta a incidentes de `thelia/thelia` —leído por bytes— dice
*«The reporting obligations apply from 11 September 2026»* bajo un epígrafe que se declara custodio
y no fabricante. **Las dos fuentes están leídas de primera mano y el conflicto se publica sin
promediarse.**

El error tiene dirección: **adelanta** el reloj y nunca lo atrasa, porque la fecha de los fabricantes
es la que circula en prensa. Un proyecto que la adopta se impone un deber quince meses antes de
tiempo; una empresa que la adopta al revés —aplicando 2027 a un producto que vende— llega tarde al
deber que sí tiene.

**So what:** revisar qué rol tiene cada artefacto publicado y qué fecha le corresponde es un trabajo
de media tarde por proyecto, con un entregable de una página y un riesgo asimétrico claro a ambos
lados. Es la oferta de entrada más fácil de colocar de todo este plano porque **el cliente puede
comprobar el defecto él mismo en cinco minutos**, y porque existe ya un artefacto MIT que hace la
clasificación de forma determinista (`cra_scope_classifier.py`, ver `## Receta 181`).

## 31. El obligado delimita el perímetro de su propia obligación, y lo hace publicando

En el régimen del custodio de software abierto **no hay autoridad que valide el alcance del deber:
lo fija el sujeto obligado**. La guía de la Comisión, vía `orcwg/cra-hub` (leído por bytes,
`HEAD 2dc8127`), lo dice sin rodeos sobre las versiones obsoletas: *«The project itself decides
which versions are still covered, by declaring a version's end of life where users will see it»*. Y
el criterio no es la antigüedad: *«A version still maintained is covered, however old it is»*,
porque el deber de reportar alcanza sólo *«to the extent that they are involved in the
development»* (art. 24(3)) y sólo al software *«intended for commercial activities»* (art. 3(14)).

Lo mismo pasa con el cese entero: el rol termina cuando la conducta termina —*«ceases to provide
systematic support on a sustained basis… may no longer meet the definition of steward»*
(`CRA-GUIDANCE point 83`)— y la guía sólo **anima** a *«communicate clearly the change in its
status»*, que el hub traduce como *«say so where the project's users will see it»*. **No hay
registro donde conste, no hay autoridad que lo reciba y, aun así, esa declaración es la que decide
qué versiones entran.**

**So what:** cambia la naturaleza del entregable. En casi todo el resto del cumplimiento, publicar es
**informar de un hecho** que existe aparte; aquí **publicar CONSTITUYE el hecho**. Eso convierte una
tarea documental en una decisión de alcance con consecuencia jurídica, y significa que el cliente que
no publica nada **no está en silencio: está declarando implícitamente que todo sigue cubierto**. Es
el argumento más fuerte para vender la revisión de `status` y de fechas de fin de vida, y se
comprueba en cinco minutos sobre el árbol del propio cliente.

## 32. El número vive donde el deber no vive

Medido en un solo pase, sobre un solo plano —cuándo se considera que alguien dejó de sostener un
software— y en los cuatro ejes regionales:

| Instrumento | Cifra que lleva | ¿Obliga? |
| --- | --- | --- |
| CRA + guía (EMEA) | **ninguna**; *«sustained basis»* queda a criterio | ✅ **sí, desde 11 dic 2027** |
| `ossf/security-insights-spec`, `docs/GOVERNANCE.md:88` | **6 meses** sin actividad → `Emeritus` | ❌ gobernanza de un proyecto |
| California SB 898 | **5 años** de soporte mínimo + aviso a **6 meses** y al final de vida | ❌ **retenido en comisión 2026-08-13** |
| Massachusetts H.5114 | aviso **≥ 6 meses** antes | ❌ en tramitación |
| PL brasileño de servidores | **180 días** de aviso + **2 años** de soporte | ❌ en tramitación |

**La única norma en vigor es la única sin cifra, y las cuatro cifras vienen de instrumentos que no
obligan.** La asimetría no es casual: una norma vinculante que fija *«seis meses»* queda obsoleta y
se litiga; un estándar comunitario o un proyecto de ley puede permitirse el número porque **nadie
paga una multa por él**. El regulador europeo compró flexibilidad al precio de la certeza, y el
precio **lo paga el integrador**, que es quien tiene que decidir si un proyecto sigue sostenido.

**So what:** el umbral hay que **pactarlo en contrato**, porque no lo da la norma y el único
disponible —seis meses— es el de una fundación. En una propuesta eso es una cláusula concreta
(«se considerará cesado el sostenimiento tras 6 meses sin actividad verificable —el único
umbral medido en todo el plano—, declarado en `SECURITY-INSIGHTS.yml`»), y es **vendible precisamente porque la norma deja el hueco**.

## 33. El rol es del par (organización, proyecto) — y el RELOJ también

El pase 59 de esta KB estableció que el rol regulatorio dejó de ser atributo de la empresa para
serlo del par *(empresa, proyecto)*. Este pase mide la consecuencia temporal, en
`orcwg/cra-hub:faq/stewards/duties/start-date.md`: *«An organisation that is a manufacturer for one
project and a steward for another reports **from the earlier date for the first and from the later
date for the second**»*. Son **11 de septiembre de 2026** y **11 de diciembre de 2027**: **quince
meses de diferencia, corriendo a la vez dentro de la misma empresa**.

A eso se suma el tercer eje, ya medido en el pase 59 y confirmado aquí: **la versión**. Un custodio
que empieza a vender el proyecto pasa a ser su **fabricante** desde la fecha de puesta en el
mercado, **y las versiones anteriores siguen bajo el régimen de custodio**. Y vender
actualizaciones de seguridad de una versión obsoleta **es monetizarla**, lo que convierte al
vendedor en **fabricante de esa versión** (`CRA-GUIDANCE point 57`).

**So what:** cualquier tabla corporativa con una columna *«fecha de cumplimiento CRA: X»* **publica
un dato que no existe**, exactamente igual que la columna *«rol: custodio»* que el pase 59 desmontó.
La unidad mínima sobre la que se puede escribir un rol, una fecha y una obligación es la terna
**(organización, proyecto, versión)** — y ése es el esquema de datos con el que hay que entrar al
cliente, porque cualquier cosa más gruesa produce respuestas falsas con apariencia de inventario.

## 34. El rol que una bifurcación asigna no es el del custodio: es el del fabricante

La pregunta que los equipos hacen —*«si bifurco, ¿me vuelvo custodio del fork?»*— **tiene la
respuesta menos interesante de las dos posibles: no, y además da igual.** El rol de custodio se
constituye por conducta sobre el par *(organización, proyecto)* y **no se transmite**, así que un
fork arranca en conducta-cero y **nadie lo custodia** hasta que alguien lo sostenga. Pero el custodio
**no puede ser multado** ([[CRA Article 64(10)(b)]]), de modo que su ausencia no cuesta dinero.

Lo que sí cuesta es el otro rol. La guía dice que quien publica una versión comunitaria y vende una
monetizada *«is deemed a steward to the free (or community) version, and a manufacturer to the
monetised version»* ([[CRA-GUIDANCE point 76]], [[CRA-GUIDANCE point 53]]). **Bifurcar una
plataforma base y meterla en un producto que se cobra es exactamente ese caso**, y mueve al cliente
al lado **con** multa: obligaciones de fabricante ([[CRA Article 13]]), SBOM incluido y
**componentes incluidos** ([[CRA Article 13(5)]], [[CRA Article 13(8)]]).

⇒ **La conversación útil con un cliente no es «¿quién custodia tu fork?» sino «¿tu fork te convirtió
en fabricante?»** — y la respuesta se calcula con dos datos que el cliente ya tiene: si lo monetiza y
en qué mercado lo pone.

## 35. El canal que mediría la custodia no ve bifurcaciones, así que el censo es de NO-bifurcaciones

Medido el 2026-12-22 con control positivo y en tres canales dentro del mismo minuto:
`repo:ossf/scorecard filename:LICENSE` → **13 ficheros**; el mismo query sobre el fork
`laurentsimon/scorecard` → **0**; el fichero, leído por bytes en `raw.githubusercontent.com` →
**`200`, 11.355 bytes**; el repositorio, por `git ls-remote` → **268 refs**. **`search/code` no
indexa forks.**

La consecuencia es estructural, no anecdótica. `ossf/scorecard` tiene **834 forks** y el censo de
ficheros `security-insights.yml` **no ve ninguno**: los **643** ficheros indexados son un **censo de
no-bifurcaciones por construcción**. ⇒ **Cualquier cifra publicada sobre «cuántos proyectos declaran
su estado» excluye, sin decirlo, a toda la población sobre la que se pregunta.**

📌 Y el detalle que lo vuelve peor: la única copia que el canal **sí** vio reporta `fork: false` —
es una **copia desprendida**. **El canal sólo ve las copias que han roto la relación de fork**, que
son precisamente las que ningún auditor puede rastrear hacia atrás.

## 36. La declaración de procedencia viaja con la copia y habla del padre

`ossf/scorecard` → `security-insights.yml`, **8.544 B**. `ydnmu/scorecard` → **8.564 B**. **Única
diferencia: 20 bytes**, dentro de un párrafo del modelo de amenazas. `header.url`,
`repository.url`, `repository.status` (`active`) y `header.last-reviewed` (`2026-10-08`) son
**idénticos**: todos nombran al padre.

⇒ **Una máquina que lee la copia aprende que el padre está activo y no aprende nada de la copia** —
y se lleva además una fecha de revisión que corresponde a quien revisó otro repositorio. **La copia
cambió el contenido de seguridad y no cambió la identidad de seguridad.**

El mecanismo está en el esquema, no en el descuido: `header.url` se define como *«the canonical URL
where this file is published … it lets readers find the latest version of the file when they hold an
outdated copy»*, y `header.project-si-source` hace que un fichero **herede** la información de
proyecto de un padre, prohibiéndole entonces llevar la suya (`project?: _|_`). **La única herencia
que el esquema modela es deliberada y centrípeta (muchos repos → un proyecto); una bifurcación es
accidental y centrífuga (un proyecto → muchos), y para eso no hay campo.**

## 37. `NOASSERTION` no es un defecto: son tres hechos distintos vestidos con una etiqueta

Siete filas leídas por bytes en un solo pase, y la insignia falla por **tres causas que exigen tres
reacciones opuestas**: (1) **excedente alrededor del texto canónico** —`odoo/odoo`, 43.529 B, es
LGPL-3.0 con prólogo propio; `orcwg/cra-hub`, 13.277 B, es CC-BY-4.0— ⇒ **corregir la fila**;
(2) **partición declarada en prosa** —`BerriAI/litellm`, 1.435 B, *«Portions of this software are
licensed as follows»*; `ossf/security-insights`, 789 B, *Community Specification License 1.0* para la
especificación y **MIT** para el código— ⇒ 🥇 **aquí el `NOASSERTION` es CORRECTO**, porque **ningún
valor SPDX único puede expresarlo**; (3) **no es una licencia abierta** —`nocobase/nocobase`,
8.592 B, *«NocoBase License Agreement»*— ⇒ **sacar la fila de la categoría**.

⇒ La regla del pase 58 (*bytes, no insignia*) **se mantiene y se afina**: lo que hay que leer no es
«la licencia real» sino **cuál de las tres causas aplica**, porque dos de ellas no son errores del
índice y la tercera es la única que cuesta dinero. **Y la dirección del error se invierte**: en el
resto de esta KB el fallo siempre **sub-reporta**; la causa 3 **sobre-reporta apertura**.

## 38. El objeto más común del software enterprise no tiene sustantivo buscable, pero sí tiene un verbo

El componente **vendorizado y modificado** —la copia dentro de `third-party/`, parcheada a mano, sin
remoto— es el artefacto más extendido del software corporativo y **no tiene término de arte**. Se
midió el corpus abierto con siete sondas y el resultado es que **cada sustantivo candidato colisiona
con otro dominio**:

| Token candidato | Resultados | Lo que devuelve de verdad |
| --- | --- | --- |
| `vendored` | 59.035 | **«Vendor» como PROVEEDOR COMERCIAL**: fabricantes Android, arquitecturas *vendor-neutral*. |
| `pedigree` | 1.780 | **Genealogía y genética clínica**: `pedigreejs` (riesgo de cáncer de mama), árboles familiares en D3. |
| `patched upstream` | 1.559 | ✅ **3 de 3 cabeceras ON-FUNCTION.** |
| `bundled dependency` | 1.529 | El *«Bundle»* de Symfony como tipo de paquete. |
| `third-party directory` | 242 | **Active Directory** y «directorio» como catálogo. |
| `substantial modification` | **22** | Trabajos de clase: *«requires substantial modification»*. |
| `ancestors sbom` | **0** | Los dos vocabularios no coexisten en ningún nombre ni descripción. |

⇒ **`62-L1`: cuando el sustantivo de un plano es una palabra común del inglés, se busca el ACTO, no
la COSA.** El único token que rinde es un **sintagma verbal**: `patched upstream`. Es la inversión
de la prueba del verbo de `energy` 64 —allí el verbo predecía que un agente EXISTE; aquí el verbo es
lo único que hace **localizable al objeto**.

## 39. La familia de licencia sigue al TIPO DE AUTOR, no a la capa

`energy` 64 concluyó que la familia de licencia es **propiedad de la capa**: consorcio abajo
(Apache-2.0), autor único arriba (MIT). En el plano del vendorizado **las dos capas coinciden**:
sustrato 3 de 5 Apache-2.0, herramienta **14 de 17 Apache-2.0**, MIT **2 de 17 (11,8 %)**.

La causa está a la vista en los nombres: **OWASP, Linux Foundation, OpenSSF, CNCF, Google,
Microsoft, SAP, Anchore.** No hay autores individuales en este plano. ⇒ **La capa nunca fue la
causa: era un proxy del tipo de autor, y aquí el proxy falla porque las dos capas tienen el mismo
tipo de autor.** Corolario operativo: **`AGPL-3.0` aparece justo donde hay una empresa con producto
comercial detrás** (`renovatebot/renovate`, 23.612 ★ — el artefacto más estrellado del plano y el
único que Globant no puede empaquetar).

## 40. Una región desregula mientras otra aprieta, en el mismo plano y el mismo año

Primera vez que esta KB mide **movimiento en direcciones opuestas sobre el mismo deber dentro del
mismo año natural**:

- **EMEA aprieta.** Las obligaciones de notificación del **CRA empezaron el 11-09-2026**; el grueso,
  **SBOM incluido, aplica desde el 11-12-2027**. Y es la **única** región donde el disparador es la
  **modificación misma**: quien modifica sustancialmente **se convierte en fabricante**.
- **North America afloja.** La **OMB rescindió en enero de 2026** los memorandos federales de
  atestación de software seguro, dejando la petición de SBOM **a discreción de cada agencia**. Lo
  que queda vinculante es **sectorial**: FD&C §524B(b)(3) para dispositivos médicos.

Las **CISA 2026 Minimum Elements for an SBOM (29-07-2026)** son **guía, no mandato**, por mucho que
las co-firmen quince agencias.
## 41. El primer deber cuyo destinatario es el upstream, y el único sin filtro de explotabilidad

Las 36 puertas que esta KB abrió antes tenían por destinatario **al cliente o al regulador**. El
art. 13 del CRA introduce el tercero: **el mantenedor del componente de software libre que el
fabricante integró**. Y lo hace con una asimetría que ninguna de las anteriores tiene: según el
análisis de Kirkland, **si el fallo no es explotable en el producto del propio fabricante, el
reporte a ENISA pasa a ser voluntario y el aviso al upstream SIGUE SIENDO OBLIGATORIO**. Régimen
pleno el **11-12-2027**; el reporte descendente arrancó el **11-09-2026**.

**So what:** en una propuesta, el deber ascendente se dispara **antes y más veces** que el
descendente. Un cliente que sólo haya construido el camino hacia el regulador tiene el tubo
montado al revés.

## 42. El formato ya tiene el campo; lo que no tiene es población

Medido por bytes sobre `bom-1.6.schema.json` (262.666 B): el enum de `externalReference.type` de
CycloneDX tiene **43 valores** y uno es **`security-contact`**, definido como *«a way to contact the
maintainer, supplier, or provider in the event of a security incident»*, admitiendo `mailto:`,
`tel:` y `dns:` (Security TXT). **`maintainer` no existe como tipo**: el mantenedor aparece en el
esquema **sólo** como receptor de avisos. La adopción, con la corrección de `64-L9` aplicada
(`search/code` cuenta coincidencias, no ficheros): `"security-contact" cyclonedx` da **2.176** y
**ninguna fila de cabecera es un campo poblado** —son copias del esquema, parsers, tablas del enum y
structs—; acotado a `bom.json` quedan **41**.

**So what:** es el patrón del `pedigree` del pase 62 repetido un piso más abajo —especificado,
transportado por todas las herramientas, no usado—. La venta no es construir el formato: es
**rellenarlo**, y es trabajo de una semana, no de un trimestre.

## 43. La rama por defecto es un eje de fallo silencioso en cualquier censo por bytes

`madler/zlib` publica su `SECURITY.md` y un censo que pida `main` y `master` lo declara **ausente**:
su `HEAD` resuelve a **`refs/heads/develop`**, y `master` existe pero no es la rama por defecto.
Ninguna ampliación del glob de rutas cruza ese eje, y el README tampoco —es la lección `64-L3` con
un piso por debajo—. La sonda que lo resuelve en una llamada es
**`git ls-remote --symref HEAD`**.

**So what:** todo inventario automatizado que lea ficheros de un repositorio ajeno —SBOM,
cumplimiento, due diligence del art. 13— está produciendo **falsos ausentes** si adivina la rama.
Y un falso ausente en una due diligence **se parece exactamente a un incumplimiento del proveedor**.

## 44. El primer deber que mueve un artefacto y deliberadamente no mueve la moneda

El art. 13(6) del CRA obliga al fabricante a entregar el arreglo al mantenedor del componente. **No
existe, en ninguna de las cuatro regiones, instrumento vinculante que diga quién financia ese
trabajo** (medido: 0 de 4). La asimetría es de diseño y tiene tres piezas: el **fabricante** tiene
dinero y sanción pero ningún deber de pagar al de arriba; el **steward** tiene deberes de reporte
desde el **11-12-2027** (art. 24(3)) y **ninguna sanción**; el **mantenedor no comercial** no tiene
deber alguno **ni obligación de aceptar el parche, integrarlo o seguir existiendo**.

Los cuatro presupuestos públicos que sí existen apuntan a otro sitio, y eso es lo que convierte el
hueco en estructural y no en provisional: **NSF 15 M USD a investigación** (cierre 28-04-2026),
**Japón 10.000 M¥ a sistemas gubernamentales** (06-11-2026), **Brasil a preferencia en compra**
(PL 2110/23), **Alemania a agencias** (Sovereign Tech). ⇒ Para una propuesta: **el cliente paga el
arreglo de su bolsillo en las cuatro jurisdicciones y en una está además obligado a regalarlo.**
Fuentes secundarias de despacho; articulado primario no leído (`2064-G2`).

## 45. La familia de licencia es propiedad del VERBO, no de la capa

El pase 64 de `energy` midió que la familia de licencia es propiedad de la **capa** (sustrato
Apache/MPL, capa de agente MIT). En el plano del dinero esa regla se afina un piso más arriba:
**sigue al verbo**. Medido en 7 repositorios on-function: todo lo que **MIDE** es permisivo
(`ossf/criticality_score` Apache-2.0 ★1.503, `ossf/scorecard` Apache-2.0 ★5.957,
`opensource-observer/oss-funding` Apache-2.0 ★21), lo que **VALIDA** es MIT
(`funding-manifest/go-funding-json` ★14) y **las dos únicas cosas que PAGAN son copyleft fuerte**
(`drips-network/app` **GPL-3.0** ★54, `ecosyste-ms/funds` **AGPL-3.0** ★11, 34.523 B leídos).

Las cinco filas empaquetables suman **1.574 ★**; las dos que no lo son suman **65 ★**. ⇒ **el
ecosistema construyó el termómetro y dejó la caldera bajo la licencia que un producto cerrado no
puede aceptar.** Consecuencia de arquitectura: un agente que diga *«este componente es crítico»* es
embebible; uno que diga *«y aquí está el dinero»* hay que consumirlo **como servicio externo**, nunca
enlazarlo.

## 46. El tercer estado: «vacío» y «no medido» comparten símbolo, y por eso los censos mienten en las dos direcciones

Tres pases consecutivos han medido el mismo defecto con tres herramientas distintas. `search/code`
**cuenta coincidencias y no ficheros** ⇒ fabricó una **presencia** (192 «resultados» en un único
fixture, pase 63). `rc=$?` leído **después de una tubería a `wc -l`** ⇒ fabricó un **éxito** (pase 64
de `energy`, donde el control inventado daba 0). `curl` devuelve **`000`** tanto si el host no sirve
el fichero como si el proxy rechazó la conexión ⇒ fabricó una **ausencia** (este pase: 15 de 20
dominios de `security.txt` nunca se alcanzaron, y la lectura bruta «1 de 10» habría invertido el
signo — el denominador honesto era 2, y la tasa entre alcanzados, 100 %).

**La causa común no es la herramienta: es que el discriminador de «vacío» y el de «no medido» son el
mismo símbolo.** La corrección no es mirar mejor el número, es exigir que **toda sonda devuelva un
tercer estado explícito** (`UNREACHABLE`) distinto de `0`. Corolario para el sobre de predicciones:
**dos predicciones que comparten canal comparten modo de fallo**, así que una meta-predicción sobre
el *signo* de sus errores no puede ver el fallo que de verdad las mata (`E64-L4`).

## 47. El parche sube y la responsabilidad no sube con él

El CRA (art. 13(6)) obliga al integrador a **entregar** el arreglo al mantenedor upstream. La PLD
—Directiva (UE) 2024/2853, aplicable a productos puestos en el mercado desde el **8/9 de diciembre
de 2026**, fecha en disputa por el corrigendum de 07-05-2026— deja la responsabilidad del defecto
**en el integrador comercial** (recital 15, art. 8(1)) y **excluye expresamente** el software libre
desarrollado o suministrado fuera de actividad comercial (recital 14, art. 2(2)). Y la ICLA de
Apache (cl. 6) entrega la contribución **«AS IS», sin soporte y sin garantías**. ⇒ **Las tres normas
apuntan al mismo actor.** La contribución upstream transfiere **cero** responsabilidad y **cero**
coste, y en EMEA además **es obligatoria**. Es la Puerta 38 (nadie paga) elevada un piso: **nadie
paga Y nadie responde**, y lo segundo ya no es un vacío sino una exclusión escrita.

## 48. Dos definiciones opuestas, el mismo responsable: la pregunta definicional no es la que decide

Europa mete el software **dentro** de la definición de «producto» y por esa vía responsabiliza al
integrador comercial. Japón lo deja **fuera** —el software, por inmaterial, no es 製造物 bajo el
製造物責任法— y, valorando el defecto del software embebido dentro del defecto del producto, llega
**al mismo integrador**. **Definiciones contrarias, destinatario idéntico.** ⇒ El debate que ocupa
todo el comentario de despacho («¿es el software un producto?») **no determina quién paga**; lo
determina **quién ejerce actividad comercial sobre el artefacto**, y en eso las dos normas coinciden
aunque no coincidan en nada más. Corolario operativo: una arquitectura diseñada para la pregunta
europea sirve en Japón, **y un argumento diseñado para la definición europea no viaja.**

## 49. Un término de arte es buscable en proporción inversa a su antigüedad en la boilerplate

El censo `#425`-`#432` midió `liability` en **92.012.544** coincidencias y `DCO` en **356.515.840**,
con filas de cabecera en `NEWS` y `LICENSE.md`: el vocabulario de la responsabilidad lleva cuarenta
años dentro del descargo de **todas** las licencias, de modo que **es fondo y no señal**. La única
sonda de las ocho que aterriza es **`steward`** —acuñada por el CRA hace tres años, sin sentido
informático previo— y lo hace en la **primera** fila (`orcwg/cra-hub::faq.md`). ⇒ Regla para las
doce industrias: **sondear por el término que la REGULACIÓN inventó, no por el que el DERECHO ya
usaba.** Es el complemento exacto del hallazgo de `energy` (*«know your agent» se disuelve en
stems*): allí el término nuevo era inbuscable por tokenización, aquí el término viejo es inbuscable
por saturación. **Las dos puntas del mismo problema de canal.**

## 50. La precisión de una norma es inversamente proporcional a su cobertura del caso agéntico

Medido sobre las cuatro regiones en la Puerta 40 (¿quién responde del componente que el agente eligió
en runtime?). La **PLD europea** es el instrumento más preciso del plano —incluye el software en
«producto», trata los servicios conexos como componentes (recital 17) y **define** «control»— y es
**precisamente su precisión la que lo deja corto**: ancla el deber a un componente integrado o
interconectado, y un paquete que el agente resolvió solo **no tiene acto de integración**. La regla
**menos** precisa —**México: conducta, control y nexo causal, sin mención alguna de la IA**— imputa a
**quien opera el agente**, y **operar no se interrumpe nunca**, así que el caso le entra entero.

**So what:** al preparar una propuesta multirregión, **no se ordenan las jurisdicciones por madurez
regulatoria**. Una norma detallada da al cliente una lista de requisitos y **un borde por el que
escaparse**; una cláusula general de responsabilidad civil **no tiene bordes**. En EMEA se discute si
el supuesto encaja; en LATAM **encaja por defecto y lo que se discute es el importe**.

## 51. La industria resolvió la observabilidad del agente y se saltó su procedencia

**7 de 7** frameworks de agentes medidos por árbol (`crewAI`, `agent-framework`,
`openai-agents-python`, `pydantic-ai`, `mcp/python-sdk`, `autogen`, `langgraph`) tienen rutas de
`tracing`/`telemetry`/`otel`; **0 de 7** tienen ruta alguna de `sbom`/`cyclonedx`/`spdx`. **Los 7
tienen lockfile** —saben fijar lo que eligió un humano en build— y **ninguno fija lo que eligió el
agente en runtime**. La traza es **efímera, por ejecución y orientada a depurar**; el manifiesto que
haría falta es **duradero, por composición y orientado a responder**.

Y no es un descuido de los frameworks: **el campo tampoco existe en los estándares.** CycloneDX 1.6 y
SPDX 2.3/3.0.1 suman **cuatro** términos de «runtime» y **ninguno** registra *quién seleccionó* el
componente — clasifican por **necesidad** (`RUNTIME_DEPENDENCY_OF`), por **alcanzabilidad**
(`component.scope`) y por **fase de observación del documento entero** (`SbomType/runtime`).

**So what:** cuando el cliente pida «trazabilidad del agente», hay que **desambiguar en la primera
reunión**: casi siempre ya tiene trazas y cree que eso le cubre. **No le cubre**, porque la traza
responde *qué hizo* y la pregunta de responsabilidad es *de qué estaba hecho cuando lo hizo*. Ese
malentendido **es el entregable**.

## 52. Nueve estados de licencia, y el noveno es el primero en que `NOASSERTION` acierta

Esta flota lleva censados nueve estados en que un repositorio no entrega un SPDX limpio. **Los ocho
primeros eran fallos del CANAL o del CENSO** —ruta, rama, caso del nombre, concesión en el README,
puntero por referencia, aviso corto de Apache, un `LICENSE` que es un verso, una renuncia CC0— y en
los ocho **el dato existía y el censo no lo encontraba**. El noveno es distinto:
`modelcontextprotocol/servers` (**93.113 ★**) declara una **transición de MIT a Apache-2.0 en curso**,
y la licencia de cada contribución depende de **si su autor consintió el relicenciamiento**, hecho que
**no está publicado en el repositorio**. ⇒ **La licencia de una línea cualquiera es indecidible desde
el repo, y `NOASSERTION` es la aserción correcta.**

El décimo, inmediatamente al lado, es su complemento exacto: `twentyhq/twenty` (**62.617 ★**) es AGPL
*«mostly»*, con **934 ficheros** marcados `/* @license Enterprise */` y paquetes sueltos en MIT. **Las
dos son licencias POR UNIDAD y se diferencian en una sola cosa: si el discriminante está publicado.**
En MCP no lo está (indecidible); en Twenty sí (decidible, leyendo 934 cabeceras).

**So what:** **un `NOASSERTION` sobre un repositorio grande no es una respuesta, es una instrucción**:
buscar `@license` en las cabeceras y `license` en los manifiestos de paquete antes de concluir nada. Y
cuando el `LICENSE` describa una **transición**, el censo **no resuelve a un SPDX** — registra **la
fecha de la copia**, que a partir de ese momento es un dato jurídico del proyecto.

## 53. El hueco no está en la previsibilidad: está en la palabra MAL USO. Todas las normas del mundo castigan la DESVIACIÓN, y el fallo agéntico que importa es el CONFORME

Es la tendencia que cierra la Puerta 41, y se sostiene sobre **texto primario leído por bytes** en una
región y sobre **doctrina citada** en otra.

**Las cuatro regiones construyen su responsabilidad sobre un concepto de DESVIACIÓN:**

| Región | Concepto | Qué tiene que pasar para que la norma enganche |
| --- | --- | --- |
| **EMEA** | `reasonably foreseeable misuse`, **AI Act art. 3 (13)** | que el uso **«is not in accordance with its intended purpose»** |
| **North America** | `scope of authority` (common law de agencia) | que la conducta **salga** del ámbito — y entonces **exculpa al principal** |
| **APAC** | «comportamiento imprevisible» (IMDA, 20-05-2026) | que sea imprevisible — **término no definido** |
| **LATAM** | responsabilidad por el **hecho del dependiente** | 🥇 **nada: imputa por el hecho mismo, sin test de previsibilidad** |

🔑 **Tres de las cuatro necesitan una desviación. El fallo agéntico que de verdad produce pérdidas no
es una desviación: es un fallo CONFORME.** El agente hace exactamente lo que se le autorizó —consulta
el sistema permitido, llama la herramienta permitida, gasta dentro del presupuesto permitido— y el
resultado agregado es el daño. **Para el art. 3 (13) eso literalmente no es «misuse» de nada**, porque
el uso **sí** fue conforme al `intended purpose`. ⇒ **No hay cobertura que ampliar: falta una
CATEGORÍA.** No existe en ninguna de las cuatro regiones un nombre jurídico para *«hizo lo que se le
dijo y eso fue el problema»*.

🥇🥇 **Y la contradicción que lo demuestra está DENTRO de un solo artículo.** El AI Act define el
objeto en el **art. 3 (1)** como *«designed to operate with varying levels of autonomy… may exhibit
**adaptiveness after deployment**»* y define su ámbito en el **art. 3 (12)** como lo que el
**PROVEEDOR** fijó *«in the **instructions for use**»*, materiales promocionales y documentación
técnica. **El sistema cambia después del despliegue; su permiso está escrito antes.** El ámbito que
gobierna de verdad a un agente —qué herramientas llama, cuánto gasta, qué toca— lo fija el
**DESPLEGADOR en runtime**, y ese objeto **no aparece en la norma**.

**So what — y son tres consecuencias operativas, no una moraleja:**

1. **No se vende cumplimiento de la Puerta 41, porque no hay nada que cumplir.** Se vende **prueba
   propia**: el registro de qué se concedió, para poder enfrentarlo después a lo que se hizo.
2. **El argumento cambia por región y el código no.** EMEA: reconciliar el art. 3 (12) con el runtime,
   y el art. 26 pone la obligación en el cliente que construyó el agente sobre un GPAI. North America:
   **California cerró la defensa «fue la IA» y el `Restatement (Third) of Agency` impide tratar al
   programa como agente** ⇒ el cliente responde y **no tiene con qué demostrar qué autorizó**. APAC:
   la IMDA dice que **quien tiene control no puede descargarse** y a la vez que **lo imprevisible puede
   no tener titular** ⇒ el entregable sitúa la frontera. LATAM: se exporta la **categoría**.
3. **Y la mitad técnica ya está medida: no existe dónde escribirlo.** CycloneDX 1.6 (**262.666 B**,
   `sha256_12 18f57f748259`) tiene **0** campos de `permission`/`grant`/`entitlement`/`privilege`, sus
   **5** `authoriz*` son **firmantes humanos de una atestación**, y su único `scope`
   🔴 **ORDENA colapsar el caso**: *«Components that are installed but due to configuration or other
   restrictions are **prohibited from being called** must be scoped as **`required`**»* — el componente
   prohibido por política y el plenamente permitido **comparten valor**. SPDX 3.0.1
   `LifecycleScopeType` clasifica **CUÁNDO** (`design`…`runtime`), nunca **QUIÉN AUTORIZÓ**.

⚠️ **Reserva de fuente, y va en la tendencia porque la tendencia se apoya en ella:** el art. 3 se leyó
en un **mirror de GitHub** ([`mcekikj/eu-ai-act-knowledge-graph`](https://github.com/mcekikj/eu-ai-act-knowledge-graph),
**1 ★**, `NOASSERTION`), cuyos ficheros declaran `source: "OJ L, 2024/1689, 12.7.2024"` y
`status: "authoritative-text"`. **Es transcripción de tercero leída por bytes, no el DOUE**; `eur-lex`
no resuelve desde esta sesión (**33.º pase**). Las citas de North America y APAC son **extractos
servidos por el buscador**. **La estructura del argumento no depende de una sola cita, pero cada cita
vale lo que vale su canal, y aquí está dicho cuál es.**

## 54. La industria construye el MOMENTO y se salta el REGISTRO — dos pases, dos ejes, misma forma

No es una tendencia de mercado: es una **regularidad medida dos veces sobre los mismos siete marcos**,
y se publica como regularidad **y no como ley**, con sus dos puntos a la vista.

| Pase | Lo que un reclamo necesita | Lo efímero (construido) | Lo durable (omitido) |
| --- | --- | --- | --- |
| **66** | **qué se hizo** | **trazas: 7 de 7** (`tracing\|telemetry\|otel` — crewAI 5.494) | **manifiesto: 0 de 7** (`sbom\|cyclonedx\|spdx`) |
| **67** | **qué se autorizó** | **portón de aprobación: `approval` = 2.090 · 774 · 659 · 455** | **módulo de permisos: 1 de 7** (`allowed_tools` = 3 · 44 · 61 · 3) |

🔑 **Las dos mitades de la prueba son justamente las dos cosas que nadie persiste.** Hay observabilidad
sin procedencia y hay portón sin concesión. **El patrón es el mismo: se construye el instante de la
decisión y se tira el acta.**

🥇 **Y el único marco que modela una concesión de verdad la trajo prestada:**
`modelcontextprotocol/python-sdk` tiene `scope` con semántica de **autorización** porque lo heredó de
**OAuth 2.1** (`tests/interaction/auth/test_scopes.py`), no porque la ingeniería de agentes lo
inventara. **`pydantic/pydantic-ai` es el único con módulo propio** (`permissions/README.md` dentro del
paquete de harness). Los demás llaman `scope` a otra cosa: **memoria** (crewAI `memory_scope.py`),
**telemetría/workflow** (`ScopeId.cs`, `BaseUserAgentScope.cs`), **streaming** (`test_scoped_handles.py`).

**So what:** al auditar un marco de agentes, **`approval` ≠ `permission`**. Preguntar por el portón da
una respuesta tranquilizadora y no sirve: lo que decide un litigio es si existe **un objeto durable que
diga qué estaba concedido en el momento del hecho**. Hoy, en código abierto, eso se compra en la capa
de política —**OPA**, **Cedar**, **OPAL**, todos Apache-2.0— o en
[`GetBusbar/busbar`](https://github.com/GetBusbar/busbar) (**Apache-2.0**, **256 ★**), el único
artefacto medido que trae **concesión** (*approved destinations*, presupuestos) **y registro**
(*audit evidence*) en la misma pieza.

⚠️ **Números de `search/code`: son COINCIDENCIAS, no ficheros** (`64-L9`), y órdenes de magnitud.
🔴 **Y `microsoft/autogen` no entra en la cuenta de 2026-12-23: está ARCHIVADO (62.042 ★) y
`search/code` devuelve 0 donde el mismo canal devolvió 1.837 horas antes, mientras `ls-remote` y
`search/repositories` siguen contestando. La causa queda declarada como INDETERMINADA.**
## 55. El deber de DETECTAR y el deber de RESPONDER son dos planos distintos del mismo artículo, y sólo uno está escrito

La Puerta 41 cerró con que el AI Act no tiene **categoría** para el fallo conforme: el art. 3 (13)
excluye el caso por definición, porque si el agente actuó conforme a las instrucciones no hay *misuse*.
De ahí se siguió —y era un error— que la norma no veía el caso. **La norma lo ve. Lo que no hace es
asignar la pérdida.**

El art. 26 (5), leído por bytes (10.209 B, `sha256_12 46323d6479cf`), nombra el supuesto con sus
palabras y le pone una tarea:

> *«Where deployers have reason to consider that the use of the high-risk AI system **in accordance
> with the instructions** may result in that AI system presenting a risk within the meaning of
> Article 79(1), they shall, **without undue delay**, inform the provider or distributor and the
> relevant market surveillance authority, and **shall suspend the use of that system**.»*

**Lo que hay es un deber de conducta —detectar, avisar, suspender— sin un deber de resultado
correlativo.** El desplegador que detecta y suspende **cumple**, y la pérdida ya causada sigue cayendo
donde cayó. El que no detecta incumple **el art. 26 (5)**, no responde del daño: responde de no haber
mirado.

**So what:** son dos conversaciones distintas con el cliente y conviene no mezclarlas. *«¿Quién paga
el daño?»* no tiene respuesta en EMEA para el caso conforme. *«¿Quién tenía que haberlo visto?»* **sí
la tiene, es nominativa y es auditable.** La segunda es la que se puede convertir en un entregable;
la primera es la que lleva a una discusión de seguros. **Vender la segunda y no prometer la primera.**

## 56. La simplificación llegó al sujeto que no tenía reloj, y la única fecha dura del artículo obligaba al regulador

El art. 72 original fijaba una fecha: la Comisión *«shall adopt an implementing act laying down
detailed provisions establishing a template for the post-market monitoring plan … **by 2 February
2026**»*. Esa fecha **no obligaba al proveedor**: obligaba a la Comisión.

El **Reglamento (EU) 2026/1744** (*Digital Omnibus on AI*, de 8 de julio de 2026, en vigor el
2026-07-27, CELEX `32026R1744`), leído por bytes en el espejo
[`lexifina/european-union-law`](https://github.com/lexifina/european-union-law) (`art-001.md`,
50.503 B, `sha256_12 39cbbe830a42`), hace esto en su punto **(30)**:

> *«in Article 72, paragraph 3 is replaced by the following: “… The Commission, taking utmost account
> of the opinion of the Board, shall adopt **guidance, including a template**, on the post-market
> monitoring plan **by 2 September 2027**.”»*

Tres cambios en una línea: **acto de ejecución → guía** (de instrumento vinculante a instrumento
blando), **2 feb 2026 → 2 sep 2027** (+19 meses), y la plantilla pasa a ser —según el recital 41, *que
NO se ha leído y por tanto es afirmación secundaria*— **voluntaria**.

🥇 **Y el orden de los hechos importa más que el cambio: la enmienda es de julio de 2026, cinco meses
DESPUÉS de que la fecha original hubiera vencido.** No se derogó una obligación antes de madurar: se
reescribió **una ya incumplida**. La Oficina de IA seguía listando la plantilla voluntaria como
trabajo pendiente en una instantánea de 2026-11-17.

🔑 **Lo que esto dice del plano, y es la forma general:** el Omnibus **tocó el art. 72 (proveedor) y no
tocó el art. 26 (desplegador)** — comprobado por ausencia sobre el propio texto de la enmienda: cero
menciones al art. 26 entre sus puntos. **La simplificación alcanzó al sujeto cuyo deber no tenía reloj
propio, y dejó intacto el del sujeto que carga con «without undue delay», la suspensión y los seis
meses de logs.**

**So what:** para un encargo europeo, **la carga está del lado del cliente desplegador y no va a
aflojar**. Quien espere que «la simplificación» alivie su obligación de supervisión está leyendo la
reforma del artículo equivocado. Es, además, un argumento de venta con fecha: **hasta septiembre de
2027 no habrá plantilla oficial ni siquiera para el proveedor**, así que el que quiera una tabla
defendible tiene que construirla.
