<picture>
  <source media="(max-width: 640px)" srcset="assets/architect-mobile.jpg">
  <img src="assets/ai-data-architect.jpg" width="100%" alt="Alexandre Beguel · Architecte IA et Data. Je conçois des systèmes que les équipes peuvent exploiter, mesurer et améliorer.">
</picture>

<div align="center">

[English](README.md) · **Français** · [Español](README.es.md)   [Portfolio](https://alebgl77.github.io/fr/) · **[LinkedIn](https://www.linkedin.com/in/beguel/)**

</div>

**20 ans d’expérience en informatique et en data.** Je conseille les DSI sur leurs choix d’architecture et déploie des systèmes d’IA avec leurs équipes.

## Contributions open source

**[OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516)** · J’ai contribué à la convention de suivi des tokens, puis [à son implémentation en Python](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1298) pour éviter les doubles comptes dans les métriques.

**[Google / Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model/pull/681)** · Test d’un agent d’achat face à des frais de port inconnus.

**[LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818)** · Intégration des modèles Mistral sans dépendance supplémentaire.

**[Grafana plugin-tools](https://github.com/grafana/plugin-tools/pull/2830)** · Migration du modèle de plugin vers Node.js 24 et [guide de signature des commits](https://github.com/grafana/plugin-tools/pull/2841).

<details>
<summary>Autres contributions et référencements</summary>

- **[OpenTelemetry #504](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504)** · Adaptation du serveur de test pour simuler une réponse en cours de génération.
- **[OpenTelemetry #864](https://github.com/open-telemetry/semantic-conventions-genai/pull/864)** · J’ai documenté comment compter une seule inférence même si la réponse est lue plusieurs fois. L’[exemple de référence](https://github.com/open-telemetry/semantic-conventions-genai/pull/900) mesure séparément la durée de l’inférence et celle de chaque lecture.
- **[OpenTelemetry #696](https://github.com/open-telemetry/semantic-conventions-conformance/pull/696)** · J’ai corrigé un contrôle qui exigeait un décompte des tokens même quand le cache fournissait la réponse complète.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · Harmonisation des instructions des agents entre environnements de développement.
- **[AgentShield #123](https://github.com/affaan-m/agentshield/pull/123)** · Correction de la détection des fichiers `.mcp.json` à la racine des projets.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285)** · Le mainteneur a [repris le correctif JSON-LD en v2.3.0](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972) en conservant l’attribution.

**Référencements** · [Grafana LLMOps Forge](https://github.com/adriannovegil/awesome-observability/pull/114) · [Claude, Inc.](https://github.com/hashgraph-online/awesome-ai-plugins/pull/1814) · [FTP Deploy MCP](https://github.com/punkpeye/awesome-mcp-servers/pull/10642)

</details>

## Recherche et ingénierie

**[Assistant documentaire sur Azure](case-studies/assistant-documentaire.fr.md)** · Droits d’accès SharePoint et suivi des usages dans Grafana dès la mise en production.

**[Google Agent Mesh × Hermes](https://github.com/google/agentmesh/issues/1081#issuecomment-7692827236)** · CRM simulé sur deux machines. Le système autorise la lecture et bloque l’écriture. L’[exemple local](https://github.com/google/agentmesh/pull/1123) vérifie que le contact reste inchangé après le refus.

**[Anthropic Skills](https://github.com/anthropics/skills/discussions/2376)** · J’ai testé 64 requêtes dans deux configurations. [Certaines traces s’arrêtent trop tôt](https://github.com/anthropics/skills/discussions/2376#discussioncomment-20748186) pour conclure qu’une configuration est meilleure.

<details>
<summary>Revues techniques, mesures et travaux en cours</summary>

- **[Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit/issues/4363#issuecomment-7749200663)** · Vérification de la ressource affichée lors de l’approbation d’une action.
- **[Hugging Face Transformers](https://github.com/huggingface/transformers/pull/49043#discussion_r4660684384)** · Revue de la cohérence du cache après un retour arrière partiel en décodage spéculatif.
- **[TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory/issues/2085#issuecomment-7677733989)** · Mesure du surcoût en tokens sur 15 enregistrements selon la structure de la mémoire.
- **[MCP Toolbox · OTLP](https://github.com/luk3skyw4lker/mcp-toolbox/pull/1)** · Mes tests sur la limite de 200 points par requête ont été intégrés au fork d’un contributeur.

### Pull requests ouvertes

- **[Google MCP Toolbox](https://github.com/googleapis/mcp-toolbox/pull/4851)** · Mes tests figurent dans la PR #4851. L’auteur [me crédite aussi pour le diagnostic d’un test instable](https://github.com/googleapis/mcp-toolbox/pull/4855) dans la PR #4855.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Préserver les balises de raisonnement écrites littéralement dans les réponses de Ripple.

</details>

## Projets phares

<a href="https://alebgl77.github.io/ai-factory/docs/validation-agent.html"><picture><source media="(max-width: 640px)" srcset="assets/erp-mobile.webp"><img src="assets/erp-fr.webp" width="49%" alt="AI Factory · Relancer la commande de 1 299 € ?"></picture></a> <a href="https://alebgl77.github.io/VerifyLoop/challenge.html#fr/eval"><picture><source media="(max-width: 640px)" srcset="assets/verify-mobile.webp"><img src="assets/verify-fr.webp" width="49%" alt="VerifyLoop · Pourquoi le test passe-t-il ?"></picture></a>

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Examiner les actions proposées par les agents et suivre les coûts par modèle. [Vérifier la commande](https://alebgl77.github.io/ai-factory/docs/validation-agent.html) · [Explorer la démo 3D](https://alebgl77.github.io/ai-factory/?lang=fr)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Relancer les tests et détecter quand un agent abaisse un seuil de validation. [Examiner le test](https://alebgl77.github.io/VerifyLoop/challenge.html#fr/eval) · [Six exemples](https://alebgl77.github.io/VerifyLoop/)
- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Créer des tableaux de bord Grafana pour comparer coûts, consommation et qualité par modèle. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Coordonner plusieurs agents et vérifier leurs livrables avant mise en production. [Démo de livraison](https://alebgl77.github.io/claude-inc/missions.html#mission=release) · [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Distinguer les outils d’IA installés de ceux dont l’usage est observé. Version préliminaire. [v0.3.0](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)
- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Exploiter l’historique des tests pour identifier les tâches qu’un modèle moins coûteux peut traiter. [Résultats du pilote](https://github.com/alebgl77/tierdecay/blob/main/benchmarks/pilot-v1/RESULTS.md) · [v0.5.1](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.1)

<details>
<summary>Étude VerifyLoop et limites</summary>

Dans [l’étude VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study), la suite complète de tests a détecté les 18 régressions introduites volontairement, avec ou sans VerifyLoop. L’outil a automatisé les 18 demandes de correction. Nous n’avons pas mesuré les réparations effectives.

</details>

## Portfolio complet

[Explorer les 17 projets](https://alebgl77.github.io/fr/#portfolio)

<details>
<summary>11 autres projets, dont AnswerLineage</summary>

- **[AnswerLineage](https://github.com/alebgl77/AnswerLineage)** · Prototype pour retrouver les réponses d’agents affectées par la correction d’une donnée.
- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Enrichir les traces existantes avec les résultats d’évaluation. Version préliminaire. [v0.1.0](https://github.com/alebgl77/openspanguard/releases/tag/v0.1.0)
- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Vérifier les transferts de fichiers avant déploiement par FTP, FTPS ou SFTP. [v0.4.0](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.4.0)
- **[harnessmeter](https://github.com/alebgl77/harnessmeter)** · Estimer la place des instructions du projet dans le contexte du modèle. [v0.4.0](https://github.com/alebgl77/harnessmeter/releases/tag/v0.4.0)
- **[DeepSeek Harness · OpenTelemetry](https://github.com/alebgl77/dsh-plugin-otel-genai)** · Exporter les métriques de consommation et de latence via OTLP.
- **[Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor)** · Mesurer la visibilité des marques dans les réponses des modèles.
- **[Awesome AI Architect](https://github.com/alebgl77/awesome-ai-architect)** · Explorer un répertoire d’outils pour l’ingénierie IA.
- **[Pilovo](https://github.com/alebgl77/pilovo)** · Suivre l’activité des assistants IA dans les onglets Chrome.
- **[Promptor](https://github.com/alebgl77/promptor)** · Affiner des prompts par étapes avec validation humaine.
- **[Design MD Viewer](https://github.com/alebgl77/design-md-viewer)** · Inspecter les styles et composants d’un système de design dans le navigateur.
- **[Open FullScreenshot](https://github.com/alebgl77/open-fullscreenshot)** · Capturer des pages web entières dans Chrome.

</details>

---

Paris, France · Français, anglais et espagnol · **[Me contacter](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel)

<sub>Vérifié le 27 décembre 2026.</sub>
