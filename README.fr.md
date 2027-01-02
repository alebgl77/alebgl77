<picture>
  <source media="(max-width: 640px)" srcset="assets/architect-mobile.jpg">
  <img src="assets/ai-data-architect.jpg" width="100%" alt="Alexandre Beguel · Architecte IA et Data. Je conçois des systèmes que les équipes peuvent exploiter, mesurer et améliorer.">
</picture>

<div align="center">

[English](README.md) · **Français** · [Español](README.es.md)   [Portfolio](https://alebgl77.github.io/fr/) · **[LinkedIn](https://www.linkedin.com/in/beguel/)**

</div>

**20 ans d’expérience en informatique et en data.** J’accompagne les DSI et leurs équipes dans la mise en production d’agents IA. Je les aide à suivre les accès, les actions et les coûts de chaque agent.

## [BenchFlip](https://github.com/alebgl77/benchflip) · Neuf tâches contestées peuvent-elles changer le vainqueur ?

J’ai testé toutes les combinaisons de retrait de neuf tâches signalées dans SWE-bench Verified. Sur les 11 systèmes comparés en février 2026, le premier garde cinq tâches d’avance dans les 512 cas. Deux égalités peuvent être départagées.

[Essayer sur six tâches](https://alebgl77.github.io/benchflip/) · [Vérifier les résultats et le code](https://github.com/alebgl77/benchflip/tree/main/research/recounts) · [Lire la note de recherche](https://github.com/alebgl77/benchflip/blob/main/research/benchflip.pdf)

## Contributions intégrées

**[OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516)** · J’ai [implémenté la convention en Python](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1298). Chaque lecture reprend les compteurs de tokens disponibles dans sa trace, sans les ajouter aux métriques. L’[exemple de référence](https://github.com/open-telemetry/semantic-conventions-genai/pull/864) distingue [la durée de l’inférence](https://github.com/open-telemetry/semantic-conventions-genai/pull/900) de celle des lectures.

**[Google Agent Mesh](https://github.com/google/agentmesh/pull/1123)** · Un agent en lecture seule tente de modifier une fiche CRM en appelant directement un outil masqué. Mon test vérifie le refus dans le journal et l’état de la fiche après l’appel. [Essai distinct sur deux machines](https://github.com/google/agentmesh/issues/1081#issuecomment-7692827236) avec un CRM simulé, sans modèle.

**[Conformité OpenTelemetry](https://github.com/open-telemetry/semantic-conventions-conformance/pull/696)** · J’ai corrigé une fausse alerte sur les tokens manquants quand le cache fournit toute la réponse. Si seul le prompt est en cache, le décompte reste obligatoire.

**[Google · Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model/pull/681)** · Un clavier à 99 $ respecte-t-il un budget de 100 $ livraison comprise ? J’ai ajouté un cas qui exige de demander les frais de port avant de valider l’achat.

<details>
<summary>Autres contributions et référencements</summary>

- **[LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818)** · Intégration des modèles Mistral sans dépendance supplémentaire.
- **[Grafana plugin-tools](https://github.com/grafana/plugin-tools/pull/2830)** · Migration du modèle de plugin vers Node.js 24 et [guide de signature des commits](https://github.com/grafana/plugin-tools/pull/2841).
- **[OpenTelemetry #504](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504)** · Adaptation du serveur de test pour simuler une réponse en cours de génération.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · Harmonisation des instructions des agents entre environnements de développement.
- **[AgentShield #123](https://github.com/affaan-m/agentshield/pull/123)** · Correction de la détection des fichiers `.mcp.json` à la racine des projets.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285)** · Le mainteneur a [repris le correctif JSON-LD en v2.3.0](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972) en conservant l’attribution.

**Référencements** · [Grafana LLMOps Forge](https://github.com/adriannovegil/awesome-observability/pull/114) · [Claude, Inc.](https://github.com/hashgraph-online/awesome-ai-plugins/pull/1814) · [FTP Deploy MCP](https://github.com/punkpeye/awesome-mcp-servers/pull/10642)

</details>

## Recherche et ingénierie

**[Assistant documentaire sur Azure](case-studies/assistant-documentaire.fr.md)** · Droits d’accès SharePoint et suivi des usages dans Grafana dès la mise en production.

**[Plugin pour DeepSeek Harness](https://github.com/alebgl77/dsh-plugin-otel-genai)** · Mon plugin exporte par OTLP le nombre de tokens et la durée de chaque étape par modèle et fournisseur. Les métriques excluent les prompts, les réponses et les arguments des outils. [Annuaire communautaire des plugins](https://github.com/dshworks/awesome-dsh-plugins/blob/c04680aaaa2eb47dbeb9e035e5d9b230d8b02ecc/lists/usage-cost.md#L2171).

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

<sub>Vérifié le 28 décembre 2026.</sub>
