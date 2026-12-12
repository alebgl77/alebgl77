![Alexandre Beguel · Creo agentes de IA que puedes auditar.](assets/identity.jpg)

**[Probar Claude, Inc.](https://alebgl77.github.io/claude-inc/?skill=ai-data-steward&agent=gemini-cli#one-skill)** · El CRM indica 14 días de prueba y el sistema de facturación indica 7. ¿Qué debe responder el agente a ventas?

[Revisar un umbral de prueba modificado](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · **[Un asistente de IA en producción en unos dos meses](case-studies/asistente-documental.es.md)**

**Contribuciones integradas** · [OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) · Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841) · [LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818) · [LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)

[English](README.md) · [Français](README.fr.md) · **Español** · [Web](https://beguel.com/) · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel) · [Portfolio técnico](https://alebgl77.github.io/es/)

## Proyectos seleccionados

- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Prueba una habilidad en Claude Code, Codex o Gemini CLI. [Preparar un lanzamiento (EN)](https://alebgl77.github.io/claude-inc/missions.html#mission=release) · **[v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)** · 54 manuales en 8 departamentos. La rama `main` incluye 64 en 9 departamentos, con CAIO y Growth.

- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Ejecutar comprobaciones después de cada cambio y bloquear la validación si el agente relaja un criterio protegido. [Probar qué pasa si el agente baja el umbral (EN)](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · [Explorar los seis casos](https://alebgl77.github.io/VerifyLoop/)

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Seguir las tareas de los agentes, revisar las decisiones y sus fundamentos, y analizar el enrutamiento de modelos y el costo de los tokens. [Reintentar un pedido en el ERP sin duplicarlo (EN)](https://alebgl77.github.io/ai-factory/docs/agent-approval.html) · [Demo 3D en inglés con datos ficticios](https://alebgl77.github.io/ai-factory/?lang=en)

- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Descubrir la telemetría existente y generar dashboards de Grafana para costes LLM, agentes, calidad y gobernanza. Comprobaciones automáticas de consultas y despliegues; revisión visual separada. **[v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)**

<details>
<summary>Otros cuatro proyectos</summary>

- **[OpenShadow AI](https://github.com/alebgl77/open-shadow-ai)** · Correlacionar señales de red, equipos e identidad para descubrir Shadow AI con alojamiento propio. Cada hallazgo distingue presencia de uso observado. **[v0.3.0 preview](https://github.com/alebgl77/open-shadow-ai/releases/tag/v0.3.0)**; pilotos controlados

- **[TierDecay](https://github.com/alebgl77/tierdecay)** · Certificar modelos más económicos para tareas de código recurrentes, con comprobaciones estadísticas y recertificación cuando cambian los modelos. **[v0.5.0](https://github.com/alebgl77/tierdecay/releases/tag/v0.5.0)**; CLI + MCP

- **[OpenSpanGuard](https://github.com/alebgl77/openspanguard)** · Enriquecer spans de generación OTLP/HTTP JSON con señales de evaluación y cobertura, preservando la identidad de las trazas y las marcas de tiempo. **Developer preview**; código fuente + demo sin conexión

- **[FTP Deploy MCP](https://github.com/alebgl77/ftp-deploy-mcp)** · Desplegar por FTP/FTPS/SFTP con confinamiento de rutas y fijación de clave del servidor. Confirmación, promoción por etapas y rollback pertenecen al flujo duradero opcional (`stateDir`). **[v0.3.2](https://github.com/alebgl77/ftp-deploy-mcp/releases/tag/v0.3.2)**; npm + registro MCP

</details>

### Evidencias consultables

- **[Estudio de VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study)** · Tres agentes de programación resolvieron seis ejercicios de JavaScript cada uno al primer intento. Las 18 soluciones superaron las pruebas desde el inicio. El estudio no demostró ninguna mejora en la tasa de éxito inicial. Después introdujimos deliberadamente 18 regresiones, una por solución. Las pruebas rápidas no detectaron ninguna. La batería completa detectó **18 de 18 regresiones**, tanto al ejecutarla directamente con npm como con VerifyLoop. En la simulación, el hook emitió **18 solicitudes de corrección**. No volvimos a ejecutar los agentes para medir las correcciones efectivas.
- **Forge:** [Consultas PromQL generadas ejecutadas en Prometheus y comprobaciones E2E de Grafana](https://github.com/alebgl77/grafana-llmops-forge#how-this-is-verified). La revisión visual semántica es un paso separado, realizado por una persona o un agente.
- **TierDecay:** [piloto controlado y replay del protocolo](https://github.com/alebgl77/tierdecay/blob/main/benchmarks/pilot-v1/RESULTS.md): 36 ejecuciones + 3 destilaciones; **24 % de ahorro estimado en replay** frente a always-frontier. El resultado **0,657×** compara el modelo rápido sin playbook con frontier, con costes normalizados de caché caliente. Ambos resultados se limitan a esta fixture.
- **FTP Deploy MCP:** [43 escenarios programados en cada uno de los idiomas inglés y francés](https://github.com/alebgl77/ftp-deploy-mcp), con un cliente SDK MCP real y un adaptador remoto en memoria. El repositorio documenta por separado la validación de transportes y clientes.

### Herramientas complementarias

**[harnessmeter](https://github.com/alebgl77/harnessmeter)** estima la huella de tokens de instrucciones y contexto. npm **0.3.0** cubre el flujo Claude publicado; Codex, auditoría estática, baselines y presupuestos CI están disponibles actualmente desde el código fuente aún no publicado. El perfilado local funciona sin conexión por defecto; la revisión T2 opcional llama a un proveedor de modelos.

**[Generative Engine Monitor](https://github.com/alebgl77/generative-engine-monitor)** compara la visibilidad de marcas en respuestas de las API de proveedores, con intervalos de confianza y replay de respuestas almacenadas. **[dsh-plugin-otel-genai](https://github.com/alebgl77/dsh-plugin-otel-genai)** ofrece instrumentación de telemetría sin contenido. **[awesome-ai-architect](https://github.com/alebgl77/awesome-ai-architect)** cartografía el stack de ingeniería GenAI.

## Contribuciones integradas

- **[OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516)** · Aclaré cómo registrar los tokens de la generación original en los spans `fetch_response` sin volver a contarlos en las métricas de uso.
- **Grafana plugin-tools [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841)** · Configuré Node.js 24 como versión predeterminada en la plantilla de plugins y documenté cómo firmar commits.
- **[LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818)** · Incorporé Mistral como proveedor de modelos.
- **[LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)** · Documenté rutas portables para los archivos fuente de los agentes y unifiqué las instrucciones de `CLAUDE.md` y `AGENTS.md`.

## Otras contribuciones

- **[OpenTelemetry semantic-conventions-conformance #504](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504), integrada:** el mock de OpenAI devuelve ahora `in_progress` en la primera consulta de una respuesta en segundo plano, lo que permite al escenario de referencia comprobar que los spans `fetch_response` solo registran el uso cuando la respuesta lo incluye.
- **[AgentShield #123](https://github.com/affaan-m/agentshield/pull/123), integrada:** descubrimiento y clasificación de `.mcp.json` en la raíz, con pruebas de regresión de seguridad.
- **[Claude SEO #285](https://github.com/AgriciDaniel/claude-seo/pull/285):** correcciones de detección de JSON-LD, [incorporadas en v2.3.0 con atribución](https://github.com/AgriciDaniel/claude-seo/pull/285#issuecomment-5623681972).

### Pull requests abiertas

- **[OpenTelemetry GenAI #833](https://github.com/open-telemetry/semantic-conventions-genai/pull/833)** · Una prueba de conformidad para detectar si las métricas vuelven a contar los tokens al recuperar una respuesta. Un revisor ya aprobó el cambio.
- **[vLLM #69268](https://github.com/vllm-project/vllm/pull/69268)** · Conservar las etiquetas literales de razonamiento una vez iniciada la respuesta de Ripple.

## Trabajar conmigo

Acompaño a los equipos desde la arquitectura hasta la puesta en producción de sistemas de IA generativa, con calidad, costes y gobernanza medibles. Vivo en París, soy fundador de Digitalizor y Chief AI Officer (CAIO) externo, con 20 años de experiencia en TI, datos e IA.

Junto con TI, desplegué un asistente documental que respeta los permisos de SharePoint y permite medir el consumo de tokens por modelo.

Arquitectura y RAG · evaluación, LLMOps y FinOps · inventarios de IA y evidencias de auditoría · control del acceso a herramientas · CAIO externo y formación de equipos.

Trabajo con los requisitos de evidencia del EU AI Act, ISO/IEC 42001 y NIST AI RMF. Mis principios: modos de fallo explícitos, mínimo privilegio, componentes revisables y resultados medidos.

**Stack principal:** Python · TypeScript · MCP · OpenTelemetry · Prometheus · Grafana · Docker.

París, Francia · Francés, inglés y español · [Contacto](https://beguel.com/)

<sub>Estado de los proyectos y contribuciones revisado el 11 de diciembre de 2026.</sub>
