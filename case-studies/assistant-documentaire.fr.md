# De l’atelier métier à la production en deux mois environ

**Français** · [English](document-assistant.md) · [Español](asistente-documental.es.md)

**Deux collègues posent la même question. Peuvent-ils recevoir la même réponse ?**

Avec la DSI, j’ai déployé un assistant capable d’interroger la documentation interne depuis LibreChat. Chacun se connecte avec son compte d’entreprise et conserve ses droits d’accès. La DSI suit les usages et la consommation de tokens par modèle.

*Mission anonymisée · Plateforme interne d’IA générative · 2026*

## Le choix qui a structuré le projet

Prenons un exemple. Deux collègues demandent à l’assistant quelle procédure appliquer. Tous deux peuvent consulter le guide commun. Un seul peut lire son annexe confidentielle. Si l’assistant résume cette annexe au second, le lien SharePoint peut rester parfaitement verrouillé et l’information a tout de même circulé.

C’est pour cette raison que nous avons conservé les droits existants lors de la recherche dans SharePoint. La question décisive pour la DSI était de savoir **quels documents pouvaient alimenter une réponse pour une personne donnée**.

## Mon rôle avec la DSI

J’ai animé les ateliers métier pour préciser les questions que les équipes voulaient poser à leur documentation. Avec la DSI, j’ai traduit ces usages en décisions d’architecture, participé à la mise en production et formé les utilisateurs à la prise en main des assistants.

| Décision | Mise en œuvre | Ce que cela permet |
| --- | --- | --- |
| Un point d’entrée commun | LibreChat sous Docker dans l’environnement Azure du client, authentification unique et rôles | Les équipes accèdent au service avec leur identité d’entreprise. |
| Des réponses adaptées aux droits | Recherche documentaire RAG avec PostgreSQL et pgvector. Interrogation de SharePoint selon les autorisations existantes | La DSI conserve la maîtrise des accès lorsque les équipes utilisent l’assistant. |
| Plusieurs modèles accessibles depuis la même interface | Intégration de plusieurs modèles, dont Mistral et Azure OpenAI | Les équipes gardent leurs repères quand elles changent de modèle. |
| Un suivi opérationnel dès la mise en service | Tableaux de bord Grafana pour les usages, les assistants et la consommation de tokens par modèle | La DSI peut identifier les usages qui méritent une analyse de coût. |

## Ce que la DSI pouvait décider après le lancement

J’ai conçu les tableaux de bord pour répondre à une question concrète. Si la consommation augmente, est-ce que davantage de personnes utilisent le service ou est-ce que les usages se déplacent vers un autre modèle ?

En rapprochant l’adoption, la répartition des modèles et les volumes de tokens, la DSI peut cibler son analyse avant de modifier l’offre de modèles ou de renforcer la formation. Pour traduire les volumes en euros, il faut ensuite appliquer les tarifs d’entrée et de sortie du contrat.

**Résultat livré** — En deux mois environ, les équipes sont passées des ateliers à un service documentaire en production, avec connexion d’entreprise, recherche soumise aux droits existants et suivi par la DSI. Le déploiement visait environ 500 collaborateurs.

[Retour au profil GitHub](../README.fr.md) · [Portfolio technique](https://alebgl77.github.io/fr/) · [Échanger sur un projet](https://beguel.com/)
