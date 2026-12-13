# Prácticas de auditoría

Referencia de consulta de `ux-audit`. Contiene el desarrollo completo de secciones que el
`SKILL.md` resume en pocas líneas. **No se recorre entera**: se abre la sección que la tarea
necesita. El `SKILL.md` sigue siendo el contrato; esto es su detalle.

## Separar síntoma observado de causa inferida

> **Observe the failure; label the hypothesized cause as inference until verified.**

Si observas que tres personas vuelven al listado y deben reconstruir sus filtros, ese es el síntoma
observado (`Verificado`). Que el estado no persista porque el componente se desmonta o la URL no
guarda los parámetros es una causa técnica inferida (`Inferido`) hasta verificar el código. No
presentes hipótesis técnicas como hechos vistos.

Esto aplica también a las explicaciones psicológicas: evita muletillas automáticas como *"esto
genera carga cognitiva"*. Describe el costo observable concreto: *"la persona debe recordar cuatro
valores de la pantalla anterior para poder decidir aquí"*. Es más preciso y accionable.

---

## No diagnosticar estados mentales sin evidencia

No afirmes sin evidencia empírica directa:
- *"el usuario está confundido"*;
- *"el usuario se siente inseguro"*;
- *"esto genera ansiedad"*;
- *"la persona no confía"*.

Prefiere describir los hechos observables y sus costos funcionales: la acción no comunica su
resultado; dos opciones no se distinguen en pantalla; el costo aparece después de decidir; no
existe confirmación de guardado; la persona debe probar a ciegas para entender. Si existe
investigación cualitativa real que documenta la reacción del usuario, cítala como evidencia.

---

## Convenciones como contexto, no como prueba

> **A convention is supporting context, not proof of a problem.**

Evita emitir hallazgos formulados como *"las best practices dicen que…"* o *"normalmente se
recomienda…"*. Una convención o patrón conocido sirve para plantear una hipótesis de trabajo; el
hallazgo real exige demostrar un costo demostrable para esta persona, en esta tarea y bajo este
contexto.

---

## Cuando no hay render disponible

No bloquees automáticamente. Puedes ejecutar una **UX risk review** sobre flujo aparente,
labels, estructura del formulario, estados contemplados, mensajes, decisiones de navegación y
condiciones visibles en el código. Rotúlala explícitamente:

> **UX risk review basada en implementación; no se verificó la experiencia renderizada.**

Y no afirmes *"el usuario no ve…"*, *"visualmente compite…"*, *"el CTA domina…"* si no lo
viste. **No uses severidad visual basada en código.** Declara qué habría que comprobar en
pantalla para convertirla en auditoría.

---

## Evaluar costo a la tarea

### Auditar costo de tarea, no presencia de patrones

> **Audit the cost to the task, not the presence of a pattern.**

No emitas hallazgos porque una pantalla contenga un modal, un dropdown, un scroll, un formulario
largo, una tabla densa, muchas acciones, varias pantallas, un menú secundario, una confirmación o
un disclosure. La pregunta siempre es:

> **¿Qué costo concreto introduce esto para esta persona intentando completar esta tarea?**

El costo demostrable puede ser:
- inducir un error;
- provocar una decisión equivocada o desinformada;
- pérdida de contexto o de trabajo realizado;
- trabajo repetido o pasos redundantes;
- espera o bloqueo innecesario;
- navegación errática o incapacidad de encontrar una acción;
- pérdida de información relevante;
- incertidumbre operativa;
- riesgo irreversible.

Si no existe un costo demostrable para la persona o la tarea, **no fabriques un hallazgo**.

### Fricción accidental vs fricción protectora

> **Friction is a cost to evaluate, not automatically a defect to remove.**

Una interacción adicional o un paso más no es automáticamente un defecto. Distingue tres tipos
de fricción:

1. **Fricción accidental:** pedir el mismo dato dos veces, obligar a reconstruir filtros al volver,
   anidar acciones frecuentes tras tres menús, obligar a retroceder para consultar datos necesarios o
   mostrar confirmaciones redundantes en acciones inocuas. **Candidata prioritaria a reducirse.**
2. **Fricción protectora:** exigir confirmación clara antes de una acción destructiva e irreversible,
   revisar monto y destinatario antes de transferir fondos, advertir que un cambio expondrá datos a
   terceros o verificar cambios críticos de permisos. **Es deseable y necesaria para evitar desastres.**
3. **Fricción necesaria del dominio:** información obligatoria por regulación legal, verificaciones de
   seguridad requeridas o revisiones obligatorias del negocio. **No se elimina solo para acortar el flujo.**

> **Reduce accidental friction; preserve or redesign protective friction according to consequence and reversibility.**

### Cantidad de clics no es puntaje de calidad

> **Interaction count is evidence of effort, not a quality score.**

Evita conclusiones superficiales como *"3 clics = malo, 1 clic = mejor"*. La cantidad de
interacciones evidencia esfuerzo, no calidad de experiencia. Una acción crítica como *"Eliminar
organización"* requiere más deliberación y resguardo que *"Abrir ficha de cliente"*. Evalúa
frecuencia, consecuencia, reversibilidad, riesgo de error, claridad y contexto disponible sin
establecer umbrales universales de clics.

### Opciones y ambigüedad de decisión

> **Reduce decision ambiguity, not necessarily the number of choices.**

No apliques reglas ciegas como *"hay 8 opciones → esconder 5"*. Múltiples opciones visibles son
correctas cuando la tarea las necesita, la persona las conoce, corresponden a un entorno operacional,
permiten comparar o están categorizadas con claridad. El problema aparece cuando compiten sin
jerarquía, son ambiguas, se presentan antes de tener datos para decidir o mezclan acciones
rutinarias con excepcionales. Recomienda jerarquía, agrupación semántica, disclosure progresivo o
mejores etiquetas antes de ocultar capacidades útiles.

### Decisión en el momento correcto

> **Ask for a decision when the person has enough information to make it.**

Detecta decisiones prematuras (elegir plan antes de conocer precio, aceptar términos sin conocer
su alcance, configurar opciones sin comprender qué alteran) e información crítica que llega tarde
(costos adicionales o restricciones revelados en el último paso). El costo es retroceso, decisiones
al azar, frustración y abandono.

### Información en el punto de decisión y continuidad de memoria

> **Keep decision-relevant context available where the decision is made.**

No obligues a recordar información de pantallas previas (dirección, precio, estado, cliente) para
decidir en el paso actual. Proporciona resúmenes, contexto persistente, breadcrumbs o etiquetas
visibles donde se toma la decisión, sin repetir pantallas completas.

> **Do not make the user remember information the interface already knows when that memory is required to continue the task.**

Si la interfaz ya conoce el filtro aplicado, el registro en edición, la restricción activa o el código
seleccionado, muéstralo donde se requiera para continuar. No obligues a memorizar datos que el sistema
ya tiene.

### Continuidad de estado entre pasos y sesiones

Evalúa si al navegar, filtrar, buscar, seleccionar o ingresar borradores se pierde el estado.
Pregunta: **¿perder este estado obliga a repetir trabajo o reconstruir contexto necesario?** Si la
respuesta es sí, es un hallazgo UX legítimo.

### Defaults y automatización: ahorro vs sorpresa

> **Automation is helpful when it removes work without hiding consequential decisions.**

Preseleccionar, autocompletar o guardar automáticamente ahorra esfuerzo, pero debe evaluarse por
su visibilidad, reversibilidad y facilidad de corrección. Si una automatización genera efectos
importantes (cambios de estado, cobros, envío de datos), la persona debe comprender qué ocurrió y
poder modificarlo.

### No esconder consecuencias para aparentar simplicidad

> **A shorter flow is not better if it makes the decision less informed.**

En pagos, borrados, permisos, publicaciones, suscripciones o cambios comerciales, simplificar no
puede significar ocultar precio, renovación, alcance, destinatario, irreversibilidad ni consecuencias.

### Familiaridad sin dogmas

Una interacción inesperada produce costo si obliga a adivinar o reaprender controles habituales.
Pero no declares que algo está mal solo porque difiere de otros sitios web. Pregunta: **¿la
diferencia aporta una ventaja suficiente para compensar el aprendizaje o la incertidumbre
adicional?** Guíate por las convenciones del producto y su dominio, sin copiar ciegamente a la
competencia ni citar nombres de leyes o autores.

### Feedback proporcional a la incertidumbre

> **Add feedback when uncertainty has a cost; do not add feedback as decoration.**

No toda interacción requiere spinner, toast o modal. Evalúa la duración real, si el resultado ya es
visible de inmediato, el riesgo de doble envío y la importancia de saber si se completó. Agrega
feedback cuando la incertidumbre genere costo; no lo agregues por adorno ni impongas tiempos
universales.

### Prevención, costo y recuperación ante errores

Sigue un orden riguroso:
```text
evitar el error cuando sea razonable → detectar → explicar con claridad → preservar trabajo → ofrecer recuperación
```
En acciones reversibles, un mecanismo de deshacer visible y confiable puede reducir o reemplazar la
necesidad de confirmación previa cuando el costo del error y la recuperación lo permiten. En acciones
irreversibles o de alto impacto, evalúa qué fricción protectora proporcional necesita la decisión: una
confirmación explícita es una estrategia posible, no una solución universal (pudiendo existir pasos
deliberados, separación física de acciones, ventanas de recuperación o selección explícita del objeto).
La pregunta clave es: **¿qué cuesta equivocarse y qué tan fácil es recuperarse?**

---

## Sistemas operacionales y sitios comerciales no se juzgan igual

**CRM, intranets y herramientas de uso frecuente.**
> **Operational simplicity means less work, not necessarily less information.**
El costo relevante es el trabajo acumulado por sesión: velocidad, densidad útil, escaneabilidad,
acciones frecuentes visibles, continuidad entre registros, filtros persistentes, comparación,
atajos, operaciones en lote y contexto que no se pierde al navegar. **No recomiendes "más aire",
"menos información" ni "una acción por pantalla" por estética**: la simplicidad de una herramienta
es reducir trabajo repetido y fatiga, no vaciar la pantalla de datos necesarios.

**Sitios comerciales y e-commerce.**
> **A business outcome does not replace user-task evidence.**
Claridad de la oferta, objeciones previsibles, información suficiente para decidir, costo de
encontrar precio, disponibilidad y condiciones, prueba real y coherencia entre la promesa y el paso
siguiente. **No asumas que mayor conversión equivale automáticamente a mejor UX**: una interfaz puede
forzar conversiones ocultando costos o apurando decisiones. La auditoría debe proteger que la persona
pueda evaluar la oferta y decidir de forma informada. No inventes datos de conversión ni benchmarks.

**Manipulación y presión observable.**
Si observas opciones de rechazo camufladas, costos revelados a última hora, opciones negativas
visualmente ocultas, urgencia falsa observable, consentimiento ambiguo o suscripciones difíciles de
cancelar, registra el costo concreto para la autonomía y la decisión informada de la persona. **No
atribuyas intención maliciosa**: describe con exactitud el comportamiento observable y su efecto
sobre la tarea.
