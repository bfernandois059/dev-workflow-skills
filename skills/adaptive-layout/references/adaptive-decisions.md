# Decisiones de adaptación

Referencia de consulta de `adaptive-layout`. Contiene el desarrollo completo de secciones que el
`SKILL.md` resume en pocas líneas. **No se recorre entera**: se abre la sección que la tarea
necesita. El `SKILL.md` sigue siendo el contrato; esto es su detalle.

Los patrones por componente siguen en [`adaptive-patterns.md`](adaptive-patterns.md).

## Clasificar qué debe sobrevivir

Ante cualquier elemento en disputa por espacio, evalúa contextualmente su naturaleza:

- **Capacidad funcional** (filtrar, guardar, exportar, navegar, ordenar, abrir detalle): debe seguir
  disponible si pertenece al alcance de la pantalla.
- **Información necesaria** (datos para identificar registros, comparar opciones, decidir o
  completar la tarea): debe seguir siendo recuperable.
- **Contexto** (datos para entender sobre qué se opera: entidad activa, filtros aplicados, paso
  actual, periodo): puede reubicarse o requerir disclosure, pero no desaparecer si su ausencia vuelve
  ambigua la tarea.
- **Apoyo visual** (refuerzo de marca, evidencia visual, diagramas explicativos): su permanencia
  depende de su rol real en la experiencia aprobada (ver sección de Media).
- **Decoración** (fondos ornamentales, texturas, ilustraciones accesorias): puede reducirse u omitirse
  legítimamente si no aporta capacidad ni comprensión.

Esta clasificación es una herramienta interna de decisión para guiar la adaptación, no un checklist
burocrático que deba transcribirse en cada entrega.

---

## Continuidad de estado entre representaciones

Cuando una misma tarea o capacidad cambia de presentación entre tamaños:

```text
sidebar → drawer
tabla → resumen/detalle
tabs → selector desplegable
toolbar → menú overflow
filtros fijos → sheet modal
master/detail → navegación en dos pasos
```

El estado significativo **debe conservarse íntegramente a través de la transición**:

- Filtros activos y términos de búsqueda.
- Selección de registros o entidad activa.
- Pestaña seleccionada, ordenamiento y paginación.
- Campos editados y borradores en progreso.
- Estado de acordeones o secciones expandidas.

> **Responsive adaptation must preserve meaningful state when the representation changes.**

Si en desktop el usuario tenía seleccionado el cliente `#123` o el filtro `Región = Metropolitana`,
reducir la ventana o pasar a mobile debe mostrar al cliente `#123` en la vista de detalle y el filtro
activo en el sheet. Perder el contexto de trabajo y resetear la vista al listado inicial vacío es un
fallo adaptativo grave.

---

## Viewport ≠ dispositivo ≠ contexto ≠ intención

> **A viewport width does not tell you why the user is there.**

Un ancho reducido es una restricción de espacio físico disponible para renderizar, no evidencia
de qué busca el usuario ni de su nivel de experiencia. No asumas automáticamente:

```text
mobile  → usuario apurado, necesita menos información, solo touch
desktop → usuario avanzado, sesión larga, solo teclado y ratón
```

Un viewport estrecho puede ser:

- Un teléfono móvil.
- Una ventana redimensionada o reducida en un monitor de escritorio.
- Una sesión de pantalla dividida (split screen) en desktop.
- Una tablet en multitarea horizontal.
- Una vista embebida (webview) dentro de otra aplicación.

Y un dispositivo grande puede operarse mediante pantalla táctil o stylus, del mismo modo que un
dispositivo pequeño puede conectarse a teclado o puntero externo.

> **Layout constraints and input modality are related in practice, but one does not prove the
> other.**

No elimines datos avanzados ni recortes capacidades operacionales asumiendo que "en mobile se
necesita menos". Y no transformes automáticamente `hover → tap` o `tooltip → bottom sheet` solo
porque bajó el breakpoint: toma decisiones según espacio disponible, tarea conocida, jerarquía y
contenido real.

---

## Viewport breakpoint vs container constraint

> **Respond to the constraint that actually changes.**

Antes de vincular una transformación a una media query de ventana, hazte esta pregunta:

*¿Este componente necesita adaptarse porque cambió el viewport general o porque cambió el espacio que su contenedor inmediato le entrega?*

- **Viewport breakpoint**: adecuado para el shell global, la navegación principal, el layout de la
  página, encabezados y pies.
- **Container constraint** (container queries o layouts elásticos locales): adecuado para
  componentes modulares que pueden colocarse en distintos contextos (sidebar, modal, columna de
  dashboard, widgets de retícula) y cuyo comportamiento depende de su propio ancho disponible.

No inventes dependencias ni fuerces una tecnología si el proyecto no la usa; respeta el tooling
existente y responde a la restricción que realmente cambia.

---

## Variabilidad real de contenido

No elijas una transición o un breakpoint basándote en que "con el texto de ejemplo cabe":

- Comprueba nombres reales largos, cifras grandes, textos localizados/traducidos y estados dinámicos.
- La composición adaptativa debe tolerar variación razonable sin desbordar ni cortar información
  crítica.
- No crees un breakpoint específico para cada string extremo: resuelve el envoltorio, el espaciado y
  el truncamiento accesible dentro de la composición general.

---

## Tablas y datos densos

> **Una tabla no se convierte automáticamente en cards en mobile.**

Las tablas existen a menudo porque el usuario necesita **comparar filas y columnas**. Convertir
cada registro en una tarjeta puede destruir exactamente esa capacidad.

**Identifica la tarea antes de elegir la estrategia:**

| Estrategia | Cuándo corresponde |
|---|---|
| **Scroll horizontal contenido** | Las columnas deben compararse y la estructura tabular importa. El scroll vive **dentro** de la tabla; no produce overflow horizontal de la página |
| **Columnas prioritarias** | Se muestran primero las necesarias para identificar y decidir; las secundarias se revelan en detalle, se expanden o quedan en otra vista. **No se eliminan datos necesarios** |
| **Columna clave fija** | El usuario necesita conservar contexto mientras se desplaza horizontalmente |
| **Resumen → detalle** | Cada fila es una entidad que normalmente se inspecciona de a una |
| **Cards** | La tarea real es **leer entidades individuales**, no comparar columnas entre registros |

Cards es una opción legítima, no una prohibición ni un default. Lo inválido es elegirla porque
*"mobile usa cards"*.

### Densidad en sistemas operacionales

Un CRM, una intranet o una herramienta administrativa **no se convierte en una landing espaciosa
al pasar a mobile**. Se preservan velocidad, scanning, acciones frecuentes, información
operacional y contexto suficiente.

La densidad simultánea sí puede bajar —hay menos espacio—, pero mediante **prioridad, agrupación,
disclosure, navegación contextual y acciones progresivas**, no por eliminación indiscriminada.
Una pantalla más pequeña no significa que el usuario necesite menos información.

---

## Navegación y acciones

**Navegación.** Adáptala según la arquitectura existente, la cantidad de destinos, su frecuencia,
la profundidad y la distinción entre acciones globales y contextuales. `sidebar → drawer`,
`navegación horizontal → menú compacto`, o destinos primarios persistentes con los secundarios en
menú: son opciones, **ninguna es receta universal**.

**No inventes una arquitectura de información nueva y no reduzcas diez destinos a cuatro porque
no caben.** La estructura funcional permanece; cambia cómo se accede a ella.

**Acciones.** Preserva la prioridad y la accesibilidad de las acciones, no una visibilidad
permanente dogmática:

> **Preserve action priority and reachability, not a universal physical position.**

Una acción primaria frecuente o dominante debe conservar su jerarquía, descubribilidad y acceso
predecible desde el punto de decisión de la tarea. Sin embargo, no todo flujo exige un botón fijo
en pantalla todo el tiempo:
- Acciones contextuales que aparecen tras seleccionar un registro o elemento son legítimas.
- Acciones al final de un formulario donde se completa la decisión se colocan donde corresponde leerlas.
- Barras fijas inferiores pueden ser útiles en mobile cuando hay scroll largo, pero innecesarias en desktop.
- **Evalúa la fricción añadida:** si una acción **frecuente** pasa a un menú o submenú, evalúa el
  costo de acceso; si el usuario la ejecuta constantemente, no debe quedar enterrada.
- **Acciones destructivas:** comprueba que una acción destructiva no gane protagonismo indebido por
  quedar aislada en una fila tras apilarse.
- **Iconos vs etiquetas:** agrupa las secundarias cuando convenga, evita toolbars saturadas y no
  sustituyas etiquetas esenciales por iconos mudos solo para ganar ancho.

---

## Media e imágenes: evaluar el rol

> **Preserve the visual role when the role matters; do not preserve an asset merely because it
> existed on desktop.**

En lugar de asumir dogmas como *"una imagen nunca se elimina en mobile"* o su opuesto *"en mobile
las imágenes estorban"*, pregúntate:

*¿Qué rol cumple esta imagen en la experiencia aprobada?*

- **Rol estructural o esencial:**
  - Evidencia de producto o catálogo (e-commerce, inventario).
  - Fotografía principal de identificación (inmobiliario, fichas, proyectos).
  - Diagrama, gráfico o explicación visual necesaria para la tarea.
  - Hero cuya dirección visual aprobada depende intrínsecamente de esa imagen.
  *Preserva su rol:* adapta crop, proporción (`aspect-ratio`), punto focal, reordenamiento con el
  texto o escala. No la elimines simplemente porque incomoda el layout.
- **Rol decorativo, redundante o atmosférico:**
  - Fondos ornamentales, texturas o ilustraciones accesorias.
  - Imágenes duplicadas de apoyo que no aportan evidencia ni capacidad.
  *Tratamiento legítimo:* puede reducirse, diferirse u omitirse si la dirección aprobada y la tarea
  sobreviven íntegramente sin ella.

---

## Herramientas: la herramienta sigue al problema

Usa primero lo que el proyecto ya tiene: CSS, Tailwind, grid, flex, container queries, primitives
y librerías de componentes existentes.

> **Responsive adaptation does not justify rebuilding capabilities the project already has.**

Si el proyecto ya cuenta con drawers, sheets, dialogs, popovers, responsive tables o librerías de
gráficos, apóyate en sus capacidades antes de construir otra implementación paralela solo para
mobile:

- **No reconstruyas gráficos a mano** con SVGs artesanales si el proyecto ya integra una librería de
  visualización; la mayoría ya incluye opciones responsivas.
- **No inventes overlays caseros** si existe un primitive de sheet, drawer o dialog competente y
  accesible en el codebase.
- **No introduzcas JavaScript** para algo que CSS resuelve bien.
- **No fuerces una solución CSS extremadamente compleja** cuando el comportamiento pedido
  necesita estado real de interfaz.
- **No crees hooks genéricos de `isMobile`** para decisiones que el layout resuelve
  declarativamente, ni uses render condicional por ancho cuando una sola estructura correcta
  sirve para todos los tamaños.
- Cuando **sí** hay una diferencia funcional real de representación, usa el patrón técnico que el
  proyecto ya emplea.

**Componentes.** Puedes crear o modificar los componentes locales que la adaptación necesite; no
evites uno por minimizar archivos ni dupliques la pantalla entera en dos versiones sin
necesidad. Si descubres que muchas pantallas resuelven el mismo patrón responsive de formas
distintas: **resuelve tu alcance, señala el patrón y deriva la consolidación a
`component-architecture`.** No amplíes el PR.
