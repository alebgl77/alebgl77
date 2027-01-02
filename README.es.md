<picture>
  <source media="(max-width: 640px)" srcset="assets/architect-mobile.jpg">
  <img src="assets/ai-data-architect.jpg" width="100%" alt="Alexandre Beguel · Arquitecto de IA y datos. Diseño sistemas que los equipos pueden operar, medir y mejorar.">
</picture>

<div align="center">

[English](README.md) · [Français](README.fr.md) · **Español**   [Portfolio](https://alebgl77.github.io/es/) · **[LinkedIn](https://www.linkedin.com/in/beguel/)**

</div>

**20 años de experiencia en tecnología y datos.** Ayudo a los responsables de TI y a sus equipos a poner agentes de IA en producción y a controlar a qué datos acceden, qué cambian y cuánto cuestan.

## [BenchFlip](https://github.com/alebgl77/benchflip) · ¿Pueden nueve tareas en disputa cambiar al ganador?

Probé todas las combinaciones posibles al excluir nueve tareas señaladas en SWE-bench Verified. Entre los 11 sistemas comparados en febrero de 2026, el líder conserva una ventaja de cinco tareas en los 512 casos. Solo se pueden romper dos empates.

[Probar con seis tareas](https://alebgl77.github.io/benchflip/) · [Revisar los resultados y el código](https://github.com/alebgl77/benchflip/tree/main/research/recounts) · [Leer la nota de investigación](https://github.com/alebgl77/benchflip/blob/main/research/benchflip.pdf)

## Contribuciones integradas

**[OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516)** · [Implementé la convención en Python](https://github.com/open-telemetry/opentelemetry-python-genai/pull/1298). Cada consulta registra los conteos de tokens disponibles en su traza sin sumarlos a las métricas. El [ejemplo de consultas periódicas](https://github.com/open-telemetry/semantic-conventions-genai/pull/864) separa [la duración de la inferencia](https://github.com/open-telemetry/semantic-conventions-genai/pull/900) del tiempo que tarda cada consulta.

**[Google Agent Mesh](https://github.com/google/agentmesh/pull/1123)** · Un agente con acceso de solo lectura intenta modificar un contacto del CRM con una herramienta oculta. Mi prueba verifica el rechazo en el registro de auditoría y confirma que el contacto sigue intacto. [Prueba independiente en dos equipos](https://github.com/google/agentmesh/issues/1081#issuecomment-7692827236) con un CRM simulado y sin modelo.

**[Conformidad con OpenTelemetry](https://github.com/open-telemetry/semantic-conventions-conformance/pull/696)** · Corregí una falsa alerta por falta de tokens cuando la caché devuelve la respuesta completa. Si solo se reutiliza el prompt, el recuento sigue siendo obligatorio.

**[Google · Elephant Goldfish Model](https://github.com/google/elephant-goldfish-model/pull/681)** · ¿Alcanzan 100 dólares para un teclado de 99 con envío incluido? Añadí un caso que exige pedir el costo del envío antes de aprobar la compra.

<details>
<summary>Otras contribuciones y directorios</summary>

- **[LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818)** · Integré los modelos de Mistral sin añadir dependencias.
- **[Grafana plugin-tools](https://github.com/grafana/plugin-tools/pull/2830)** · Actualicé la plantilla a Node.js 24 y [documenté la firma de commits](https://github.com/grafana/plugin-tools/pull/2841).
- **[OpenTelemetry #504](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504)** · Adapté el servidor de pruebas para simular una respuesta aún en proceso.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · Unifiqué las instrucciones de los agentes entre entornos de desarrollo.
- **[AgentShield #123](https://github.com/affaan-m/agentshield/pull/123)** · Corregí la detección de archivos `.mcp.json` en la raíz de los proyectos.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285)** · El mantenedor [incorporó la corrección de JSON-LD en la v2.3.0](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972) conservando la autoría.

**Directorios** · [Grafana LLMOps Forge](https://github.com/adriannovegil/awesome-observability/pull/114) · [Claude, Inc.](https://github.com/hashgraph-online/awesome-ai-plugins/pull/1814) · [FTP Deploy MCP](https://github.com/punkpeye/awesome-mcp-servers/pull/10642)

</details>

## Investigación e ingeniería

**[Asistente documental en Azure](case-studies/asistente-documental.es.md)** · Permisos de SharePoint y métricas de uso en Grafana desde el primer día.

**[Plugin para DeepSeek Harness](https://github.com/alebgl77/dsh-plugin-otel-genai)** · Mi plugin exporta por OTLP el consumo de tokens y la duración de cada paso por modelo y proveedor. Las métricas excluyen prompts, respuestas y argumentos de las herramientas. [Directorio comunitario de plugins](https://github.com/dshworks/awesome-dsh-plugins/blob/c04680aaaa2eb47dbeb9e035e5d9b230d8b02ecc/lists/usage-cost.md#L2171).

**[Anthropic Skills](https://github.com/anthropics/skills/discussions/2376)** · Probé 64 solicitudes en dos configuraciones. [Algunas trazas se cortaron antes de tiempo](https://github.com/anthropics/skills/discussions/2376#discussioncomment-20748186), por lo que los registros no permiten saber cuál funciona mejor.

<details>
<summary>Revisiones técnicas, mediciones y trabajos en curso</summary>

- **[Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit/issues/4363#issuecomment-7749200663)** · Revisé si el recurso mostrado para aprobación coincide con el que modifica el agente.
- **[Hugging Face Transformers](https://github.com/huggingface/transformers/pull/49043#discussion_r4660684384)** · Revisé la coherencia de la caché tras una reversión parcial en la decodificación especulativa.
- **[TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory/issues/2085#issuecomment-7677733989)** · Medí el coste en tokens de varias estructuras de memoria con 15 registros.
- **[MCP Toolbox · OTLP](https://github.com/luk3skyw4lker/mcp-toolbox/pull/1)** · Mis pruebas del límite de 200 puntos por petición se integraron en el fork de un colaborador.

### Pull requests abiertas

- **[Google MCP Toolbox](https://github.com/googleapis/mcp-toolbox/pull/4851)** · El autor incluyó mis pruebas en la PR #4851 y [reconoció mi diagnóstico](https://github.com/googleapis/mcp-toolbox/pull/4855) de otro fallo en la PR #4855.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Conservar las etiquetas de razonamiento literales en las respuestas de Ripple.

</details>

## Proyectos destacados

<a href="https://alebgl77.github.io/ai-factory/docs/agent-approval.html"><picture><source media="(max-width: 640px)" srcset="assets/erp-mobile.webp"><img src="assets/erp-es.webp" width="49%" alt="AI Factory · ¿Reintentar el pedido de 1299 €?"></picture></a> <a href="https://alebgl77.github.io/VerifyLoop/challenge.html#eval"><picture><source media="(max-width: 640px)" srcset="assets/verify-mobile.webp"><img src="assets/verify-es.webp" width="49%" alt="VerifyLoop · ¿Por qué pasó la prueba?"></picture></a>

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Revisar las acciones propuestas por agentes y seguir los costes por modelo. [Revisar el pedido (EN)](https://alebgl77.github.io/ai-factory/docs/agent-approval.html) · [Ver la demo 3D (EN)](https://alebgl77.github.io/ai-factory/?lang=en)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Ejecutar las pruebas después de cada cambio y detectar si un agente ha rebajado un criterio de validación. [Revisar la prueba (EN)](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · [Seis ejemplos (EN)](https://alebgl77.github.io/VerifyLoop/)
- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Crear paneles de Grafana para comparar costes, consumo y calidad por modelo. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Planificar un lanzamiento con varios agentes y revisar sus entregables. [Demo de lanzamiento](https://alebgl77.github.io/claude-inc/missions.html#mission=release) · [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Distinguir las herramientas de IA instaladas de las que tienen uso comprobado. Versión preliminar. [v0.3.0](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)
- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Usar el historial de pruebas para identificar tareas que puede resolver un modelo de menor coste. [Resultados del piloto](https://github.com/alebgl77/tierdecay/blob/main/benchmarks/pilot-v1/RESULTS.md) · [v0.5.1](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.1)

<details>
<summary>Estudio de VerifyLoop y limitaciones</summary>

En el [estudio de VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study), la batería completa de pruebas detectó las 18 regresiones introducidas deliberadamente, con y sin VerifyLoop. La herramienta automatizó las 18 solicitudes de corrección. No medimos si los agentes las corrigieron.

</details>

## Portafolio completo

[Explorar los 17 proyectos](https://alebgl77.github.io/es/#portfolio)

<details>
<summary>Otros 11 proyectos, incluido AnswerLineage</summary>

- **[AnswerLineage](https://github.com/alebgl77/AnswerLineage)** · Prototipo para rastrear qué respuestas de agentes dependen de un dato corregido.
- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Añadir señales de evaluación a las trazas existentes. Versión preliminar. [v0.1.0](https://github.com/alebgl77/openspanguard/releases/tag/v0.1.0)
- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Revisar transferencias antes de desplegar por FTP, FTPS o SFTP. [v0.4.0](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.4.0)
- **[harnessmeter](https://github.com/alebgl77/harnessmeter)** · Estimar el contexto que consumen las instrucciones del proyecto. [v0.4.0](https://github.com/alebgl77/harnessmeter/releases/tag/v0.4.0)
- **[DeepSeek Harness · OpenTelemetry](https://github.com/alebgl77/dsh-plugin-otel-genai)** · Exportar métricas de consumo y latencia por OTLP.
- **[Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor)** · Medir la visibilidad de marcas en respuestas de modelos.
- **[Awesome AI Architect](https://github.com/alebgl77/awesome-ai-architect)** · Explorar herramientas de ingeniería de IA.
- **[Pilovo](https://github.com/alebgl77/pilovo)** · Seguir la actividad de asistentes de IA en Chrome.
- **[Promptor](https://github.com/alebgl77/promptor)** · Refinar instrucciones con revisión humana en cada etapa.
- **[Design MD Viewer](https://github.com/alebgl77/design-md-viewer)** · Inspeccionar estilos y componentes de diseño en el navegador.
- **[Open FullScreenshot](https://github.com/alebgl77/open-fullscreenshot)** · Capturar páginas completas en Chrome.

</details>

---

París, Francia · Español, francés e inglés · **[Contacto](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel)

<sub>Revisado el 28 de diciembre de 2026.</sub>
