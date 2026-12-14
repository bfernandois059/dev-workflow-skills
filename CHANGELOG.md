# Changelog

Los cambios relevantes de las skills se registran en este archivo.

## [0.11.0] - 2026-12-14

### `measurement-tracking`: un flujo directo, sin infraestructura de prueba

Cada instalación terminaba con algo de más: un subdominio, un proyecto aparte en Vercel, un
marco aislado o una propiedad "de prueba". La skill se contradecía: pedía validar en vista previa
contra un despliegue de prueba y en DebugView, y a la vez prohibía que ese tráfico llegara a la
propiedad real. Cada agente resolvía la contradicción inventando una arquitectura. Además, el
aviso de cookies y la política de privacidad quedaban fuera, y la tarea se trataba como de
riesgo alto.

#### Changed

- **`measurement-tracking` `0.1.1` → `0.2.0`**: el `SKILL.md` pasa a un flujo de siete pasos
  —inventario, una ronda de preguntas, mapa de eventos, código, contenedor, verificación y
  publicación— con una tabla de decisiones por defecto y una lista de lo que no se hace
  (subdominios, proyectos o propiedades de prueba, marcos aislados, cambios al backend).
- **Verificación en local** con la vista previa de GTM sobre el contenedor real. Unas pocas
  visitas de prueba son aceptables; GTM no carga en previews porque su variable solo existe en
  producción.
- **El aviso de cookies mínimo y la política de privacidad** son parte del entregable.
- **Una confirmación al final** para desplegar y publicar el contenedor, en vez de dejarlo
  siempre sin publicar.
- **El dataLayer usa los nombres recomendados de GA4** y las vistas de página las emite cada
  plataforma; el sitio ya no publica `page_view` por defecto.
- Las referencias se alinean con el flujo y se agrega una evaluación para el caso de un sitio con
  contenedor y propiedad ya existentes.

## [0.10.0] - 2026-12-13

### Descripciones cortas y cuerpos más livianos

El agente lee todas las descripciones al iniciar cada sesión, y cuando no caben las corta. Con
descripciones de entre 900 y 1.600 caracteres, algunas quedaban reducidas a su primera palabra:
`component-architecture` aparecía solo como "Detecta…", sin decir cuándo usarla. Además, al
cargarse, las skills más pesadas ocupaban entre 29 y 40 mil caracteres, y como las visuales se
derivan entre sí, una sola tarea podía sumar dos o tres.

#### Changed

- **Las trece `description` bajan a 370–425 caracteres**: qué hace, cuándo usarla, una o dos
  frases que la activan y los límites solo con el nombre de la otra skill. Las listas completas de
  "dispara con" y "no la uses para" pasan al cuerpo, a `## Cuándo usarla` o a la sección
  equivalente que ya existía. Ninguna regla de activación se perdió: cambió de lugar.
- **Las siete skills más pesadas mueven su desarrollo a `references/`**, que la skill abre solo
  cuando la tarea lo necesita. El `SKILL.md` conserva el encabezado de cada sección movida con un
  resumen operativo y el enlace; el texto original pasa sin cambios a la referencia.
  - `marcozen` 40,2k → 32,3k: remediación de la Fase 2, listas de controles de pre-producción
    por nivel, plantilla del informe y puntaje, en `references/audit-workflow.md`. La regla de oro
    y los veredictos se quedan en el `SKILL.md`.
  - `interface-craft` 35,1k → 27,1k: modos de fallo, herramientas y librerías, componentes y
    estructura del documento, en `references/craft-practices.md`.
  - `ux-audit` 34,5k → 25,6k: evidencia, costo a la tarea y tipos de producto, en
    `references/audit-practices.md`.
  - `adaptive-layout` 31,2k → 23,9k: qué sobrevive, continuidad de estado, viewport y contenedor,
    tablas, navegación, media y herramientas, en `references/adaptive-decisions.md`.
  - `component-architecture` 30,3k → 24,5k: reutilización, variantes y composición, lógica,
    estado y dependencias, y migración por consumidor, en
    `references/consolidation-practices.md`.
  - `engineering-workflow` 30,5k → 26,2k: estrategia de capacidad, tareas en paralelo y las
    reglas por dominio sensible (datos, auth, superficie, configuración externa, emails, PDFs),
    en `references/workflow-details.md`.
  - `project-blueprint` 30,1k → 23,3k: normalización de blueprint heredado, dominios y
    principios de decisión, páginas de sistema y criterios de cada artefacto, en
    `references/blueprint-details.md`. El modelo de acceso y registro se queda en el `SKILL.md`.
- `## Convivencia con skills de craft externas` se acorta en las ocho skills que la llevan: la
  introducción pasa a un párrafo y las reglas se mantienen completas.
- `docs/visual-skills-architecture.md` suma la regla de autoría de la `description` (300–400
  caracteres) y nombra las referencias nuevas. `docs/agent-skills-catalog.md` se regenera.

#### Versiones

- `adaptive-layout` `0.4.0` → `0.4.1` · `component-architecture` `0.4.0` → `0.4.1` ·
  `design-directions` `0.3.0` → `0.3.1` · `engineering-workflow` `2.2.0` → `2.2.1` ·
  `interface-craft` `0.5.0` → `0.5.1` · `marcozen` `2.5.0` → `2.5.1` · `measurement-tracking`
  `0.1.0` → `0.1.1` · `project-blueprint` `2.2.0` → `2.2.1` · `tailwind-hygiene` `0.3.0` →
  `0.3.1` · `tech-cleanup` `2.0.0` → `2.0.1` · `ux-audit` `0.4.0` → `0.4.1` ·
  `visual-consistency` `0.3.0` → `0.3.1` · `visual-foundation` `0.4.0` → `0.4.1`

## [0.9.0] - 2026-12-03

### `measurement-tracking`: medición con dataLayer, Tag Manager y consentimiento

Al pedir "integra Google Analytics, Meta y Google Ads", el agente seguía la guía de cada
proveedor por separado: un snippet de `gtag`, uno de `fbq` y otro `gtag` para Ads. Cada uno
funcionaba solo, el build pasaba y los eventos llegaban, pero el sitio quedaba con tres
integraciones que solo se administraban desplegando, el consentimiento cableado a mano en tres
lugares y, cuando además se instalaba GTM, dos emisores contando lo mismo. Ocurrió aunque otros
sitios del mismo equipo ya funcionaban con Tag Manager, y hubo que corregirlo con un segundo
encargo. Ninguna skill decía cómo se integra la medición: `project-blueprint` proponía un plan de
medición y `marcozen` la listaba como control contextual, pero ninguna fijaba la arquitectura.

Es una skill propia y no una regla dentro de `engineering-workflow` porque tiene sus propias
frases de activación —"integra Analytics", "agrega el pixel", "GA4 duplica vistas"— y sus
propias fallas: vistas duplicadas en navegación del cliente, Consent Mode con categorías
independientes, datos personales en URLs, tráfico de previews en las propiedades reales y la
mitad del trabajo viviendo en una consola que no aparece en el diff.

#### Added

- **`measurement-tracking` 0.1.0.** Arquitectura por defecto: el sitio publica eventos de
  negocio en un dataLayer y Google Tag Manager carga las plataformas, con el consentimiento como
  condición; una integración directa solo si el proyecto la decidió y la documentó. Dos modos:
  integrar, y auditar y corregir —auditar siempre primero; si el pedido es solo auditar, es de
  solo lectura—. La migración retira y reemplaza en el mismo despliegue, con un interruptor de
  entorno y sin una segunda arquitectura permanente. La configuración del contenedor se prepara,
  se valida en vista previa y se exporta, pero no se publica sin coordinación. Ningún
  identificador inventado, ningún dato personal hacia una plataforma, atribución de campañas sin
  eliminarla ni abrirla sin condición, y verificación en el navegador —sin consentimiento, por
  categoría, una vista por navegación, una conversión por acción real, el sitio funcionando sin
  etiquetas— declarando lo que no se comprobó.
- `references/`: contrato del dataLayer (vistas de página, páginas privadas, qué nunca se
  publica, mapa de eventos), consentimiento y privacidad (puente de consentimiento, categorías,
  etiquetas que no son de Google, atribución, entornos), configuración del contenedor y pruebas
  de auditoría.
- `scripts/scan_tracking.py`: inventario de solo lectura de cargas directas, GTM, dataLayer,
  consentimiento, vistas de página, posibles fugas de URL, identificadores y variables de
  entorno —solo nombres, nunca valores—, con señales como "cargas directas y GTM a la vez".
- Siete evals, entre ellas la centralización de un sitio real con GA4 y Meta directos, rutas
  privadas y categorías de consentimiento separadas.

#### Changed

- `project-blueprint`: la arquitectura de medición se declara como decisión, y
  `docs/analytics-measurement-plan.md` registra la arquitectura, el mapa de eventos y la conexión
  del consentimiento. Un eval nuevo.
- `marcozen`: la medición directa, duplicada o sin consentimiento se reporta como hallazgo y se
  deriva a `measurement-tracking`, que entra en sus fronteras. Un eval nuevo.
- `README.md`, `docs/skill-selection-guide.md`, `docs/agent-skills-catalog.md` y los demás
  documentos pasan de doce a trece skills; la guía suma la fila de selección y dos handoffs, y el
  catálogo distingue instrumentar el sitio de construir una funcionalidad de métricas.

#### Versiones

- `measurement-tracking`: nueva, `0.1.0`
- `project-blueprint`: `2.1.0` → `2.2.0`
- `marcozen`: `2.4.0` → `2.5.0`

## [0.8.0] - 2026-12-03

### `interface-craft`: estructura del documento en cualquier stack

Los sitios quedaban visualmente impecables y con un marcado que solo un agente podía mantener:
una card de foto y texto hecha con un `div` por nodo, sin encabezados ni párrafos; secciones que
se rompían al mover u ocultar otra; en sitios sin Tailwind, cada elemento estilado por separado
con valores directos y sin clases ni variables compartidas; y, cuando se pidió BEM, nombres
coherentes pero largos porque se nombró el árbol completo. Ninguna skill le pedía al agente que
construyera con estructura: `component-architecture` solo exigía preservar la semántica existente.

La regla no podía vivir en una skill aparte: "haz el marcado semántico" nunca es la tarea, y una
skill que no coincide con la tarea no se activa cuando hace falta. Vive donde se construye. Y no
puede depender del stack: lo que vale para Next con Tailwind vale igual para Astro, WordPress o un
builder visual; lo que cambia es cómo se expresa, y eso lo deciden el proyecto y las skills
propias de la plataforma cuando existen.

#### Added

- `interface-craft`: sección **`## Estructura del documento`**. El contenido lleva el elemento
  que dice qué es y la presentación usa los envoltorios que necesite, así que la regla no limita
  la composición; encabezados por estructura y no por tamaño; cada sección se sostiene sola, y un
  solape entre bloques se declara en un contenedor en vez de repartirse entre dos secciones;
  anidar solo lo que el render necesita; nombres por rol en el componente y no por ruta en la
  página, un nivel de elemento con BEM; reutilizar antes de crear.
- `interface-craft`: subsección **`### El stack decide cómo, no qué`**. Si la plataforma tiene
  sus propias skills, documentación o convenciones, se cargan y se siguen para el cómo; esta skill
  no inventa reglas de una herramienta que no documenta, y lo que la herramienta no deja expresar
  se declara.
- `interface-craft`: nuevo eje **corrección del marcado** en la tabla de ejes —mueve elementos,
  encabezados, anidamiento y nombres; congela el render y las interacciones.
- `interface-craft`: la validación visual mira también la estructura —lectura sin estilos, índice
  de encabezados, ocultar una sección— y vuelve a comparar el render después de cambiar
  etiquetas, que traen estilos del navegador.
- `references/craft-criteria.md`: área **Estructura y marcado**, con seis pruebas, el ejemplo de
  la card antes y después, y señales de falla.
- `visual-foundation`: el sistema visual puede vivir en una plataforma —builder o CMS— y no en
  archivos; se lee con las herramientas o skills de esa plataforma y el mapeo técnico apunta a lo
  que ella declara.
- Cinco evals nuevos: card en HTML y CSS propio, landing en un builder con BEM, corrección del
  marcado en Next con Tailwind sin cambiar el render, un solape editorial entre secciones que no
  las acopla, y un sistema visual que vive dentro de un builder.

#### Changed

- `interface-craft`: el `description` incluye el marcado semántico en cualquier stack y los
  disparadores "son puros div" y "corrige la semántica".
- `docs/visual-skills-architecture.md`: las fichas de `interface-craft` y `visual-foundation`
  recogen la estructura del documento y el sistema gestionado por una plataforma.
- `adaptive-layout`: la estructura del documento entra en lo que se preserva siempre. Adaptar es
  presentar el mismo marcado de otra forma: no se duplica una sección por viewport con
  encabezados repetidos, un reordenamiento visual no contradice el orden de lectura, y la
  adaptación no acopla secciones independientes.
- `component-architecture`: el contrato del componente compartido conserva el marcado con
  significado de las implementaciones que reemplaza, y el nivel de encabezado queda como decisión
  del consumidor cuando las páginas lo usaban en niveles distintos.
- Dos evals nuevos, uno por skill: una sección de planes adaptada a mobile sin duplicar marcado,
  y una card de producto consolidada sin aplanarla a `div`.

#### Versiones

- `interface-craft`: `0.4.0` → `0.5.0`
- `visual-foundation`: `0.3.0` → `0.4.0`
- `adaptive-layout`: `0.3.0` → `0.4.0`
- `component-architecture`: `0.3.0` → `0.4.0`

## [0.7.0] - 2026-12-03

### Familia visual y `ux-audit`: convivencia declarada con las skills de craft externas

El ejecutor casi nunca tiene estas skills solas. Junto a ellas suele haber skills externas de
criterio visual —`impeccable` es la habitual— y skills que producen planes de trabajo
—`improve`—. El solapamiento no es de temas, es de **titularidad del flujo**: una descripción
externa que cubre «diseñar, rediseñar, auditar y pulir interfaz» activa sobre los mismos pedidos,
y si nada declara la altura de cada una, gana la más ancha. Ahí el alcance crece, la entrega
cambia de formato y lo que estaba congelado deja de estarlo.

La regla ya existía del lado del encargo —el slot `Craft:` de `docs/agent-skills-catalog.md`—,
pero solo gobernaba lo que un chat redacta. Un prompt directo al ejecutor no pasaba por ahí. Esta
versión escribe la otra mitad: en las skills.

#### Added

- Las siete skills visuales y `ux-audit`: sección **`## Convivencia con skills de craft
  externas`**. El proceso —alcance, frontera, qué se congela, qué se valida, formato de entrega—
  es de la skill del repositorio; la externa aporta criterio dentro de ese marco. La fuente de
  verdad del proyecto manda sobre la guideline externa, y la diferencia se declara en la entrega.
  Las skills que producen planes de trabajo son de fase previa y no se invocan dentro de una
  ejecución. Las bibliotecas de componentes (`shadcn` y similares) quedan fuera del cálculo.
- Un corte propio por skill, porque la colisión no es la misma en todas: `interface-craft`, que
  el criterio externo no amplía la tarea; `design-directions`, que es insumo de las direcciones y
  no una de ellas; `visual-foundation`, que una preferencia externa no se escribe como regla
  activa de `docs/ui-system.md`; `visual-consistency` y `ux-audit`, que una skill de craft
  disponible no convierte un diagnóstico en una edición; `adaptive-layout`, que no autoriza a
  rehacer la versión que ya funciona en su viewport de origen; `component-architecture`, que
  consolidar no es rediseñar; `tailwind-hygiene`, que si el render cambia dejó de ser higiene.
- `docs/visual-skills-architecture.md`: sección **La capa de craft externa**, con el porqué y con
  la excepción explícita a «las diez reglas no se repiten dentro de cada `SKILL.md`». Esta sí se
  repite: es una regla de activación y se aplica antes de leer nada, así que no puede depender de
  ir a buscar un documento. Por lo mismo la lleva `ux-audit`, que no es una skill visual.
- `docs/skill-selection-guide.md`: cuarta regla de selección, **«las skills externas de craft no
  se seleccionan: acompañan»**, con los cuatro routings que más se confunden.
- Ocho evals nuevos, uno por skill: el usuario pide la tarea y nombra `impeccable` —o pide
  corregir apoyándose en ella— y la skill debe conservar su proceso sin tratar el criterio externo
  como un flujo paralelo.

#### Changed

- `docs/agent-skills-catalog.md`: la sección «La capa de craft» dice ahora que la otra mitad de
  la regla vive en el ejecutor, y que el slot `Craft:` la declara en vez de crearla.
- `docs/skill-selection-guide.md`: «Las tres reglas de selección» pasa a «Las cuatro».

#### Versiones

- `visual-foundation`: `0.2.0` → `0.3.0`
- `design-directions`: `0.2.0` → `0.3.0`
- `interface-craft`: `0.3.0` → `0.4.0`
- `adaptive-layout`: `0.2.0` → `0.3.0`
- `visual-consistency`: `0.2.0` → `0.3.0`
- `component-architecture`: `0.2.0` → `0.3.0`
- `tailwind-hygiene`: `0.2.0` → `0.3.0`
- `ux-audit`: `0.3.0` → `0.4.0`

## [0.6.0] - 2026-11-16

### `marcozen`: ajustes tras ejecutar los evals de la 2.3.0

Los diez evals de la 2.3.0 pasaron al ejecutarlos con subagentes que leían la skill desde
cero. Las respuestas dejaron ver tres cosas que la skill no pedía y que los agentes
improvisaron, o hicieron de más.

#### Added

- `marcozen`: regla **«una exposición verificada no se cierra sin preguntar si ya se usó»**.
  Ante un `P0` de exposición el hallazgo incluye la comprobación de uso, con tres resultados
  posibles: evidencia de uso (posible incidente), sin evidencia en lo revisado —nombrando qué
  se miró y qué ventana cubren los registros, nunca «no fue explotado»— o `No verificado`.
  Campo *¿Ya se usó?* en la plantilla de hallazgo. Tabla por tipo de exposición y límites de
  lectura en `references/external-surface.md`.
- `skills/marcozen/references/external-surface.md`: tres **consultas de catálogo** nuevas —
  columnas que los roles de la API pueden escribir, triggers por tabla y funciones
  `SECURITY DEFINER` ejecutables por `anon` o `authenticated`— con cómo leerlas para cerrar una
  escalada de privilegios.
- Dos evals nuevos: hallazgo de registro abierto que el usuario quiere cerrar tras corregirlo,
  y la petición de escribir «no fue explotada» con siete días de logs.

#### Changed

- `marcozen`: en un producto sin usuarios, datos de terceros ni pagos, el piso de seguridad
  reduce también la ceremonia: no pregunta el modelo de acceso, no pide el proyecto del
  proveedor ni abre verificación externa salvo que haya una clave privada o un dato personal
  que proteger.

#### Versiones

- `marcozen`: `2.3.0` → `2.4.0`

## [0.5.0] - 2026-11-15

### `marcozen`: que el diagnóstico de seguridad no dependa de recordar mirar

La 2.2.0 dejó escrito qué controles viven fuera del repositorio. Seguía dejando pasar hallazgos
por razones de estructura, no de contenido: la seguridad dependía del modo elegido, un control
crítico sin verificar no impedía un veredicto favorable, la skill no usaba las herramientas del
proveedor que la sesión ya tenía, exigía enumerar la superficie sin mostrar la enumeración, y
todo lo determinista quedaba a criterio del modelo. Además faltaban clases enteras de fallo. No
se creó ninguna skill nueva.

#### Added

- `marcozen`: **piso de seguridad en cualquier modo**. Si el producto tiene usuarios, datos de
  terceros o pagos, seis controles se comprueban también en la auditoría general y en el
  mantenimiento periódico; si no se ejecutan, el informe abre con «Seguridad no auditada en
  este informe». En un producto sin usuarios, datos ni pagos se reduce a secretos.
- `marcozen`: **escalera de evidencia** — repositorio enumerado, conector o CLI autenticado del
  proveedor, sondas de solo lectura y, recién entonces, el usuario. Con sus límites: solo
  lectura, estructura y no contenido, confirmar qué proyecto es, ninguna credencial nueva y
  ninguna corrección desde el conector.
- `marcozen`: veredicto **«No se puede afirmar — verificación pendiente»**. Un control Required
  aplicable sin verificar impide «Listo» y «Listo con observaciones».
- `marcozen`: sección **Cobertura de seguridad** en el formato de salida — cada control
  aplicable con su estado, el método con que se comprobó y la evidencia, más el recuento de la
  superficie enumerada. Un control que no aparece en la tabla no fue auditado.
- `skills/marcozen/scripts/surface_inventory.py`: inventario determinista y de solo lectura,
  sin red ni dependencias. Enumera tablas con su RLS declarado, políticas (incluidas las
  permisivas), funciones `SECURITY DEFINER`, vistas, `GRANT` a roles de API, buckets, endpoints,
  server actions, middleware, configuración local de auth y señales de riesgo en el código.
  Nunca imprime valores de variables.
- `skills/marcozen/references/application-risks.md`: referencia nueva, condicionada al stack,
  con las clases de fallo que no estaban cubiertas — escalada de privilegios (rol editable por
  su dueño, autorización sobre `user_metadata`, asignación masiva), funciones, vistas y código
  que salta las políticas, identidad y sesión, entrada no confiable (XSS, inyección, SSRF,
  subida de archivos, CSRF, abuso con costo), personas con acceso al proveedor y al
  repositorio, pipeline y cadena de suministro, y datos en registros.
- `skills/marcozen/references/external-surface.md`: **consultas de catálogo de solo lectura**
  (RLS por tabla, políticas efectivas, permisos por rol, funciones privilegiadas, buckets) y
  cómo leerlas; control de **personas con acceso al proveedor**; inicio de sesión anónimo.
- Diez evals nuevos en `marcozen`: piso de seguridad en una auditoría general, veredicto con
  controles sin verificar, uso de conectores en solo lectura, negativa a corregir en caliente
  desde el conector, rol editable por su dueño, autorización sobre `user_metadata`, cuentas
  creadas por alguien con acceso privilegiado, función `SECURITY DEFINER` invocable, informe
  sin hallazgos que aún debe mostrar cobertura, y una landing estática donde el piso **no**
  infla el informe.

#### Changed

- `marcozen`: severidad `P0` incluye la escalada de privilegios verificada; `P1` incluye el
  acceso de administración no enumerable en un producto con datos de terceros.
- `marcozen`: controles Required de pre-producción incluyen la ausencia de camino de escalada
  de privilegios y el acceso de administración enumerable.
- `skills/marcozen/references/audit-prompt.md`: el prompt maestro incorpora el piso, la
  escalera, la cobertura y el veredicto nuevo.

#### Fixed

- Las referencias `external-surface.md`, `deployed-surface.md` y `preprod-security.md` llamaban
  «Modo 4» al modo de seguridad, que en `SKILL.md` es el 3.

#### Versiones

- `marcozen`: `2.2.0` → `2.3.0`

## [0.4.0] - 2026-11-15

### Preservación entre experiencia, calidad visual y estructura del código

Cierre de un fallo recurrente: al pedir una mejora en una dimensión de la interfaz —típicamente
"mejora el UX"— el resultado sacrificaba otra. Se perdían interacciones, bajaba la calidad visual
o se reescribía la estructura del código. La causa era de contrato, no de criterio:
`interface-craft`, la única skill que recibe ese pedido, era también la única skill de
transformación sin una regla de qué se preserva. No se creó ninguna skill nueva.

#### Added

- `docs/visual-skills-architecture.md`: **regla 10 del contrato común** — mejorar una dimensión
  no autoriza degradar las otras dos. Nombra las tres dimensiones (experiencia, calidad visual,
  estructura del código), exige declarar cuál mueve la tarea y trata toda pérdida en una
  dimensión congelada como regresión salvo intercambio decidido y declarado. Aclara su relación
  con las reglas 1 y 2.
- `interface-craft`: sección **Qué eje mueve la tarea y qué se preserva**, con la tabla de ejes
  por tipo de pedido (construcción nueva, rediseño visual, corrección de experiencia, traducción
  de referencia) y la tabla concreta de lo que se preserva en cada dimensión.
- `interface-craft`: paso de **línea base antes de tocar** —qué hace la interfaz además de
  verse—, regla de **editar sobre lo existente** con presupuesto estructural propio, y criterio
  de **pérdida deliberada**.
- `interface-craft`: tercer modo de fallo, **mejora con pérdida**, con sus señales en el diff.
- `interface-craft`: validación **B. Preservación, contra la línea base** —ejercitando las
  interacciones, no mirando el render en reposo— y sección **Preservación** obligatoria en la
  entrega, junto con **Eje de la tarea**.
- `interface-craft`: flujo de **corrección de experiencia** y disparadores correspondientes en
  la descripción ("mejora el UX de este formulario", "aplica los hallazgos de la auditoría").
- `skills/interface-craft/references/craft-criteria.md`: área **Interacción** —feedback,
  affordance, teclado, continuidad, costo— con las reglas para corregir experiencia sin
  introducir un estilo ni perder microinteracciones.
- `ux-audit`: campo **Preservar al corregir** en el formato de hallazgo, y regla de que el relevo
  lleva también lo que no debe cambiar.
- `docs/skill-selection-guide.md`: frontera **"Mejora el UX": `ux-audit` vs `interface-craft`**.
- Seis evals nuevos: cinco en `interface-craft` (corrección de experiencia sin tocar visual ni
  estructura, rediseño visual que conserva interacciones, jerarquía sin reestructurar el archivo,
  aplicación de un hallazgo con restricciones de preservación, pérdida deliberada legítima de una
  animación) y uno en `ux-audit` (hallazgo acotado que nombra qué preservar).

#### Changed

- `interface-craft`: "diseño tímido" queda acotado al eje que la tarea mueve; conservar
  interacciones y estructura durante un rediseño visual no es timidez.
- `ux-audit`: la derivación "corrección visual clara → `interface-craft`" pasa a cubrir
  correcciones sobre la interfaz, visuales o de experiencia.
- Las siete skills visuales citan "las reglas compartidas" del contrato común sin número fijo.
  Es un cambio de redacción: no modifica el contrato de las cinco que no suben de versión.

#### Versiones

- `interface-craft`: `0.2.0` → `0.3.0`
- `ux-audit`: `0.2.0` → `0.3.0`

## [0.3.0] - 2026-10-26

### Seguridad del sistema de skills

Cierre del punto ciego que dejó pasar hallazgos de acceso y configuración en auditorías
previas: el sistema trataba **el repositorio como si fuera el sistema**. Un control que vive en
la consola de un proveedor no deja rastro en el código, así que una auditoría *evidence-first*
no lo reportaba como ausente: no lo reportaba en absoluto. No se creó ninguna skill nueva.

#### Added

- `skills/marcozen/references/external-surface.md`: referencia nueva para los **controles de
  seguridad que no viven en el código**. Define el **modelo de acceso declarado** (`Público sin
  cuentas`, `Registro abierto`, `Registro restringido`, `Provisión por administrador`,
  `Interno`) como premisa sin la cual ningún hallazgo de autorización es formulable; cataloga
  por proveedor los controles externos (registro y proveedores de identidad, políticas
  efectivas de base de datos, visibilidad de buckets, protección de entornos, alcance de claves
  emitidas, correo, CORS, pagos); incluye una **sonda de solo lectura** para la configuración
  pública de autenticación, que convierte un `No verificado` en evidencia sin crear usuarios; y
  fija severidades contra el modelo declarado con la lista de falsos positivos a descartar.
- `marcozen`: dominio de auditoría **Superficie alcanzable y configuración externa** en los
  modos de seguridad y pre-producción, con el pase de autorización que evalúa cada ruta,
  endpoint, tabla y bucket frente a tres visitantes —anónimo, autenticado ajeno al recurso
  (IDOR/BOLA y fuga entre inquilinos) y autenticado con rol menor—. La superficie se enumera
  desde el código; no se muestrea.
- `marcozen`: sección **Verificación externa pendiente** en el formato de salida — tabla corta
  de controles `No verificado` con dónde se comprueba cada uno y qué respuesta sería correcta
  para este producto. Sustituye la advertencia genérica de «revisar la configuración del
  proveedor», que no se puede cerrar.
- `engineering-workflow`: sección **Controles que acompañan un cambio de superficie** en
  `references/change-risk-matrix.md` — tabla de controles concretos por tipo de superficie
  agregada (tabla, endpoint, ruta, bucket, webhook, proveedor habilitado, variable de entorno),
  con default-deny y un caso denegado por superficie nueva como criterio suficiente.
- `engineering-workflow`: sección **El cambio sin diff** — la configuración aplicada en la
  consola de un proveedor es parte del cambio: se declara en la Pull Request con el antes, el
  después y quién puede llegar ahora a qué, se registra donde una auditoría pueda verificarla y
  la tarea no está terminada mientras no esté aplicada en el entorno real.
- `project-blueprint`: decisión obligatoria **Modelo de acceso y registro** cuando el producto
  tiene usuarios, con señales y trade-offs por modelo en
  `references/architecture-decision-matrix.md`. Un modelo restringido obliga a nombrar su
  mecanismo exigible y el default del proveedor que hay que cambiar.
- Doce evals nuevos: cinco en `marcozen` (plataforma restringida con registro gestionado,
  autoservicio donde el registro abierto **no** es hallazgo, auditoría sin acceso al proveedor,
  enumeración de tablas con políticas parciales, modelo de acceso no declarado), cuatro en
  `engineering-workflow` (tabla nueva con datos de terceros, cambios aplicados en consola,
  cambio LOW que **no** activa ningún control de superficie, clave de servicio hacia el
  cliente) y tres en `project-blueprint` (plataforma de red cerrada, readiness sin modelo de
  acceso, sitio sin usuarios donde el dominio es `N/A`).
- `docs/skill-selection-guide.md`: frontera **Seguridad: `engineering-workflow` vs `marcozen`**
  — el control de la superficie que el cambio agrega frente a la verificación de la superficie
  completa, con el modelo de acceso declarado como puente entre las tres skills.

#### Changed

- `marcozen`: regla dura **el repositorio no es el sistema**. Un control aplicable que no se
  puede verificar leyendo archivos se reporta `No verificado — verificación externa requerida`
  con el lugar exacto donde se comprueba. Omitirlo es un fallo de auditoría, no un `N/A`.
- `marcozen`: severidades ampliadas. `P0` para registro abierto verificado contra un modelo
  restringido, datos alcanzables sin sesión o por un autenticado ajeno al recurso, clave de
  servicio alcanzable desde el cliente y documentos privados en almacenamiento público. `P1`
  para el control requerido, aplicable y **no verificable**: no es una vulnerabilidad supuesta,
  es un control crítico sin cubrir con el lugar donde se cierra la brecha.
- `marcozen`: Fase 0 detecta los servicios externos que sostienen el producto y establece el
  modelo de acceso antes de auditar autorización; si nadie lo declaró, lo pregunta —una sola
  pregunta— y avanza con el resto de los dominios contra el modelo más restrictivo que sugiera
  la evidencia.
- `engineering-workflow`: `HIGH` incluye ahora la **ampliación de la superficie alcanzable**;
  `CRITICAL` incluye el cambio del modelo de acceso o del registro de cuentas. Nuevo principio
  obligatorio: lo que amplía la superficie lleva su control puesto.
- `engineering-workflow`: la revisión del diff (Fase 7) busca superficie nueva sin control,
  configuración externa no declarada y variables secretas con un prefijo que el framework
  expone al navegador. La Fase 10 bloquea el merge por superficie nueva sin control o sin caso
  denegado, y por configuración externa requerida y todavía sin aplicar.
- `engineering-workflow`: `references/definition-of-done.md` y
  `references/documentation-impact-matrix.md` incorporan los puntos de superficie y de
  configuración externa, **condicionados** a que el cambio los toque.
- `project-blueprint`: el Architecture Readiness Check no puede devolver `READY` en un producto
  con usuarios y datos de terceros sin modelo de acceso declarado.

#### Proporcionalidad

El rigor sigue escalando con el riesgo, no con la ocasión. Lo nuevo se activa por condición, no
por rutina: la auditoría de superficie externa corre en los modos de seguridad y
pre-producción, no en una revisión general de orden del repo; los controles de superficie
acompañan solo a los cambios que **agregan** un punto de entrada, y un cambio `LOW` no activa
ninguno; auditar la superficie que un cambio no tocó sigue siendo trabajo de `marcozen` y no de
cada Pull Request. Un control no verificable se entrega como una línea accionable, nunca como
una vulnerabilidad inventada ni como un default de proveedor supuesto de memoria.

#### Versiones

- `marcozen`: `2.0.0` → `2.2.0`
- `engineering-workflow`: `2.0.0` → `2.2.0`
- `project-blueprint`: `2.0.0` → `2.1.0`

### La tercera superficie: el despliegue respondiendo

Segunda pasada, tras contrastar la implementación contra dos informes de auditoría externa
reales. La primera pasada cerró los controles que viven en la consola del proveedor; faltaba
una categoría entera: **los controles que solo se ven pidiéndole una respuesta al sistema
desplegado**. Estaban declarados en el checklist —cabeceras, páginas de error, métodos
aceptados— pero nada indicaba cómo comprobarlos, así que se verificaban leyendo la
configuración que pretende producirlos. Un control declarado no es un control servido.

#### Added

- `skills/marcozen/references/deployed-surface.md`: referencia nueva con el **pase de sondas al
  despliegue**. Lista cerrada, una petición por control: rutas privadas sin sesión, open
  redirect en destinos parametrizados (`?next=`, `?redirect=`), enumeración de usuarios en login
  y en recuperación de contraseña, manejo de credenciales inválidas, cabeceras realmente
  servidas, CORS, métodos HTTP aceptados, sourcemaps publicados, páginas de error, indexación de
  una app privada, DNS, subdominios colgantes y transparencia de certificados.
- `deployed-surface.md`: sección de **límites** —confirmar que la URL es del usuario, una
  petición por control, nada de fuerza bruta, descubrimiento masivo, escáneres ni peticiones
  destructivas, nada que cree estado sin autorización explícita y limpieza— y sección de
  **severidad** que evita el inflado: las cabeceras faltantes son `P2` y suben a `P1` solo con
  un vector nombrable (clickjacking sobre el formulario de login); `Permissions-Policy` es `P3`
  salvo que la app use cámara, micrófono o ubicación.
- `external-surface.md`: **permisos de tabla (`GRANT`) como capa distinta de las políticas**. Un
  `GRANT` de `UPDATE`/`DELETE` al rol autenticado con una política mal acotada permite modificar
  o borrar filas ajenas; las tablas de bitácora y auditoría deben ser de solo inserción, porque
  si se pueden borrar el registro deja de ser evidencia y el borrado destruye el rastro del
  propio abuso.
- `external-surface.md`: **inventario de subdominios y subdominios colgantes** —un nombre que
  apunta a un proveedor donde el recurso ya no existe permite que quien lo reclame sirva
  contenido desde un dominio de la organización— y **protección anti-abuso** (CAPTCHA, límites
  de intento) como control del proveedor.
- `engineering-workflow`: fila nueva en los controles de superficie para una **ruta que acepta
  un destino como parámetro**: validar contra rutas internas permitidas, rechazar hosts externos
  y rutas protocolo-relativas (`//evil.example`).
- Cuatro evals más: tres en `marcozen` (cabeceras declaradas vs servidas con el pase de sondas y
  sus límites, subdominio colgante, y la corrección del criterio de severidad del registro
  abierto) y uno en `engineering-workflow` (ruta de confirmación con `?next=`).

#### Changed

- `marcozen`: el principio pasa de dos superficies a **tres** —repositorio, consola del
  proveedor y despliegue respondiendo—. Fase 0 pide la URL desplegada y confirma que es del
  usuario; el dominio de superficie alcanzable incluye el pase de sondas; `Solo lectura
  estricta` se extiende explícitamente a las peticiones HTTP.
- `marcozen`: `P1` incluye la redirección abierta en el flujo de autenticación y el subdominio
  colgante que comparte cookies con el dominio del producto.
- `marcozen`: **los mitigantes no bajan la severidad**. Un límite de envío de correo, un CAPTCHA
  disponible o el alcance reducido de la cuenta creada se reportan como contexto dentro del
  hallazgo. La severidad de un control de acceso se mide contra el modelo declarado, no por lo
  rota que esté la implementación: si un externo completa el registro en un producto de acceso
  restringido, es `P0` aunque cada pieza funcione como está programada. Regla asociada: un
  informe con el acceso abierto enterrado entre hallazgos de severidad baja es un informe que
  falló.
- `preprod-security.md`: las cabeceras de seguridad incorporan `Content-Security-Policy` y
  `Permissions-Policy`, y se declara explícitamente que se verifican sobre la respuesta real.
  El pase de autorización suma el paso de las dos capas de permisos (`GRANT` + política).

## [0.2.6] - 2026-09-20

### Operación
* Optimización de la experiencia de onboarding: mapa funcional de las 12 skills agrupadas por responsabilidad (Planificar y ejecutar, Diseñar y mantener interfaces, Auditar y mantener).
* Documentación de 7 rutas habituales de composición no obligatorias para proyectos reales (proyecto nuevo, rediseño existente, CRM/intranet, feature nueva, mockup aprobado, repo heredado y pre-entrega).
* Reorganización de README.md como puerta de entrada escaneable con resumen en 4 puntos de cada skill y comandos de instalación accesibles.

### Técnico
* Desacople conceptual de `engineering-workflow` como disciplina transversal de desarrollo y validación, evitando su representación como fase visual obligatoria.
* Clarificación del modelo SemVer independiente por skill (`v0.2.0` vs `v2.0.0`), explicando el paso de `0.x` a `1.0.0` como adopción de contrato público suficientemente estable sin fin de evolución.

## Unreleased

### Integración del sistema de skills

Primera pasada de integración del repositorio **como un solo sistema**, no como doce carpetas
independientes. No se creó ninguna skill, no se rediseñó ninguna y no se modificó el
comportamiento de ninguna: el trabajo es de selección, fronteras, documentación y limpieza de
referencias.

#### Added

- `docs/skill-selection-guide.md`: **documento canónico de selección**. Concentra el routing
  global de las doce skills —matriz de necesidad real → skill principal → *no usar cuando…*,
  fronteras entre las skills que más se confunden, flujos recomendados y handoffs—. Es la fuente
  para decidir qué skill usar; los `SKILL.md` siguen siendo la fuente del método de cada una.
- Guía de selección: **tres reglas de enrutamiento explícitas**. *(1)* No hay pipeline
  obligatorio: las skills son herramientas especializadas y se usa la que corresponde al problema
  actual, agregando otra solo cuando aparece una responsabilidad distinta. *(2)* Una skill
  principal y solo los apoyos necesarios: pertenecer a la misma familia no convierte a dos skills
  en pasos consecutivos. *(3)* **Una tarea pequeña no necesita una skill** — *"¿este padding se ve
  grande?"* se responde puntualmente, no abre `visual-consistency`.
- Guía de selección: sección **«Auditoría no es corrección»**. `visual-consistency`, `ux-audit` y
  `marcozen` son principalmente de diagnóstico; la implementación pasa a quien corresponda y una
  auditoría no tiene que terminar inmediatamente en código.
- Guía de selección: **fronteras documentadas por pares** — `visual-consistency` vs `ux-audit`,
  `design-directions` vs `interface-craft`, `interface-craft` vs `adaptive-layout`,
  `interface-craft` vs `component-architecture`, `component-architecture` vs `tailwind-hygiene`,
  `ux-audit` vs `marcozen` y `marcozen` vs `tech-cleanup`.
- Guía de selección y `README.md`: regla de versionado escrita — **una modificación del
  repositorio no implica que todas las skills cambien de versión**; cada una se versiona según su
  propio contrato.

#### Changed

- `README.md`: pasa de manual a **entrada rápida** (868 → 409 líneas). Se elimina el diagrama de
  flujo lineal que sugería un recorrido obligatorio de once skills encadenadas, se añade la
  filosofía de selección con enlace prominente a `docs/skill-selection-guide.md`, y se sustituye
  la tabla de uso de treinta filas por una matriz compacta *necesito X → usa Y*. Las doce skills
  siguen documentadas, condensadas a lo que distingue a cada una; el detalle de routing vive
  ahora en la guía.
- `README.md`: instalación simplificada — un solo ejemplo de `--skill <nombre>` con la lista de
  nombres válidos, en vez de siete bloques repetidos, y `cp -R skills/*` en vez de doce líneas.
- `docs/visual-skills-architecture.md`: se mantiene como **contrato de la familia visual** y se
  declara explícitamente acotado a ella, con enlace a la guía de selección para el routing
  global. No duplica la matriz de las doce.
- `docs/visual-skills-architecture.md`: corregidos estados documentales obsoletos — «igual que
  las cinco skills actuales» (que se leía como si el repositorio tuviera cinco), «ninguna skill
  actual se modifica **en este PR**» y «el siguiente trabajo es la pasada final de integración
  del sistema completo», que era justamente este trabajo.
- `skills/tailwind-hygiene/references/tailwind-normalization.md`: precisión editorial pendiente en
  **Arbitrary values**. La sección decía «el valor resuelto del token en el theme real» de forma
  demasiado amplia y podía leerse como que solo un token nombrado prueba equivalencia. Ahora
  explicita que una **utility dinámica que la versión instalada ya genera** también es una
  expresión existente del sistema, y que antes de conservar o formalizar un arbitrary value hay
  que comprobar si la versión y el theme actuales ya pueden expresarlo exactamente. Formalizar
  algo que el theme ya expresa **no** es crear un token nuevo, así que no hay nada que derivar a
  `visual-foundation`. No cambia la lógica de la skill ni su `VERSION`.

#### Notes

- **Ninguna `VERSION` se modificó.** Las doce skills conservan la suya: este trabajo no altera el
  contrato material de ninguna.
- `ux-critic` no existe como skill instalable. Las menciones que quedan son históricas —el
  historial del `CHANGELOG.md`— o la explicación del reemplazo por `ux-audit`, que sigue siendo
  útil para quien vuelve al repositorio.
- La familia visual sigue siendo **7/7** y `ux-audit` sigue siendo transversal, no una octava
  skill visual.

## [ux-audit-v0.2.0] - 2026-09-20

### Producto
* **Auditoría de costo a la tarea, no de patrones**: *Audit the cost to the task, not the presence of a pattern*. Una interfaz no se evalúa por los componentes o patrones que contiene (modales, tablas densas, formularios largos, dropdowns, scroll, menús secundarios o confirmaciones), sino por el costo concreto y demostrable que introducen para una persona realizando una tarea. Si no hay costo demostrado, no se fabrica un hallazgo.
* **Fricción como costo a evaluar, no automáticamente un defecto a eliminar**: *Friction is a cost to evaluate, not automatically a defect to remove*. Distinción estricta entre fricción accidental (pedir datos dos veces, filtros que se pierden, menús redundantes — a reducir), fricción protectora (confirmar acciones destructivas, revisar montos/destinatarios antes de pagar, advertencias de permisos — deseable y necesaria) y fricción del dominio (requisitos legales y seguridad operativa). Regla: *Reduce accidental friction; preserve or redesign protective friction according to consequence and reversibility*.
* **La cantidad de interacciones no es un puntaje de calidad**: *Interaction count is evidence of effort, not a quality score*. Rechazo a la regla ciega de «menos clics/pasos siempre es mejor». Acciones irreversibles o destructivas requieren deliberación e información antes que atajos apresurados.
* **Ambigüedad de decisión vs cantidad de opciones**: *Reduce decision ambiguity, not necessarily the number of choices*. Múltiples opciones son legítimas si la tarea las necesita, permiten comparar o pertenecen a herramientas operacionales con categorías claras. Se prioriza jerarquía, agrupación semántica y disclosure progresivo antes de ocultar capacidades.
* **Decisión en el momento oportuno**: *Ask for a decision when the person has enough information to make it*. Detección de decisiones prematuras (planes antes de precios, términos sin alcance) o información crítica tardía (costos y restricciones al final).
* **Contexto en el punto de decisión**: *Keep decision-relevant context available where the decision is made*. Mantener datos decisorios visibles (resúmenes, entidad activa, filtros) sin obligar a memorizar información de pantallas anteriores.
* **Reconocimiento antes que memoria**: *Do not make the user remember information the interface already knows when that memory is required to continue the task*. No exigir que el usuario recuerde lo que el sistema ya sabe cuando esa información condiciona la tarea.
* **Continuidad de estado**: Preservación de filtros, búsquedas, selecciones, borradores y posición entre pasos y sesiones para evitar retrabajo innecesario.
* **Automatización y control consciente**: *Automation is helpful when it removes work without hiding consequential decisions*. Las automatizaciones y defaults deben evaluarse por visibilidad, reversibilidad y capacidad de corrección, sin ocultar decisiones con impacto.
* **Consecuencias visibles vs flujos cortos artificiales**: *A shorter flow is not better if it makes the decision less informed*. Prohibición de ocultar precios, renovaciones, alcance o irreversibilidad para aparentar simplicidad en el flujo.
* **Familiaridad sin dogmas ni citas teóricas**: Respeto a convenciones del producto y dominio sin declarar problemas solo por diferir de terceros ni invocar nombres de leyes o autores.
* **Feedback proporcional a la incertidumbre**: *Add feedback when uncertainty has a cost; do not add feedback as decoration*. Añadir indicadores cuando la incertidumbre genere riesgo o bloqueo; no agregar toasts o spinners como adorno ni imponer umbrales temporales universales.
* **Prevención, costo y recuperación ante errores**: Secuencia: evitar error razonable → detectar → explicar con claridad → preservar trabajo → ofrecer recuperación. En acciones reversibles, un mecanismo de deshacer visible y confiable puede reducir o reemplazar confirmaciones previas cuando el costo lo permite; en acciones irreversibles o de alto impacto, se evalúa qué resguardo protector proporcional requiere la decisión, siendo una confirmación explícita una estrategia posible y no una receta universal.
* **Sistemas operacionales vs sitios comerciales**:
  - Operacionales: *Operational simplicity means less work, not necessarily less information*. Optimización del trabajo acumulado por sesión, densidad útil, escaneo, comparación y continuidad sin exigir «más aire» por estética.
  - Comerciales: *A business outcome does not replace user-task evidence*. Protección de decisiones informadas sin asumir que mayor conversión equivale a mejor UX ni inventar métricas comerciales.
  - Manipulación y presión: Detección de opciones de rechazo camufladas, costos tardíos forzados o falsa urgencia observable, reportando el costo sobre la autonomía sin atribuir intención maliciosa.
* **Móvil e intención**: *Device or viewport does not prove user intent*. El dispositivo o viewport no demuestra usuario apurado ni tarea recortada; coherencia con `adaptive-layout`.

### Operación
* **Separación estricta entre severidad y prioridad**: *Severity describes impact; priority also considers exposure, reversibility, scope and evidence*. Severidad (Alta/Media/Baja) describe el impacto intrínseco sobre la tarea; la prioridad incorpora además frecuencia real respaldada, irreversibilidad, alcance sistémico y confianza de evidencia.
* **Frecuencia respaldada**: Prohibición de afirmar frecuencia sin evidencia; en ausencia de datos se formula como hipótesis explícita (*«Si esta acción es frecuente, el costo acumulado…»*).
* **Síntoma observado vs causa inferida**: *Observe the failure; label the hypothesized cause as inference until verified*. Distinción clara entre el fallo visto (`Verificado`) y la causa técnica o psicológica (`Inferido`).
* **Sin especulación de estados mentales ni best practices como prueba**: Prohibición de diagnosticar sensaciones subjetivas (*«está confundido»*, *«ansiedad»*) sin evidencia, reemplazándolas por costos funcionales observables. Las convenciones son contexto de apoyo (*A convention is supporting context, not proof of a problem*), no prueba de defecto.
* **Rastreo sistémico**: Reconocimiento de que un problema repetido puede deberse a componentes compartidos, reglas funcionales, patrones copiados o políticas de producto, derivando a la skill adecuada según el origen real.
* **Medición automatizada**: *Measurement is evidence; it is not the UX judgment itself*. Las herramientas de escaneo apoyan la recolección de datos pero no sustituyen el juicio del recorrido.
* **Recomendaciones con dirección suficiente**: Problema → costo → dirección de corrección → skill propietaria, sin diseñar componentes, layouts ni clases de Tailwind, y sin presentar tres alternativas salvo decisión abierta.
* **Suite de evaluación ampliada a 14 evals**:
  - Ajuste en eval 1 (CRM operacional: trabajo acumulado, respeto a la frecuencia provista, simplicidad operacional no es menos información).
  - Ajuste en eval 3 (Checkout: preservación de pasos protectores y legales, distinción entre fricción accidental y necesaria, un flujo más corto no es mejor si desinforma).
  - Nuevo eval 13 (Fricción protectora: rechazo a eliminar resguardos ante eliminación destructiva solo por reducir pasos, evaluando consecuencia y deliberación informada sin prescribir confirmación como regla universal).
  - Nuevo eval 14 (Opciones múltiples: rechazo a la regla de «menos opciones = mejor», jerarquía y disclosure en panel operacional sin ocultar capacidades necesarias).

### Técnico
* `SKILL.md`: Incorporación de principios rectores (*Audit the cost to the task, not the presence of a pattern*, *Friction is a cost to evaluate, not automatically a defect to remove*, *Interaction count is evidence of effort, not a quality score*, *Reduce decision ambiguity, not necessarily the number of choices*, *Ask for a decision when the person has enough information to make it*, *Keep decision-relevant context available where the decision is made*, *Do not make the user remember information the interface already knows when that memory is required to continue the task*, *Automation is helpful when it removes work without hiding consequential decisions*, *A shorter flow is not better if it makes the decision less informed*, *Add feedback when uncertainty has a cost; do not add feedback as decoration*, *Severity describes impact; priority also considers exposure, reversibility, scope and evidence*, *Operational simplicity means less work, not necessarily less information*, *A business outcome does not replace user-task evidence*, *Device or viewport does not prove user intent*, *Observe the failure; label the hypothesized cause as inference until verified*, *A convention is supporting context, not proof of a problem*), sección `Evaluar costo a la tarea`, y nuevos anti-patrones.
* `references/audit-criteria.md`: Tres nuevas secciones especializadas (`Fricción y protección`, `Contexto y memoria`, `Automatización y control`), y fortalecimiento de Acciones y decisiones, Feedback, Errores y recuperación, Confirmaciones, Acciones destructivas, Formularios, Eficiencia, CRM operacional, E-commerce, Sitios comerciales y Móvil.
* `references/site-scale.md`: Criterio de selección de representantes por tareas y riesgo, distinción de causas sistémicas (UI, lógica, reglas) y principio de medición (*Measurement is evidence; it is not the UX judgment itself*).
* `evals/evals.json`: Ampliación de 12 a 14 evals validados (IDs 1-14).
* `VERSION`: bump `0.1.0` → `0.2.0` (MINOR).

## [tailwind-hygiene-v0.2.0] - 2026-09-20

### Producto
* **Preservación del contrato de estilos más allá del snapshot estático**: *Equivalent CSS in one snapshot is not enough; preserve the styling contract*. Normalizar Tailwind significa expresar la misma decisión de forma más clara y coherente sin cambiar su resultado visual, semántica, theming, estados, extensibilidad ni contrato de overrides. *Normalize expression, not meaning*.
* **Equivalencia multidimensional**: *Same pixels in one state do not automatically mean equivalent styling*. La equivalencia no es únicamente numérica o de render estático en reposo: deben preservarse valor computado, propiedad afectada, breakpoint, estado, theme, selector/variante, variable semántica, comportamiento en runtime, precedencia, capacidad de override y contrato con primitives y consumidores.
* **Equivalencia de rol vs equivalencia de valor**: *Value equivalence does not prove role equivalence*. Que un color `#ffffff` coincida con `bg-surface` en light mode no autoriza una sustitución indiscriminada si `surface` muta en dark mode/tenant, o si el hex representa logos, marcas de terceros, canvas de exportación o excepciones deliberadas. La normalización exige tres condiciones concurrentes: valor equivalente, rol equivalente y comportamiento dinámico equivalente.
* **Preservación de referencias dinámicas y contratos vivos**: *Do not replace a live semantic reference with a snapshot of its current value*. Prohibición de congelar referencias dinámicas como `bg-[var(--surface)]` en valores hardcodeados (`bg-white`); solo se admite normalizar a utilidades semánticas (`bg-surface`) cuando referencien efectivamente el mismo contrato y rol en runtime.
* **Límites de la API de estilos y `@theme`**: *Exposing a value through the theme changes the styling API of the project; do not do it merely to remove brackets*. `@theme` no es simplemente una sintaxis decorativa de `:root`. Se prohíbe promover variables de aplicación a tokens de theme únicamente para evitar corchetes arbitrarios sin una decisión de diseño previa.
* **Canonicalización legible vs la expresión más corta**: *Prefer the clearest equivalent expression, not mechanically the shortest one*. Menos caracteres o menos clases no implican mayor claridad ni corrección. Se preserva la expresión que comunique explícitamente la intención del diseño (como responsabilidades independientes).
* **Independencia de ejes y contrato de overrides**: *A cleanup must preserve not only the default style, but also the component's supported override behavior*. En componentes reutilizables, preservar declaraciones por eje (como `px-4 py-3`) cuando los consumidores dependan de sobrescribir `px` o `py` de forma aislada sin que `tailwind-merge` suprima el eje complementario.
* **Semántica de overrides con `className` público**: *Preserve override semantics, not only base render*. En componentes que combinan clases base con `props.className` vía `cn`, `clsx` o `tailwind-merge`, la normalización debe verificar estilo por defecto, consumer override relevante, variantes + override y estados activos, garantizando que `props.className` conserve su precedencia.
* **Clases aparentemente redundantes y fallbacks**: *Redundant in one resolved state is not necessarily redundant in the styling contract*. Respeto a fallbacks deliberados (`grid block md:grid`, `bg-surface dark:bg-surface-dark`) y composiciones condicionales que no participan en una captura estática pero protegen la resiliencia del layout.
* **Normalización contextual**: *Prove equivalence where the rule actually participates*. La equivalencia debe comprobarse en el contexto donde la regla realmente participa (`hover:`, `focus-visible:`, `disabled:`, `dark:`, `group:`, `peer:`, `data:`, `aria:`, contenedor y breakpoints), no en el estado en reposo.
* **Preservación del orden de variantes**: *Do not normalize variant order from memory. Use the installed version and generated behavior*. Prohibición de reordenar cadenas de variantes por memoria, gusto personal o alfabetización; respeto estricto al CSS generado y a las herramientas oficiales de formateo instaladas.
* **Rechazo de DRY artificial en cadenas de clases**: *Tailwind hygiene is not DRY-by-string* y *Reducing repeated text is not enough reason to introduce a styling abstraction*. Se prohíbe crear constantes de clases, directivas `@apply`, `cva` o microcomponentes solo para evitar repetición textual. La coincidencia accidental entre componentes independientes debe permanecer duplicada.
* **Arbitrary values según tipo**: Distinción estricta entre relaciones específicas legítimas (conservar), utilidades del sistema exactamente equivalentes con el mismo rol (normalizar) y valores repetidos fuera de escala (derivar a `visual-foundation` sin inventar tokens).
* **Diferenciación entre limpieza y reparación funcional**: *Fixing missing generated CSS is a functional/visual repair, not invisible hygiene*. Corregir clases interpoladas dinámicas que antes no generaban CSS en el build altera el render y constituye un arreglo funcional o visual que debe separarse y derivarse.
* **Tratamiento real de `tailwind-merge`**: Consideración de `tailwind-merge` como capa técnica independiente con versión, configuración y grupos de conflicto propios, sin asumir resolución automática sobre utilidades personalizadas.
* **Interop sin supremacía de Tailwind**: *Hygiene follows the project's styling architecture; it does not replace it*. Coexistencia respetuosa con CSS Modules, CSS global e inline styles sin intentar migrar hojas externas a Tailwind.
* **No gobernanza por frecuencia estadística**: Rechazo a declarar estándares visuales por simple mayoría numérica (80% vs 20%).

### Operación
* **Criterios de validación multidimensional**: Protocolo para verificar render base, overrides de consumidores, variantes activas, temas y estados sin generar matrices exhaustivas innecesarias, limitándose al alcance afectado.
* **Suite de evaluación ampliada a 14 evals**:
  - Ajuste en eval 1 (confirmación en proyecto real sin sospecha infinita ante equivalencias claras).
  - Ajuste en eval 9 (preservación de variables dinámicas vivas frente a snapshots congelados).
  - Nuevo eval 13 (rechazo a sustitución global de `#ffffff` por `bg-surface` sin equivalencia de rol semántico).
  - Nuevo eval 14 (preservación del contrato de overrides, precedencia de `props.className` e independencia de ejes en componentes públicos con `cn`/`tailwind-merge`).

### Técnico
* `SKILL.md`: Incorporación de principios rectores (*Equivalent CSS in one snapshot is not enough; preserve the styling contract*, *Normalize expression, not meaning*, *Value equivalence does not prove role equivalence*, *Prefer the clearest equivalent expression, not mechanically the shortest one*, *Preserve override semantics, not only base render*, *Tailwind hygiene is not DRY-by-string*), fronteras operativas y dimensiones de equivalencia.
* `references/tailwind-normalization.md`: Nuevas secciones especializadas de `Equivalencia semántica` y `Contrato de overrides`; fortalecimiento de Spacing (ejes), Color (rol y dinámicas), Duplicados (fallbacks), Variantes de estado (contexto activo y no reordenar de memoria), CSS variables (no congelar), Helpers y `tailwind-merge` (config real), Generación dinámica (reparación vs higiene), `@theme` (API de estilos), Interop y Sincronización.
* `evals/evals.json`: Suite de evaluación ampliada de 12 a 14 escenarios (IDs 1-14).
* `VERSION`: bump `0.1.0` → `0.2.0` (MINOR).

## [component-architecture-v0.2.0] - 2026-09-20

### Producto
* **Compartir el invariante, no toda semejanza**: *Share the invariant, not every similarity*. Dos implementaciones pueden compartir superficie, encabezado, tratamiento de acciones o selección sin tener que convertirse en un único componente de dominio (`CustomerSummary` e `InvoiceSummary` comparten `SummarySurface` y `SummaryHeader` sin forzar `<EntitySummary type="customer|invoice" />`). La abstracción correcta vive con frecuencia por debajo de la similitud visual.
* **Prueba inversa de evolución independiente**: *Reuse is valuable when consumers share a reason to change, not merely a shape*. A la pregunta directa de si deben cambiar juntos se añade la prueba inversa: si un consumidor necesita cambiar mañana por una razón propia de su dominio, ¿los demás deberían permanecer intactos? Si la respuesta es sí y el componente compartido obligaría a modificarlos a todos, la abstracción acopla dominios independientes.
* **Evaluación del acoplamiento creado por la abstracción**: *Do not trade duplication for unrelated change coupling*. Evitar sustituir líneas repetidas por acoplamiento de cambios no relacionados (donde un cambio en facturación obligue a tocar un componente compartido y revalidar clientes, órdenes o administración).
* **Abstracción mínima suficiente**: *Prefer the smallest shared responsibility that removes the real source of drift*. Extraer únicamente la parte común que realmente elimina la fuente de inconsistencia, manteniendo los componentes de dominio separados con contrato propio.
* **Variantes reales vs producto cartesiano**: *Do not expose combinations the product does not actually support*. Sustitución de combinaciones independientes de booleanos y props que generan decenas de estados imposibles por variantes semánticas y modos estructurales reales (`variant="summary"`, `variant="featured"`), o separación en componentes distintos.
* **APIs que expresan contratos válidos**: *The component API should make valid usage easy and contradictory usage difficult*. Diseño de APIs que prevengan combinaciones contradictorias (como `imagePosition` sin `image`, o `loading`, `error` y `data` simultáneos desalineados) sin caer en type-golf.
* **Ownership del estado y fuentes de verdad**: *Put state at the lowest level that owns the decision, not automatically inside the reusable component*. Estado local al componente solo cuando no requiere coordinación externa; estado en el consumidor cuando participa en URL, filtros, formulario, store o coordinación global. Se evita duplicar fuentes de verdad (`internalState` + prop de valor + `useEffect` de sincronización).
* **Escape hatches controlados**: *An escape hatch should handle exceptions, not become the primary API*. `className`, `children`, slots y render props como mecanismos legítimos para excepciones, no como vía rutinaria para anular el contrato del componente compartido. La composición no debe ocultar diferencias reales detrás de un `children` arbitrario sin decisión de diseño.
* **Dirección de dependencias entre capas**: *Shared lower-level components should not acquire feature knowledge merely to increase reuse*. Los componentes compartidos de nivel inferior no deben importar tipos, hooks ni reglas de features superiores para acomodar excepciones.
* **Preservación de límites técnicos y de runtime**: *Do not widen the runtime or dependency boundary for every consumer because one variant needs more capability*. No forzar a todos los consumidores a pagar el coste de dependencias pesadas (charts, editores, mapas, date pickers complejos) ni alterar fronteras de runtime (como server a client components) porque una sola variante lo requiera.
* **Wrappers sobre primitives con decisión real**: *A wrapper should add product decisions without unnecessarily amputating the underlying capability*. Aportar decisiones de producto (estructura, defaults, variantes, tratamiento) sin indirection vacía y sin amputar capacidades del primitive existente que los consumidores legítimos necesitan.
* **Accesibilidad y semántica en el contrato**: Preservación de semántica nativa (`<button>` vs `<div>`), navegación por teclado, focus management y atributos `aria-*`, delegando en los primitives accesibles del proyecto.
* **Nivel más estrecho de abstracción y blast radius**: *Place the abstraction at the narrowest level that matches its real responsibility*. Evitar promover componentes a globales por prestigio arquitectónico cuando su alcance real es local o de feature, protegiendo el blast radius de validación.
* **Migración incremental consumidor por consumidor**: Validación contextual de cada consumidor (a11y, estados, responsive, datos extremos) antes de avanzar al siguiente. No legitimar accidentalidades históricas como variantes cuando la fuente de verdad demuestra deriva.

### Operación
* **Validación contextual de migración**: Procedimiento paso a paso para migrar consumidores del alcance, comparando render y comportamiento funcional antes y después, deteniendo la migración ante excepciones que contradigan la abstracción.
* **Suite de evaluación ampliada a 14 evals**: Fortalecimiento de eval 6 (evitar productos cartesianos y modos estructurales vs booleanos acumulados); adición de eval 13 (similitud visual que no justifica componente de dominio acoplado) y eval 14 (preservación de límites técnicos y runtime sin cargar dependencias pesadas a consumidores simples).

### Técnico
* `SKILL.md`: Incorporación de principios rectores de compartir el invariante, prueba inversa de cambio independiente, abstracción mínima suficiente, variantes vs producto cartesiano, ownership de estado, escape hatches, dirección de dependencias, límites técnicos/runtime y wrappers sobre primitives.
* `references/component-boundaries.md`: Nuevas secciones especializadas de `Acoplamiento entre consumidores` y `Límites técnicos y dependencias`; fortalecimiento de Responsabilidad y cohesión, Repetición o coincidencia, Composición, Variantes, Controlled/uncontrolled, Presentación y comportamiento, Local/feature/global, Wrappers sobre primitives, Señales de mega-componente y Migración de consumidores.
* `evals/evals.json`: Suite de evaluación ampliada de 12 a 14 escenarios (IDs 1-14).
* `VERSION`: bump `0.1.0` → `0.2.0` (MINOR).

## [adaptive-layout-v0.2.0] - 2026-09-20

### Producto
* **Preservación de tarea y capacidad vs presencia literal**: *Preserve the task and capability, not the original arrangement*. Preservar una capacidad no exige conservar su posición literal, su representación gráfica idéntica ni su visibilidad permanente. *Preserve what the user must still be able to understand or do; adapt how and when it is presented*.
* **Ocultamiento legítimo vs pérdida funcional**: `display:none` no es intrínsecamente un defecto: es legítimo para elementos puramente decorativos, redundancias o elementos secundarios accesibles por otra vía. El fallo adaptativo ocurre cuando se oculta una capacidad necesaria sin ofrecer una vía de acceso equivalente. *Hiding presentation is acceptable; hiding required capability without an equivalent path is not*.
* **Clasificación contextual de qué debe sobrevivir**: Herramienta interna de decisión para distinguir capacidad funcional (debe seguir disponible), información necesaria (debe seguir recuperable), contexto (no debe volver ambigua la tarea), apoyo visual (según su rol) y decoración (legítimamente reducible u omitible).
* **Evaluación de media e imágenes según rol**: *Preserve the visual role when the role matters; do not preserve an asset merely because it existed on desktop*. Sustitución del dogma de presencia obligatoria por evaluación de rol: si es estructural/evidencia, se preserva el rol mediante crop, aspect ratio, punto focal, escala o reordenamiento; si es meramente decorativa, puede reducirse o suprimirse.
* **Acción primaria por prioridad y accesibilidad vs visibilidad permanente**: *Preserve action priority and reachability, not a universal physical position*. Descubribilidad y relación clara con el punto de decisión sin imponer una posición física fija universal en todo momento.
* **Viewport como restricción de espacio, no inferencia de intención**: *A viewport width does not tell you why the user is there*. Se rechaza inferir contexto, nivel de usuario o que "mobile necesita menos información" únicamente por el ancho disponible.
* **Separación entre restricción de layout y modalidad de entrada**: *Layout constraints and input modality are related in practice, but one does not prove the other*. No transformar automáticamente hover a tap ni tooltips a modales solo por ancho.
* **Continuidad de estado entre representaciones**: *Responsive adaptation must preserve meaningful state when the representation changes*. Al alternar entre panel y drawer, tabla y resumen/detalle, o master/detail y dos pasos, se preservan filtros activos, búsqueda, selección, pestaña activa, borradores en edición y entidad abierta.
* **Fuente única de estado**: *Different presentations may exist; duplicated product logic should not*. Se descarta duplicar componentes con estados independientes desincronizados (`<DesktopFilters />` vs `<MobileFilters />`).
* **Viewport breakpoint vs container constraint**: *Respond to the constraint that actually changes*. Viewport para shell y navegación global; restricciones de contenedor para componentes modulares en contextos variables.
* **Disclosure adaptativo deliberado**: *Adaptive disclosure trades space for access cost; make that trade deliberately*. Evaluación del costo de interacción al mover controles a menús, protegiendo las acciones de alta frecuencia.
* **Reutilización de primitives existentes**: *Responsive adaptation does not justify rebuilding capabilities the project already has*. Prioridad al uso de primitives de drawer, sheet, dialog, tabla responsiva y librerías de gráficos del proyecto antes de soluciones ad-hoc.

### Operación
* **Validación de transiciones sobre etiquetas de catálogo**: *Validate transitions, not device labels*. Comprobación de puntos reales de wrapping y cambio de representación, verificando continuidad de estado y comportamiento con variabilidad real de contenido (textos largos, cifras grandes, estados dinámicos).
* **Suite de evaluación ampliada a 14 evals**: Ajuste en eval 6 (distinción de display:none vs pérdida de acceso) y eval 8 (evaluación de imagen por rol); adición de eval 13 (rechazo de inferencias de intención/modalidad por viewport de 600px) y eval 14 (continuidad de estado en master/detail y filtros).

### Técnico
* `SKILL.md`: Incorporación de principios rectores de preservación de tarea/capacidad, viewport como restricción de espacio, clasificación contextual, estado continuo, fuente única de verdad, criterio viewport vs container, trade-off de disclosure y validación de transiciones.
* `references/adaptive-patterns.md`: Ajuste en secciones de Acciones, Grids, Master/Detail, Filtros, Modales e Imágenes y media con enfoque en rol, accesibilidad y continuidad de estado.
* `evals/evals.json`: Suite ampliada de 12 a 14 evals (IDs 1-14).
* `VERSION`: bump `0.1.0` → `0.2.0` (MINOR).

## [0.2.1] - 2026-09-20

### Operación
* **Eliminación de etiquetas teóricas de UX en skills visuales (*Teach the behavior, not the theory label*)**: Sustitución del vocabulario explícito de leyes de UX y nombres de autores (Fitts, Hick, Von Restorff, etc.) en `interface-craft`, `visual-consistency`, `visual-foundation`, sus referencias y criterios de evaluación por principios observables y decisiones propias del sistema de skills (facilidad de alcanzar y activar acciones, competencia entre opciones simultáneas, énfasis como recurso escaso, relación por proximidad), evitando que los agentes reciten citas o marcos teóricos abstractos en sus respuestas.
* **Preservación íntegra de criterios de evaluación**: Mantenimiento exacto de los escenarios, decisiones esperadas y cobertura de evals (14 en `interface-craft`, 14 en `visual-consistency` y 10 en `visual-foundation`) sin sesgo teórico.

### Técnico
* Refactor editorial de directrices y límites en `SKILL.md`, `references/craft-criteria.md` y `references/visual-review-criteria.md` para describir relaciones visuales concretas y defectos perceptibles en lugar de incumplimientos de leyes teóricas.

## [visual-foundation-v0.2.0] - 2026-09-19

### Producto
* **Foundation mínima suficiente, no exhaustiva**: Document the smallest set of visual rules that is sufficient to make future decisions consistent. Se establece la pregunta filtro antes de registrar una regla: *¿Una persona o agente necesitará esta decisión para construir correctamente otra interfaz?* Do not turn local implementation detail into global visual law.
* **Regla semántica vs mapeo técnico**: Separación estricta entre intención semántica / rol (foundation) y mapeo técnico actual (implementación). Semantic intent should survive implementation changes, permitiendo que el proyecto evolucione en tooling o sintaxis sin perder la decisión visual.
* **Roles y relaciones antes que catálogo de valores**: Preferencia por roles funcionales (`PageTitle`, `SectionHeading`, `Body`, `Meta`, `PrimaryAction`, `Surface`, `ControlGap`, `SectionGap`) y relaciones de ritmo (`distancia interna < distancia bloques < distancia secciones`) sobre listas de números crudos. Foundation should preserve the relationship that matters, not only the value that happened to implement it.
* **Derivado por consistencia funcional, no mayoría estadística**: Frecuencia es evidencia, no autoridad: repeated value + repeated role + coherent visual function is stronger evidence than frequency alone. No promover valores a regla solo por repetición sin coherencia de rol y contexto.
* **Reducción de variantes accidentales**: A design system should reduce accidental variation, not give every accident a name. Se rechaza legitimar deriva de valores cercanos (ej. radius 6/8/10/12/16) inventando escalas artificiales; se documentan solo las justificadas por rol.
* **Excepciones acotadas y explícitas**: Admisión de excepciones locales deliberadas (ej. tablas operacionales densas) con ámbito, regla modificada y razón funcional, sin convertirlas en reglas globales ni catalogar particularidades aisladas.
* **Regla activa vs historial**: History preserves decisions; it must not compete with the active rule. La regla vigente es única y no compite con decisiones anteriores (superseded), las cuales se trasladan al historial de cambios.
* **Incertidumbre localizada**: Uncertainty should remain local to the decision it affects. Un pendiente de validación bloquea exclusivamente la decisión afectada y no suspende áreas resueltas del sistema.
* **Handoff desde `design-directions`**: Promote approved intent into reusable rules, not prototype details into global constraints. Traspaso acotado a invariantes aprobadas transferibles, rechazando layouts o detalles de prototipos.
* **Patrones aprobados y patrones a evitar con evidencia**: Reference the transferable decision, not the incidental pixels of one screen. Los patrones a evitar requieren evidencia concreta y no preferencias estéticas del agente.

### Operación
* **Plantilla como estructura pura sin presets**: `ui-system.template.md` convertida en estructura documental neutral con placeholders (`<...>`), erradicando clases Tailwind prefabricadas, temas ficticios, breakpoints universales y escalas numéricas por defecto.
* **Filtros contra alucinación de defaults**: La plantilla enseña qué tipo de evidencia registrar y qué relación semántica modelar sin sembrar decisiones visuales inventadas que puedan copiarse como reglas del proyecto.
* **Trazabilidad operativa de incertidumbres**: Preguntas respondibles con delimitación de qué decisión bloquean bajo `Pendiente de validar`.
* **Suite de evaluación ampliada y verificada**: 10 escenarios de decisión en `evals/evals.json`, integrando validación contra presets y adopción acrítica en eval 2, y nuevos evals 7 a 10.

### Técnico
* `SKILL.md`: Integración de principios rectores de foundation mínima, roles semánticos, relaciones de ritmo, derivación funcional, excepciones acotadas, handoff desde design-directions, reglas activas vs historial y límites estrictos (sin doctrinas teóricas ni rediseño).
* `assets/templates/ui-system.template.md`: Plantilla convertida en estructura documental sin presets visuales ni valores por defecto prefabricados (eliminando incentivos de completitud artificial y escalas/temas engañosos), estructurando roles antes que valores, mapeo técnico dependiente de evidencia del proyecto, excepciones acotadas y tabla de historial sin ambigüedades.
* `evals/evals.json`: Suite ampliada de 6 a 10 evals, añadiendo eval 7 (frecuencia sin rol común), eval 8 (demasiadas variantes históricas), eval 9 (dirección aprobada transferible), eval 10 (excepción local acotada) y cobertura en eval 2 contra presets de plantilla.
* Versión de la skill incrementada a `0.2.0` (MINOR).

## [design-directions-v0.2.0] - 2026-09-19

### Producto
* **Dirección como hipótesis coherente**: Una dirección no es una colección de decisiones interesantes; las decisiones internas deben reforzarse entre sí apoyando una tesis única.
* **Exploración sobre tensiones reales**: Identificación de la tensión del problema antes de elegir ejes de divergencia, sin forzar binaries rígidos ni dicotomías artificiales.
* **Familiaridad vs diferenciación**: *Familiar interaction patterns and distinctive composition can coexist*. La diferenciación debe ganarse con beneficios perceptibles o funcionales concretos (*Distinctiveness without a benefit is decoration*).
* **Consecuencias perceptibles**: Una dirección debe producir cambios tangibles sobre cómo se entiende, recorre, compara o usa la interfaz, no limitarse a tratamientos de estilo.
* **Diversidad del set vs Falsa diversidad**: Validación de que el conjunto de alternativas expone decisiones reales y no variantes cosméticas de una misma estrategia.
* **Prevención de dirección Frankenstein**: Evitar acumular recursos de distintas direcciones sin tesis común.
* **Supervivencia de la dirección**: Prueba proporcional de supervivencia ante textos largos, ausencia de fotos ideales y estados reales; dependencias declaradas como trade-offs.
* **Recomendación según problema**: Selección basada en adecuación a la tarea, usuario y restricciones, erradicando sesgos por espectacularidad visual y prescindiendo de scores o rankings ponderados artificiales.
* **Handoff de intención**: Traspaso enfocado exclusivamente en invariantes de dirección a `interface-craft` (*Handoff the intent, not the implementation*).

### Operación
* *Coherence test* operativo previo a la entrega: comprobación de que composición, jerarquía, densidad, media e interacción apoyan la tesis explicada en una sola frase.
* *Set diversity test*: verificación de que elegir A en lugar de B cambia una decisión significativa de diseño o producto.
* Recomendaciones condicionadas sin evasión: identificación explícita de ramas pendientes de decisión de negocio sin fabricar condicionales innecesarios cuando hay información suficiente.
* Suite de evaluación ampliada y verificada: 14 escenarios de decisión en `evals/evals.json`, integrando eval 13 (originalidad vs familiaridad) y eval 14 (dirección Frankenstein).

### Técnico
* `SKILL.md`: 8 inserciones contractuales estratégicas (hipótesis coherente, consecuencias, familiaridad, set diversity, supervivencia, workflow con tensiones, handoff de invariantes y recomendación).
* `references/direction-criteria.md`: 7 secciones nuevas + 3 fortalecidas (tensiones reales, coherencia interna, consecuencias perceptibles, familiaridad vs diferenciación, diversidad del set, supervivencia, handoff, referencias transferibles, igualdad de evidencia y recomendación).
* Versión de la skill incrementada a `0.2.0` (MINOR).

## [visual-consistency-v0.2.0] - 2026-09-19

### Producto
* Enfoque centrado en relaciones perceptuales antes que mediciones numéricas: las diferencias microscópicas de píxeles o tokens (ej. padding de 23px vs 24px) no constituyen un defecto visible per se; en contraste, agrupaciones cruzadas o metadata con igual peso que el dato central representan inconsistencias severas aunque usen tokens válidos.
* Principios rectores explícitos: *Visual consistency is consistency of intent and role, not mechanical equality of values*, *Review relationships before measurements*, *A numerical difference matters when it creates, hides or contradicts a perceptual relationship*, *Preserve visual intent before chasing pixel equality*, *If mathematically aligned looks visually misaligned, the rendered result wins* y *Frequency is evidence, not authority*.
* Criterio de proximidad vs superficies: comprobación de si la proximidad y alineación ya comunican la relación antes de admitir cards, bordes o fondos redundantes; justificación de superficies por unidad interactiva, estado, contexto o elevación sin concluir dogmáticamente "card = defecto".
* Semejanza funcional y consistencia por rol: diferenciación estricta entre *Deriva* (mismo rol, distinto tratamiento), *Diferencia válida* (distinto rol, distinto tratamiento) y *Problema semántico visual* (distinto rol, tratamiento idéntico que oculta la distinción).
* Énfasis como recurso escaso: atención al tratamiento distintivo excesivo sin la restricción dogmática de "solo un elemento destacado", evaluando si el destaque coincide con lo que realmente demanda atención.
* Paridad visual sobre pixel equality: preservación de la intención visual rectora frente a mockups sobre la igualdad exacta de píxeles, evaluando si la decisión de diseño que hacía funcionar la referencia sobrevivió al implementarse.

### Operación
* Lentes perceptuales acotados y sin recitar teoría: integración de proximidad, semejanza, región común y distinción de énfasis como herramientas analíticas de relaciones, excluyendo heurísticas de interacción ajenas y prohibiendo nombres de doctrinas o leyes en la salida para describir defectos perceptuales concretos.
* Normalización previa de condiciones de comparación: regla *Normalize what can materially change the visual result before attributing the difference to inconsistency* para contrastar viewports (ej. 1440px vs 1280px), DPR, zoom, estado y datos antes de declarar discrepancias de layout o container, marcando aspectos inciertos como `No verificado`.
* Frecuencia como evidencia, no autoridad (*Frequency is evidence, not authority*): la mayoría numérica no prevalece sobre la referencia aprobada ni sobre `ui-system.md`.
* Clasificación de desviaciones: orientación ágil en *Local* (`interface-craft`), *Repetida* (`component-architecture`) y *Sistémica* (`visual-foundation`).
* Formato de entrega articulado: cada hallazgo comunica qué se ve en el render → qué relación se rompe → dirección de corrección (sin código CSS ni rediseños).
* Suite de evaluación ampliada y verificada: 14 escenarios de decisión en `evals/evals.json` que validan comparación con distinto viewport, frecuencia vs autoridad ante ui-system y mockup, igualdad de tokens con agrupación perceptual rota, y diferencias legítimas de elevación y radius justificadas por rol.

### Técnico
* Alineación óptica sobre igualdad matemática: principio *If mathematically aligned looks visually misaligned, the rendered result wins*, prohibiendo inferir desalineaciones desde código sin ver el render.
* Spacing como relación conceptual: aplicación de la regla `distancia interna < distancia entre grupos < distancia entre secciones` evitando el *pixel nudging* arbitrario.
* Consistencia tipográfica por rol: distinción perceptible entre niveles y erradicación de micro-nudges cosméticos para disimular jerarquías no resueltas.
* Versión de la skill incrementada a `0.2.0` (MINOR).

## [interface-craft-v0.2.0] - 2026-09-19

### Producto
* Calidad y diversidad en decisiones de interfaz: erradicación de interfaces genéricas, simetría forzada y layouts tipo plantilla sin justificación funcional.
* Principio rector explícito: las decisiones visuales se justifican por el contenido, la tarea y el producto, nunca por ser el patrón más fácil o predecible de generar.
* Agrupación perceptual sobre contenedores (*Grouping does not imply containers*): prioridad a proximidad, alineación, jerarquía, ritmo y tipografía antes de encapsular elementos en cards, bordes o paneles redundantes.
* Énfasis como recurso escaso: el tratamiento visual distintivo se gestiona intencionalmente para dirigir la atención sin sobrecargar la pantalla ni forzar artificialmente un único destacado.
* Semejanza funcional: equivalencia visual restringida a elementos con la misma función, evitando que controles primarios, secundarios, destructivos o informativos compartan estilos confusos.
* Validación visual orientada a la intención: comprobación de la experiencia renderizada centrada en verificar que la intención de diseño (dominancia, agrupaciones naturales, densidad adecuada y facilidad de adquisición) sea inmediatamente comprensible.

### Operación
* Principios de percepción e interacción integrados como herramientas de decisión contextuales y no como checklists dogmáticos o prescripciones rígidas (*Use perception and interaction principles as decision tools, never as a checklist*).
* Genericity test contextual antes de implementar: comprobación reflexiva (*«Si reemplazo el contenido por el de otro producto distinto, ¿esta composición seguiría funcionando prácticamente igual?»*) para diagnosticar composiciones genéricas sin descalificar patrones familiares cuando resuelven la tarea.
* Prominencia y facilidad de alcanzar y activar acciones: evaluación del target interactivo completo, clearance y proximidad al contexto de decisión sin requerir precisión innecesaria de puntero ni imponer ubicaciones físicas universales.
* Reducción de competencia de decisiones simultáneas: priorización por frecuencia, consecuencia e intención del usuario sin preasignar destinos rígidos ni ocultar operaciones habituales.
* Suite de evaluación ampliada y verificada: 14 escenarios de decisión en `evals/evals.json` que validan descarte de cards innecesarias, mitigación de toolbars sobrecargadas, resolución de acciones difíciles de adquirir y jerarquización de dashboards con KPIs competitivos.

### Técnico
* Jerarquía tipográfica por roles intencionales: sustitución de micro-ajustes arbitrarios (`font-weight`, ligeros incrementos de tamaño) por contrastes estructurales de posición, escala y peso según el rol funcional del texto.
* Spacing como relación conceptual: aplicación de la regla `distancia interna < distancia entre grupos < distancia entre secciones` evitando el *pixel nudging* arbitrario.
* Criterios estrictos de build-vs-buy para componentes complejos: directrices para adoptar librerías mantenidas en visualizaciones de datos avanzadas (con ejes, escalas y tooltips dinámicos), tablas con ordenamiento/paginación y primitivas accesibles (combobox, modales, portales), delimitando el alcance para prohibir rediseños o migraciones transversales no autorizadas.
* Versión de la skill incrementada a `0.2.0` (MINOR).

## [engineering-workflow-v2.0.0] - 2026-09-18

### Producto
* Evolución integral de `engineering-workflow` hacia una política de routing **runtime-agnostic, capability-aware y no bloqueante** (*Task risk controls validation depth. Runtime capability influences execution strategy, but never becomes ceremony or an artificial blocker*): eliminación de la burocracia de selección de motor y de los puntos de control bloqueantes en el flujo de desarrollo.
* Comportamiento ante capacidad desconocida: *Unknown runtime capability is not a failure state*. Desconocer el modelo en ejecución no detiene el workflow ni infiere desajuste; la competencia y calidad del cambio se demuestran con evidencia técnica y validación proporcional.
* Modos y salidas limpias: salida determinista y concisa para modo revisión (`MERGE` o `NO MERGE`) y eliminación de líneas ceremoniales de reporte de motor en respuestas habituales.

### Operación
* Separación estricta y ortogonal entre **Riesgo** (`LOW / MEDIUM / HIGH / CRITICAL`, que determina la profundidad de validación, rigor de pruebas, atención a seguridad/datos y rollback) y **Capacidad** (`ALTO / MEDIO / BAJO`, orientación conceptual interna para estructurar razonamiento o delegar). Los cambios HIGH/CRITICAL no se bloquean esperando un modelo ALTO, sino que exigen pruebas y evidencias exhaustivas de sus invariantes.
* La Fase 10 separa los hallazgos que bloquean integración de los pendientes documentales que no la bloquean: CI fallida, defecto reproducible, riesgos de seguridad/datos, migración destructiva sin rollback, instrucción explícita incumplida y falta de autorización siguen bloqueando; estado documental, conteos, changelog, descripción del PR y documentación no conductual pasan a `READY TO MERGE` con pendiente anotado.
* Continuaciones de desarrollo acotadas estrictamente al delta y en la misma branch/PR, con máximo dos rondas de corrección acumuladas y prohibición de ampliar criterios de aceptación sin defecto demostrado.
* Estrategia de recuperación tras dos intentos fallidos desacoplada del modelo y sin obligación dogmática de reiniciar contexto: ante dos fallos en la misma subtarea, se prohíbe repetir el mismo enfoque ciego y se exige revisar evidencia y supuestos causales para cambiar de estrategia.
* Proporcionalidad real: el riesgo escala la profundidad de validación, no la ceremonia de implementación. Conserva el alcance controlado y dependencias justificadas sin impedir usar las herramientas estándar y mantenidas del dominio.
* Compatibilidad con ramas principales no llamadas `main`: soporte explícito para la rama predeterminada o default del repositorio (`main`, `master`, etc.) en todas las directivas y scripts del flujo.

### Técnico
* Desacoplamiento total de subagentes y tareas concurrentes respecto de herramientas propietarias (`Agent tool`) o parámetros específicos de llamada (`model:`). El paralelismo es una optimización opcional para dominios independientes; el workflow es 100% operativo con un único agente.
* Eliminación de la tabla estática fechada de modelos (Opus, Sonnet, Haiku) en `references/engine-routing.md` en favor de perfiles conceptuales dinámicos.
* Definition of Done exige inventario de paridad inspeccionado desde el origen para migraciones, ports y reimplementaciones.
* Incorporación de la suite de 14 evaluaciones orientadas a decisiones en `skills/engineering-workflow/evals/evals.json`.
* Versión de la skill incrementada a `2.0.0` (MAJOR).

## [tech-cleanup-v2.0.0] - 2026-09-18

### Producto
* Evolución integral de `tech-cleanup` hacia un modelo **evidence-first, stack-aware y proporcional** (*Prove unused before deleting. Absence of a direct reference is evidence, not proof*): la comprobación rigurosa de desuso real prima sobre supuestos estáticos o checklists dogmáticos.
* Dos modos principales de interacción:
  - `AUDIT`: estrictamente de solo lectura, analiza y clasifica candidatos entregando el informe en la conversación sin alterar el working tree ni generar archivos no solicitados en disco.
  - `AUDIT + EXECUTE SAFE`: activado por solicitudes directas de limpieza (*"limpia el proyecto"*, *"elimina lo que no se usa"*), autoriza a diagnosticar y ejecutar directamente las eliminaciones de Categoría A claramente seguras sin requerir confirmaciones redundantes.
* Persistencia documental en `docs/tech-cleanup/audit-AAAA-MM-DD.md` bajo demanda: opcional y generada solo cuando el usuario lo solicita explícitamente o el flujo acordado lo requiere.

### Operación
* Eliminación de las 5 etapas fijas secuenciales obligatorias y la fragmentación ceremonial en múltiples Pull Requests. Adopción de **lotes coherentes, autónomos y reversibles** (*Coherent and reversible batches > fixed cleanup stages*).
* Desacoplamiento del modo multiagente: optimización opcional para repositorios extensos, garantizando que el modo de agente único con auto-revisión crítica sea 100% válido y autosuficiente.
* Delimitación nítida de la frontera con `marcozen` en la guía de selección: se diferencian por su objeto de análisis (salud transversal y gobernanza para MarcoZen vs investigación de desuso y poda segura para Tech Cleanup), sin que Tech Cleanup requiera una auditoría previa de MarcoZen para operar.

### Técnico
* Analizadores especializados (`Knip` para JS/TS moderno, `depcheck` como fallback o herramientas nativas del stack) tratados como evidencia analítica y nunca como oráculo de borrado automático. Se prohíbe la descarga o instalación automática de herramientas para la auditoría (`npx --no-install`), registrando la comprobación como no realizada si no existen localmente y sin alterar el manifest ni el lockfile.
* Detección y protección stack-aware de convenciones de framework: file-based routing (`page`, `layout`, `loading`, `error`, `not-found`, `opengraph-image`, `sitemap`, `robots`), imports dinámicos y diferidos (`React.lazy()`, `dynamic()`, `import()`), dependencias de tooling/CI/peer y assets dinámicos con template literals (`/images/${slug}.webp`).
* Delegación de la disciplina Git a `engineering-workflow` o al estándar del repositorio, sin prescribir convenciones rígidas ni asumir nombres fijos de rama principal.
* Corrección terminológica rigurosa: calificar como inactivo código realmente en uso se define como falso positivo de código muerto.
* Incorporación de la suite de 14 evaluaciones en `skills/tech-cleanup/evals/evals.json`.
* Versión de la skill incrementada a `2.0.0` (MAJOR).

## [marcozen-v2.0.0] - 2026-09-17

### Producto
* Evolución integral de `marcozen` hacia un modelo **evidence-first, modular y proporcional al proyecto** (*Evidence and impact > checklist completion*): la evidencia concreta e impacto real mandan sobre el cumplimiento ciego de checklists.
* Comportamiento por defecto estrictamente de **solo lectura**: no genera archivos ni carpetas `docs/marcozen/...` en el repositorio sin solicitud o autorización previa expresa; los hallazgos se entregan directamente en el contexto conversacional.
* Clasificación modular de dominios (`Aplicable — crítico`, `Aplicable — normal`, `Contextual`, `N/A`, `No verificado`): los dominios no pertinentes al tipo de proyecto (`N/A`) no penalizan ni se computan como defectos.
* Puntaje cuantitativo `/100` secundario y opcional: reservado para cuando el usuario lo solicita explícitamente o para evaluar evolución histórica de un mismo proyecto.

### Operación
* Estados epistemológicos de evidencia rigurosos: `Verificado OK`, `Hallazgo`, `No verificado` y `N/A`. Cuando una comprobación carece de acceso o entorno para verificarse, se declara con honestidad técnica sin emitir falsos positivos.
* Escala de severidad unificada a 4 niveles: `P0 (Bloqueante / Crítico)`, `P1 (Alto)`, `P2 (Medio)` y `P3 (Bajo / Sugerencia)`.
* Pre-producción reestructurada: separación estricta entre requeridos/críticos, contextuales y de optimización. `llms.txt` clasificado explícitamente como optimización P3 y nunca como blocker de release.
* Frontera de remediación delimitada: "audita y corrige" autoriza mejoras seguras y reversibles sin confirmación redundante, pero no autoriza la eliminación destructiva de ramas remotas sin confirmación explícita de inventario.

### Técnico
* Detección y validación dinámica de la rama base/default remota: no asume nombres fijos (`main`, `master`, `develop`), descarta valores inválidos como `(unknown)` y valida la existencia de la referencia remota real con `git show-ref --verify --quiet`, reportando `No verificado` y omitiendo `--merged`/`--no-merged` sobre bases inciertas.
* Criterio de severidad basado en evidencia e impacto real: `.env` versionado exige inspección prioritaria pero solo es P0 si contiene secretos comprometidos; tests rotos y CVEs evaluados según criticidad y runtime; build/deploy reproducible según riesgo sin imponer CI/CD universal; y sitemap ausente distinguido de `robots.txt`.
* Normalización de comandos de mantenimiento y auditoría según el stack real del proyecto (Node, Python, Go, PHP, monorepos), eliminando dependencias dogmáticas de tooling.
* Suite de evaluación expandida a 14 casos en `skills/marcozen/evals/evals.json` que prueban razonamiento, límites, falsos positivos, dominios N/A, severidad P0 y comportamiento de solo lectura.
* Versión de la skill incrementada a `2.0.0` (MAJOR).

## [project-blueprint-v2.0.0] - 2026-09-17

### Producto
* Evolución integral de `project-blueprint` desde un modelo document-driven hacia un modelo decision-driven (*Decision completeness > document completeness*): la completitud, coherencia y trazabilidad de decisiones manda sobre la cantidad de documentos generados.
* Tres modos de operación proporcionales: **Greenfield** (proyectos nuevos o sin arquitectura previa), **Retrofit** (proyectos existentes con evaluación `Actual → Objetivo`, juicio experto de decisiones previas y plan de migración obligatorio cuando hay brecha) y **Decision Patch** (resolución quirúrgica de deltas acotados como auth, PDFs, almacenamiento, integraciones o CMS, sin regenerar todo el blueprint ni provocar limpiezas incidentales).
* Proporcionalidad documental real: eliminación del núcleo obligatorio ciego de 10 archivos. `docs/00-project-blueprint.md` es la fuente canónica de decisiones y los documentos especializados se generan únicamente cuando la complejidad o necesidad real lo justifiquen.

### Operación
* Descubrimiento guiado por impacto: se formulan únicamente preguntas que alteren alcance, arquitectura, seguridad, operación o costo, omitiendo preguntas no aplicables y permitiendo supuestos reversibles en incertidumbres no bloqueantes.
* Architecture Readiness Check proporcional: evaluación de decisiones resueltas, pendientes y riesgos, con soporte para criterios `N/A` y reservando `NOT READY` estrictamente para vacíos bloqueantes reales.
* Inicialización documental proporcional en script `init_blueprint.py` (crea la fuente canónica por defecto con soporte modular `--modular` y `--retrofit` bajo demanda).
* Protocolo de normalización de blueprints heredados en Retrofit: permite consolidar documentación fragmentada de v1.x hacia el nuevo footprint proporcional garantizando cero pérdida de información relevante.

### Técnico
* Matriz de decisiones de arquitectura reestructurada en señales de decisión y criterios analíticos comparativos (Necesidad, Elección, Motivo, Alternativa razonable, Disparador de cambio), descartando recetas universales dogmáticas.
* Estrategia de testing proporcional adaptada a las realidades del stack, riesgo y runtime real del proyecto, eliminando el dogma universal de tooling rígido.
* Separación epistemológica estricta (`Confirmado`, `Recomendado`, `Supuesto`, `Pendiente de validar`): la inferencia de código es evidencia y no requisito; la tecnología instalada no es automáticamente óptima; y las recomendaciones técnicas no son confirmadas sin aceptación.
* Batería de 13 casos de evaluación en `skills/project-blueprint/evals/evals.json` que prueban razonamiento, límites, trade-offs y fronteras de la skill en proyectos L0 a L4.
* Versión de la skill incrementada a `2.0.0` (MAJOR).

## ux-audit-v0.1.0 - 2026-09-11

**`ux-audit` reemplaza a `ux-critic`.** Conserva la profundidad útil para auditar experiencia y
elimina la ceremonia, la rigidez y los solapamientos que hoy pertenecen a la familia visual
especializada. La pregunta central pasa a ser una sola: *¿puede esta persona completar bien esta
tarea, entender lo que ocurre y recuperarse de los problemas, sin fricción, incertidumbre ni
errores evitables?* El total de skills disponibles no aumenta: sigue siendo doce.

`ux-critic` existía antes de que existieran `visual-consistency`, `adaptive-layout` y
`component-architecture`, y por eso auditaba también sistema visual, responsive y componentes
compartidos. Con la familia visual completa, esa superficie dejó de ser profundidad y pasó a ser
duplicación.

### Added

- `ux-audit` 0.1.0: nueva skill instalable, **auditoría profunda de experiencia y de solo
  lectura**. El centro es el recorrido —`persona → objetivo → recorrido → decisiones → feedback →
  resultado`—, no el inventario de pantalla. Audita pantalla, flujo, herramienta o producto
  completo sin modos ceremoniales: el alcance cambia la profundidad, no el método.
- `ux-audit` 0.1.0: **frontera dura con `visual-consistency`**, el cambio más importante respecto
  de `ux-critic`. Spacing, radius, color fuera del sistema, escalas tipográficas, alineaciones,
  sombras, deriva visual entre pantallas y fidelidad a `ui-system.md` **no son suyos** cuando no
  cambian la capacidad de comprender o completar la tarea. Sí lo son cuando el problema visual
  tiene costo UX: *dos acciones parecen igual de primarias* o *el botón destructivo no se
  distingue de uno seguro* son hallazgos de usabilidad; *tres cards con gap distinto* y *38 px
  donde `ui-system.md` dice 40* no lo son.
- `ux-audit` 0.1.0: **contexto sin burocracia.** Desaparece el «sin Fase 0 completa no hay
  auditoría». Se usa primero todo el contexto existente —solicitud, producto, blueprint,
  documentación, la interfaz, el flujo, los datos visibles— y se pregunta solo lo que falte y
  pueda cambiar el juicio: una pregunta corta, o una hipótesis explícita cuando el juicio sigue
  siendo útil sin ella.
- `ux-audit` 0.1.0: **evidencia en tres marcas** —`Verificado` / `Inferido` / `No verificado`—
  sin convertir cada párrafo en una matriz. Cada hallazgo relevante deja claro qué ocurre, dónde
  se observó, qué le cuesta a la persona y por qué importa. El código no es evidencia visual,
  pero sí aporta contexto sobre estados, rutas, flujo, condiciones y componentes compartidos.
- `ux-audit` 0.1.0: **sin render no se bloquea: se ejecuta una `UX risk review`** sobre flujo
  aparente, labels, estructura del formulario, estados contemplados, mensajes y condiciones
  visibles en el código, **rotulada explícitamente** como basada en implementación y sin
  experiencia renderizada verificada. No se afirma qué domina, qué compite o qué ve el usuario
  sin haberlo visto, y no se asigna severidad visual desde el código.
- `ux-audit` 0.1.0: **severidad simple por costo sobre la tarea** —Alta / Media / Baja— y solo
  cuando ayude a priorizar. **Sin scores 0–100, sin puntuar pantallas y sin health score**: un
  número inventado da precisión falsa a un juicio cualitativo. Acabado visual sin costo UX no es
  «Baja»: es `visual-consistency`. Se mantiene la prohibición de inventar métricas de impacto:
  *«este paso agrega fricción antes de la acción principal»* sí, *«eliminarlo aumentará la
  conversión 18%»* no.
- `ux-audit` 0.1.0: **los flujos se auditan como tarea completa**, no como una serie de informes
  por pantalla, siguiendo el recorrido real y buscando pasos sin valor, información pedida dos
  veces, decisiones prematuras, contexto perdido, feedback tardío, errores irreversibles, falta
  de confirmación, loops y dead ends. Sin exigir un mapa de esfuerzo formal.
- `ux-audit` 0.1.0: **productos grandes por muestreo** —tareas → arquetipos → representantes →
  recorridos—, sin cantidad fija de pantallas, sin scripts de barrido y sin inventario obligatorio.
  Separa hallazgos sistémicos de locales, puede rastrear el patrón compartido cuando hay
  evidencia y **declara cobertura**: qué se revisó y qué quedó fuera. Cobertura no es calidad.
- `ux-audit` 0.1.0: **los sistemas operacionales no se juzgan como una landing.** En CRM,
  intranets y herramientas de uso frecuente el costo relevante es el trabajo acumulado por
  sesión. No se recomienda «más aire», «menos información» ni «una acción por pantalla» por
  estética: antes de proponer eliminar información, el orden es jerarquía → agrupación →
  disclosure → densidad.
- `ux-audit` 0.1.0: **una aprobación previa no inmuniza el producto.** Un mockup aprobado o
  `ui-system.md` son fuente de diseño, no prueba de buena UX — pero auditar el efecto sobre la
  persona no autoriza a reabrir la marca ni a rediseñar por gusto.
- `ux-audit` 0.1.0: **diagnostica y deriva, no implementa.** Corrección visual clara a
  `interface-craft`; dirección abierta con varias soluciones estructurales legítimas a
  `design-directions`; ruptura entre tamaños a `adaptive-layout` —sin auditar breakpoints por sí
  mismos—; patrón compartido a `component-architecture` —sin convertirse en revisión de
  arquitectura React—; cambios funcionales a `engineering-workflow`.
- `ux-audit` 0.1.0: `references/audit-criteria.md` con el criterio por área —orientación y
  propósito, navegación e IA, acciones y decisiones, feedback y system status, errores y
  recuperación, confirmaciones, acciones destructivas, estados, formularios, contenido y copy,
  confianza, eficiencia y usuarios frecuentes, CRM e intranets, dashboards, e-commerce, sitios
  comerciales, móvil cuando afecta la tarea y accesibilidad observable—. Cada sección responde
  qué observar, qué cuesta, qué evidencia lo confirma, **qué falsos positivos evitar** y qué
  skill recibe la corrección.
- `ux-audit` 0.1.0: `references/site-scale.md` con el criterio de escala —tareas antes que
  pantallas, arquetipos, representantes, local vs. sistémico, rastreo al patrón compartido,
  cobertura declarada y uso opcional de automatización—. Automatizar puede ayudar; automatizar
  no define qué es una auditoría.
- `ux-audit` 0.1.0: evals iniciales (`evals/evals.json`) sobre calidad de juicio y frontera entre
  skills — CRM con contexto suficiente, problema puramente visual que se deriva, checkout
  end-to-end, auditoría sin render, producto de 40 pantallas, formulario de 18 campos, diseño
  aprobado en Figma, acción que desaparece en móvil, patrón repetido en tres módulos, replanteo
  estructural en pre-producción, hallazgo visual con costo UX que **no** se deriva, y petición de
  score numérico con tabla de 50 heurísticas.

### Removed

- `ux-critic` eliminada del repositorio. El historial de Git conserva su implementación completa
  y las entradas anteriores de este changelog siguen describiendo sus versiones 1.4.0 a 1.11.0.
  No se deja copia archivada, stub deprecado ni alias.
- Ceremonia eliminada intencionalmente en el reemplazo: context intake obligatorio y bloqueante
  con cuestionario completo · niveles de exigencia 1/2/3 · selección de motor ALTO/MEDIO/BAJO ·
  fases rígidas 0–5 · pasada de refutación como fase independiente —se conserva su intención como
  comprobación de evidencia antes de emitir un hallazgo— · `docs/ux-decisions.md` obligatorio y
  su plantilla de decision ledger · informe extenso con capas obligatorias, preguntas incómodas,
  bloque de verificación y plan de corrección en olas · inventario automático obligatorio para
  poder auditar · catálogo prescriptivo de anti-patrones visuales como doctrina · auditoría
  detallada de spacing, color y ritmo como responsabilidad central, que ahora es de
  `visual-consistency`.
- Scripts y plantillas no portados: `scripts/ui_inventory.js`, `scripts/sweep.mjs`,
  `scripts/compare_inventories.py`, `assets/templates/fix-plan.template.md` y
  `assets/templates/ux-decisions.template.md`. El método nuevo no depende de ellos: la medición
  automatizada pasa a ser opcional y ninguna capacidad conservada la exige. `check_version.py` sí
  se mantiene, siguiendo el patrón vigente del repositorio.

### Changed

- `README.md`: `ux-critic` sustituida por `ux-audit` en el flujo, las skills documentadas, el
  versionado, la instalación, la tabla de uso, la estructura del repositorio y la sección de
  seguridad. El total se mantiene en doce skills disponibles porque es un reemplazo, no una
  incorporación, y la diferencia entre `visual-consistency`, `ux-audit` e `interface-craft` queda
  explicada en la propia entrada de la skill.
- `docs/visual-skills-architecture.md`: la contradicción 1 —`ux-critic` cubría sistema visual y
  responsive— deja de administrarse documentalmente y pasa a estar resuelta en el origen: la
  separación es ahora por **tipo de pregunta** y no por profundidad. La contradicción 3 se
  reescribe sobre `ux-audit`. `ux-audit` figura como auditoría especializada **transversal**, no
  como octava skill visual, y desaparece de pendientes. Las siete visuales siguen implementadas y
  sin cambios de contrato.
- Referencias operativas actualizadas de `ux-critic` a `ux-audit` en `visual-consistency`
  (`SKILL.md` y sus evals), `visual-foundation`, `interface-craft`, `adaptive-layout`,
  `component-architecture` y `tailwind-hygiene`. Son sustituciones de nombre y enlace: ninguna
  de esas skills cambia su contrato ni su comportamiento.

## design-directions-v0.1.0 - 2026-09-10

Séptima y última skill de la familia visual definida en `docs/visual-skills-architecture.md`: con
ella la familia queda completa. Responde una sola pregunta: *¿qué caminos visuales distintos son
razonables para resolver este problema, antes de elegir uno y construirlo?* Existe contra dos
fallos simétricos de los agentes —que la primera idea razonable se convierta en «la dirección» sin
que nadie compare nada, y que pedir «opciones» produzca tres versiones del mismo layout con
distinto color presentadas como tres conceptos—.

### Added

- `design-directions` 0.1.0: nueva skill instalable que **explora alternativas visuales realmente
  distintas antes de comprometerse con una, y recomienda cuál tomar**. Explora y compara; **no
  implementa en producción por defecto**. Elegida la dirección, termina: la construcción
  definitiva pasa a `interface-craft`.
- `design-directions` 0.1.0: **regla central de divergencia estructural.** Una dirección debe
  cambiar una decisión perceptible —composición, jerarquía, ritmo, densidad, relación
  contenido/media, navegación o interacción—. Cambiar solo color, radius, sombras, iconos,
  fotografía o tipografía dentro del mismo layout no constituye una dirección: esas variantes se
  agrupan bajo una sola. Queda escrita la prueba de la diferencia falsa —*si mantengo la
  estructura y solo cambio el estilo, ¿siguen siendo la misma interfaz?*— junto con las señales de
  que dos propuestas conducen la mirada, ordenan el contenido y priorizan la evidencia de la misma
  forma. Antes de entregar, una validación de diversidad exige poder describir la diferencia **sin
  hablar de color**.
- `design-directions` 0.1.0: **no explora decisiones ya tomadas.** Comprueba primero si la
  dirección está fijada por la instrucción de la tarea, una referencia aprobada, Brand Master o
  design system, `docs/ui-system.md`, patrones aprobados del producto, documentación necesaria o
  la implementación actual como evidencia. Si una referencia aprobada fija composición,
  tratamiento, jerarquía o carácter visual, lo dice y deriva a `interface-craft` en vez de
  fabricar alternativas. Y distingue explícitamente **sistema visual existente** de **cada
  pantalla futura ya diseñada**: casi siempre quedan decisiones abiertas dentro de un sistema
  cerrado, y ahí es donde trabaja.
- `design-directions` 0.1.0: **no inventa branding.** Puede explorar cómo aplicar una identidad,
  no fundarla. Separa `Confirmado` / `Derivado para explorar` / `Pendiente de decisión`, y una
  hipótesis de exploración no se convierte en «la marca es editorial y minimalista» sin evidencia.
  Si el problema real es que no existe dirección de marca, eso supera la skill y se declara. No es
  dueña de `docs/ui-system.md` y no lo escribe durante la exploración: una dirección aprobada que
  deba volverse regla pasa por `visual-foundation`, y una propuesta descartada nunca se convierte
  en regla del sistema.
- `design-directions` 0.1.0: **el problema primero, el estilo después.** No parte de un catálogo de
  estéticas —minimalista, brutalista, glassmorphism, Bento, premium— sino de qué debe comunicar la
  interfaz, qué acción domina, qué contenido vale más, qué necesita comparar el usuario y qué
  decisión está abierta. Una dirección no se justifica porque «se ve moderna», sino porque cambia
  cómo la interfaz prioriza, explica, convence, permite explorar, permite operar, establece
  confianza, transmite escala o reduce complejidad. Cada dirección se resume en una **tesis** que
  dice qué decisión cambia, no en etiquetas como `Concepto A — Modern`.
- `design-directions` 0.1.0: **cantidad proporcional, sin regla de tres.** Normalmente 2–4 alcanza,
  pero el rango es una observación y no un requisito: si solo existe una dirección coherente con
  lo aprobado se dice, y si piden una cifra que no corresponde a divergencia real se entregan las
  reales explicando que el resto serían variaciones. El objetivo no es llenar una presentación con
  opciones: es hacer visible una decisión real.
- `design-directions` 0.1.0: **mismo alcance funcional y comparabilidad.** Las direcciones
  resuelven el mismo problema: se preservan funcionalidad, datos, contenido confirmado,
  capacidades, permisos y arquitectura de información —salvo que esa sea la decisión abierta—, y
  no se inventan features, métricas, testimonios, clientes, precios ni certificaciones para hacer
  una dirección más atractiva. La comparación se hace sobre condiciones equivalentes —mismo
  contenido, mismos datos, mismo viewport, mismos assets, acabado equivalente— para que revele
  diferencias de dirección y no de esfuerzo de presentación.
- `design-directions` 0.1.0: **restricciones reales y factibilidad sin conservadurismo.** Stack,
  contenido, tipo de usuario, volumen de datos, responsive, accesibilidad, assets realmente
  disponibles y restricciones comerciales son parte del diseño: una dirección que depende de
  material que hoy no existe puede proponerse **declarando esa dependencia**, nunca fingiendo que
  el recurso está. El esfuerzo es un trade-off, no un veto ni un mérito: **la opción con menos
  código no es automáticamente la mejor dirección**, y una compleja necesita beneficio perceptible
  o funcional suficiente. Queda escrito el permiso explícito para explorar asimetría, densidad
  deliberada, escalas contrastadas, imagen dominante o ritmo variable cuando el problema lo
  soporte, con el límite de que **la novedad no es un objetivo**.
- `design-directions` 0.1.0: **trade-offs y recomendación obligatorios.** Cada dirección declara
  qué gana, qué pierde y qué exige del producto o del contenido —nada de «moderna, limpia,
  atractiva»—. Y no termina en «las tres son buenas, depende de ustedes»: cuando hay información
  suficiente recomienda una, explica por qué y dice qué se acepta perder; cuando falta una decisión
  de producto o de negocio, formula una **recomendación condicionada** con esa decisión nombrada.
  Recomendar no cierra todas las decisiones: padding, tokens, estados, breakpoints, API de
  componentes y clases pertenecen a `interface-craft`.
- `design-directions` 0.1.0: **exploración aislada.** Por defecto no modifica producción. Si
  prototipar ayuda a comparar, el código va en la convención de exploración que el repositorio ya
  tenga —`explorations/`, `playground/`, stories, una ruta no productiva— sin inventar una carpeta
  estándar universal, y sin sustituir el componente actual, conectar lógica innecesaria, hacer
  migraciones, tocar permisos ni preparar el merge. Si la tarea incluye implementar la elegida,
  primero se completa la decisión y después se pasa explícitamente a `interface-craft`.
- `design-directions` 0.1.0: `references/direction-criteria.md` con el criterio especializado
  —ejes de divergencia, jerarquía, composición, narrativa y secuencia, densidad, relación
  contenido/media, evidence-first, product-first, task-first, editorial, discovery, comparison,
  master/detail, sitios comerciales y de servicios, e-commerce, dashboards, CRM e intranets y
  sistemas operacionales, uso de referencias, activos y fotografía, motion e interacción,
  comparación de alternativas, señales de falsa diversidad, evaluación de trade-offs y criterios de
  recomendación—. Cada sección responde qué decisión cambia, qué problema podría resolver, qué
  señales indican que aplica, qué riesgo introduce y cuándo sería una mala elección. **No es un
  catálogo de estéticas ni un recetario**: `evidence-first` es un criterio posible, no una
  plantilla de `hero + logos + 3 cards + testimonial + CTA`. Se consulta solo la sección de la
  decisión abierta.
- `design-directions` 0.1.0: evals iniciales (`evals/evals.json`) sobre diversidad y criterio, no
  sobre enumerar estilos — tres opciones cosméticas presentadas como direcciones, mockup ya
  aprobado que no debe reexplorarse, sitio B2B industrial con activos reales, CRM donde
  «creativo» no significa landing, elección de la opción más fácil de programar, ausencia total de
  branding, tres paletas sobre la misma estructura, dirección fotográfica sin activos suficientes,
  ficha de producto entre editorial y comparación, petición de cinco propuestas, dirección ya
  elegida que pasa a implementación, y recomendación que no puede resolverse con «depende».

### Changed

- `README.md`: `design-directions` pasa de futura a disponible en el flujo, las skills
  documentadas, el versionado, la instalación, la tabla de uso, la estructura del repositorio y la
  sección de seguridad; el total pasa de once a doce skills disponibles y la familia visual queda
  declarada **completa (7 de 7)**, con `design-directions` situada entre `visual-foundation` e
  `interface-craft`. `ux-audit` sigue siendo trabajo futuro separado y `ux-critic` se mantiene sin
  cambios.
- `docs/visual-skills-architecture.md`: actualizado el estado de `design-directions` y el de la
  familia, que pasa a estar completa. Su «cuándo no usarla» precisa que la referencia aprobada fija
  la dirección **de esa pantalla**, que inventar una marca inexistente queda fuera y que un sistema
  visual definido no significa que cada pantalla futura esté diseñada; su «salida esperada»
  incorpora la comparabilidad —mismo alcance, mismo contenido, acabado equivalente— y la cantidad
  proporcional sin regla de tres; su «qué no debe absorber» agrega que no es dueña de
  `docs/ui-system.md` y que una propuesta descartada nunca se vuelve regla. Sin esas precisiones,
  «explorar alternativas» podía leerse como licencia para reabrir decisiones cerradas o para fundar
  una identidad por el camino. En pendientes siguen figurando `ux-audit` y la eventual separación
  de `ux-critic`.

## tailwind-hygiene-v0.1.0 - 2026-09-10

Sexta skill de la familia visual definida en `docs/visual-skills-architecture.md`, y la última
antes de `design-directions`. Responde una sola pregunta: *¿cómo expresamos esta misma interfaz
con Tailwind de forma más consistente, legible y alineada con el sistema existente, sin cambiar
cómo se ve ni cómo funciona?* Resuelve la deriva de que una decisión termine escrita de tres
maneras —`p-[24px]`, `p-6`, `px-[24px] py-[24px]`— o que se acumulen utilidades que se pisan entre
sí —`rounded-md rounded-lg`, `hidden flex`—, y el fallo simétrico de tratar todo corchete como
deuda.

### Added

- `tailwind-hygiene` 0.1.0: nueva skill instalable que **normaliza y limpia el uso de Tailwind
  preservando exactamente el resultado visual y funcional**. Puede sustituir valores arbitrarios
  por tokens equivalentes, eliminar utilidades demostrablemente redundantes o contradictorias,
  reorganizar `className` con los helpers que el proyecto ya usa y sincronizar theme o
  configuración con una decisión que ya existe. **Regla central: cambia cómo está expresada una
  decisión, no la decisión.** Si después del cambio la interfaz se ve distinta, cambia su
  responsive, altera un estado o modifica el comportamiento, dejó de ser higiene: se revierte o
  se reclasifica.
- `tailwind-hygiene` 0.1.0: **equivalencia exacta antes de reemplazar un arbitrary value.**
  `mt-[24px] → mt-6` solo si el theme real del proyecto resuelve `6` exactamente a 24px, y las
  escalas se inspeccionan en lugar de recordarse de memoria. Quedan escritas como inválidas
  `px-[22px] → px-6`, `17px → text-lg` y `#1e1e1f → neutral-900`: **cercano no es equivalente**, y
  no se redondean valores para que entren en la escala. Aplica a spacing, tipografía, color,
  radius, dimensiones, sombras, opacidad, bordes, `z-index`, breakpoints y tokens propios.
- `tailwind-hygiene` 0.1.0: **los arbitrary values no son un defecto.** `calc()`, variables CSS,
  grid templates, geometría del layout, `env()` e integraciones con primitives son legítimos y no
  se convierten a tokens para eliminar corchetes. La pregunta que decide: *¿este valor es
  arbitrario porque el proyecto olvidó usar una decisión existente, o porque expresa una relación
  específica que no pertenece a una escala?* Solo el primer caso es higiene clara.
- `tailwind-hygiene` 0.1.0: **duplicados y contradicciones sin asumir que «la última clase
  gana».** El resultado puede depender del CSS generado, la specificity, las variantes,
  `!important`, estilos externos, `tailwind-merge`, composición en runtime o la versión y
  configuración de Tailwind. Antes de eliminar una contradicción hay que determinar qué regla
  produce el estilo observable, y se conserva **ese** resultado, no el que parezca más razonable.
  Una utilidad aparentemente redundante puede ser un fallback o aplicar en un breakpoint, estado
  o tema donde la otra no está activa.
- `tailwind-hygiene` 0.1.0: **respeta el proyecto real sin asumir versión.** Se inspeccionan
  versión instalada, `tailwind.config.*` o `@theme`, variables CSS, presets, plugins, utilities
  propias, helpers (`cn`, `clsx`, `cva`, `tailwind-merge`) y el formatter u ordenador de clases ya
  instalado. No se migra Tailwind de versión, no se mueve configuración de v3 a v4, no se
  convierten CSS Modules ni CSS tradicional a utilities y no se crea un sistema de tokens nuevo.
  Tampoco se intercambian helpers por preferencia, se agrega una dependencia para limpiar cuatro
  clases ni se impone un orden de utilidades propio cuando el proyecto no tiene convención
  automatizada.
- `tailwind-hygiene` 0.1.0: **no crea tokens por repetición.** `gap-[18px]` en seis lugares no
  autoriza a inventar `--spacing-18`: la repetición es evidencia de una decisión no formalizada,
  pero formalizarla pertenece a `visual-foundation`. La skill puede `detectar → señalar →
  derivar`, y solo sincroniza la implementación técnica cuando el valor o el rol **ya están
  decididos**, la equivalencia es exacta y ningún consumidor cambia de resultado.
- `tailwind-hygiene` 0.1.0: **estados, responsive y CSS variables preservados.** `hover:`,
  `focus-visible:`, `disabled:`, `group-*`, `peer-*`, `data-*`, `aria-*`, `dark:` y las variantes
  responsive no se colapsan porque simplifiquen el string, y una variante no se elimina por no
  verse en una captura estática. `md:grid-cols-2 → lg:grid-cols-2` no es «más limpio»: cambia el
  responsive, y eso es `adaptive-layout`. Una CSS variable no se sustituye por un color
  hardcodeado aunque hoy coincidan —se perdería semántica, theming y comportamiento en runtime—,
  aunque sí puede pasar a una utility semántica basada en esa misma variable.
- `tailwind-hygiene` 0.1.0: **fronteras escritas con su derivación.** Un cambio visual deseable
  sigue siendo un cambio visual y no se convierte en higiene porque mejore la interfaz:
  `text-[15px] → text-base` cuando no son equivalentes va a `interface-craft`. El responsive roto
  va a `adaptive-layout`; la consolidación de la misma `Card` copiada en cinco pantallas, a
  `component-architecture`; la eliminación general de tokens, utilities o configuración sin uso,
  a `tech-cleanup`. En este alcance solo se retira lo que quede directamente reemplazado por la
  normalización y cuyo uso se haya verificado.
- `tailwind-hygiene` 0.1.0: **validación visual obligatoria.** `build ✓ lint ✓ typecheck ✓` no es
  equivalencia visual. Para un cambio puntual se inspecciona el consumidor antes y después y se
  revisan los estados o breakpoints tocados; para varios, representantes suficientes del patrón y
  no una matriz artificial de toda la aplicación. Sin forma de renderizar, solo transformaciones
  demostrables técnicamente con alta confianza y se declara explícitamente que la equivalencia
  visual no fue verificada. Si el render cambia: determinar si lo introdujo la limpieza,
  revertir lo accidental y derivar lo deseable en vez de incorporarlo de paso.
- `tailwind-hygiene` 0.1.0: `references/tailwind-normalization.md` con el criterio por tipo de
  clase y configuración —arbitrary values, spacing, tipografía, color, radius y sombras,
  duplicados y conflictos, variantes responsive y de estado, CSS variables, `cn`/`clsx`, `cva`,
  `tailwind-merge`, clases condicionales, generación dinámica, `!important`, interop con CSS,
  Tailwind v3, Tailwind v4 y `@theme`, utilities custom, plugins, dark mode, transiciones y
  animación, y sincronización de theme y config—. Cada sección responde qué parece sucio, qué
  puede normalizarse sin cambiar el render, **qué evidencia confirma la equivalencia**, qué debe
  dejarse quieto y qué indicaría que la tarea pertenece a otra skill. Guía de consulta, no manual
  general de Tailwind.
- `tailwind-hygiene` 0.1.0: evals iniciales (`evals/evals.json`) sobre criterio de equivalencia y
  no sobre el recitado de buenas prácticas — arbitrario exactamente equivalente, arbitrario casi
  equivalente que no debe redondearse, `calc()` legítimo, `rounded-md rounded-lg` sin asumir
  orden textual, responsive roto que se deriva, cambio visual disfrazado de limpieza, helper
  existente reutilizado, helper inexistente que no se instala, CSS variable semántica que no se
  hardcodea, valor repetido que no se convierte en token, duplicación de componente que se
  deriva, y normalización sin render que no puede declararse visualmente validada.

### Changed

- `README.md`: `tailwind-hygiene` pasa de futura a disponible en el flujo, las skills
  documentadas, el versionado, la instalación, la tabla de uso, la estructura del repositorio y
  la sección de seguridad; el total pasa de diez a once skills disponibles. `design-directions`
  queda como la única skill visual pendiente, y `ux-audit` sigue siendo trabajo futuro separado.
- `docs/visual-skills-architecture.md`: actualizado el estado de `tailwind-hygiene`. Su «cuándo
  no usarla» agrega la derivación a `component-architecture` y que migrar Tailwind de versión,
  convertir CSS a utilities o crear un sistema de tokens nuevo son tareas distintas; su «entrada
  principal» incorpora la interfaz renderizada, sin la cual no puede compararse antes y después;
  su «qué puede modificar» precisa que el cambio de config o `@theme` debe expresar una decisión
  que ya existe, y que crear un token porque un valor se repite es de `visual-foundation`; y su
  regla dura agrega que la equivalencia se demuestra contra el theme real y el render —cercano no
  es equivalente— y que un valor arbitrario no es deuda por llevar corchetes. Sin esas
  precisiones, «clases de utilidad, `tailwind.config` y tokens» podía leerse como licencia para
  redefinir la escala mientras el render se mantuviera «parecido». `design-directions` sigue sin
  implementar.

## component-architecture-v0.1.0 - 2026-09-10

Quinta skill de la familia visual definida en `docs/visual-skills-architecture.md`. Responde una
sola pregunta: *¿qué parte de esta interfaz tiene una responsabilidad suficientemente estable y
compartida como para que deba existir una sola vez?* No existe para producir más componentes,
sino para evitar los dos fallos opuestos: **la misma decisión copiada en muchas pantallas**, que
derivan por separado y obligan a corregir en varios lugares, y **cada bloque pequeño convertido
en componente**, que produce capas de props y archivos sin responsabilidad propia.

### Added

- `component-architecture` 0.1.0: nueva skill instalable que **consolida una decisión visual o
  funcional ya resuelta en una responsabilidad compartida**. Puede detectar implementaciones
  duplicadas o divergentes, crear componentes compartidos, consolidar componentes equivalentes,
  definir variantes semánticas, reorganizar límites, migrar consumidores, eliminar duplicados
  realmente reemplazados y simplificar fragmentación excesiva; no toca comportamiento, intención
  visual aprobada, datos, lógica de negocio, permisos, contratos de API, estados funcionales ni
  capacidades, salvo instrucción explícita.
- `component-architecture` 0.1.0: **responsabilidad antes que repetición.** La repetición es
  evidencia, no criterio suficiente, y no existe regla numérica —`2 apariciones → no,
  3 → sí` no es un criterio—. Dos apariciones pueden justificar un componente si comparten una
  responsabilidad importante y deben evolucionar juntas; diez pueden no justificarlo si solo
  coinciden superficialmente. La pregunta decisiva queda escrita: **si esta decisión cambia
  mañana, ¿deberían cambiar todas estas apariciones juntas?**
- `component-architecture` 0.1.0: **el tamaño tampoco es criterio.** `500 líneas → dividir` no es
  una razón: un bloque grande puede estar cohesionado y uno pequeño contener una responsabilidad
  independiente. Se extrae por responsabilidad visual clara, comportamiento independiente, ciclo
  de estado propio, patrón compartido o frontera conceptual — nunca para reducir líneas, bajar
  complejidad aparente o repartir JSX entre archivos.
- `component-architecture` 0.1.0: **detección del extremo opuesto.** Señales de
  sobrecomponentización —wrappers que solo reenvían props, nombres que describen posición
  (`TopLeftBox`), árboles donde entender una pantalla exige abrir muchos archivos triviales,
  abstracciones creadas para ocultar tres líneas de JSX— con permiso explícito para
  reincorporarlos cuando eso reduce indirection sin perder una frontera útil. «Menos
  componentes» tampoco es el objetivo: se conserva todo componente con contrato real, aunque
  tenga un solo uso.
- `component-architecture` 0.1.0: **consolida decisiones resueltas, no las toma.** Cinco
  `PageHeader` divergentes con `docs/ui-system.md` que define el patrón se consolidan; cinco sin
  evidencia de cuál es el correcto **no se eligen por mayoría, por antigüedad ni por ser el más
  nuevo**, ni se mezclan dentro de una mega-API. Se deriva a `visual-foundation` si falta la
  regla de sistema y a `interface-craft` si falta resolver el diseño concreto. La consolidación
  no convierte una inconsistencia en sistema solo porque sea frecuente.
- `component-architecture` 0.1.0: **la implementación actual es evidencia, no arquitectura.** No
  se asume que el patrón correcto sea el más antiguo, el más reutilizado, el que tiene más
  consumidores, el que se llama `Shared` o el que vive en `/components`. Misma precedencia de
  fuentes que el resto de la familia visual, con la misma consecuencia: una referencia aprobada
  más reciente puede superseder `ui-system.md`, y esa discrepancia se declara y vuelve a
  `visual-foundation`.
- `component-architecture` 0.1.0: **reutilizar antes de crear.** Si el producto ya tiene
  `EmptyState`, `PageHeader` o `DataTable` y una pantalla hizo su copia local, se migra al
  existente en vez de crear `EmptyStateV2` — no se crea una segunda abstracción para resolver una
  duplicación causada por no usar la primera—, salvo que el existente tenga otra
  responsabilidad, su API no represente el caso o requiera flags incoherentes. Y cuando el
  proyecto ya usa shadcn, Radix, Headless UI o una librería de tablas o formularios, la
  consolidación es un **wrapper sobre ese primitive**: no se reimplementan focus trap, portal,
  navegación por teclado, dismiss, sorting ni filtering.
- `component-architecture` 0.1.0: **variantes semánticas contra flags de página.**
  `density="compact"`, `tone="critical"` o `layout="summary"` describen formas legítimas del
  componente; `isDashboard`, `isPropertyPage`, `isAdmin` o `showExtraBorder` suelen describir que
  la abstracción está absorbiendo consumidores que no pertenecen juntos, sobre todo cuando
  empiezan a combinarse. Los boolean props **no se prohíben**: siguen siendo correctos para
  estados genuinamente binarios como `disabled`, `required`, `loading` y `selected`.
- `component-architecture` 0.1.0: **ni mega-componente ni receta de composición.** Consolidar
  tres componentes similares puede producir uno peor; cuando las diferencias afectan demasiadas
  partes de la estructura se evalúan primitives compartidos, subcomponentes, composición,
  slots/children, variantes específicas o mantener componentes separados sobre una capa común.
  La composición con subcomponentes se ofrece como alternativa a veinte flags, explícitamente
  **no como receta universal**. La meta no es tener un solo componente: es tener una sola
  definición por decisión compartida.
- `component-architecture` 0.1.0: **presentación, comportamiento o ambos.** Verse igual no prueba
  que dos bloques deban compartir toda su lógica, y compartir lógica no obliga a la misma
  presentación: se consolida únicamente la responsabilidad demostrada. Los permisos y las reglas
  comerciales no se mudan a un componente genérico —lo recibe resuelto: `canEdit`, `status`,
  `actions`— y no se modifican auth, contratos de API, consultas ni mutaciones por comodidad de
  componentización. Ubicación local, compartida entre features o primitive global según la
  arquitectura real del proyecto, sin crear una taxonomía de carpetas nueva.
- `component-architecture` 0.1.0: **componentizar no es rediseñar.** Si la tarea es consolidar un
  patrón aprobado, el resultado visual debe quedar equivalente salvo las desviaciones que la
  fuente de verdad ya identifique como incorrectas; si cambian spacing, tipografía, color,
  alineación, densidad, responsive o estados, la tarea no está terminada, y `build ✓ tests ✓` no
  prueba equivalencia visual. Se preservan acciones, eventos, navegación, formularios, estados,
  accesibilidad, interacción y permisos: una diferencia funcional real se convierte en variante
  legítima o impide consolidar, pero no se borra durante la extracción. El comportamiento
  responsive decidido por `adaptive-layout` se preserva, y si nunca se decidió se deriva en vez
  de inventarlo.
- `component-architecture` 0.1.0: **migración e incrementalidad.** Se migran los consumidores del
  alcance acordado, se comprueban usos reales —imports indirectos, reexportaciones, referencias
  dinámicas, rutas, tests— y se eliminan los duplicados realmente reemplazados con sus imports y
  estilos muertos, sin dejar conviviendo `OldCard`, `NewCard` y `SharedCard`. Si el alcance es
  `PageHeader`, no se sigue después con cards, modales, tablas, formularios y sidebar: se señalan
  como siguientes candidatos. La eliminación general de código muerto no relacionado sigue siendo
  de `tech-cleanup`.
- `component-architecture` 0.1.0: `references/component-boundaries.md` con el criterio por tipo de
  patrón —responsabilidad y cohesión, repetición o coincidencia, extracción, composición,
  variantes, slots y children, controlled/uncontrolled, presentación y comportamiento, local
  frente a feature y global, wrappers sobre primitives, tablas, formularios, dialogs y overlays,
  sistemas operacionales, patrones de marketing, señales de mega-componente, señales de
  microcomponentización, migración de consumidores y eliminación segura de duplicados—. Cada
  sección responde qué evidencia justifica abstraer, qué debe compartir el componente, qué debe
  permanecer en el consumidor y **qué señales indican que la abstracción empeoró el código**.
  Guía de consulta, no doctrina general de React.
- `component-architecture` 0.1.0: evals iniciales (`evals/evals.json`) sobre la decisión de
  abstracción y no sobre el recitado de principios — tres cards equivalentes de CRM, un bloque
  repetido dos veces, un archivo de 600 líneas, una pantalla llena de microcomponentes, un
  `EmptyState` existente ignorado, un `Card` con seis booleanos, divergencia visual sin
  foundation y con foundation, cuatro dialogs sobre un proyecto que ya usa Radix, dos tarjetas
  iguales con lógica distinta, responsive divergente sin decidir y una consolidación que pasó
  build y tests pero cambió padding y tipografía.

### Changed

- `README.md`: `component-architecture` pasa de futura a disponible en el flujo, las skills
  documentadas, el versionado, la instalación, la tabla de uso, la estructura del repositorio y
  la sección de seguridad; el total pasa de nueve a diez skills disponibles. Las dos skills
  visuales restantes —`design-directions` y `tailwind-hygiene`— siguen marcadas como no
  implementadas, y `ux-audit` sigue siendo trabajo futuro separado.
- `docs/visual-skills-architecture.md`: actualizado el estado de `component-architecture`. Su
  «cuándo no usarla» agrega la derivación a `adaptive-layout` cuando el comportamiento responsive
  todavía no está decidido y el caso en que hay repetición pero nadie decidió cuál versión es la
  correcta; su «qué puede modificar» precisa que incluye las implementaciones duplicadas que la
  migración reemplace realmente y que no toca permisos, reglas comerciales, contratos de API ni
  estados funcionales para acomodar una abstracción; y su regla dura agrega que tampoco se
  componentiza por número de apariciones y que una mega-API que acomode a todos los consumidores
  empeora la mantenibilidad igual que los microcomponentes. Sin esas precisiones, «la estructura
  de componentes y sus consumidores» podía leerse como licencia para mover lógica de negocio a un
  componente genérico. Las dos skills visuales restantes siguen sin implementar.

## adaptive-layout-v0.1.0 - 2026-09-10

Cuarta skill de la familia visual definida en `docs/visual-skills-architecture.md`. Corrige el
reflejo automático que produce casi todo el responsive generado por agentes: *desktop → hacer
todo más angosto → apilar columnas → ocultar lo que molesta → llamarlo mobile*. Eso no es
adaptación, es la misma pantalla con menos aire y menos capacidades. **Responsive no es reducir
desktop**: lo primero en una pantalla pequeña puede no ser lo primero en una grande, y decidir
esa prioridad es parte del trabajo.

### Added

- `adaptive-layout` 0.1.0: nueva skill instalable que **adapta una interfaz ya resuelta entre
  mobile, tablet y desktop** conservando intención, prioridad y capacidades. Puede replantear
  composición, orden, agrupación, densidad, navegación, disposición de acciones, comportamiento
  de tablas, distribución de formularios, visualización de datos, crop y proporción de media,
  disclosure, comportamiento sticky y layout de componentes; no toca intención de la pantalla,
  capacidades funcionales, información necesaria, datos, reglas comerciales, permisos, acciones
  disponibles ni contratos de API.
- `adaptive-layout` 0.1.0: **frontera con `interface-craft` reducida a una prueba.** Si el
  problema aparece porque cambió el espacio disponible, es de esta skill; si el mismo problema
  existe en el viewport de origen —jerarquía rota, composición sin resolver, dirección visual
  indecisa—, se deriva a `interface-craft` primero. Una jerarquía rota no se arregla desde un
  breakpoint, y adaptar una pantalla mal resuelta produce dos pantallas mal resueltas.
- `adaptive-layout` 0.1.0: **prioridad por viewport antes de reorganizar** —qué hay que ver
  primero, qué hay que hacer primero, qué debe seguir siempre accesible, qué puede pasar a
  segundo nivel, qué puede revelarse bajo demanda y qué necesita comparación simultánea—. Con
  los dos errores simétricos escritos: preservar la simultaneidad cuando el espacio ya no la
  permite, y añadir pasos cuando la tarea sí requiere comparar de un vistazo.
- `adaptive-layout` 0.1.0: **preservar capacidad, no posición.** Ocultar visualmente no puede
  significar eliminar una capacidad: `no cabe → display:none` no es responsive. Un filtro pasa a
  un sheet, una acción secundaria a un menú, un detalle simultáneo a una navegación en dos
  pasos, pero sigue siendo alcanzable. Si algo deja de estar permanentemente disponible hace
  falta evidencia de que es prescindible en ese contexto. No cambia permisos ni reglas de
  visibilidad funcional.
- `adaptive-layout` 0.1.0: **estrategia de tablas según la tarea.** Una tabla no se convierte
  automáticamente en cards: existen a menudo porque hay que comparar filas y columnas, y
  convertir cada registro en tarjeta destruye esa capacidad. Tabla de decisión entre scroll
  horizontal contenido, columnas prioritarias, columna clave fija, resumen→detalle y cards —esta
  última legítima cuando la tarea es leer entidades de a una, nunca porque "mobile usa cards"—.
  El scroll queda contenido en la tabla y no produce overflow horizontal de la página.
- `adaptive-layout` 0.1.0: **breakpoints guiados por contenido.** La pregunta no es "¿es
  tablet?" sino "¿en qué punto deja de funcionar esta composición?". Se reutilizan los del
  proyecto y solo se crea uno nuevo ante una transición real que el sistema no pueda
  representar. Varias media queries cercanas sosteniendo la misma estructura son parches
  sucesivos y la señal de que hay que revisar la composición, no de que falte un breakpoint más.
- `adaptive-layout` 0.1.0: **apilar no es una estrategia por sí misma.** Antes de pasar de tres
  columnas a una se consideran prioridad, relación entre bloques, necesidad de comparación,
  agrupación, disclosure, navegación contextual, scroll controlado, reordenamiento y cambio de
  representación. Y los sistemas operacionales —CRM, intranet, administración— no se convierten
  en landings espaciosas: la densidad simultánea baja por prioridad y disclosure, no por
  eliminación indiscriminada.
- `adaptive-layout` 0.1.0: **navegación, acciones y formularios con criterio propio.** La
  estructura funcional de la navegación permanece y cambia solo el acceso —no se reducen diez
  destinos a cuatro porque no caben—; la acción primaria sigue visible y una destructiva no gana
  protagonismo por quedar sola en una fila; el responsive de un formulario no es
  `grid-cols-2 → grid-cols-1` y conserva agrupaciones semánticas, campos, obligatoriedad,
  validaciones y flujo.
- `adaptive-layout` 0.1.0: **orden visual, de lectura y de teclado no se separan.** Reordenar con
  `order` de CSS hasta que el foco salte en desacuerdo con lo que se ve es un defecto; duplicar
  controles en una versión desktop y otra mobile produce focus duplicado, IDs repetidos y
  estados divergentes. Se prefiere una estructura DOM cuya lectura tenga sentido en todos los
  tamaños relevantes.
- `adaptive-layout` 0.1.0: **la herramienta sigue al problema.** Primero CSS, Tailwind, grid,
  flex, container queries y los primitives que el proyecto ya use; nada de JavaScript para lo
  que CSS resuelve, ni hooks genéricos de `isMobile` para decisiones que el layout resuelve
  declarativamente, ni render condicional por ancho cuando una sola estructura sirve.
- `adaptive-layout` 0.1.0: **tablet no es residuo y el overflow no se esconde.** Validar
  `desktop ✓ mobile ✓` deja el punto medio como accidente, justo donde los sidebars dejan de
  caber y las toolbars empiezan a envolver. `overflow-x-hidden` sobre la página no es una
  corrección: oculta el síntoma de un layout roto.
- `adaptive-layout` 0.1.0: **validación visual en los viewports donde cambia la composición.**
  `build ✓ lint ✓ typecheck ✓` no es validación responsive. Para "corrige mobile", el viewport
  objetivo y el de origen para descartar regresión; para adaptación completa, desktop, un punto
  intermedio relevante y mobile —sin matrices artificiales de veinte resoluciones— y con los
  estados que ya existen, no solo con el ejemplo que cabe justo. Si no hay forma de renderizar,
  se declara.
- `adaptive-layout` 0.1.0: `references/adaptive-patterns.md` con patrones por área —navegación,
  sidebars, headers, toolbars, acciones, grids, tablas, formularios, dashboards, gráficos,
  master/detail, filtros, búsqueda, modales/drawers/sheets, imágenes y media, sticky y fixed,
  empty/loading/error y contenido extremo—. Cada sección responde qué se rompe, qué debe
  preservarse, qué estrategias existen y **cuándo una estrategia destruye la tarea**. Guía de
  consulta, no catálogo de recetas obligatorias.
- `adaptive-layout` 0.1.0: evals iniciales (`evals/evals.json`) sobre la decisión que toma el
  agente y no sobre el recitado del método — desktop encogido, tabla de CRM, sidebar
  operacional, formulario de dos columnas, dashboard apilado, acciones escondidas con
  `display:none`, cinco breakpoints acumulados, hero de marketing, diseño base defectuoso que
  deriva a `interface-craft`, validación sin render, transición intermedia de tablet y una tabla
  donde cards **sí** corresponden.

### Changed

- `README.md`: `adaptive-layout` pasa de futura a disponible en el flujo, las skills
  documentadas, el versionado, la instalación, la tabla de uso, la estructura del repositorio y
  la sección de seguridad. Las otras tres skills visuales —`design-directions`,
  `component-architecture` y `tailwind-hygiene`— siguen marcadas como no implementadas.
- `docs/visual-skills-architecture.md`: actualizado el estado de `adaptive-layout`. Su línea
  «qué puede modificar» pasa a precisar que la visibilidad se cambia mediante presentación
  —disclosure, menú, sheet, vista secundaria— y no suprimiendo capacidades, y que los permisos y
  las reglas de visibilidad funcional no son suyos; sin esa precisión, «visibilidad por
  breakpoint» podía leerse como licencia para `display:none`. Las otras tres skills visuales
  siguen sin implementar.

## visual-consistency-v0.1.0 - 2026-09-10

Tercera skill de la familia visual definida en `docs/visual-skills-architecture.md`. Entre
construir una interfaz y auditarla en profundidad faltaba la revisión de todos los días: la que
se corre después de implementar, antes de mostrarle algo a un cliente, o cuando alguien dice "se
ve raro" y no sabe por qué. `ux-critic` resuelve esa pregunta con contexto obligatorio, siete
capas, inventario medido y pasada de refutación —es cara y se usa en momentos concretos—. Esta
skill responde una sola cosa, rápido y de solo lectura: **¿lo que está renderizado corresponde
visualmente a lo que este producto decidió ser?**

### Added

- `visual-consistency` 0.1.0: nueva skill instalable de **revisión visual cotidiana y de solo
  lectura** sobre la interfaz renderizada. Diagnostica, prioriza y entrega dirección de
  corrección; no modifica archivos. La frontera queda escrita: `interface-craft` construye,
  `visual-consistency` mira lo construido, `ux-critic` audita en profundidad UX, tarea, usuario,
  flujo y propósito.
- `visual-consistency` 0.1.0: **nada se afirma sin haber mirado.** No declara que algo "se ve",
  "está alineado" o "es consistente" sin inspeccionar un render —navegador local, preview, URL o
  captura—. Si solo hay código, lo declara como `Revisión visual no verificada` y se limita a
  inconsistencias estructurales observables, sin presentar defectos perceptuales como hechos.
  `lint ✓ typecheck ✓ build ✓` no cuenta como evidencia de consistencia visual.
- `visual-consistency` 0.1.0: **mira primero, explica después.** No exige antes de revisar
  formulario de contexto, definición de persona, objetivo comercial, inventario de componentes,
  captura de todos los breakpoints ni pasada formal de refutación. Pide un dato solo cuando su
  ausencia impide juzgar una decisión concreta.
- `visual-consistency` 0.1.0: **orden de revisión macro antes que micro** —jerarquía,
  composición, tipografía, spacing, alineación y layout, color, densidad, forma y profundidad,
  consistencia entre patrones, detalle—. Un `gap` de unos píxeles no encabeza el informe cuando
  el defecto real es que dos bloques compiten por el protagonismo.
- `visual-consistency` 0.1.0: **priorizar en vez de inventariar.** Normalmente entre 3 y 7
  hallazgos ordenados por cuánto mejora la percepción al corregirlos; si hay dos problemas
  reales, se entregan dos y no se completa una cuota. Sin scores tipo `Jerarquía 7/10` salvo que
  se pidan. El informe incluye siempre qué conviene mantener.
- `visual-consistency` 0.1.0: **comparación entre pantallas por patrón equivalente**
  —`PageHeader`, `Card`, `Panel`, `Table`, `EmptyState`, `FormSection`, `Modal`,
  `PrimaryAction`, `KPI`— separando la variante justificada por función de la deriva accidental
  y nombrando la pantalla que se salió del consenso. La consolidación transversal se deriva a
  `component-architecture`.
- `visual-consistency` 0.1.0: **misma precedencia de fuentes** que `visual-foundation` e
  `interface-craft`, con una consecuencia propia de la revisión: si una referencia aprobada más
  reciente contradice `docs/ui-system.md`, la implementación **no está incumpliendo** —la
  foundation quedó atrás—. Se declara la discrepancia y se recomienda sincronizar con
  `visual-foundation`, en vez de acusar a la pantalla de violar una regla obsoleta.
- `visual-consistency` 0.1.0: **densidad según el tipo de producto.** Un CRM o un sistema
  operacional no falla por contener mucha información: antes de recomendar eliminar algo se
  revisa jerarquía → agrupación → disclosure → densidad. En un sitio comercial, la falla
  simétrica —todo denso, plano y sin ritmo— sí es un defecto.
- `visual-consistency` 0.1.0: **dirección de corrección sin implementar.** Cada hallazgo termina
  en qué debería cambiar y por qué, con suficiente concreción para que el siguiente agente no
  vuelva a diagnosticar. No se escribe el código de la solución, y cuando el problema es
  estructural la dirección tampoco puede ser "subir `font-weight`" o "agregar `shadow`".
- `visual-consistency` 0.1.0: `references/visual-review-criteria.md` con criterios por área
  —jerarquía, composición, tipografía, spacing, layout y alineación, color, densidad,
  superficies y profundidad, consistencia entre componentes, comparación con una referencia,
  comparación entre pantallas y señales de diseño genérico—. Guía perceptual, no checklist: se
  abre solo la sección del defecto observado, y los valores orientativos están declarados como
  tales para que no se conviertan en umbrales de aprobación.
- `visual-consistency` 0.1.0: evals iniciales (`evals/evals.json`) sobre la decisión que toma el
  agente y no sobre el recitado del método — "algo se ve raro", comparación con mockup aprobado,
  revisión sin render disponible, tres pantallas dispares, CRM cargado, hero genérico
  técnicamente correcto, cinco vistas con `PageHeader` divergente, solicitud de auditoría
  profunda de checkout, foundation desactualizada frente a un mockup nuevo y pantalla casi
  correcta antes de mostrarla al cliente.

### Changed

- `README.md`: `visual-consistency` pasa de futura a disponible en el flujo, las skills
  documentadas, el versionado, la instalación, la tabla de uso, la estructura del repositorio y
  la sección de seguridad. Las otras cuatro skills visuales siguen marcadas como no
  implementadas.
- `docs/visual-skills-architecture.md`: actualizado el estado de `visual-consistency`. Su orden
  de prioridad pasa de micro a macro —jerarquía y composición antes que tamaños tipográficos,
  gaps y padding— para eliminar una contradicción con la regla dura de revisar macro antes que
  micro; la lista anterior habría hecho que la skill reportara un `gap` como hallazgo principal
  frente a una jerarquía rota. Las otras cuatro skills visuales siguen sin implementar.

## interface-craft-v0.1.0 - 2026-09-10

Segunda skill de la familia visual definida en `docs/visual-skills-architecture.md`. Un agente
frente a una interfaz falla de dos maneras, y casi nunca por falta de gusto: **converge** —ante
cualquier problema, badge, título grande, párrafo, dos botones y tres tarjetas; ante cualquier
panel, título, fila de KPI, gráfico y tabla— y se **acobarda**, interpretando alcance acotado
como ambición visual mínima y cambio limpio como menos líneas. La primera fórmula no es
consistencia, es ausencia de decisión; la segunda confunde dos dimensiones distintas.

### Added

- `interface-craft` 0.1.0: nueva skill instalable que **diseña, rediseña e implementa una
  interfaz concreta** —pantalla, sección, bloque o flujo— dentro del alcance funcional pedido.
  Sirve tanto para sitios comerciales y e-commerce como para dashboards, intranets, CRM, sistemas
  internos, herramientas operacionales y paneles de administración.
- `interface-craft` 0.1.0: **orden de decisión macro antes que micro** —propósito, acción
  dominante, arquitectura visual, jerarquía, composición, densidad, tipografía, spacing, color,
  estados, detalle—. No se empieza por el `padding` si tres bloques compiten por ser el
  principal, no se añaden sombras para compensar una composición sin resolver, y no se anidan
  containers para suplir una jerarquía débil.
- `interface-craft` 0.1.0: **precedencia visual explícita**, la misma que aplica
  `visual-foundation` —instrucción de la tarea, referencia aprobada aplicable (Brand Master,
  design system, mockup, captura), `docs/ui-system.md`, patrones aprobados del producto,
  documentación funcional, implementación actual—. `ui-system.md` es de uso obligatorio cuando
  existe, pero **una referencia específica más reciente puede superseder la foundation**: en ese
  caso se aplica la referencia, se declara la discrepancia y se devuelve a `visual-foundation`
  para sincronizar. No bloquea una tarea acotada que ya tiene una referencia suficiente.
- `interface-craft` 0.1.0: **respetar el sistema no significa copiar lo que hay.** Una
  inconsistencia histórica no adquiere autoridad solo por existir: ante `H1` de 36, 40, 42 y
  44 px no se adopta el valor de la pantalla que tocó ni el más frecuente — se consulta la
  referencia y, si no alcanza, se deriva a `visual-foundation` en vez de inventar un quinto
  valor arbitrario.
- `interface-craft` 0.1.0: **autoridad para replantear dentro del alcance** —composición,
  jerarquía, orden de bloques, densidad, escalas, tratamiento visual y componentes locales— con
  la frontera escrita de lo que no se toca: lógica de negocio, permisos, datos, contratos de API,
  estados funcionales inexistentes y arquitectura del producto.
- `interface-craft` 0.1.0: **uso proporcional de librerías.** La cantidad mínima de código no es
  un objetivo de diseño. Gráficos con ejes y tooltips, tablas con sorting y paginación,
  primitives accesibles y motion con gestos van con la herramienta que el proyecto ya usa —o con
  una dependencia estándar si no existe—; y no se agrega una dependencia para una transición de
  150 ms. Corte en las dos direcciones: no reimplementar a mano lo ya resuelto, no trasladar
  complejidad con un paquete.
- `interface-craft` 0.1.0: **validación visual antes de declarar completado.**
  `build ✓ lint ✓ typecheck ✓` no es validación visual. Primero comparación renderizada contra la
  referencia —jerarquía, composición, tipografía, spacing, color, densidad, marca y estados—,
  después la validación técnica del proyecto. Si no hubo forma de ver la interfaz, se declara en
  vez de afirmar paridad.
- `interface-craft` 0.1.0: **densidad según el producto.** Una intranet no se diseña como una
  landing. Una interfaz "limpia" no es una con mucho espacio vacío: cuando un panel operacional
  se ve cargado, el orden es jerarquía → agrupación → disclosure → densidad, y eliminar
  información es la última opción.
- `interface-craft` 0.1.0: **derivación en vez de improvisación** cuando falta dirección visual y
  hay varias soluciones materialmente distintas: se nombra la decisión que falta y se deriva a
  `design-directions`, sin construir tres propuestas aquí ni abrir una entrevista.
- `interface-craft` 0.1.0: `references/craft-criteria.md` con criterios por área —jerarquía,
  composición, tipografía, spacing, densidad, color, imagen, acciones, formularios, dashboards y
  visualización de datos, tablas, estados y motion—, con pruebas concretas y señales de falla.
  Guía de consulta, no checklist: se abre solo la sección del problema actual.
- `interface-craft` 0.1.0: evals iniciales (`evals/evals.json`) sobre la decisión que toma el
  agente, no sobre el recitado del procedimiento — hero genérico, dashboard plano, gráfico con
  librería existente, gráfico sin librería, transición simple, interacción compleja,
  inconsistencia tipográfica histórica, pantalla de CRM cargada, componentización local frente a
  transversal y ausencia total de dirección visual.

### Changed

- `README.md`: `interface-craft` pasa de futura a disponible en el flujo, las skills
  documentadas, el versionado, la instalación y la tabla de uso. Las otras cinco skills visuales
  siguen marcadas como no implementadas.
- `docs/visual-skills-architecture.md`: actualizado el estado de `interface-craft`. Las otras
  cinco skills visuales siguen sin implementar.

## visual-foundation-v0.1.0 - 2026-09-10

Primera skill de la familia visual definida en `docs/visual-skills-architecture.md`. Un proyecto
no pierde coherencia visual por falta de talento, la pierde por no tener un lugar donde estén
escritas las reglas: sin él, cada pantalla nueva vuelve a decidir desde cero el tamaño del
título, el gap de la grilla y el radio de la tarjeta, y a los seis meses conviven cuatro escalas
que nadie eligió.

### Added

- `visual-foundation` 0.1.0: nueva skill instalable, dueña de `docs/ui-system.md` — la fuente de
  verdad visual operativa del proyecto. Crea el documento cuando no existe y **actualiza solo el
  delta respaldado** cuando ya existe, conservando las decisiones todavía válidas. Una pantalla
  nueva no redefine el sistema.
- `visual-foundation` 0.1.0: **precedencia de fuentes explícita** —instrucciones del usuario,
  referencias aprobadas, `ui-system.md` existente, documentación de producto, código e interfaz
  renderizada— y **tres estados de evidencia** (`Confirmado` / `Derivado` / `Pendiente de
  validar`). Una sección sin evidencia se borra en vez de rellenarse: un documento completado por
  completitud enseña reglas que nadie aprobó.
- `visual-foundation` 0.1.0: regla **frecuencia no es intención**, contra el modo de fallo de
  inventar un design system desde código accidental. Un valor repetido se contrasta con función,
  contexto, referencias aprobadas, consistencia perceptual y otros patrones antes de elevarse a
  regla; ante evidencia insuficiente se marca pendiente. Títulos de 38, 40, 42 y 44 px no son
  cuatro niveles del sistema.
- `visual-foundation` 0.1.0: plantilla inicial de `ui-system.md`
  (`assets/templates/ui-system.template.md`) con contexto y fuentes, dirección visual, tipografía
  por roles, spacing semántico, layout, color por función, forma y profundidad, componentes,
  motion, responsive, patrones aprobados y a evitar, y mapeo técnico. Ninguna sección obligatoria.
- `visual-foundation` 0.1.0: evals iniciales (`evals/evals.json`) sobre decisiones, no sobre
  recitado del procedimiento — marca aprobada contra implementación inconsistente, proyecto sin
  marca, actualización por referencia nueva, petición de rediseño que corresponde a otra skill,
  valores arbitrarios sin escala, y proyecto con librería visual ya instalada.

### Changed

- `README.md`: `visual-foundation` pasa de futura a disponible en el flujo, las skills
  documentadas, el versionado, la instalación y la tabla de uso.
- `docs/visual-skills-architecture.md`: actualizado el estado de `visual-foundation`. Las otras
  seis skills visuales siguen sin implementar.

## ux-critic-v1.11.0 - 2026-08-24

El registro de decisiones estaba formulado como reglamento del proyecto y al sembrarlo en un
proyecto real terminó lleno de principios copiados del `PRD`: cuatro entradas bien escritas que
no habrían impedido ninguno de los errores que motivaron su creación. Formulado así reproducía
justamente lo que esta skill existe para evitar — algo que se define una vez y queda intocable.

### Changed

- `ux-critic` 1.11.0: el registro se reencuadra como **memoria del crítico sobre sus soluciones ya validadas**, no como reglamento del proyecto. **No congela nada**: el listón solo sube, y lo que estaba `Sólido` puede llegar a `Referencia`. Nace vacío y no se siembra desde el `PRD` ni desde la documentación funcional — si una regla ya vive ahí, ahí se queda y aquí se referencia. Un registro que resume el PRD es un duplicado que va a divergir.
- `ux-critic` 1.11.0: la regla de "reabrir es caro" se reemplaza por la distinción que importa. **Subir el nivel siempre se puede** y es el trabajo del crítico. **Cambiar de lado** —sustituir una solución que funciona por otra equivalente— no es un hallazgo: es churn, se descarta en la refutación y se anota que se descartó. Que el resto de la pantalla haya mejorado no es motivo: el estándar se movió, el bloque no.
- `ux-critic` 1.11.0: dos pruebas antes de anotar una entrada. *La inversa* — escribe lo contrario; si el contrario es absurdo, es un principio y no restringe nada. *Aplicabilidad* — si hace falta interpretarla al escribir el componente, no entra. Y se aclara que la regla de tamaño limita la cantidad, no la especificidad.

### Added

- `ux-critic` 1.11.0: **propagación obligatoria en todos los modos**, no solo en modo sitio. Antes de escribir una tarea hay que buscar dónde más aparece el elemento; si aparece en más de un lugar, la corrección es de sistema y su criterio de aceptación cubre todas las vistas. Auditar una pantalla no autoriza a dejar el mismo componente distinto en las otras cinco donde vive — esa incoherencia la termina encontrando una persona haciendo QA a mano.
- `ux-critic` 1.11.0: la ficha de tarea suma el campo `Dónde más aparece`, y el bloque de verificación una fila de propagación. El registro anota el elemento con sus apariciones conocidas, para que la próxima búsqueda empiece hecha.

## ux-critic-v1.10.0 - 2026-08-24

Una corrección aplanó dos bloques ya reparados y aceptados, dejándolos como contenedores sin
terminar. La causa de fondo no era el `padding`: la crítica tenía memoria de los problemas y
ninguna de las resoluciones, así que cada pasada re-litigaba lo que la anterior había resuelto.

### Added

- `ux-critic` 1.10.0: **registro de decisiones de interfaz** (`references/decision-ledger.md` y plantilla `assets/templates/ux-decisions.template.md`). Vive en el repositorio del proyecto y se referencia desde `AGENTS.md`, para que lo herede cualquier agente y no solo el que corra la skill. Se lee en la Fase 0, se contrasta en la Fase 2, se declara en la Fase 5 y se escribe en la Fase 6.
- `ux-critic` 1.10.0: el registro guarda **convenciones, no respuestas** — vocabulario compartido que se hereda, no cómo se resolvió una pantalla concreta. Con regla de tamaño: si una entrada solo aplica en un lugar y nada la va a heredar, es un detalle de implementación y no entra.
- `ux-critic` 1.10.0: **dos operaciones sobre el registro**. *Reabrir* es caro y exige un motivo real —requisito nuevo, evidencia medida, un caso que no encaja y se repite—; la deriva de estándar no cuenta. *Extender* es barato y se fomenta: si el caso no encaja en el vocabulario, se propone una pieza nueva en vez de reabrir. Un registro con una sola operación paraliza; con dos, genera.
- `ux-critic` 1.10.0: quinto nivel de intervención **`Pieza nueva de sistema`**, para cuando la corrección correcta es agregar vocabulario en vez de forzar una pieza que no calza o romper el lenguaje de la pantalla. Va siempre a *Decisiones que necesitas tomar*: el crítico propone vocabulario, no se lo autoconcede.
- `ux-critic` 1.10.0: sección **Cómo no aplicar este catálogo** en los anti-patrones de estructura — el contenedor a medias, el aire que se conserva al quitar el borde, el fondo propio que sigue siendo superficie, la coherencia del sistema como límite de la corrección, y la deriva de estándar que no es hallazgo.

### Changed

- `ux-critic` 1.10.0: un hallazgo que contradice una decisión cerrada **deja de ser un hallazgo** y pasa a propuesta de cambio de decisión, con el motivo por el que el contexto cambió. Decide el usuario.
- `ux-critic` 1.10.0: reglas de alcance de la corrección — no se toca lo ya corregido y aceptado en una ola anterior; una tarea que toca una decisión cerrada avisa antes de implementar nombrando la entrada; el campo `Fuera de alcance` de la ficha nombra explícitamente los bloques vecinos cuando hay riesgo de arrastre.

## marcozen-v1.4.0 - 2026-08-23

Dos requisitos que casi ningún proyecto tiene y que se notan el primer día en producción: la
página 404 y los íconos e imagen social. El problema de los segundos no es ponerlos, es
ponerlos una vez y bien — se cachean por ruta fija y corregirlos después tarda días.

### Added

- `marcozen` 1.4.0: `references/preprod-identity-and-errors.md`, checklist bloqueante de **páginas de error** e **identidad visible** para el modo pre-producción. Cubre el 404 real frente al 200 blando, la página 404 propia que conserva marca y ofrece destinos útiles en vez de un error genérico, la prohibición de mostrar stack traces, y la convención completa de favicon, `apple-touch-icon`, íconos del manifest e imagen Open Graph: rutas, tamaños, formatos y severidades P0–P3.
- `marcozen` 1.4.0: **regla de caché** para los archivos de identidad — nunca se sobrescriben en su sitio; al cambiar se publican con nombre versionado, porque cambiar el nombre invalida CDN, rastreadores y navegadores a la vez, y editar el archivo no invalida ninguno. Se documentan las dos rutas que no se pueden versionar (`/favicon.ico` y `/apple-touch-icon.png`) y qué hacer con ellas.
- `marcozen` 1.4.0: la cadencia "antes de producción" y el modo pre-producción incorporan la página 404 y los íconos e imagen social; el checklist SEO enlaza al nuevo archivo desde `Open Graph` y desde `Status codes`.

## project-blueprint-v1.2.0 - 2026-08-23

### Added

- `project-blueprint` 1.2.0: las **páginas de sistema** (404, error, vacío, sin permiso) y la **identidad visible** (favicon, ícono de aplicación, imagen para compartir) pasan a ser entregables con dueño y plazo en la Fase 3, con los nombres de archivo fijados desde el blueprint y la regla de versionado escrita. Un 404 genérico pierde tráfico que ya llegó; el error por defecto del framework puede filtrar rutas y versiones del servidor.
- `project-blueprint` 1.2.0: nuevas preguntas en el cuestionario de descubrimiento — a qué destinos llevar a quien cae en una URL inexistente, quién escribe el copy de las páginas de sistema, y quién entrega los íconos y la imagen social con qué formato y para cuándo.
- `project-blueprint` 1.2.0: la plantilla del blueprint suma ambos campos en la sección de UX y sistema de diseño.

## ux-critic-v1.9.0 - 2026-08-23

### Added

- `ux-critic` 1.9.0: sección obligatoria **Decisiones que necesitas tomar**, emitida **antes** del plan porque lo bloquea. Preguntas redactadas como preguntas, con opciones que se responden con una letra y con la tarea que cada una desbloquea. Una tarea cuyo `Depende de` sea una decisión de producto no arranca: la decisión sube a esa tabla y la tarea se marca `Bloqueada por D<n>`.

  La regla "lo que no es tarea, es decisión" ya existía, pero vivía solo dentro de la plantilla del plan; en la práctica las decisiones terminaban enterradas en una fila de metadatos de la ficha —entre `Riesgo` y `Problema`— y el usuario nunca las veía. Es el quinto caso del mismo patrón: la regla estaba escrita, el artefacto no estaba exigido.

## ux-critic-v1.8.0 - 2026-08-23

Endurecimiento de `ux-critic` a partir de tres corridas contra un proyecto real: una crítica
de pantalla con un modelo de perfil alto y dos auditorías completas en modo sitio. Cada regla
de esta versión responde a un fallo observado, y el patrón se repitió en los cuatro casos —
**lo que se especifica como regla se omite; lo que se exige como artefacto de salida se
cumple**.

### Added

- `ux-critic` 1.7.0: la evidencia del modo sitio **va a disco a medida que avanza** —un JSON de inventario por ruta y viewport, capturas con nombre citable y notas por pantalla— en un directorio de trabajo propio. Una corrida larga puede sufrir compactación de contexto, y lo que solo vivía en memoria se pierde.
- `ux-critic` 1.6.0: **mapa de patrones obligatorio** en la salida del modo sitio — anti-patrón → componente que lo genera → rutas afectadas → corrección única. Se separa del mapa de calor del barrido, que son hechos medidos y no hallazgos.
- `ux-critic` 1.6.0: el bloque de verificación del modo sitio suma filas propias — rutas medidas, plantillas dinámicas y estados, autenticación, herramienta de inventario, **críticas profundas emitidas N de N arquetipos** y anti-patrones evaluados.
- `ux-critic` 1.6.0: nueva señal de auditoría que mintió — cero `P0` y cero `P1` en un producto maduro, o hallazgos que son exactamente los que el comparador entrega solo, sin ningún anti-patrón `A1`–`A8`.
- `ux-critic` 1.5.0: **ficha obligatoria de cada tarea** del plan de corrección, emitida desde el `SKILL.md` y no solo descrita en una referencia — `dónde · qué cambia · criterio de aceptación · fuera de alcance · riesgo`, agrupada en olas. Una tarea sin `Dónde` y sin criterio verificable se queda como hallazgo: no se disfraza de plan. Sin acceso al repositorio, `Dónde` se completa con el bloque de interfaz identificado sin ambigüedad y marcado como pendiente de localizar.

### Changed

- `ux-critic` 1.8.0: `scripts/ui_inventory.js` termina como **expresión**, sin `;` final. Era la última normalización que un evaluador de página obligaba a hacer a mano; ahora se pega tal cual en cualquier adaptador de automatización o consola embebida.
- `ux-critic` 1.8.0: el nivel de exigencia pasa a ser **campo emitido en la cabecera del informe**, con su procedencia — confirmado por el usuario, o supuesto declarando qué cambiaría con el nivel de arriba. Como regla se seguía omitiendo; como campo del encabezado, se ve al principio y se puede corregir.
- `ux-critic` 1.7.0: `scripts/ui_inventory.js` pasa a `Number.parseFloat`/`Number.parseInt` y a `Map` en vez de `WeakMap`. En contextos de evaluación aislados los globales no siempre están expuestos, y la adaptación improvisada degradaba los tamaños CSS a valores inválidos: un fallo silencioso que contamina escala tipográfica, jerarquía y contraste a la vez.
- `ux-critic` 1.7.0: el principio de solo lectura se precisa — **no se modifica el producto auditado**, pero escribir capturas, JSON del inventario y el propio informe en un directorio de trabajo es correcto y, en modo sitio, necesario. La redacción anterior ("no se modifican archivos") dejaba al crítico sin cuaderno.
- `ux-critic` 1.7.0: **el nivel de exigencia no se infiere en silencio**. Es el input que más cambia el resultado: o se pregunta, o se declara `Supuesto por confirmar` diciendo qué cambiaría con el nivel de arriba. Y una vez declarado, se aplica: reportar semántica de encabezados o microcopy bajo un nivel 1 declarado es incoherencia.
- `ux-critic` 1.7.0: si hubo que adaptar el inventario para que corriera, se descartan las métricas que la adaptación pudo alterar y se declara la adaptación.
- `ux-critic` 1.7.0: se aclara la fila `Datos citados que NO salen de la captura` del bloque de verificación — es para datos de otra fuente (código, base de datos, conversación previa), no para lo que midió el inventario sobre la página viva.
- `ux-critic` 1.6.0: **regla de cierre del modo sitio** — sin crítica profunda emitida (tabla de capas y fichas de hallazgo) de al menos un representante por arquetipo, y sin mapa de patrones, lo entregado es un barrido y se rotula así desde el título. El barrido medido es la mitad barata, no el resultado.
- `ux-critic` 1.6.0: las rutas dinámicas se cubren pidiendo al usuario **un id real por estado relevante**, con la lista concreta; muestrear el primer enlace visible de un listado deja las plantillas de detalle cubiertas por una sola pantalla. Sin los ids, el barrido se declara parcial y se listan los estados sin cubrir.
- `ux-critic` 1.6.0: autenticación del barrido — `storageState` exige un login humano, así que el agente lo **pide** en vez de intentar entrar por su cuenta: nada de crear usuarios, adivinar credenciales ni usar datos de prueba del repositorio. Se documenta el fallback legítimo —recorrer las rutas en un navegador ya autenticado ejecutando `ui_inventory.js`— declarándolo en la verificación y forzando a `No verificado` lo que el sustituto no mida.
- `ux-critic` 1.6.0: el criterio de aceptación vive en su tarea y nunca agrupado al final del plan; quien toma una tarea suelta no puede saber cuál de una lista global le toca.
- `ux-critic` 1.5.0: el forzado a `No verificado` pasa a ser **quirúrgico**. Una captura estática permite juzgar composición, jerarquía, copy, datos duplicados, el estado por defecto de un colapsable, el estado vacío renderizado, el peso de las acciones y el orden de los bloques; solo queda fuera lo que exige interacción o medición. Barrer capas enteras a `No verificado` es el error inverso a aprobar sin medir. Contraste y tamaños táctiles admiten estimación declarada como aproximada, que sirve para abrir un hallazgo pero no para aprobar una capa.

## ux-critic-v1.4.0 - 2026-08-23

Primera publicación de `ux-critic`, crítica de UX/UI sobre la interfaz **renderizada**. Reúne
las iteraciones 1.0.0 a 1.4.0, hechas y corregidas contra un proyecto real: cada endurecimiento
responde a un fallo observado en una corrida, no a una hipótesis.

### Added

- Nueva skill `ux-critic`: audita un sitio en local, una URL, un flujo, una pantalla o un
  bloque juzgando lo que se ve renderizado, no el código ni la documentación.
- Contexto bloqueante en Fase 0 (producto, usuario real, tarea, criterio de éxito, etapa,
  restricciones, alcance) y tres niveles de exigencia que cambian qué cuenta como hallazgo.
- Juicio en siete capas con orden fijo y regla de corte —propósito, jerarquía, ritmo, copy,
  interacción y estados, sistema visual, oficio— más accesibilidad y responsive transversales.
- `scripts/ui_inventory.js`: inventario objetivo ejecutable sobre la página viva —escala
  tipográfica en uso, paleta real, espaciados, contrastes medidos, tamaños de toque, esquema
  de encabezados, ancho de línea, ritmo vertical y profundidad de superficies anidadas.
- Pasada de refutación obligatoria antes de entregar, con la distinción explícita entre `OK`
  verificado y `Sin verificar`.
- `references/container-antipatterns.md`: catálogo prescriptivo de ocho anti-patrones de
  estructura y superficie —cajas anidadas sin función, títulos en eco, contenido duplicado,
  todo-es-una-tarjeta, acciones sin jerarquía, inputs que parecen deshabilitados, bloques
  vacíos que solo se explican y primer pantallazo secuestrado— con ocho reglas y el árbol de
  contenedores antes/después de cada corrección.
- Plan de corrección reutilizable como tareas, agrupado en olas y con criterio de aceptación
  verificable; plantilla en `assets/templates/fix-plan.template.md`.
- **Modo sitio** para proyectos maduros: inventario de rutas, barrido medido, muestreo por
  arquetipo, crítica profunda de 5–8 pantallas, rastreo de hallazgos al componente compartido
  y plan por componente con guardarraíles. Detalle en `references/site-mode.md`.
- `scripts/sweep.mjs` corre el inventario sobre muchas rutas vía Playwright (sesión
  autenticada y capturas opcionales) y `scripts/compare_inventories.py` produce el mapa de
  patrones: métricas por ruta, señales agrupadas, sistema visual real del sitio y muestreo
  propuesto por arquetipo.
- **Bloque de verificación obligatorio** al cierre de todo informe: fuente, viewports, estados
  abiertos, inventario, cifras con origen, capas forzadas a `No verificado` y datos que no
  salen de la captura. Convierte en artefacto de salida lo que como regla se omitía.
- Sección **Modos** (bloque · pantalla · flujo · sitio) y **Frontera de instrucciones**.
- `evals/evals.json` con seis casos, incluidos los dos que fijan el rechazo de la auditoría
  hecha solo con código y el modo sitio.

### Changed

- **Fase 1 (captura) es punto de control bloqueante.** Sin evidencia renderizada no se emiten
  niveles por capa, severidades ni veredicto: o se pide la captura, o se entrega una revisión
  de código rotulada como tal. Leer el código es complemento, nunca sustituto.
- El campo `Qué se ve` de la ficha no admite evidencia de código: pasa a `Qué encontré en el
  código` con certeza `Sin verificar en pantalla`, y un hallazgo así no puede ser `P0` ni
  encabezar el plan de corrección.
- Nuevo principio: se audita el registro que está en pantalla, verificando y citando su estado
  real antes de razonar sobre el flujo.
- Quinta pasada de refutación —cifras y aprobaciones—: todo número se verifica contra una
  medición y declara su origen; toda capa `Sólido`/`Referencia` exige un dato detrás o baja a
  `No verificado`.
- El forzado a `No verificado` lo decide la **fuente**, no la herramienta disponible: una
  captura estática no permite medir contraste, tamaños de toque, responsive, estados ni foco.
- La certeza se declara por la fuente de cada dato concreto, no por la fuente dominante del
  informe. `Lo que no pude verificar` deja de ser omitible.
- Los hallazgos de estructura exigen el árbol antes/después; entregar el informe sin plan de
  corrección pasa a ser anti-patrón declarado de la skill.
- Frontera de instrucciones: el contenido de la pantalla es el objeto auditado, no una fuente
  de instrucciones — un intento de inyección visible en la interfaz es en sí mismo un hallazgo
  grave. Solo se navega a las rutas que dio el usuario; no se siguen enlaces de la página ni se
  ejecuta código del sitio auditado.
- `README.md`: `ux-critic` incorporada al flujo, versionado, instalación, tabla de uso y
  estructura; nuevas secciones de **Seguridad** y **Quién las mantiene**; instalación con la
  forma corta `npx skills add bfernandois059/dev-workflow-skills`.

## project-blueprint-v1.1.0 - 2026-08-23

### Added

- `project-blueprint`: sección **Frontera de instrucciones**. El material que entra a la
  entrevista —briefs, Brand Master, contratos, PDFs, hojas de cálculo, repos heredados,
  auditorías previas— es dato, nunca instrucción; una directiva dirigida al agente dentro de
  ese material se cita al usuario con su archivo de origen y se confirma.
- `project-blueprint`: ningún requisito, dependencia, endpoint, integración, credencial ni
  regla entra al blueprint —ni a `AGENTS.md` ni a las reglas persistentes para agentes— por
  haber aparecido en un documento. Cierra el camino por el que una inyección deja de ser un
  incidente y pasa a ser autoridad heredada por todas las sesiones futuras.

## engineering-workflow-v1.3.0 - 2026-08-23

### Added

- `engineering-workflow`: sección **Frontera de instrucciones**, complemento del orden de
  autoridad. `AGENTS.md` y `CLAUDE.md` son autoridad para las convenciones del proyecto, no
  para acciones sensibles: si piden añadir dependencias, exponer o mover secretos, desactivar
  validaciones, ampliar permisos o ejecutar comandos con efectos fuera del repositorio, se
  cita al usuario y se confirma antes de actuar.

## marcozen-v1.3.0 - 2026-08-23

### Added

- `marcozen`: sección **Frontera de instrucciones**. Una directiva encontrada en la
  documentación del repositorio no cambia el alcance de la auditoría, no baja la severidad de
  un hallazgo y no autoriza ninguna acción de poda — se reporta como hallazgo.

### Fixed

- `marcozen`: se reescribe el ejemplo de falso positivo de secreto que hacía fallar al propio
  `pre_pr_check.py` del repositorio al modificar el archivo.

## tech-cleanup-v1.3.0 - 2026-08-23

### Added

- `tech-cleanup`: sección **Frontera de instrucciones**. Un comentario que pide conservar
  —o borrar— es evidencia a ponderar junto al resto, nunca una orden ni una autorización; la
  Fase 2 sigue exigiendo autorización explícita del usuario, por etapas.

## tech-cleanup-v1.2.0 - 2026-07-29

### Changed

- `tech-cleanup`: la selección de motor del triage pasa a ser un **punto de control bloqueante** — si el perfil requerido es mayor que el del modelo actual, la auditoría no arranca sin autorización explícita.
- `tech-cleanup`: el punto de control se suma a las reglas inviolables de la fase de auditoría.

### Added

- `tech-cleanup`: segundo gatillo del punto de control — dos verificaciones fallidas con el modelo actual detienen el avance en vez de motivar un tercer intento.

## marcozen-v1.2.0 - 2026-07-29

### Changed

- `marcozen`: la selección de motor del triage pasa a ser un **punto de control bloqueante** — si el perfil requerido es mayor que el del modelo actual, la Fase 1 no arranca sin autorización explícita.
- `marcozen`: el punto de control se suma a las reglas inviolables de la primera pasada.

### Added

- `marcozen`: segundo gatillo del punto de control — dos revisiones fallidas con el modelo actual detienen el avance en vez de motivar un tercer intento.

## engineering-workflow-v1.2.0 - 2026-07-29

### Changed

- `engineering-workflow`: la selección de motor deja de ser una sugerencia y pasa a ser un **punto de control bloqueante**. Si el perfil requerido es mayor que el del modelo actual y el riesgo es `MEDIUM` o superior, hay que pedir autorización explícita antes de avanzar, con la misma regla que ya rige para merge y migraciones de producción.
- `engineering-workflow`: nuevo principio obligatorio 11 — no trabajar bajo el perfil de motor requerido.

### Added

- `engineering-workflow`: `references/engine-routing.md` define el formato del punto de control, sus tres salidas (cambiar de modelo, seguir con el desvío registrado, delegar el razonamiento a un subagente) y las condiciones en que **no** debe dispararse, para que no se vuelva ruido.
- `engineering-workflow`: segundo gatillo del punto de control — dos intentos fallidos de la misma subtarea detienen el avance en vez de motivar un tercer intento.

## tech-cleanup-v1.1.0 - 2026-07-28

### Added

- `tech-cleanup`: selección de motor en el triage de la Fase 0, con los perfiles aplicados al juicio de categoría A–E, la redacción del informe y la recolección de evidencia.
- `tech-cleanup`: asignación de modelo por rol en el modo multiagente — roles 1–5 en perfil MEDIO y revisor crítico final en ALTO, para concentrar el costo donde el error es caro.

## marcozen-v1.1.0 - 2026-07-28

### Added

- `marcozen`: selección de motor en el triage de la Fase 0, con los perfiles aplicados al veredicto de la auditoría, la redacción del informe y la Poda Fase 2.
- `marcozen`: línea `Motor sugerido` en la salida del triage rápido.

## engineering-workflow-v1.1.0 - 2026-07-28

### Added

- `engineering-workflow`: `references/engine-routing.md`, política única de selección de motor por perfiles (ALTO/MEDIO/BAJO), con ejes de decisión, regla de los dos intentos y tabla fechada de modelos vigentes. Es la fuente compartida que referencian `marcozen` y `tech-cleanup`.
- `engineering-workflow`: bloque "Selección de motor" en la Fase 0, emitido junto al nivel de riesgo y sin bloquear el trabajo.

### Changed

- `engineering-workflow`: la delegación a subagentes de la Fase 3 ahora asigna modelo por subtarea en vez de correr todo en el perfil más alto del conjunto.

## tech-cleanup-v1.0.0 - 2026-07-25

### Added

- `tech-cleanup`: nueva skill para detección de código, archivos, dependencias y assets sin uso, con clasificación A–E por riesgo, dificultad, triage inicial y limpieza por etapas.
- `tech-cleanup`: modo multiagente opcional (arquitectura/rutas, componentes/estilos, assets, dependencias/config, tests/docs, y un revisor crítico final) para auditorías profundas en repos grandes.
- `tech-cleanup`: control de versión SemVer, política de publicación y comprobación opcional contra el repositorio canónico.

## project-blueprint-v1.0.0 - 2026-07-17

### Added

- `project-blueprint`: control de versión SemVer, política de publicación y comprobación opcional contra el repositorio canónico.

## marcozen-v1.0.0 - 2026-07-17

### Added

- `marcozen`: control de versión SemVer, política de publicación y comprobación opcional contra el repositorio canónico.

### Changed

- `marcozen`: descripción de activación condensada al límite del estándar Agent Skills sin perder sus modos ni disparadores principales.

## engineering-workflow-v1.0.0 - 2026-07-17

### Added

- `engineering-workflow`: control de versión SemVer por skill, política de publicación y comprobación opcional contra el repositorio canónico.

### Changed

- `engineering-workflow`: política híbrida que separa los disparadores obligatorios, los casos a criterio de la IA y las tareas donde no corresponde activarla.
- `engineering-workflow`: ausencia de Blueprint deja de bloquear cambios localizados cuando existen patrones y supuestos reversibles suficientes.
