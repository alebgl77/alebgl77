<picture>
  <source media="(max-width: 640px)" srcset="assets/architect-mobile.jpg">
  <img src="assets/ai-data-architect.jpg" width="100%" alt="Alexandre Beguel · Architecte IA et Data. Je conçois des systèmes que les équipes peuvent exploiter, mesurer et améliorer.">
</picture>

<div align="center">

[English](README.md) · **Français** · [Español](README.es.md)   [Portfolio](https://alebgl77.github.io/fr/) · **[LinkedIn](https://www.linkedin.com/in/beguel/)**

</div>

## Un assistant IA en production en deux mois environ

<a href="case-studies/assistant-documentaire.fr.md"><img src="assets/document-access.webp" width="21%" align="right" alt="Comment l’assistant respecte les droits SharePoint"></a>

**Deux collègues posent la même question. Un seul peut ouvrir une annexe confidentielle.** Si l’assistant en cite un extrait dans les deux réponses, la fuite a déjà eu lieu.

J’ai animé les ateliers métiers et travaillé avec la DSI pour déployer LibreChat sur Azure. Nous avons appliqué les droits SharePoint de chaque utilisateur avant de transmettre les documents au modèle. J’ai conçu les tableaux de bord Grafana pour suivre l’adoption et la consommation de tokens par modèle.

**[Architecture, déploiement et retour d’expérience →](case-studies/assistant-documentaire.fr.md)**

## Contributions fusionnées

**Relire une réponse ne doit pas doubler le nombre de tokens comptabilisés.** J’ai contribué à définir comment [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) rattache la consommation à la génération initiale. J’ai aussi [adapté le serveur de test](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504) pour simuler une réponse en cours de génération.

J’ai ajouté [la prise en charge de Mistral dans LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818) et corrigé [la détection des fichiers de configuration dans AgentShield](https://github.com/affaan-m/agentshield/pull/123).

## Démos interactives

<a href="https://alebgl77.github.io/ai-factory/docs/validation-agent.html"><picture><source media="(max-width: 640px)" srcset="assets/erp-mobile.webp"><img src="assets/erp-fr.webp" width="49%" alt="AI Factory · Relancer la commande de 1 299 € ?"></picture></a> <a href="https://alebgl77.github.io/VerifyLoop/challenge.html#fr/eval"><picture><source media="(max-width: 640px)" srcset="assets/verify-mobile.webp"><img src="assets/verify-fr.webp" width="49%" alt="VerifyLoop · Pourquoi le test passe-t-il ?"></picture></a>

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · L’ERP ne répond plus. [Peut-on réessayer sans créer de doublon ?](https://alebgl77.github.io/ai-factory/docs/validation-agent.html) · [Explorer la plateforme](https://alebgl77.github.io/ai-factory/?lang=fr)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Le score reste à 78 %. [Examiner un seuil de test modifié](https://alebgl77.github.io/VerifyLoop/challenge.html#fr/eval) · [Six exemples](https://alebgl77.github.io/VerifyLoop/)

<details>
<summary>Ce que VerifyLoop a automatisé sur 18 cas de test</summary>

Dans [l’étude VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study), la suite complète de tests a détecté les 18 régressions introduites volontairement, avec ou sans VerifyLoop. L’outil a automatisé les 18 demandes de correction. Nous n’avons pas mesuré les réparations effectives.

</details>

<details>
<summary>Autres projets et notes techniques</summary>

- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Créer des tableaux de bord Grafana à partir des métriques existantes pour expliquer une hausse de consommation ou de coût. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · [Préparer une mise en production](https://alebgl77.github.io/claude-inc/missions.html#mission=release) avec une équipe d’agents. [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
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

Paris, France · Français, anglais et espagnol · **[Me contacter](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel)

<sub>Vérifié le 16 décembre 2026.</sub>
