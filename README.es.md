![Alexandre Beguel · Arquitecto de IA y datos. Diseño sistemas que los equipos pueden operar, medir y mejorar.](assets/ai-data-architect.jpg)

**[Probar Claude, Inc.](https://alebgl77.github.io/claude-inc/?skill=ai-data-steward&agent=gemini-cli#one-skill)** · El CRM indica 14 días de prueba y el sistema de facturación indica 7. ¿Qué debe responder el agente a ventas?

[Revisar un umbral de prueba modificado](https://alebgl77.github.io/VerifyLoop/challenge.html#eval) · **[Un asistente de IA en producción en unos dos meses](case-studies/asistente-documental.es.md)**

**Contribuciones integradas** · [OpenTelemetry GenAI #516](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) · Grafana [#2830](https://github.com/grafana/plugin-tools/pull/2830) · [#2841](https://github.com/grafana/plugin-tools/pull/2841) · [LangChain OpenWiki #818](https://github.com/langchain-ai/openwiki/pull/818) · [LibreChat #15046](https://github.com/LibreChat-AI/LibreChat/pull/15046)

[English](README.md) · [Français](README.fr.md) · **Español** · [Web](https://beguel.com/) · [LinkedIn](https://www.linkedin.com/in/beguel/) · [Malt](https://www.malt.fr/profile/alexandrebeguel) · [Portfolio técnico](https://alebgl77.github.io/es/)

## En producción

**Dos colegas hacen la misma pregunta. Solo uno tiene acceso a un anexo confidencial. ¿Qué fuentes puede consultar el asistente para responder a cada uno?**

Dirigí los talleres con las áreas de negocio y trabajé con TI para [poner en producción un asistente documental](case-studies/asistente-documental.es.md) en unos dos meses. Integramos el inicio de sesión único y respetamos los permisos de SharePoint al recuperar documentos. TI puede consultar el consumo de tokens por modelo en Grafana.

## Contribuciones de código abierto

Ayudé a definir cómo registra OpenTelemetry el uso de tokens cuando una aplicación consulta varias veces la misma respuesta. Las [convenciones de GenAI](https://github.com/open-telemetry/semantic-conventions-genai/pull/516) atribuyen el consumo a la generación inicial. También [adapté el servidor de pruebas](https://github.com/open-telemetry/semantic-conventions-conformance/pull/504) para simular una respuesta aún en proceso.

Incorporé [Mistral a LangChain OpenWiki](https://github.com/langchain-ai/openwiki/pull/818) y corregí [la detección de archivos de configuración en AgentShield](https://github.com/affaan-m/agentshield/pull/123).

## Proyectos seleccionados

- **[AI Factory](https://github.com/alebgl77/ai-factory)** · Examinar los motivos de una acción del agente antes de autorizarla. [Demo con datos ficticios (EN)](https://alebgl77.github.io/ai-factory/?lang=en)
- **[Claude, Inc.](https://github.com/alebgl77/claude-inc)** · Preparar un lanzamiento o resolver una discrepancia entre el CRM y la facturación. [v1.5.1](https://github.com/alebgl77/claude-inc/releases/tag/v1.5.1)
- **[Grafana LLMOps Forge](https://github.com/alebgl77/grafana-llmops-forge)** · Crear paneles de Grafana con las métricas disponibles para investigar cambios en el consumo y el costo por modelo. [v2.0.5](https://github.com/alebgl77/grafana-llmops-forge/releases/tag/v2.0.5)
- **[VerifyLoop](https://github.com/alebgl77/VerifyLoop)** · Revisar los cambios de un agente y detectar si ha reducido un umbral de prueba protegido. [Seis ejemplos](https://alebgl77.github.io/VerifyLoop/)

### Resultados de las pruebas

En el [estudio de VerifyLoop](https://github.com/alebgl77/VerifyLoop/tree/main/study), la batería completa de pruebas detectó las 18 regresiones introducidas deliberadamente, con y sin VerifyLoop. La herramienta automatizó las 18 solicitudes de corrección. No medimos si los agentes las corrigieron.

<details>
<summary>Más proyectos y notas técnicas</summary>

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

Colaboro con equipos técnicos y de negocio en arquitectura, puesta en producción y formación. Tengo 20 años de experiencia en tecnología, datos e IA.

París, Francia · Español, francés e inglés · **[Contacto](https://beguel.com/)** · [LinkedIn](https://www.linkedin.com/in/beguel/)

<sub>Revisado el 16 de diciembre de 2026.</sub>
