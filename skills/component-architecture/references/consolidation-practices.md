# Prácticas de consolidación

Referencia de consulta de `component-architecture`. Contiene el desarrollo completo de secciones que el
`SKILL.md` resume en pocas líneas. **No se recorre entera**: se abre la sección que la tarea
necesita. El `SKILL.md` sigue siendo el contrato; esto es su detalle.

## Reutilizar antes de crear

Antes de crear un componente nuevo, comprueba si ya existe uno adecuado. Si el proyecto ya tiene
`PageHeader`, `DataTable`, `EmptyState`, `Dialog`, `FormField`, `Stat` o `PropertyCard` y una
pantalla implementó una copia local equivalente:

```text
migrar al existente        ✓
crear SharedPageHeaderV2   ✗
```

> **No crees una segunda abstracción para resolver una duplicación causada precisamente por no
> usar la primera.**

Pero tampoco fuerces el componente existente si tiene otra responsabilidad, su API no representa
el nuevo caso, requeriría muchos flags incoherentes, pertenece a otro contexto funcional o su
resultado visual contradice la fuente aprobada.

**Primitives y librerías.** Si el proyecto usa shadcn, Radix, Headless UI, una librería de tablas
o de formularios, o primitives internos, reutiliza esa base. La consolidación puede consistir
justamente en `cinco implementaciones locales → wrapper compartido sobre el primitive existente`.
No reimplementes focus trap, portal, navegación por teclado, dismiss, sorting ni filtering para
controlar el componente desde cero.

> **A wrapper should add product decisions without unnecessarily amputating the underlying capability.**

Un wrapper sobre un primitive debe aportar decisiones reales de producto (estructura, defaults,
variantes semánticas, tratamiento visual o comportamiento repetido). No debe ser una capa vacía de
indirection que solo reenvía props con cero decisión, ni una camisa de fuerza que amputa capacidades
necesarias obligando a los consumidores a saltárselo.

**Accesibilidad y semántica en el contrato.** Preserva roles y semántica accesible (como `<button>`
en vez de `<div onClick>`), navegación por teclado, focus management, IDs y atributos `aria-*`. Si
el primitive existente ya los resuelve, delega en él.

**Estructura del documento en el contrato.** Consolidar no aplana el marcado: el componente
compartido conserva los elementos con significado de las implementaciones que reemplaza
—`article`, encabezados, `p`, listas— y no los cambia por `div`. El **nivel** de encabezado
depende de la página donde vive el componente, no del componente; si las implementaciones lo
usaban en niveles distintos, el contrato lo expone como decisión del consumidor (prop, slot o el
mecanismo que use el stack) en vez de fijarlo. Los principios están en
[`interface-craft`](../../interface-craft/SKILL.md#estructura-del-documento).

---

## Variantes reales vs producto cartesiano

Evita diseñar APIs donde múltiples props independientes generan combinaciones que el producto no soporta:

```text
<Card
  density="compact|normal"
  orientation="horizontal|vertical"
  media="left|right|none"
  footer="visible|hidden"
  emphasis="high|low"
  actions="inline|menu"
/>
```

Antes de agregar una variante, evalúa si representa una dimensión independiente o un modo
estructural completo (`variant="summary"`, `variant="compact-list"`, `variant="featured"`). Si las
combinaciones están acopladas, modela modos reales o separa responsabilidades en componentes
distintos.

> **Do not expose combinations the product does not actually support.**
> **The component API should make valid usage easy and contradictory usage difficult.**

Modela las combinaciones legítimas de forma proporcional al stack del proyecto, evitando estados
incompatibles (como `imagePosition` sin `image`, o `loading` y `error` simultáneos) sin caer en
type-golf ni exigir tipos complejos para componentes triviales.

---

## Composición o configuración

No resuelvas toda variación agregando props. Si lo compartido es el contenedor, el header, el
tratamiento, el spacing y las acciones, pero el contenido central varía mucho, una API composable
puede ser mejor que veinte flags:

```text
<Card>
  <CardHeader>…</CardHeader>
  <CardContent>…</CardContent>
  <CardActions>…</CardActions>
</Card>
```

**Este ejemplo no es una receta universal** y la forma concreta depende del stack y de las
convenciones del proyecto. Elige composición cuando reduce excepciones y hace visible la
responsabilidad; elige props cuando la variación es pequeña, controlada y semántica.

---

## Escape hatches y composición con propósito

No prohíbas `className`, `children`, slots o render props: son válidos para casos excepcionales
legítimos. Pero detecta cuando una abstracción solo funciona porque cada consumidor termina haciendo:

```text
className="..." style={{...}} hideX showY overridePadding disableDefaultHeader
```

> **An escape hatch should handle exceptions, not become the primary API.**

Si todos los consumidores deben sobrescribir la misma parte para deshacer el contrato, esa parte
está mal ubicada en el componente.

Tampoco escondas diferencias reales detrás de un `children` arbitrario: `<Card>{anything}</Card>`
no debe ser solo un `div` con nombre elegante. La composición aporta valor cuando el componente
sigue gobernando la estructura, spacing, jerarquía, semántica, interacción o tratamiento visual que
realmente debe compartirse.

---

## Lógica de negocio

No extraigas reglas comerciales dentro de un componente genérico:

```text
<PropertyCard>
  decide internamente si un agente puede editar
  calcula reglas comerciales
  consulta datos propios
```

es incorrecto si esas responsabilidades pertenecen a otra capa. El componente puede **recibir**
`canEdit`, `status` o `actions` desde la lógica propietaria cuando esa sea la arquitectura
vigente.

**No modifiques permisos, auth, contratos de API, consultas, reglas comerciales ni mutaciones por
comodidad de componentización.** Si hay lógica duplicada y la tarea pide explícitamente
consolidarla, aplica `engineering-workflow` según su riesgo.

---

## Ownership del estado y fuentes de verdad

Antes de mover estado a una abstracción compartida, identifica **quién necesita conocerlo**:

- **Estado local al componente:** solo afecta su comportamiento interno, ningún consumidor
  necesita coordinarlo y no persiste fuera de su ciclo de vida.
- **Estado del consumidor o de la aplicación:** pertenece fuera cuando participa en URL, filtros,
  formularios, selección global, navegación, servidor o store.

> **Put state at the lowest level that owns the decision, not automatically inside the reusable
> component.**

No subas estado por defecto ("lift state") ni muevas todo el estado dentro del componente
reutilizable automáticamente.

**No crear dos fuentes de verdad.** Evita abstracciones que terminan mezclando estado interno, prop
de valor y sincronizaciones con `useEffect` sin contrato claro. Si se admite controlled y
uncontrolled porque el proyecto lo necesita, hazlo con semántica limpia del stack y sin duplicar
ownership; no lo agregues por completitud artificial si ningún consumidor lo requiere.

---

## Dirección de dependencias y límites técnicos

- **Dirección de dependencias:** Un componente compartido de nivel inferior no debe adquirir
  conocimiento de features superiores para aumentar reutilización:
  > **Shared lower-level components should not acquire feature knowledge merely to increase reuse.**
  Si `Card` o un primitive compartido necesita una excepción para `PropertyCard`, mantén la
  especificidad en la feature o pásale datos ya resueltos; no importes tipos, hooks ni reglas de la
  feature en el componente genérico.

- **Preservar límites técnicos y de runtime:**
  > **Do not widen the runtime or dependency boundary for every consumer because one variant needs more capability.**
  Si una variante necesita interactividad compleja, librerías pesadas (charts, editores, mapas, date
  pickers complejos) o APIs de navegador, no fuerces a todos los consumidores a cargar esa capacidad
  ni alteres el runtime boundary (por ejemplo, convertir componentes de servidor en componentes de
  cliente). Aísla la capacidad en la capa específica o mediante composición, manteniendo la abstracción
  base liviana.

---

## Migración consumidor por consumidor

No asumas que validar el primer consumidor garantiza que todos funcionan:

```text
consumidor → comparar render y comportamiento → corregir contrato si corresponde → siguiente consumidor
```

Cada consumidor puede contener diferencias funcionales, accesibilidad específica, estados,
responsive, analytics o datos extremos propios. Si un consumidor exige una excepción que
contradice la abstracción, detente y reevalúa el límite antes de agregar otro flag.

**No preservar accidentalidades como variantes.** Si un consumidor histórico tiene márgenes,
borders o paddings accidentales que la fuente de verdad (`ui-system.md` o referencia aprobada)
demuestra que eran deriva, no crees una variante para replicarlos: elimina la deriva sin
rediseñar.

**Duplicación temporal controlada.** Que `OldComponent` y `NewSharedComponent` convivan durante una
migración incremental es normal. El error es cerrar la tarea dejando ambos sin razón ni plan. Antes
de eliminar el antiguo: comprueba reexports, referencias dinámicas, stories, tests y rutas. **Sin
import no equivale a sin uso.**
