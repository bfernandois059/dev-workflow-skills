# Contrato del dataLayer

Qué publica el sitio, con qué forma y qué nunca publica. Lo que ya está en
[`SKILL.md`](../SKILL.md) —arquitectura, modos, migración, verificación— no se repite aquí.

---

## Principios

- **Eventos de negocio, no de proveedor.** El evento dice qué pasó en el producto:
  `lead_submitted`, `quote_item_added`, `search_performed`. No `fb_lead` ni `ga_generate_lead`.
  Cómo se llama ese evento en cada plataforma lo decide el contenedor.
- **Reutilizar los nombres que ya existen.** Si el sitio o la propiedad de GA4 ya usan un nombre
  —en especial uno marcado como evento clave, como `generate_lead`—, se conserva. Renombrar
  rompe la continuidad del histórico y de las conversiones importadas.
- **Un evento, un momento.** Cada evento se publica en un único punto del código, en el momento
  en que el hecho ocurre. Una conversión se publica cuando el servidor confirmó, no al hacer
  clic.
- **Parámetros planos y controlados.** Valores conocidos de antemano o derivados del catálogo
  (categoría, ID de producto público, cantidad, valor estimado), no texto libre del usuario.

## Forma

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'lead_submitted',
  lead_type: 'quote',
  items_count: 3,
  value: 1250000,
  currency: 'CLP',
});
```

- Un **wrapper único** en el código del sitio publica los eventos (por ejemplo `track(event,
  params)`). Los componentes llaman al wrapper, nunca a `dataLayer.push` directo ni a un SDK.
- El wrapper **no falla** si GTM no cargó, está bloqueado o el consentimiento se negó: publicar
  en el dataLayer no depende de que alguien escuche.
- Los parámetros de ecommerce, cuando existen, siguen la forma que GA4 espera (`items[]`), y se
  limpian antes de cada evento nuevo (`{ ecommerce: null }`) para que no se arrastren.

## Vistas de página

La causa más frecuente de vistas duplicadas es que **más de una fuente** emite la misma vista.

| Fuente posible | Dónde se controla |
|---|---|
| Etiqueta de Google que envía `page_view` al cargar | Configuración de la etiqueta en GTM |
| Medición mejorada de GA4 —"cambios de página basados en eventos del historial"— | Flujo de datos web en la consola de GA4 |
| Un evento explícito del sitio en cada navegación | Código del sitio |
| Pixel de Meta que emite `PageView` por sí solo al cambiar el historial | Configuración del pixel o de la etiqueta en GTM |
| Plugin del CMS o integración del hosting | Plataforma |

**Elige una fuente por herramienta y apaga las demás.** En una aplicación con navegación del
lado del cliente (Next, Astro con transiciones, SPA), la opción más controlable suele ser:

- el sitio publica `page_view` una vez en la carga y una vez por navegación efectiva —no por
  cada render, ni por cambios de query que no cambian la página—, con una ruta ya saneada;
- la etiqueta de Google no envía su vista automática;
- la medición mejorada no cuenta cambios del historial;
- el pixel no cuenta `pushState` por su cuenta.

Cualquier combinación es válida si deja **exactamente una** vista por navegación y se comprueba
en DebugView y Test Events. Lo que no es válido es elegir sin mirar la consola: un sitio puede
tener el código correcto y seguir duplicando por un ajuste de GA4.

## Páginas privadas y URLs

- Las rutas privadas —administración, cotizaciones o pedidos accesibles por token, comprobantes,
  solicitudes de datos personales— **no publican vistas ni eventos**, también durante la
  navegación del lado del cliente: salir de una página pública hacia una privada no puede
  arrastrar el listener.
- La URL que se publica (`page_location`, `page_path`) se sanea: se eliminan tokens,
  identificadores privados y parámetros que no estén en una lista permitida. Los parámetros de
  campaña permitidos se conservan.
- El título de página no se publica si puede contener datos de la persona.

## Qué nunca se publica

Emails, teléfonos, nombres, RUT u otros identificadores nacionales, direcciones, contenido de
formularios, mensajes, tokens de sesión o de acceso, IDs internos de cotización o pedido que den
acceso a un recurso, y cualquier valor escrito libremente por la persona. Si una plataforma
necesita datos de coincidencia avanzada, eso es una decisión explícita del proyecto con su base
legal, fuera del alcance por defecto de esta skill.

## Mapa de eventos

La entrega incluye el mapa completo, en una tabla, y la guía de medición del proyecto lo
conserva:

| Evento del dataLayer | Cuándo se publica | Parámetros | GA4 | Meta | Google Ads |
|---|---|---|---|---|---|
| `page_view` | Carga y navegación efectiva | `page_location` saneada | `page_view` | `PageView` | — |
| `lead_submitted` | El servidor confirmó el registro | `lead_type`, `items_count`, `value`, `currency` | `generate_lead` (clave) | `Lead` | Conversión de lead |

Los nombres de la tabla son un ejemplo de forma, no una lista para copiar: el mapa sale del
producto y de lo que ya se mide.
