<picture>
  <source media="(max-width: 640px)" srcset="assets/architect-mobile.jpg">
  <img src="assets/ai-data-architect.jpg" width="100%" alt="Alexandre Beguel · AI & Data Architect. I build AI systems that teams can run, measure and improve.">
</picture>

<div align="center">

**English** · [Français](README.fr.md) · [Español](README.es.md)   [Portfolio](https://alebgl77.github.io/) · **[LinkedIn](https://www.linkedin.com/in/beguel/)**

</div>

**20 years in IT and data.** I advise technology leaders on AI architecture and build production systems with their teams.

## Selected open source contributions

**[OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516)** · Helped define how to record token usage on retrieval and [implemented it in Python](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1298) without double counting in metrics.

**[Google / Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model/pull/681)** · Tested how a purchasing agent handles an unknown shipping cost.

**[LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818)** · Added Mistral models without introducing a new dependency.

**[Grafana plugin-tools](https://github.com/grafana/plugin-tools/pull/2830)** · Updated the plugin template to Node.js 24 and [documented commit signing](https://github.com/grafana/plugin-tools/pull/2841).

<details>
<summary>Additional contributions and directory listings</summary>

- **[OpenTelemetry #504](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504)** · Updated the test server to simulate a background response still in progress.
- **[OpenTelemetry #864](https://github.com/open-telemetry/semantic-conventions-genai/pull/864)** · Showed how to count one background inference across repeated reads. The [reference example](https://github.com/open-telemetry/semantic-conventions-genai/pull/900) times the full inference separately from each read.
- **[OpenTelemetry #696](https://github.com/open-telemetry/semantic-conventions-conformance/pull/696)** · Fixed a conformance check that flagged missing token counts when the entire response came from cache.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · Made agent instructions portable across development environments.
- **[AgentShield #123](https://github.com/affaan-m/agentshield/pull/123)** · Fixed detection of project-level `.mcp.json` files.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285)** · The maintainer [incorporated the JSON-LD fix into v2.3.0](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972) with author credit.

**Directory listings** · [Grafana LLMOps Forge](https://github.com/adriannovegil/awesome-observability/pull/114) · [Claude, Inc.](https://github.com/hashgraph-online/awesome-ai-plugins/pull/1814) · [FTP Deploy MCP](https://github.com/punkpeye/awesome-mcp-servers/pull/10642)

</details>

## Research & engineering

**[Document assistant on Azure](case-studies/document-assistant.md)** · Deployed with SharePoint permissions and usage tracking in Grafana.

**[Google Agent Mesh × Hermes](https://github.com/google/agentmesh/issues/1081#issuecomment-7692827236)** · Tested a simulated CRM across two hosts. The read succeeded and the mesh denied the write. The [local example](https://github.com/google/agentmesh/pull/1123) checks that the contact stayed unchanged after the denied write.

**[Anthropic Skills](https://github.com/anthropics/skills/discussions/2376)** · I tested 64 requests in two configurations. [Some traces ended early](https://github.com/anthropics/skills/discussions/2376#discussioncomment-20748186), so the logs cannot establish which configuration works better.

<details>
<summary>Technical reviews, benchmarks and work in progress</summary>

- **[Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit/issues/4363#issuecomment-7749200663)** · Reviewed how the approval screen identifies the resource an agent will actually modify.
- **[Hugging Face Transformers](https://github.com/huggingface/transformers/pull/49043#discussion_r4660684384)** · Reviewed cache consistency after partial rollback in speculative decoding.
- **[TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory/issues/2085#issuecomment-7677733989)** · Compared token overhead across memory layouts using 15 records.
- **[MCP Toolbox · OTLP](https://github.com/luk3skyw4lker/mcp-toolbox/pull/1)** · My batching tests were merged into a contributor’s fork. They cover the 200-point request limit.

### Open pull requests

- **[Google MCP Toolbox](https://github.com/googleapis/mcp-toolbox/pull/4851)** · My tests are included in #4851. The author also [credited me for diagnosing a flaky test](https://github.com/googleapis/mcp-toolbox/pull/4855) in #4855.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Preserve literal reasoning tags in Ripple answers.

</details>

## Featured projects

<a href="https://alebgl77.github.io/ai-factory/docs/agent-approval.html"><picture><source media="(max-width: 640px)" srcset="assets/erp-mobile.webp"><img src="assets/erp.webp" width="49%" alt="AI Factory · Retry the €1,299 order?"></picture></a> <a href="https://alebgl77.github.io/VerifyLoop/challenge.html#eval"><picture><source media="(max-width: 640px)" srcset="assets/verify-mobile.webp"><img src="assets/verify.webp" width="49%" alt="VerifyLoop · Why did the test pass?"></picture></a>

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Review an agent’s proposed actions, check the evidence and track model costs. [Review the order](https://alebgl77.github.io/ai-factory/docs/agent-approval.html) · [Explore the 3D demo](https://alebgl77.github.io/ai-factory/?lang=en)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Run project checks after an agent edits code and flag changes that weaken a test. [Inspect the test](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · [Six examples](https://alebgl77.github.io/VerifyLoop/)
- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Build Grafana dashboards from existing metrics to compare model costs, usage and quality. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Plan a release with a team of agents and review what each one delivered. [Release demo](https://alebgl77.github.io/claude-inc/missions.html#mission=release) · [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Distinguish installed AI tools from observed use across the organization. Preview. [v0.3.0](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)
- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Use a repository’s test history to identify coding tasks a lower-cost model can handle. [Pilot results](https://github.com/alebgl77/tierdecay/blob/main/benchmarks/pilot-v1/RESULTS.md) · [v0.5.1](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.1)

<details>
<summary>VerifyLoop study and limitations</summary>

In the [VerifyLoop study](https://github.com/alebgl77/VerifyLoop/tree/main/study), the full test suite caught all 18 deliberately introduced regressions with or without VerifyLoop. The hook automated 18 requests for correction. We did not measure whether the agents fixed the regressions.

</details>

## Full portfolio

[Explore the 17 projects](https://alebgl77.github.io/#portfolio)

<details>
<summary>11 more projects, including AnswerLineage</summary>

- **[AnswerLineage](https://github.com/alebgl77/AnswerLineage)** · Prototype for tracing which agent answers depend on a corrected source.
- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Add evaluation signals to existing traces. Developer preview. [v0.1.0](https://github.com/alebgl77/openspanguard/releases/tag/v0.1.0)
- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Review file transfers before deployment over FTP, FTPS or SFTP. [v0.4.0](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.4.0)
- **[harnessmeter](https://github.com/alebgl77/harnessmeter)** · Estimate the context used by project instructions. [v0.4.0](https://github.com/alebgl77/harnessmeter/releases/tag/v0.4.0)
- **[DeepSeek Harness · OpenTelemetry](https://github.com/alebgl77/dsh-plugin-otel-genai)** · Export token and latency metrics over OTLP.
- **[Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor)** · Measure brand visibility in model responses.
- **[Awesome AI Architect](https://github.com/alebgl77/awesome-ai-architect)** · Explore a catalog of AI engineering tools.
- **[Pilovo](https://github.com/alebgl77/pilovo)** · Monitor activity in AI assistant tabs in Chrome.
- **[Promptor](https://github.com/alebgl77/promptor)** · Refine prompts with human review at each step.
- **[Design MD Viewer](https://github.com/alebgl77/design-md-viewer)** · Inspect design tokens and components in the browser.
- **[Open FullScreenshot](https://github.com/alebgl77/open-fullscreenshot)** · Capture full web pages in Chrome.

</details>

---

Paris, France · English, French and Spanish · **[Contact](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel)

<sub>Reviewed on 27 December 2026.</sub>
