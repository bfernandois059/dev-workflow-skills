# Detalle del blueprint

Referencia de consulta de `project-blueprint`. Contiene el desarrollo completo de secciones que el
`SKILL.md` resume en pocas líneas. **No se recorre entera**: se abre la sección que la tarea
necesita. El `SKILL.md` sigue siendo el contrato; esto es su detalle.

## Normalización de blueprint heredado

Cuando un proyecto existente ya contiene artefactos generados por una versión anterior de `project-blueprint`, **no asumir que esa estructura documental sigue siendo necesaria bajo el contrato actual**.

Si el usuario solicita revisar, actualizar, migrar, modernizar u ordenar el blueprint existente, Retrofit debe evaluar también el footprint documental:
1. Identifica los documentos heredados (`docs/01` a `docs/07`, ADRs iniciales, `AGENTS.md`, `CLAUDE.md`, `.env.example`).
2. Revisa si contienen decisiones únicas, requisitos, riesgos o contexto histórico no replicado.
3. Conserva documentos especializados que sigan teniendo una responsabilidad real e independiente según la complejidad actual del proyecto.
4. Consolida en `docs/00-project-blueprint.md` información fragmentada que ya no justifique archivos separados.
5. Retira artefactos redundantes **únicamente cuando se haya comprobado que no contienen información necesaria** o tras consolidar su contenido.

**Regla de seguridad estricta para normalización:**  
*Nunca eliminar documentos simplemente porque v2 ya no los considera obligatorios.* Antes de consolidar o retirar cualquier artefacto heredado:
1. Inspeccionar su contenido íntegro.
2. Identificar decisiones, requisitos, riesgos o información única.
3. Determinar exactamente dónde vivirá esa información bajo el nuevo footprint canónico.
4. Preservar la trazabilidad relevante (incluyendo decisiones históricas de ADRs si aportan contexto).
5. Recién entonces retirar el archivo redundante.  
*La reducción documental nunca puede significar pérdida de información.*

---

## Dominios de decisión a evaluar (según aplique):

- Framework y estrategia de renderizado (SSG, SSR, SPA, híbrido).
- Hosting, ambientes y despliegue continuo.
- Persistencia y base de datos (relacional, clave-valor, sin persistencia).
- Autenticación, sesiones y autorización (público, RBAC, SSO/OIDC), incluido el **modelo de acceso y registro** cuando el producto tiene usuarios.
- CMS y gestión editorial (código, headless, tradicional, N/A).
- Almacenamiento y procesamiento de archivos (CDN público, buckets privados, URLs firmadas).
- Emails, notificaciones y comunicaciones transaccionales.
- Generación de documentos formales / PDF (cuando aplique).
- Búsqueda y filtrado (búsqueda en base de datos, índices de texto completo, servicios dedicados).
- Analítica, telemetría y observabilidad. La **arquitectura de medición** se declara como decisión: por defecto, el sitio publica eventos en un dataLayer y Google Tag Manager carga las plataformas; una integración directa solo con su razón documentada. La implementa `measurement-tracking`.
- Integraciones externas y procesamiento asíncrono.
- Estrategia de testing y verificación adaptada al stack y riesgo real.
- Seguridad, secretos, respaldos y recuperación ante desastres.
- Estrategia de componentes y sistema de diseño.

---

## Principios analíticos (anti-dogma y anti-hype):

- **Next.js no es automático:** Evaluar SSG puro, Vite/React, Astro o backend clásico según SEO, interactividad y costo operativo.
- **Supabase no es automático:** Recomendar cuando la combinación de Postgres + Auth + Storage + Realtime aporte valor conjunto real frente a un Postgres estándar o servicio desacoplado.
- **CMS requiere modelo editorial:** Solo si usuarios no técnicos editan contenido frecuente. Definir roles, preview y flujo editorial; no decir simplemente "usar CMS".
- **Microservicios descartados por defecto:** Monolito modular como base indiscutible salvo múltiples equipos independientes o requerimientos extremos de escalabilidad desacoplada.
- **IA con utilidad demostrada:** Solo si resuelve un problema concreto con costos, latencia, fallback y evaluación de calidad definidos.
- **Testing adaptado al contexto:** Detectar las verificaciones reales del stack (lint, typecheck, tests unitarios, tests de integración, E2E, smoke tests) y justificar las críticas según el riesgo funcional y de datos. No imponer listas rígidas de tooling en entornos donde no aplican.

---

## Páginas de sistema e identidad visible:

- **Páginas de sistema (404, 500, estados vacíos, acceso denegado):** Son parte de la experiencia de producto. Definir quién redacta el copy y a qué 2-3 destinos útiles redirigen.
- **Identidad visible (Favicon, Web Clip, Open Graph):** Definir responsable, formatos canónicos (`/favicon.ico`, `/icon.svg`, `/icon-192.png`, `/icon-512.png`, `/apple-touch-icon.png`, `/og.png` 1200×630) y regla de versionado por cambio de nombre (`og-v2.png`) para evitar bloqueo de caché.

---

## Criterios de necesidad para artefactos desacoplados

Desacoplar en archivos especializados **solo** cuando se cumplan estas condiciones:

- `README.md`: Se crea/mantiene cuando el repositorio necesita contextualización para desarrolladores, instrucciones de configuración, ejecución local y mapa del proyecto.
- `docs/01-product-requirements.md`: Desacoplar solo cuando el desglose de flujos, usuarios, historias y criterios de aceptación exceda la capacidad de lectura del blueprint principal.
- `docs/02-architecture.md`: Desacoplar solo cuando la topología técnica, diagramas C4/Mermaid complejos, límites de módulos o flujos de red ameriten una especificación técnica dedicada.
- `docs/03-data-and-integrations.md`: Desacoplar solo cuando existan esquemas de datos extensos, modelos relacionales complejos, almacenamiento estructurado o múltiples integraciones externas. **No crear en proyectos sin persistencia ni integraciones**.
- `docs/04-ux-content-and-design-system.md`: Desacoplar solo cuando haya un catálogo extenso de componentes, design tokens, flujos de diseño densos o especificación editorial compleja.
- `docs/05-security-and-operations.md`: Desacoplar solo cuando la matriz de amenazas, políticas de secretos, auditoría, cumplimiento regulatorio, respaldos o planes de contingencia requieran gestión operativa independiente.
- `docs/06-quality-and-testing.md`: Desacoplar solo cuando se definan matrices de pruebas multinivel (unitarias, integración, E2E, regresión visual, contratos) que deban mantenerse como especificación de calidad separada.
- `docs/07-delivery-plan.md`: Desacoplar solo cuando existan fases múltiples, dependencias complejas de entrega, hitos o cronogramas que requieran seguimiento específico.
- `docs/decisions/ADR-XXXX-*.md`: Crear un Architecture Decision Record solo cuando exista una decisión arquitectónica no trivial, con trade-offs significativos y necesidad de trazabilidad histórica inmutable. No crear un ADR vacío por formalismo.
- `AGENTS.md` / `CLAUDE.md`: Crear únicamente si el proyecto será desarrollado o mantenido mediante agentes de IA (Codex, Claude Code, etc.).
- `.env.example`: Crear **únicamente si el proyecto maneja variables de entorno**. No crear si no hay configuración parametrizada ni secretos.

---

## Documentos condicionales especializados

- `docs/migration-plan.md`: **Obligatorio en Modo Retrofit si existe brecha entre Actual y Objetivo**. Estructurado en fases y pasos de tamaño ejecutable por `engineering-workflow` (una branch, un propósito).
- `docs/content-model.md`: Para modelos editoriales con CMS o contenido estructurado profundo.
- `docs/permissions-matrix.md`: Para proyectos con múltiples roles, permisos granulares o RBAC/ABAC.
- `docs/api-contracts.md`: Para diseño de endpoints, webhooks o contratos OpenAPI.
- `docs/pdf-specification.md`: Cuando existen reportes formales, facturas, contratos o certificados descargables.
- `docs/analytics-measurement-plan.md`: Cuando existan embudos de conversión, tracking de eventos o KPIs críticos de negocio. Registra la arquitectura de medición, el mapa de eventos y cómo se conecta el consentimiento; lo implementa y mantiene `measurement-tracking`.
- `docs/compliance-and-privacy.md`: Para proyectos sujetos a regulaciones (GDPR, HIPAA, PCI-DSS, datos de salud, pagos o menores).
- `docs/runbook.md`: Para aplicaciones operativas con guardias, monitoreo 24/7 y procedimientos de recuperación de incidentes.

En **Decision Patch**:
No se regenera la suite documental. Se actualiza la sección correspondiente de `docs/00-project-blueprint.md` y/o el documento especializado afectado (ej. si el patch es de auth, actualizar `docs/05-security-and-operations.md` o el blueprint, sin tocar el plan de entrega ni CMS).

En **Retrofit con blueprint heredado (v1.x)**:
Si el objetivo solicitado incluye modernizar u ordenar el blueprint, aplica el protocolo de normalización: nunca eliminar archivos por patrón; revisar decisiones únicas, consolidar en `docs/00-project-blueprint.md` y preservar trazabilidad e historial relevante antes de retirar cualquier documento redundante.
