# AGENT-SKILLS — Catálogo y Routing

Este documento existe para que ChatGPT sepa **qué Agent Skills reales están disponibles** cuando
genera encargos de desarrollo para Claude, Codex o Antigravity.

Las skills ya están instaladas en los agentes ejecutores. Acá no se explica cómo ejecutarlas.
Solo se define cuáles existen, de qué responde cada una, y las fronteras entre ellas.

> **La sección de skills es generada.** Se construye desde el `description` del frontmatter de
> cada `SKILL.md`, que es el texto de routing autoritativo —el mismo que lee el agente ejecutor
> para decidir si activa la skill. No la edites a mano: corrige el `SKILL.md` y regenera.
>
> ```bash
> python3 scripts/build_skill_catalog.py
> ```
>
> `--check` falla si el catálogo quedó desincronizado. La prosa fuera de los marcadores es
> escrita a mano y el generador no la toca.

---

# 1. Regla dura

**No inventar Agent Skills.** Si un nombre no aparece en el catálogo cerrado de la sección 3,
no es una Agent Skill de este workflow.

---

# 2. Especialidad profesional ≠ Agent Skill

Un proyecto puede contener perfiles, dominios y tecnologías: Analytics, UX/UI, Full-stack,
Arquitectura, SEO, Growth, CRM inmobiliario, e-commerce, Supabase, Next.js, WordPress.

Sirven para **pensar correctamente el problema**. No son Agent Skills.

Nunca escribir `Skill: analytics`, `Skill: CRM inmobiliario`, `Craft: Supabase` ni
`Apoyo: frontend`, salvo que ese nombre esté en el catálogo cerrado.

---

<!-- BEGIN GENERATED: skills -->

# 3. Catálogo cerrado — 13 skills

Un nombre que no aparece en esta lista no es una Agent Skill de este workflow.

```text
adaptive-layout
component-architecture
design-directions
engineering-workflow
interface-craft
marcozen
measurement-tracking
project-blueprint
tailwind-hygiene
tech-cleanup
ux-audit
visual-consistency
visual-foundation
```

## `adaptive-layout` · v0.4.1

Adapta una interfaz ya resuelta entre mobile, tablet y desktop conservando intención, prioridad y capacidades. Úsala cuando algo se rompe, se corta o hace scroll horizontal en un tamaño, o cuando mobile es el desktop encogido. Dispara con "hazlo responsive" o "en mobile se ve mal". Para el diseño base, interface-craft; para revisar sin implementar, visual-consistency.

## `component-architecture` · v0.4.1

Consolida en un solo lugar una decisión visual o funcional ya resuelta que está repetida o divergente, sin rediseñar. Úsala cuando el mismo patrón está copiado en varias pantallas o un componente compartido acumuló flags de página. Dispara con "esto está copiado en tres pantallas" o "hagamos un componente común". Para diseñar el patrón, interface-craft; para clases, tailwind-hygiene.

## `design-directions` · v0.3.1

Explora y compara caminos visuales estructuralmente distintos antes de elegir uno y construirlo. Úsala cuando la dirección de una pantalla aún no está decidida y hay alternativas reales. Dispara con "exploremos opciones" o "dame direcciones para este hero". Si ya hay mockup o referencia aprobada, interface-craft; para reglas del proyecto, visual-foundation. No inventa marca.

## `engineering-workflow` · v2.2.1

Ejecuta cambios de desarrollo controlados y trazables en Git —branch, validación, documentación y Pull Request— con profundidad según el riesgo. Obligatoria cuando el usuario la nombra, el repositorio la exige o el cambio toca comportamiento, varios archivos, datos, permisos, auth, pagos, dependencias, infraestructura o superficie alcanzable. Opcional en cambios triviales; no para consultas ni diagnóstico sin cambios.

## `interface-craft` · v0.5.1

Diseña, rediseña e implementa una interfaz concreta —pantalla, sección, flujo o bloque— con criterio visual, marcado semántico y dentro del alcance pedido, en cualquier stack. Úsala para construir una vista, rehacer una genérica, traducir un mockup o aplicar hallazgos de ux-audit. Dispara con "rediseña este hero" o "esta pantalla se ve genérica". Para explorar opciones, design-directions; para responsive, adaptive-layout.

## `marcozen` · v2.5.1

Audita, poda y gobierna repositorios web, e-commerce y apps con evidencia y no con checklists: salud, seguridad, preparación para producción, dependencias, ramas, documentación y SEO/AEO, incluidos la consola del proveedor y el despliegue. Úsala al recibir un repositorio, antes de producción o de integrar pagos/auth, y en mantenimientos. Solo lectura salvo autorización. Para código muerto, tech-cleanup.

## `measurement-tracking` · v0.1.1

Integra, audita y corrige la medición —GA4, Meta Pixel, Google Ads— con un dataLayer y Google Tag Manager, y el consentimiento como condición. Úsala para instalar medición, sumar una conversión, migrar gtag/fbq directos a GTM o diagnosticar vistas duplicadas. Dispara con "integra Google Analytics" o "agrega el pixel de Meta". No analiza datos, no diseña campañas ni hace server-side salvo pedido.

## `project-blueprint` · v2.2.1

Diseña el blueprint técnico, funcional y de decisiones de un proyecto antes de implementar (Greenfield o Retrofit) o resuelve una decisión arquitectónica puntual (Decision Patch): stack mínimo suficiente, datos, seguridad, operación, entrega y modelo de acceso. Úsala al iniciar o reordenar un proyecto y ante una decisión de arquitectura. No construye el producto ni inventa requisitos.

## `tailwind-hygiene` · v0.3.1

Normaliza y limpia clases de Tailwind sin cambiar el resultado visual ni funcional: valores duplicados, utilidades contradictorias, className ilegibles y theme divergente. Dispara con "normaliza estas clases" o "estas clases se contradicen". Si el render cambia, ya no es higiene: para cambiar cómo se ve, interface-craft; para responsive, adaptive-layout; para componentes, component-architecture.

## `tech-cleanup` · v2.0.1

Detecta código, archivos, dependencias y assets sin uso y produce un plan de eliminación segura clasificado por riesgo y respaldado por evidencia. Úsala para limpiar deuda técnica en un repositorio en producción o por salir. Dispara con "hay código muerto", "elimina lo que no se usa" o "reduce el bundle". Para gobernanza y ramas, marcozen; para arquitectura nueva, project-blueprint.

## `ux-audit` · v0.4.1

Auditoría profunda de experiencia sobre una interfaz real —pantalla, flujo o producto—: si la persona puede entender, decidir y completar su tarea. Úsala cuando la gente se pierde, duda o abandona, o antes de mostrar un flujo. Dispara con "audita la UX" o "los clientes se pierden en el checkout". Solo lectura: diagnostica y deriva. Para consistencia visual, visual-consistency; para corregir, interface-craft.

## `visual-consistency` · v0.3.1

Revisa una interfaz renderizada y detecta sus desviaciones visuales respecto del sistema, un mockup o docs/ui-system.md: jerarquía, tipografía, espaciado, color, radius y densidad. Revisión rápida y de solo lectura. Dispara con "algo se ve raro acá" o "revisa esta pantalla". Para corregir, interface-craft; para auditar la tarea del usuario, ux-audit; para escribir reglas, visual-foundation.

## `visual-foundation` · v0.4.1

Crea y mantiene docs/ui-system.md, la fuente de verdad visual del proyecto, traduciendo marca, referencias aprobadas y código a reglas aplicables. Úsala cuando no hay reglas escritas, cuando tipografías, espacios o colores derivaron, o tras una referencia aprobada nueva. Dispara con "define el sistema visual" o "documenta los tokens". No diseña pantallas (interface-craft) ni inventa marca.

<!-- END GENERATED: skills -->

---

# 4. Cómo se nombran en un encargo

```text
Skill:   [una del catálogo]
Apoyo:   [una del catálogo]   · solo si hay una segunda responsabilidad real
Craft:   [capa de criterio]   · solo si el resultado visual importa
```

Lo habitual es **una skill**. El apoyo se agrega cuando aparece una responsabilidad distinta,
no porque pertenezca a la misma familia. Cero skills es válido para una tarea trivial que se
resuelve con una respuesta puntual.

No existe pipeline obligatorio. No activar una skill porque podría servir, porque normalmente
viene después, o porque quizás encuentre algo.

## La capa de craft

Las trece skills son **contrato de proceso**: cuándo activar, alcance, frontera, riesgo,
profundidad de validación, entrega. Son las dueñas del flujo.

Los agentes ejecutores suelen tener además skills externas de **criterio y oficio** —gusto
visual, guidelines, patrones de componentes. `impeccable` es la habitual. No compiten con el
catálogo: están a otra altura.

```text
interface-craft   decide el alcance, la frontera y la entrega
impeccable        aporta el criterio visual dentro de la construcción
```

El slot `Craft:` existe para declararlo. Sin esa línea, las dos reclaman el flujo y gana la
que tenga la descripción más ancha.

**Dos límites:**

- **No nombrar una skill visual sin brief visual real.** Qué pantalla, qué debe comunicar, qué
  jerarquía. `"Mantener coherencia con el sistema visual existente"` no es un brief: es la
  forma de obtener un resultado genérico. Sin brief, no hay `Apoyo:` visual ni `Craft:`.
- **Las skills externas que producen planes de trabajo** —`improve` y equivalentes— no se
  invocan dentro de un encargo que ya tiene `Skill:` asignada. Son de fase previa, cuando
  todavía no hay encargo. Dentro de uno, compiten con el flujo completo.

Las bibliotecas puras de componentes (`shadcn` y similares) no entran en este cálculo.

La otra mitad de esta regla vive en el ejecutor: las siete skills visuales y `ux-audit` la llevan
escrita en su propio `SKILL.md`, en `## Convivencia con skills de craft externas`. Por eso vale
también cuando no hay encargo de por medio. El slot `Craft:` no la crea: la declara.

---

# 5. Fronteras que más se confunden

```text
¿hay que decidir el camino visual?               → design-directions
¿el camino ya está decidido?                     → interface-craft

¿la interfaz base necesita diseño o rediseño?    → interface-craft
¿funciona en origen y falla al cambiar espacio?  → adaptive-layout

¿corresponde visualmente al producto?            → visual-consistency
¿la persona puede completar la tarea?            → ux-audit

¿la responsabilidad está duplicada?              → component-architecture
¿está correcta pero escrita inconsistentemente?  → tailwind-hygiene

¿salud transversal del repositorio?              → marcozen
¿demostrar y retirar desuso?                     → tech-cleanup

¿decisiones de arquitectura, stack o datos?      → project-blueprint
¿ejecutar un cambio de software?                 → engineering-workflow

¿instalar o corregir etiquetas, GTM, dataLayer?  → measurement-tracking
```

Una feature de métricas no crea una skill `analytics`. `measurement-tracking` instrumenta el
sitio para plataformas externas (etiquetas, Tag Manager, consentimiento); una funcionalidad que
muestra métricas dentro del producto sigue siendo desarrollo:

```text
Problema:        métricas comerciales en un CRM inmobiliario
Para pensarlo:   Analytics + CRM + UX operacional
Skill:           engineering-workflow
Apoyo:           interface-craft, si hay responsabilidad visual real y brief
```

Si el problema ya está demostrado, no uses una auditoría para descubrirlo otra vez. La acción
desaparece en mobile y el fallo está verificado → `adaptive-layout`, no
`ux-audit` → `adaptive-layout`.

---

# 6. Si el routing sigue ambiguo

Consultar el repositorio canónico `bfernandois059/dev-workflow-skills`, en este orden:

1. `docs/skill-selection-guide.md` — fronteras finas, handoffs, composición.
2. `skills/<skill-candidata>/SKILL.md` — solo de las candidatas reales.

No cargar las trece para decidir. No buscar una skill nueva para que coincida con el nombre de
la tarea.

---

# 7. Control antes de devolver un routing

```text
¿Skill y Apoyo pertenecen al catálogo cerrado?
¿Hay como máximo un apoyo?
¿Confundí una profesión, un dominio o una tecnología con una Agent Skill?
¿La skill nombrada posee realmente la decisión dominante?
¿Nombré una skill visual sin brief visual?
```

---

> **Las especialidades ayudan a entender el problema.
> Las Agent Skills definen con qué método trabaja el ejecutor.**
