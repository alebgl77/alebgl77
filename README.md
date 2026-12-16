![Alexandre Beguel · AI & Data Architect. I build AI systems that teams can run, measure and improve.](assets/ai-data-architect.jpg)

**[Try Claude, Inc.](https://alebgl77.github.io/claude-inc/?skill=ai-data-steward&agent=gemini-cli#one-skill)** · The CRM says 14 days. Billing says 7. What should the agent tell Sales?

[Inspect a changed test threshold](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · **[An internal AI assistant in production in about two months](case-studies/document-assistant.md)**

**Merged contributions** · [OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) · Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841) · [LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818) · [LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)

**English** · [Français](README.fr.md) · [Español](README.es.md) · [Website](https://beguel.com/) · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel) · [Technical portfolio](https://alebgl77.github.io/)

## In production

**Two colleagues ask the same question. Only one can open a confidential appendix. Which sources can the assistant use for each answer?**

I led the business workshops and worked with IT to [deploy a document assistant](case-studies/document-assistant.md) in about two months. We integrated single sign-on, enforced existing SharePoint permissions during retrieval and gave IT a Grafana dashboard to track token usage by model.

## Open source contributions

I helped define how OpenTelemetry records token counts when an application reads a stored response several times. The [GenAI conventions](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) keep usage metrics tied to the original generation. I also [updated the test server](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504) to simulate a response that is still in progress.

I added [Mistral support to LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818) and fixed [project configuration discovery in AgentShield](https://github.com/affaan-m/agentshield/pull/123).

## Selected projects

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Review the evidence behind an agent’s action before approving it. [Demo with sample data](https://alebgl77.github.io/ai-factory/?lang=en)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Plan a release or resolve conflicting CRM and billing records. [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Build Grafana dashboards from existing metrics to investigate changes in model usage and cost. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Check an agent’s edits and catch changes to protected test thresholds. [Six examples](https://alebgl77.github.io/VerifyLoop/)

### What the tests showed

In the [VerifyLoop study](https://github.com/alebgl77/VerifyLoop/tree/main/study), the full test suite caught all 18 deliberately introduced regressions with or without VerifyLoop. The hook automated 18 requests for correction. We did not measure whether the agents fixed the regressions.

<details>
<summary>More projects and technical notes</summary>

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

Paris, France · English, French and Spanish · **[Contact](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/)

<sub>Reviewed on 16 December 2026.</sub>
