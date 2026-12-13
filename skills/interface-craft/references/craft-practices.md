# Prácticas de craft

Referencia de consulta de `interface-craft`. Contiene el desarrollo completo de secciones que el
`SKILL.md` resume en pocas líneas. **No se recorre entera**: se abre la sección que la tarea
necesita. El `SKILL.md` sigue siendo el contrato; esto es su detalle.

## Los tres modos de fallo

### Diseño tímido

Señales: se toca solo `padding` y `radius`; se sube un `font-weight` y se declara resuelta la
jerarquía; se evita crear un componente porque "son más líneas"; se deja la composición original
intacta aunque sea la causa del problema.

**Alcance funcional y ambición visual son dimensiones distintas.** Mantener acotado *qué hace* la
pantalla no obliga a mantener tímido *cómo se ve*.

La ambición aplica **al eje que la tarea mueve**. Conservar las interacciones y la estructura
durante un rediseño visual no es timidez: timidez es no resolver lo que se pidió.

### Mejora con pérdida

Señales: el diff elimina `hover:`, `transition`, `onKeyDown` o `aria-*` que nadie mencionó; el
archivo fue reescrito completo para un cambio localizado; componentes renombrados, movidos o
fusionados sin que la tarea lo pidiera; una corrección de experiencia que de paso cambió
tipografía, colores o spacing; estilos del sistema reemplazados por valores nuevos; un estado
(loading, error, vacío) que existía y ya no se renderiza.

La causa casi nunca es una mala decisión: es **no haber hecho la línea base**.

### Diseño genérico

Antes de implementar o comprometer una composición, aplica la **prueba de genericidad** (*Genericity test*):

> **Si reemplazo el contenido por el de otro producto completamente distinto, ¿esta composición seguiría funcionando prácticamente igual?**

Si la respuesta es sí, comprueba qué parte de la estructura está justificada por el contenido, la tarea o el producto actual. Que un patrón sea reutilizable no lo vuelve incorrecto; el problema aparece cuando ninguna decisión relevante responde al caso concreto. Pregúntate: *¿estoy usando esta estructura porque responde a esta tarea o porque es el patrón más fácil de generar?*

Combinaciones que delatan la fórmula cuando aparecen **sin justificación**: todo dentro de
tarjetas; tarjetas dentro de tarjetas; radius excesivo; sombras decorativas constantes; gradientes
gratuitos; blobs y decoraciones sin función; badges innecesarios; icono + título + texto repetido
en cada sección; títulos gigantes con poco contenido; grillas perfectamente simétricas para
contenido que no lo es; cada bloque con su propia superficie; CTA repetidos; labels pequeños en
mayúsculas por todas partes; interfaz excesivamente aireada en una aplicación de alta densidad.

**Ninguno está prohibido.** Todos son correctos cuando cumplen una función. Lo que se prohíbe es
usarlos como relleno de una decisión que no se tomó.

> **Los patrones familiares son útiles; la composición genérica no es familiaridad.**

La alternativa no es originalidad por sí misma. Es **composición propia del problema**: asimetría cuando el
contenido es asimétrico, contraste de escala cuando hay algo dominante, ritmo editorial cuando hay
narrativa, disclosure cuando hay profundidad, agrupaciones desiguales cuando los grupos son
desiguales, espacio de descanso cuando hace falta respirar, densidad intencional cuando el trabajo
es comparar.

La creatividad se justifica si mejora comprensión, prioridad, carácter, diferenciación, percepción
de calidad o facilidad de uso. Si no mejora ninguna, es ruido.

---

## Herramientas y librerías

> **Minimizar dependencias es una restricción válida; minimizar la calidad de implementación no lo es.**
> **Agregar una librería donde el código nativo es más simple es igualmente una mala decisión.**

La cantidad mínima de código no es un objetivo de diseño. El objetivo es la solución más
simple, sólida y mantenible que entregue el resultado esperado.

Antes de construir a mano una capacidad: **inspecciona qué usa ya el proyecto** → reutilízalo si
es adecuado → si no existe, evalúa una dependencia estándar y mantenida cuando resuelva mejor el
problema.

| Necesidad | Construir a mano | Usar librería |
|---|---|---|
| Gráficos | Visuales simples, iconografía, formas específicas, un sparkline controlado | Ejes, escalas, tooltips, leyendas, series múltiples, interacción, accesibilidad, zoom/pan |
| Motion | Transiciones y hover con CSS | Gestos, secuencias coordinadas, estados de entrada/salida orquestados |
| Primitives accesibles | — | Focus trapping, navegación por teclado, portals, dialogs, menus, combobox, tooltips sofisticados |
| Tablas | Listado simple con orden fijo | Sorting, filtering, paginación, selección, resizing, columnas configurables |

Dos reglas de corte, en las dos direcciones:

- **No reimplementes a mano lo que una librería ya presente resuelve bien.** Dibujar un gráfico
  complejo en SVG o escribir cientos de líneas de CSS/JS para evitar una dependencia que el proyecto
  ya tiene no es austeridad: es fragilidad con más trabajo.
- **No agregues una dependencia por una operación trivial.** Debe reducir complejidad real, no
  trasladarla. Si el proyecto ya tiene una solución para eso, se usa esa y no se introduce una
  segunda.
- **Las librerías no autorizan un rediseño técnico transversal.** Resolver una vista concreta con una
  librería adecuada no autoriza a migrar el resto de las pantallas del proyecto ni a reescribir
  soluciones existentes fuera del alcance asignado.

Cuando agregues una dependencia, justifícala en una línea —qué resuelve, qué alternativa se
descartó— y respeta la política de dependencias de `engineering-workflow`.

---

## Componentes

Puedes crear los componentes que la interfaz actual necesite. **No optimices por número de
archivos ni por número de líneas.**

Cuatro errores simétricos, todos fuera de criterio:

- evitar un componente porque "son más líneas";
- construir una página monolítica para no crear archivos;
- extraer todo a microcomponentes sin responsabilidad propia;
- iniciar una refactorización transversal que nadie pidió.

Si al implementar descubres que el patrón se repite en muchas pantallas y merece consolidación
general: **resuelve bien tu alcance, señala el patrón y deriva la consolidación a
`component-architecture`.** No amplíes el PR de producto por iniciativa propia.

Crear componentes para lo que la interfaz **nueva** necesita es parte del trabajo. Reorganizar
los que ya existían es estructura, y tiene [presupuesto propio](../SKILL.md#editar-sobre-lo-existente).

---

## Estructura del documento

La interfaz se ve en el render, pero se mantiene en el marcado. Un resultado visualmente
impecable que solo un agente puede editar —todo `div`, sin encabezados, sin párrafos, secciones
que se rompen al mover una— traslada el costo a la próxima persona que abra el archivo o el
builder.

> **El contenido lleva el elemento que dice qué es; la presentación puede usar los envoltorios que necesite.**

Esto no limita la composición. Un diseño ambicioso puede necesitar capas, overlays y wrappers;
lo que se decide aquí es **qué elemento recibe cada nodo**, no cuántos nodos tiene el diseño.

- **Contenido → elemento con significado.** Regiones con `header`, `nav`, `main`, `section`,
  `aside`, `footer`; unidades autónomas —una card de producto, una entrada, un testimonio— con
  `article`; títulos con `h1`–`h6`; texto corrido con `p`; colecciones con `ul`/`ol`; imagen con
  leyenda con `figure`/`figcaption`; acciones con `button`; navegación con `a`. Una `section`
  tiene un encabezado que la nombra; si no lo tiene, probablemente es un `div`.
- **Presentación → `div` o `span`, sin culpa.** Capas de fondo, overlays, wrappers de grid o de
  motion, decoraciones. La decoración sin contenido no se anuncia a tecnologías de asistencia
  (`aria-hidden`, `alt=""`).
- **Encabezados por estructura, no por tamaño.** Un `h1` por página y niveles sin saltos dentro
  de cada región. Si un título debe verse más chico, se estiliza; no se baja a `h4`. Un texto que
  se ve grande pero no titula nada no es un encabezado.
- **Cada sección se sostiene sola.** Mover, ocultar o eliminar una sección no rompe ni desplaza a
  las demás. Lo que lo impide: márgenes negativos que montan una sección sobre la vecina,
  posicionamiento absoluto anclado a otra sección, selectores que cruzan secciones (`+`, `~`,
  `:nth-child` sobre secciones), `z-index` entrelazados, espaciado entre secciones que solo
  funciona en un orden. Cuando el diseño pide un solape entre bloques, se construye dentro de un
  contenedor que lo declara, no repartido entre dos secciones.
- **Anidar solo lo que la presentación necesita.** Un envoltorio existe porque aporta layout,
  superficie o comportamiento. Si al quitarlo el render no cambia, sobra.
- **Nombres solo donde hacen falta.** Lleva nombre propio —clase, id, etiqueta en el builder— el
  elemento que necesita estilo o comportamiento propio, y se nombra por su **rol en el
  componente**, no por su ruta en la página: `card__title`, no
  `home-features-grid-card-content-title`. Con la convención del proyecto —BEM u otra—, un nivel
  de elemento basta; un envoltorio que solo agrupa no necesita nombre. Donde el stack estiliza con
  utilidades en el marcado, no se inventan nombres.
- **Reutilizar antes de crear.** Un valor o patrón que se repite usa el mecanismo de reutilización
  del proyecto —tokens, variables, clases compartidas, componentes—, y antes de construir se
  revisa qué existe. Estilar cada elemento por separado con valores directos es la misma
  dispersión que [respetar el sistema](../SKILL.md#respetar-el-sistema-no-significa-copiar-lo-que-hay)
  prohíbe, solo que más difícil de ver.

### El stack decide cómo, no qué

Estos principios no dependen del stack: son HTML y criterio de mantenimiento, y valen igual en
Next, Astro, WordPress o un builder visual. Lo que depende del stack es **cómo** se expresan:
dónde viven los tokens, cómo se nombran las clases, qué es un componente, cómo se elige la
etiqueta de un elemento.

- **Si el stack o la plataforma tiene sus propias skills, documentación o convenciones**, se
  cargan y se siguen para el cómo. Esta skill no las reemplaza ni inventa reglas de una
  herramienta que no documenta.
- **Si el proyecto ya tiene una convención** de nombres o de estilo, se continúa: es parte de la
  estructura que se [preserva](../SKILL.md#qué-eje-mueve-la-tarea-y-qué-se-preserva). Si el usuario pide una
  —BEM, por ejemplo—, se aplica con el criterio de arriba.
- **Lo que el stack no puede expresar** se declara en la entrega en vez de resolverse con un
  atajo: una herramienta que no deja elegir la etiqueta de un bloque, una librería que fuerza
  wrappers.

Pruebas y señales de falla en
[`references/craft-criteria.md`](craft-criteria.md#estructura-y-marcado).
