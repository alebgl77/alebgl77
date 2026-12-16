<picture>
  <source media="(max-width: 640px)" srcset="assets/architect-mobile.jpg">
  <img src="assets/ai-data-architect.jpg" width="100%" alt="Alexandre Beguel · Arquitecto de IA y datos. Diseño sistemas que los equipos pueden operar, medir y mejorar.">
</picture>

<div align="center">

[English](README.md) · [Français](README.fr.md) · **Español**   [Portfolio](https://alebgl77.github.io/es/) · **[LinkedIn](https://www.linkedin.com/in/beguel/)**

</div>

## Si mañana apagaras tu IA, ¿quién la echaría de menos?

Empiezo por las tareas que tu equipo tendría que volver a hacer a mano. Con **20 años de experiencia en tecnología y datos**, ayudo a los responsables de negocio y de TI a decidir dónde invertir en IA. Después diseño los sistemas y los pongo en producción con sus equipos.

<a href="case-studies/asistente-documental.es.md"><img src="assets/document-access.webp" width="16%" align="right" alt="Asistente documental con control de acceso"></a>

En una empresa, esa tarea consistía en buscar respuestas en la documentación interna. En **unos dos meses**, el equipo de TI y yo pusimos en producción un asistente que respeta los permisos de cada empleado. TI pudo medir su adopción desde el primer día.

**[Cómo diseñamos el asistente y medimos su adopción →](case-studies/asistente-documental.es.md)**

## Contribuciones integradas

**Consultar dos veces una respuesta no debería duplicar el consumo registrado.** Ayudé a definir cómo [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) atribuye los tokens a la generación inicial y [adapté el servidor de pruebas](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504) para simular una respuesta aún en proceso.

Incorporé [Mistral a LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818) y corregí [la detección de archivos de configuración en AgentShield](https://github.com/affaan-m/agentshield/pull/123).

## Demos interactivas en inglés

<a href="https://alebgl77.github.io/ai-factory/docs/agent-approval.html"><picture><source media="(max-width: 640px)" srcset="assets/erp-mobile.webp"><img src="assets/erp-es.webp" width="49%" alt="AI Factory · ¿Reintentar el pedido de 1299 €?"></picture></a> <a href="https://alebgl77.github.io/VerifyLoop/challenge.html#eval"><picture><source media="(max-width: 640px)" srcset="assets/verify-mobile.webp"><img src="assets/verify-es.webp" width="49%" alt="VerifyLoop · ¿Por qué pasó la prueba?"></picture></a>

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · El ERP deja de responder. [¿Puedes reintentar la operación sin duplicar el pedido?](https://alebgl77.github.io/ai-factory/docs/agent-approval.html) · [Explorar la plataforma (EN)](https://alebgl77.github.io/ai-factory/?lang=en)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · El resultado sigue en el 78 %. [Revisar un umbral de prueba modificado](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · [Seis ejemplos](https://alebgl77.github.io/VerifyLoop/)

<details>
<summary>Qué automatizó VerifyLoop en 18 casos de prueba</summary>

En el [estudio de VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study), la batería completa de pruebas detectó las 18 regresiones introducidas deliberadamente, con y sin VerifyLoop. La herramienta automatizó las 18 solicitudes de corrección. No medimos si los agentes las corrigieron.

</details>

<details>
<summary>Más proyectos y notas técnicas</summary>

- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Crear paneles de Grafana con las métricas disponibles para investigar cambios en el consumo y el costo por modelo. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · [Planificar un lanzamiento](https://alebgl77.github.io/claude-inc/missions.html#mission=release) con un equipo de agentes. [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Distinguir las herramientas de IA instaladas del uso observado. Versión preliminar. [v0.3.0](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)
- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Probar qué tareas de programación funcionan con un modelo más económico. [v0.5.0](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.0)
- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Añadir resultados de evaluación a las trazas existentes. Versión preliminar.
- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Revisar las transferencias previstas y exportar evidencias del despliegue. [v0.4.0](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.4.0)
- **[harnessmeter](https://github.com/alebgl77/harnessmeter)** · Estimar cuánto espacio ocupan las instrucciones en la ventana de contexto. [v0.3.0](https://github.com/alebgl77/harnessmeter/releases/tag/v0.3.0)

Otras herramientas · [Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor) · [dsh-plugin-otel-genai](https://github.com/alebgl77/dsh-plugin-otel-genai) · [awesome-ai-architect](https://github.com/alebgl77/awesome-ai-architect)

</details>

<details>
<summary>Otras contribuciones y propuestas en curso</summary>

- **Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841)** · Actualicé la plantilla de plugins de Grafana a Node.js 24 y documenté la firma de commits.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · Documenté las rutas portátiles de los agentes en LibreChat.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285)** · [El equipo integró la corrección de JSON-LD en la versión 2.3.0.](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972)

### Pull requests abiertas

- **[OpenTelemetry Python GenAI #1298](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1298)** · Registrar los tokens en cada lectura sin contabilizarlos varias veces.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Conservar las etiquetas literales de razonamiento en las respuestas de Ripple.

</details>

## Trabajar conmigo

Colaboro con equipos técnicos y de negocio en arquitectura, puesta en producción y formación.

París, Francia · Español, francés e inglés · **[Contacto](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel)

<sub>Revisado el 16 de diciembre de 2026.</sub>
