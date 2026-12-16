<picture>
  <source media="(max-width: 640px)" srcset="assets/architect-mobile.jpg">
  <img src="assets/ai-data-architect.jpg" width="100%" alt="Alexandre Beguel · AI & Data Architect. I build AI systems that teams can run, measure and improve.">
</picture>

<div align="center">

**English** · [Français](README.fr.md) · [Español](README.es.md)   [Portfolio](https://alebgl77.github.io/) · **[LinkedIn](https://www.linkedin.com/in/beguel/)**

</div>

## From workshops to a live AI assistant in about two months

<a href="case-studies/document-assistant.md"><img src="assets/document-access.webp" width="21%" align="right" alt="How the assistant respects SharePoint permissions"></a>

**Two colleagues ask the same question. Only one can open a confidential appendix.** If the assistant quotes it in both answers, the information has already leaked.

I led the business workshops and worked with IT to deploy LibreChat on Azure. We applied each employee’s SharePoint permissions before documents reached the model. I designed Grafana dashboards so IT could track adoption and token usage by model.

**[Architecture, rollout and lessons for IT →](case-studies/document-assistant.md)**

## Merged contributions

**Reading a response twice shouldn’t double the token count.** I helped define how [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) attributes usage to the original generation and [updated the test server](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504) to simulate a response still in progress.

I added [Mistral support to LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818) and fixed [project configuration discovery in AgentShield](https://github.com/affaan-m/agentshield/pull/123).

## Interactive demos

<a href="https://alebgl77.github.io/ai-factory/docs/agent-approval.html"><picture><source media="(max-width: 640px)" srcset="assets/erp-mobile.webp"><img src="assets/erp.webp" width="49%" alt="AI Factory · Retry the €1,299 order?"></picture></a> <a href="https://alebgl77.github.io/VerifyLoop/challenge.html#eval"><picture><source media="(max-width: 640px)" srcset="assets/verify-mobile.webp"><img src="assets/verify.webp" width="49%" alt="VerifyLoop · Why did the test pass?"></picture></a>

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · The ERP stops responding. [Can you retry without creating a duplicate?](https://alebgl77.github.io/ai-factory/docs/agent-approval.html) · [Explore the platform](https://alebgl77.github.io/ai-factory/?lang=en)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · The score is still 78%. [Inspect a changed test threshold](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · [Six examples](https://alebgl77.github.io/VerifyLoop/)

<details>
<summary>What VerifyLoop automated in 18 tests</summary>

In the [VerifyLoop study](https://github.com/alebgl77/VerifyLoop/tree/main/study), the full test suite caught all 18 deliberately introduced regressions with or without VerifyLoop. The hook automated 18 requests for correction. We did not measure whether the agents fixed the regressions.

</details>

<details>
<summary>More projects and technical notes</summary>

- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Build Grafana dashboards from existing metrics to investigate changes in model usage and cost. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · [Plan a software release](https://alebgl77.github.io/claude-inc/missions.html#mission=release) with a team of agents. [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Distinguish installed AI tools from observed use. Preview. [v0.3.0](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)
- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Test which coding tasks can run on a less expensive model. [v0.5.0](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.0)
- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Add evaluation signals to existing traces. Developer preview.
- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Inspect planned file transfers and export deployment evidence. [v0.4.0](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.4.0)
- **[harnessmeter](https://github.com/alebgl77/harnessmeter)** · Estimate how much context project instructions consume. [v0.3.0](https://github.com/alebgl77/harnessmeter/releases/tag/v0.3.0)

Other tools · [Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor) · [dsh-plugin-otel-genai](https://github.com/alebgl77/dsh-plugin-otel-genai) · [awesome-ai-architect](https://github.com/alebgl77/awesome-ai-architect)

</details>

<details>
<summary>Additional contributions and open proposals</summary>

- **Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841)** · I updated the Grafana plugin template to use Node.js 24 and documented commit signing.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · I documented portable agent paths in LibreChat.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285)** · [The maintainers incorporated the JSON-LD fix into v2.3.0.](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972)

### Open pull requests

- **[OpenTelemetry Python GenAI #1298](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1298)** · Record original usage on fetch spans without counting the same tokens again.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Preserve literal reasoning tags in Ripple answers.

</details>

## Work with me

I work with business and engineering teams on architecture, implementation and training. My background spans 20 years in IT, data and AI.

Paris, France · English, French and Spanish · **[Contact](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel)

<sub>Reviewed on 16 December 2026.</sub>
