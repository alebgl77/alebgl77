![Alexandre Beguel · I build AI agents you can audit.](assets/identity.jpg)

**[Try Claude, Inc.](https://alebgl77.github.io/claude-inc/?skill=ai-data-steward&agent=gemini-cli#one-skill)** · The CRM says 14 days. Billing says 7. What should the agent tell Sales?

[Inspect a changed test threshold](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · **[An internal AI assistant in production in about two months](case-studies/document-assistant.md)**

**Merged contributions** · [OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) · Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841) · [LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818) · [LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)

**English** · [Français](README.fr.md) · [Español](README.es.md) · [Website](https://beguel.com/) · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel) · [Technical portfolio](https://alebgl77.github.io/)

## Selected projects

- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Try one skill in Claude Code, Codex or Gemini CLI. [Build a release plan](https://alebgl77.github.io/claude-inc/missions.html#mission=release) · **[v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)** · 54 manuals across 8 departments. The `main` branch has 64 across 9 departments, including CAIO and Growth.

- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Run checks after edits and withhold a pass if an agent weakens protected criteria. [See how a lowered threshold is caught](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · [Explore six cases](https://alebgl77.github.io/VerifyLoop/)

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Track agent tasks, review decisions and their supporting evidence, and inspect model routing and token costs. [Can the agent retry an ERP write safely?](https://alebgl77.github.io/ai-factory/docs/agent-approval.html) · [3D demo with fictional data](https://alebgl77.github.io/ai-factory/?lang=en)

- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Discover existing telemetry and generate Grafana dashboards for LLM costs, agents, quality and governance. Automated query/deployment checks; separate visual review. **[v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)**

<details>
<summary>Four more projects</summary>

- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Correlate network, endpoint and identity signals for self-hosted Shadow AI discovery. Each finding distinguishes presence from observed usage. **[v0.3.0 preview](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)**; controlled pilots

- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Certify cheaper model tiers for recurring coding tasks, with statistical checks and recertification when models change. **[v0.5.0](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.0)**; CLI + MCP

- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Enrich OTLP/HTTP JSON generation spans with evaluation signals and coverage, preserving trace identity and timestamps. **Developer preview**; source + offline demo

- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · FTP/FTPS/SFTP deployment with root confinement and host-key pinning. Confirmation, staged promotion and rollback belong to the optional durable workflow (`stateDir`). **[v0.3.2](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.3.2)**; npm + MCP Registry

</details>

### Evidence you can inspect

- **[VerifyLoop study](https://github.com/alebgl77/VerifyLoop/tree/main/study)** · Three coding agents solved six JavaScript tasks each on the first attempt. All 18 submissions passed, so the study showed no improvement in the initial pass rate. We then deliberately introduced 18 regressions, one per submission. Smoke tests missed all 18. The full suite caught **18/18** both directly via npm and through VerifyLoop. During replay, the hook issued **18 correction requests**. We did not run another agent turn to measure repairs.
- **Forge:** [Generated PromQL queries executed against Prometheus and Grafana E2E checks](https://github.com/alebgl77/grafana-llmops-forge#how-this-is-verified). Semantic visual review is a separate human/agent step.
- **TierDecay:** [controlled pilot and protocol replay](https://github.com/alebgl77/tierdecay/blob/main/benchmarks/pilot-v1/RESULTS.md): 36 executor runs + 3 distillations; **24% estimated savings in replay** versus always-frontier. The **0.657×** result compares the fast tier without a playbook with frontier, using normalized warm-cache costs. Both results are bounded to this fixture.
- **FTP Deploy MCP:** [43 scripted scenarios in each of English and French](https://github.com/alebgl77/ftp-deploy-mcp), using a real MCP SDK client and an in-memory remote adapter. The repository documents transport and client qualification separately.

### Supporting tools

**[harnessmeter](https://github.com/alebgl77/harnessmeter)** estimates instruction/context token footprints. npm **0.3.0** covers the published Claude workflow; Codex, static audit, baselines and CI budgets are currently available from unreleased source. Local profiling is offline by default; optional T2 review invokes a model provider.

**[Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor)** compares brand visibility in provider API responses, with confidence intervals and replay from stored responses. **[dsh-plugin-otel-genai](https://github.com/alebgl77/dsh-plugin-otel-genai)** provides content-free telemetry instrumentation. **[awesome-ai-architect](https://github.com/alebgl77/awesome-ai-architect)** maps the GenAI engineering stack.

## Merged contributions

- **[OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516)** · I updated the semantic conventions so `fetch_response` spans can carry the original generation’s token counts without counting them again in usage metrics.
- **Grafana plugin-tools [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841)** · I set Node.js 24 as the default in the plugin scaffold and documented how to sign commits.
- **[LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818)** · I added Mistral as a model provider.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · I documented portable paths for agent sources and aligned the guidance in `CLAUDE.md` and `AGENTS.md`.

## Other contributions

- **[OpenTelemetry semantic-conventions-conformance #504](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504), merged:** the OpenAI mock now reports background responses as `in_progress` on the first fetch, so the reference scenario can check that `fetch_response` spans record usage only when the response carries it.
- **[AgentShield #123](https://github.com/affaan-m/agentshield/pull/123), merged:** root `.mcp.json` discovery/classification and security regression coverage.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285):** JSON-LD detection fixes, [cherry-picked into v2.3.0 with attribution](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972).

### Open pull requests

- **[OpenTelemetry GenAI #833](https://github.com/open-telemetry/semantic-conventions-genai/pull/833)** · A conformance test to detect duplicate token usage metrics when fetching a response. One reviewer has approved the change.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Preserve literal reasoning tags once a Ripple answer has started.

## Work with me

I help teams take GenAI from architecture to production, with measurable quality, cost and governance. Based in Paris, I am the founder of Digitalizor and an external Chief AI Officer (CAIO), with 20 years of experience across IT, data and AI.

I worked with IT to deploy a document assistant that respects SharePoint permissions and tracks token usage by model.

Architecture and RAG · evaluation, LLMOps and FinOps · AI inventories and audit evidence · controlled tool access · external CAIO and team training.

I work with EU AI Act, ISO/IEC 42001 and NIST AI RMF evidence requirements. My working principles are explicit failure modes, least privilege, reviewable components and measured outcomes.

**Core stack:** Python · TypeScript · MCP · OpenTelemetry · Prometheus · Grafana · Docker.

Paris, France · French, English and Spanish · [Contact](https://beguel.com/)

<sub>Project and contribution status reviewed on 11 December 2026.</sub>
