# De los talleres con las áreas de negocio a producción en unos dos meses

[Français](assistant-documentaire.fr.md) · [English](document-assistant.md) · **Español**

**¿Cómo facilitar la búsqueda de información interna sin dar a todos acceso a todos los documentos?**

Junto con el equipo de TI, desplegué un asistente en LibreChat para consultar la documentación interna. Cada persona accede con su cuenta corporativa y conserva sus permisos. TI puede seguir el uso del servicio y el consumo de tokens por modelo.

*Caso anonimizado · Plataforma interna de IA generativa · 2026*

## La decisión que definió la arquitectura

Imaginemos que dos colegas preguntan por el mismo procedimiento. Ambos pueden consultar el manual. Solo uno tiene permiso para leer un anexo confidencial. Si el asistente resume ese anexo para la segunda persona, el enlace de SharePoint puede seguir bloqueado y la información ya se habrá divulgado.

Por eso conservamos los permisos existentes al consultar SharePoint. Para TI, la pregunta clave era **qué documentos podían servir de base para responder a cada persona**.

## Mi trabajo con el equipo de TI

Dirigí talleres con las áreas de negocio para identificar las preguntas que necesitaban resolver con su documentación. Trabajé con TI para traducir esas necesidades en decisiones de arquitectura, poner el servicio en producción y capacitar a los usuarios.

| Decisión | Implementación | Beneficio operativo |
| --- | --- | --- |
| Un único punto de entrada | LibreChat en Docker en el entorno Azure del cliente, con inicio de sesión único y acceso por roles | Los equipos acceden con su identidad corporativa. |
| Respetar los permisos de cada documento | Generación aumentada por recuperación (RAG) con PostgreSQL y pgvector. Consultas a SharePoint con los permisos existentes | TI mantiene el control de acceso cuando los equipos utilizan el asistente. |
| Ofrecer varios modelos en la misma interfaz | Integración de distintos modelos, entre ellos Mistral y Azure OpenAI | Los equipos pueden cambiar de modelo sin aprender a usar otra interfaz. |
| Medir el uso desde el lanzamiento | Paneles de Grafana para consultar la adopción, los asistentes y el consumo de tokens por modelo | TI puede identificar qué usos requieren un análisis de costos más detallado. |

## Una decisión que TI podía tomar después del lanzamiento

Diseñé los paneles en torno a una pregunta concreta. Si aumenta el consumo de tokens, ¿hay más personas usando el servicio o ha cambiado el modelo que eligen?

Al comparar la adopción, la distribución por modelo y los volúmenes de tokens, TI puede decidir qué investigar antes de ajustar la oferta de modelos o reforzar la capacitación. Para estimar el costo hay que aplicar las tarifas de entrada y salida del contrato.

**Resultado** — En unos dos meses, los equipos pasaron de los talleres a un asistente documental en producción con acceso corporativo, consultas sujetas a los permisos existentes e informes de uso para TI. El despliegue contemplaba a unos 500 colaboradores.

[Perfil de GitHub](../README.es.md) · [Portafolio técnico](https://alebgl77.github.io/es/) · [Hablemos de tu proyecto](https://beguel.com/)
