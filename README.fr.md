![Alexandre Beguel · Architecte IA et Data. Je conçois des systèmes que les équipes peuvent exploiter, mesurer et améliorer.](assets/ai-data-architect.jpg)

**[Tester Claude, Inc.](https://alebgl77.github.io/claude-inc/?skill=ai-data-steward&agent=gemini-cli#one-skill)** · Le CRM indique 14 jours d’essai, la facturation 7. Que doit répondre l’agent aux commerciaux ?

[Examiner un seuil de test modifié](https://alebgl77.github.io/VerifyLoop/challenge.html#fr/eval) · **[Un assistant IA en production en deux mois environ](case-studies/assistant-documentaire.fr.md)**

**Contributions fusionnées** · [OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) · Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841) · [LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818) · [LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)

[English](README.md) · **Français** · [Español](README.es.md) · [Site](https://beguel.com/) · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel) · [Portfolio technique](https://alebgl77.github.io/fr/)

## En production

**Deux collègues posent la même question. Un seul peut ouvrir une annexe confidentielle. Sur quelles sources l’assistant peut-il s’appuyer pour répondre à chacun ?**

J’ai animé les ateliers métiers, puis travaillé avec la DSI pour [mettre en production un assistant documentaire](case-studies/assistant-documentaire.fr.md) en deux mois environ. Nous avons intégré l’authentification unique et conservé les droits SharePoint lors de la recherche. La DSI suit la consommation de tokens par modèle dans Grafana.

## Contributions open source

J’ai contribué à définir comment OpenTelemetry comptabilise les tokens lorsqu’une application relit plusieurs fois la même réponse. Les [conventions GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) rattachent la consommation à la génération initiale. J’ai aussi [adapté le serveur de test](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504) pour simuler une réponse encore en cours de génération.

J’ai ajouté [la prise en charge de Mistral dans LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818) et corrigé [la détection des fichiers de configuration dans AgentShield](https://github.com/affaan-m/agentshield/pull/123).

## Projets sélectionnés

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Examiner les éléments qui justifient une action avant de l’autoriser. [Démo sur données fictives](https://alebgl77.github.io/ai-factory/?lang=fr)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Préparer une mise en production ou arbitrer un désaccord entre le CRM et la facturation. [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Créer des tableaux de bord Grafana à partir des métriques existantes pour expliquer une hausse de consommation ou de coût. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Contrôler les changements d’un agent et détecter tout assouplissement des seuils de test protégés. [Six exemples](https://alebgl77.github.io/VerifyLoop/)

### Résultats des tests

Dans [l’étude VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study), la suite complète de tests a détecté les 18 régressions introduites volontairement, avec ou sans VerifyLoop. L’outil a automatisé les 18 demandes de correction. Nous n’avons pas mesuré les réparations effectives.

<details>
<summary>Autres projets et notes techniques</summary>

- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Distinguer les outils IA installés des usages observés. Version préliminaire. [v0.3.0](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)
- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Tester les tâches de programmation qui peuvent passer sur un modèle moins coûteux. [v0.5.0](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.0)
- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Enrichir les traces existantes avec des résultats d’évaluation. Version préliminaire.
- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Examiner les transferts prévus et exporter les justificatifs de déploiement. [v0.4.0](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.4.0)
- **[harnessmeter](https://github.com/alebgl77/harnessmeter)** · Estimer la place des instructions du projet dans la fenêtre de contexte. [v0.3.0](https://github.com/alebgl77/harnessmeter/releases/tag/v0.3.0)

Autres outils · [Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor) · [dsh-plugin-otel-genai](https://github.com/alebgl77/dsh-plugin-otel-genai) · [awesome-ai-architect](https://github.com/alebgl77/awesome-ai-architect)

</details>

<details>
<summary>Autres contributions et propositions en cours</summary>

- **Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841)** · J’ai mis à jour le modèle de plugin Grafana pour utiliser Node.js 24 et documenté la signature des commits.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · J’ai documenté les chemins portables des agents dans LibreChat.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285)** · [L’équipe a intégré le correctif JSON-LD à la version 2.3.0.](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972)

### Pull requests ouvertes

- **[OpenTelemetry Python GenAI #1298](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1298)** · Conserver les volumes de tokens sur chaque lecture sans les compter plusieurs fois.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Préserver les balises de raisonnement écrites littéralement dans les réponses de Ripple.

</details>

## Travailler ensemble

J’accompagne les équipes métiers et techniques sur l’architecture, la mise en production et la formation. Mon parcours couvre 20 ans dans l’informatique, la data et l’IA.

Paris, France · Français, anglais et espagnol · **[Me contacter](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/)

<sub>Vérifié le 16 décembre 2026.</sub>
