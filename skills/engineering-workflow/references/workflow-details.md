# Detalle del flujo de trabajo

Referencia de consulta de `engineering-workflow`. Contiene el desarrollo completo de secciones que el
`SKILL.md` resume en pocas líneas. **No se recorre entera**: se abre la sección que la tarea
necesita. El `SKILL.md` sigue siendo el contrato; esto es su detalle.

## Estrategia de capacidad (Capability Routing)

Con el riesgo ya asignado, evalúa internamente la **capacidad de razonamiento conveniente** usando `references/engine-routing.md`. El criterio rector es la eficiencia por tarea resuelta: no sobredimensionar capacidad en tareas mecánicas con verificación automática barata, ni asumir que una tarea debe detenerse si el runtime no ofrece un modelo específico.

- **Riesgo y capacidad son ejes independientes:** El riesgo (`LOW / MEDIUM / HIGH / CRITICAL`) determina la profundidad de validación y rigor de pruebas; la capacidad conceptual (`ALTO / MEDIO / BAJO`) es una guía interna de estructuración o delegación. Un cambio `HIGH` puede ser técnicamente simple y no requiere bloquearse esperando un perfil `ALTO`, pero exige validación exhaustiva de sus invariantes.
- **Sin bloqueos artificiales:** Si el entorno permite elegir modelo o delegar, úsalo donde agregue valor. Si el entorno no permite cambiar, tiene un solo modelo o la capacidad es desconocida (*unknown runtime capability is not a failure state*), continúa normalmente compensando con mejor inspección, descomposición en pasos acotados y validación rigurosa. Nunca detengas una tarea bajo el pretexto de que el modelo actual parece inferior al recomendado.
- **Salida limpia:** El routing de capacidad es una decisión interna. No agregues líneas ceremoniales de reporte de motor en la salida habitual.
- **Estrategia tras dos intentos fallidos:** Si una misma subtarea falla dos veces, no repitas por tercera vez el mismo enfoque ciego. Revisa la evidencia y los supuestos causales, e introduce un cambio de estrategia (inspeccionar más contexto, aislar la falla con pruebas unitarias focalizadas, reducir el problema, o delegar si el runtime lo permite). Solo declara un bloqueo si se demuestra una limitación técnica material del entorno que impida verificar un criterio.

---

## Tareas grandes con dominios independientes

Si el cambio es grande pero se descompone en subtareas independientes (p. ej. un módulo de administrador con pantallas, permisos y reportes separados), no lo proceses como un solo bloque secuencial si el entorno permite concurrencia. Divide el plan por dominio y evalúa ejecutar subtareas auto-contenidas en paralelo mediante subagentes o tareas concurrentes, especialmente cuando no comparten estado ni archivos. Esto reduce tiempo total sin reducir rigor: cada subtarea o subagente sigue aplicando el nivel de riesgo que le corresponde a su parte, no el nivel más alto del conjunto.

Si el runtime permite configurar capacidades o modelos por tarea, asigna el perfil conceptual conveniente (`references/engine-routing.md`) —el patrón habitual es decidir en ALTO y ejecutar en MEDIO: plan, causa raíz y diseño arriba; tests, documentación y redacción abajo—. Si el runtime no soporta subagentes o no permite configurar capacidades independientes, ejecuta el plan de forma secuencial y estructurada con el agente actual sin que esto constituya un bloqueo.

---

## Cambios de datos

Si se modifica esquema, migraciones, seeds o retención:

- documenta la migración;
- define compatibilidad y rollback;
- valida datos existentes;
- evita operaciones destructivas por defecto;
- actualiza modelos, tipos, tests y documentación;
- no ejecutes migraciones de producción sin autorización.

---

## Autenticación y permisos

Si se modifican roles o acceso:

- actualiza matriz de permisos;
- valida autorización en servidor, no solo en UI;
- prueba casos permitidos y denegados;
- revisa exposición de datos;
- registra el cambio en seguridad y changelog;
- si el cambio afecta quién puede crear una cuenta o entrar al producto, confirma el **modelo de acceso declarado** del proyecto (público, registro abierto, registro restringido, provisión por administrador o interno) antes de implementar. Está en el blueprint o en `docs/permissions-matrix.md`; si no está declarado en ninguna parte, no lo supongas: pregúntalo. Un cambio de acceso implementado contra un modelo no declarado no se puede revisar.

---

## Superficie alcanzable

Cuando el cambio agrega un punto por el que alguien puede entrar o pedir datos —una tabla,
vista, endpoint, server action, ruta pública, bucket, webhook o job nuevo—, el control que lo
protege viaja con el cambio. `references/change-risk-matrix.md` lista, por tipo de superficie,
los pocos controles concretos que corresponden y el caso denegado que hay que probar.

Dos límites que mantienen esto proporcional:

- **Solo la superficie que este cambio agrega.** Auditar la que ya existía es trabajo de
  `marcozen` en sus modos de seguridad y pre-producción, no de esta Pull Request.
- **El caso denegado es el control.** Una prueba del camino feliz con la cuenta propia no
  prueba autorización. Basta un caso denegado por superficie nueva: el usuario autenticado
  ajeno al recurso, que es el que detecta las fugas entre inquilinos y nunca aparece en una
  prueba manual hecha con los datos propios.

---

## Configuración que vive fuera del repositorio

Habilitar un registro, cambiar la visibilidad de un bucket, activar un proveedor de identidad,
editar una variable de producción o desactivar la protección de un entorno **no produce diff**:
no pasa por revisión y no queda en el historial. Si el cambio depende de esa configuración:

- se declara en la Pull Request, con el antes y el después y quién puede llegar ahora a qué;
- se registra dónde vive (`.env.example` para variables; documento de seguridad y operación
  para políticas, entornos y proveedores);
- **la tarea no está terminada mientras la configuración no esté aplicada en el entorno real.**
  Código correcto con el control pendiente en la consola no protege nada.

---

## Emails y notificaciones

- No enviar correos reales durante desarrollo sin autorización.
- Usar ambientes, remitentes y destinatarios de prueba.
- No incluir datos sensibles innecesarios.
- Manejar errores, reintentos e idempotencia cuando corresponda.
- Documentar proveedor, eventos y variables de entorno.

---

## PDFs y archivos

- Validar permisos, tamaño, tipo y almacenamiento.
- Evitar URLs públicas permanentes para contenido privado.
- Probar saltos de página, nombres, descarga y archivado.
- Documentar plantillas y campos formales.
