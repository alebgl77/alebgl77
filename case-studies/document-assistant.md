# From business workshops to production in about two months

[Français](assistant-documentaire.fr.md) · **English** · [Español](asistente-documental.es.md)

**How do you make company knowledge searchable without making every document available to everyone?**

I worked with the IT team to deploy an internal document assistant in LibreChat. Employees sign in with their company accounts and keep their existing permissions. IT can track usage and token consumption by model.

*Anonymized engagement · Internal generative AI platform · 2026*

## The decision that shaped the architecture

Consider two colleagues asking the same question about a procedure. Both can read the handbook. Only one can open a confidential appendix. If the assistant summarizes that appendix for the second colleague, the SharePoint link can remain locked and the information has still been disclosed.

That is why we retained the existing permissions when querying SharePoint. The critical question for IT was **which documents could inform an answer for this particular user**.

## My role alongside IT

I led workshops with business teams to identify the questions they needed to ask of their documents. I worked with IT to translate those needs into architecture decisions, deploy the service and train employees to use the assistants.

| Decision | Implementation | Operational value |
| --- | --- | --- |
| Give teams one place to start | LibreChat in Docker on the client’s Azure infrastructure, with single sign-on and role-based access | Employees use their existing company identity. |
| Respect document permissions | Retrieval-augmented generation with PostgreSQL and pgvector. SharePoint queries respect existing permissions | IT retains control over access when employees use the assistant. |
| Offer multiple models in one interface | Integration of several models, including Mistral and Azure OpenAI | Teams can switch models without learning another interface. |
| Make usage visible from launch | Grafana dashboards for adoption, assistants and token consumption by model | IT can identify which workloads warrant a closer cost review. |

## A decision IT could make after launch

I designed the dashboards around a practical question. If token consumption rises, are more people using the service, or has usage shifted to a different model?

Looking at adoption, model mix and token volumes together gives IT a starting point for deciding whether to revisit model choices or provide more training. Turning those volumes into a cost estimate requires the contract’s input and output rates.

**Delivered outcome** — In about two months, the teams went from workshops to a production document assistant with corporate sign-in, permission-aware retrieval and usage reporting for IT. About 500 employees were in scope for the rollout.

[GitHub profile](../README.md) · [Technical portfolio](https://alebgl77.github.io/) · [Discuss a project](https://beguel.com/)
