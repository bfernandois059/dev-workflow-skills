# Pruebas de auditoría

Cómo se confirma cada hallazgo de la tabla de [`SKILL.md`](../SKILL.md#qué-se-busca-al-auditar).
**No se recorren todas en cada tarea**: se aplican las que el inventario hace relevantes. Cada
hallazgo se reporta con su evidencia; lo que no se pudo comprobar se declara `No verificado`.

---

## Repositorio

Primera pasada con el escáner:

```bash
python3 scripts/scan_tracking.py <ruta-del-repositorio>
```

Lista coincidencias por categoría: cargas directas, GTM, dataLayer, consentimiento,
identificadores y variables de entorno. Después, lee cada coincidencia:

- **¿Está viva?** Un componente importado en el layout no es lo mismo que uno huérfano.
- **¿Se carga condicionada?** A consentimiento, a entorno, a ruta.
- **¿Hay más de un punto** que publica la misma vista o el mismo evento?
- **¿Qué se publica?** Revisa los parámetros de cada evento contra la lista de lo que nunca se
  publica.
- **¿Qué pasa si falla?** Un `await` sobre un script externo, un `gtag(...)` sin guardia o una
  navegación que espera un callback de la etiqueta rompen el sitio cuando el script está
  bloqueado.

El escáner no ve lo que no está en el repositorio: plugins de CMS, campos de código de un
builder, inyecciones del hosting.

## Navegador

Con el sitio desplegado o en local, y la pestaña de red abierta:

| Prueba | Qué confirma |
|---|---|
| Carga sin interactuar con el aviso | Ninguna solicitud opcional sale antes del consentimiento |
| Aceptar solo analítica | Solo GA4; nada de Meta ni de publicidad de Google |
| Aceptar marketing | Las etiquetas de esa categoría, y solo esas |
| Revocar | Las etiquetas dejan de enviar en la misma sesión |
| Navegar entre tres páginas | Una vista por navegación y por herramienta |
| Entrar a una página privada | Ninguna vista ni evento; la URL privada no aparece en ninguna solicitud |
| Una acción de conversión real | El evento sale una vez, después de la confirmación del servidor |
| Bloquear GTM | Búsqueda, navegación y formularios siguen funcionando |
| URL con parámetros de prueba (`?email=prueba@ejemplo.com&utm_source=prueba`) | El email no aparece en ninguna solicitud; la campaña sí |

## Consolas

- **GA4:** medición mejorada —en especial vistas por cambios del historial—, eventos clave,
  redacción de datos, filtros de tráfico interno.
- **GTM:** versión publicada vs. espacio de trabajo, etiquetas que disparan en todas las páginas,
  configuración de consentimiento por etiqueta.
- **Meta Events Manager:** cuántas fuentes envían al pixel y si hay eventos duplicados.

## Severidad

| Severidad | Ejemplos |
|---|---|
| Alta | Datos personales enviados a terceros; etiquetas antes del consentimiento; medición en páginas privadas; el sitio se rompe sin la etiqueta |
| Media | Dos emisores activos; vistas o conversiones duplicadas; una autorización que abre otra categoría; tráfico de desarrollo en producción |
| Baja | Integración directa sin duplicado ni fuga; nombres de eventos de proveedor en el código; contenedor sin exportar |
