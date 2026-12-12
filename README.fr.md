![Alexandre Beguel · Je crée des agents IA que vous pouvez auditer.](assets/identity.jpg)

**[Tester Claude, Inc.](https://alebgl77.github.io/claude-inc/?skill=ai-data-steward&agent=gemini-cli#one-skill)** · Le CRM indique 14 jours d’essai, la facturation 7. Que doit répondre l’agent aux commerciaux ?

[Examiner un seuil de test modifié](https://alebgl77.github.io/VerifyLoop/challenge.html#fr/eval) · **[Un assistant IA en production en deux mois environ](case-studies/assistant-documentaire.fr.md)**

**Contributions fusionnées** · [OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) · Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841) · [LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818) · [LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)

[English](README.md) · **Français** · [Español](README.es.md) · [Site](https://beguel.com/) · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel) · [Portfolio technique](https://alebgl77.github.io/fr/)

## Projets sélectionnés

- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Essayez une compétence dans Claude Code, Codex ou Gemini CLI. [Générer un plan de mise en production (EN)](https://alebgl77.github.io/claude-inc/missions.html#mission=release) · **[v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)** · 54 manuels dans 8 départements. La branche `main` en compte 64 dans 9 départements, avec CAIO et Growth.

- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Lancer les contrôles après chaque modification et refuser la validation si l’agent affaiblit un critère protégé. [Voir ce qui arrive si l’agent abaisse un seuil](https://alebgl77.github.io/VerifyLoop/challenge.html#fr/eval) · [Explorer les six cas](https://alebgl77.github.io/VerifyLoop/)

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Suivre les tâches des agents, examiner les décisions et leurs justificatifs, puis analyser le routage des modèles et le coût des tokens. [Relancer une commande ERP sans doublon](https://alebgl77.github.io/ai-factory/docs/validation-agent.html) · [Démo 3D sur données fictives](https://alebgl77.github.io/ai-factory/?lang=fr)

- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Découvrir la télémétrie existante et générer des dashboards Grafana pour les coûts LLM, les agents, la qualité et la gouvernance. Contrôles automatisés des requêtes et déploiements ; revue visuelle distincte. **[v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)**

<details>
<summary>Quatre autres projets</summary>

- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Croiser les signaux réseau, poste de travail et identité pour détecter le Shadow AI en auto-hébergement. Chaque constat distingue présence et usage observé. **[v0.3.0 preview](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)** ; pilotes contrôlés

- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Qualifier des modèles moins coûteux pour les tâches de code récurrentes, avec contrôles statistiques et requalification lors des changements de modèles. **[v0.5.0](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.0)** ; CLI + MCP

- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Enrichir les spans de génération OTLP/HTTP JSON avec des signaux d’évaluation et leur couverture, en préservant l’identité des traces et les horodatages. **Developer preview** ; source + démo hors ligne

- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Déployer en FTP/FTPS/SFTP avec confinement des racines et épinglage de clé hôte. Confirmation, promotion par étapes et rollback relèvent du workflow durable optionnel (`stateDir`). **[v0.3.2](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.3.2)** ; npm + registre MCP

</details>

### Preuves consultables

- **[Étude VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study)** · Trois agents de programmation ont chacun résolu six exercices JavaScript du premier coup. Les 18 solutions ont réussi les tests dès le départ. L’étude ne démontre donc aucun gain sur le taux de réussite initial. Nous avons ensuite introduit volontairement 18 régressions, une par solution. Les tests rapides n’en ont détecté aucune. La suite complète a détecté **18 régressions sur 18**, aussi bien en exécution directe avec npm que via VerifyLoop. Lors de la simulation, le hook a émis **18 demandes de correction**. Nous n’avons pas relancé les agents pour mesurer les corrections effectives.
- **Forge :** [Requêtes PromQL générées exécutées sur Prometheus et contrôles E2E Grafana](https://github.com/alebgl77/grafana-llmops-forge#how-this-is-verified). La revue visuelle sémantique est une étape distincte, réalisée par une personne ou un agent.
- **TierDecay :** [pilote contrôlé et replay du protocole](https://github.com/alebgl77/tierdecay/blob/main/benchmarks/pilot-v1/RESULTS.md) : 36 exécutions + 3 distillations ; **24 % d’économie estimée en replay** face à always-frontier. Le résultat **0,657×** compare le modèle rapide sans playbook au modèle frontier, avec des coûts normalisés de cache chaud. Ces résultats restent limités à cette fixture.
- **FTP Deploy MCP :** [43 scénarios scriptés dans chacune des langues française et anglaise](https://github.com/alebgl77/ftp-deploy-mcp), avec un vrai client SDK MCP et un adaptateur distant en mémoire. Le dépôt détaille séparément la qualification des transports et des clients.

### Outils complémentaires

**[harnessmeter](https://github.com/alebgl77/harnessmeter)** estime l’empreinte en tokens des instructions et du contexte. npm **0.3.0** couvre le workflow Claude publié ; Codex, audit statique, baselines et budgets CI sont actuellement disponibles depuis le source non publié. Le profilage local est hors ligne par défaut ; la revue T2 optionnelle appelle un fournisseur de modèle.

**[Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor)** compare la visibilité des marques dans les réponses des API fournisseurs, avec intervalles de confiance et rejeu des réponses conservées. **[dsh-plugin-otel-genai](https://github.com/alebgl77/dsh-plugin-otel-genai)** fournit une instrumentation télémétrique sans contenu. **[awesome-ai-architect](https://github.com/alebgl77/awesome-ai-architect)** cartographie le stack d’ingénierie GenAI.

## Contributions fusionnées

- **[OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516)** · J’ai précisé comment enregistrer les tokens de la génération initiale dans les spans `fetch_response` sans les compter deux fois dans les métriques.
- **Grafana plugin-tools [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841)** · J’ai défini Node.js 24 par défaut pour les nouveaux plugins et documenté la signature des commits.
- **[LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818)** · J’ai ajouté Mistral comme fournisseur de modèles.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · J’ai documenté des chemins portables pour les sources des agents et harmonisé les consignes de `CLAUDE.md` et `AGENTS.md`.

## Autres contributions

- **[OpenTelemetry semantic-conventions-conformance #504](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504), fusionnée :** le mock OpenAI renvoie désormais `in_progress` au premier fetch d’une réponse en arrière-plan, ce qui permet au scénario de référence de vérifier que les spans `fetch_response` n’enregistrent l’usage que lorsque la réponse le contient.
- **[AgentShield #123](https://github.com/affaan-m/agentshield/pull/123), fusionnée :** découverte et classification des fichiers `.mcp.json` à la racine, avec tests de non-régression de sécurité.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285) :** corrections de détection JSON-LD, [reprises dans v2.3.0 avec attribution](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972).

### Pull requests ouvertes

- **[OpenTelemetry GenAI #833](https://github.com/open-telemetry/semantic-conventions-genai/pull/833)** · Un test de conformité pour détecter un double comptage des tokens dans les métriques lors de la récupération d’une réponse. Un premier relecteur a approuvé la proposition.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Préserver les balises de raisonnement littérales dans le texte d’une réponse Ripple déjà commencée.

## Travailler ensemble

J’accompagne les équipes de l’architecture à la mise en production de systèmes d’IA générative, avec une qualité, des coûts et une gouvernance mesurables. Basé à Paris, je suis fondateur de Digitalizor et Chief AI Officer (CAIO) externalisé, avec 20 ans d’expérience dans l’IT, la data et l’IA.

Avec la DSI, j’ai déployé un assistant documentaire qui respecte les droits SharePoint, avec un suivi de la consommation de tokens par modèle.

Architecture et RAG · évaluation, LLMOps et FinOps · inventaires IA et preuves d’audit · contrôle de l’accès aux outils · CAIO externalisé et formation des équipes.

Je travaille sur les exigences de preuve de l’EU AI Act, d’ISO/IEC 42001 et du NIST AI RMF. Mes principes : modes d’échec explicites, moindre privilège, composants vérifiables et résultats mesurés.

**Stack principal :** Python · TypeScript · MCP · OpenTelemetry · Prometheus · Grafana · Docker.

Paris, France · Français, anglais et espagnol · [Contact](https://beguel.com/)

<sub>État des projets et des contributions vérifié le 11 décembre 2026.</sub>
