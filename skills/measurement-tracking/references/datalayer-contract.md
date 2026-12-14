# Contrato del dataLayer

Qué publica el sitio, con qué forma y qué nunca publica. Lo que ya está en
[`SKILL.md`](../SKILL.md) —arquitectura, modos, migración, verificación— no se repite aquí.

---

## Principios

- **Nombres recomendados de GA4 por defecto.** `generate_lead`, `contact`, `file_download`,
  `view_item`, `add_to_cart`, `begin_checkout`, `purchase`. Así el evento de GA4 no necesita
  traducción y el contenedor solo mapea a Meta y Google Ads. Nunca nombres de otra plataforma
  (`fb_lead`, `Lead`) en el dataLayer.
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
  event: 'generate_lead',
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
Por defecto, **cada plataforma emite la suya y el sitio no publica `page_view`**:

- GA4: la etiqueta de Google envía la vista al cargar y la medición mejorada cuenta los cambios
  del historial (navegación del lado del cliente).
- Meta: la etiqueta base del pixel envía `PageView` una vez; el pixel cuenta solo los cambios
  del historial.
- No se agregan activadores de "Cambio de historial" en GTM para estas etiquetas: duplicarían.

Si el sitio ya publica su propio `page_view`, entonces se apaga la vista automática de la
etiqueta de Google y la medición mejorada por historial. Lo que importa es **una fuente por
herramienta**, comprobada en la vista previa de GTM. Fuentes a revisar cuando hay duplicados:

| Fuente posible | Dónde se controla |
|---|---|
| Etiqueta de Google que envía `page_view` al cargar | Configuración de la etiqueta en GTM |
| Medición mejorada de GA4 —"cambios de página basados en eventos del historial"— | Flujo de datos web en GA4 |
| Un evento explícito del sitio en cada navegación | Código del sitio |
| Pixel de Meta que cuenta `pushState` | Pixel o etiqueta en GTM |
| `gtag` directo, plugin del CMS o integración del hosting | Código o plataforma |

## Páginas privadas y URLs

- Las rutas privadas —administración, cotizaciones o pedidos accesibles por token, comprobantes—
  usan un layout que **no carga GTM**. Es la forma más simple de que no se midan.
- No se publican URLs con tokens o datos personales en el dataLayer. En GA4 se activa la
  redacción de emails y de parámetros de consulta en el flujo de datos.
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
| `generate_lead` | El servidor confirmó el registro | `lead_type`, `items_count`, `value`, `currency` | `generate_lead` (clave) | `Lead` | Conversión de lead |

Los nombres de la tabla son un ejemplo de forma, no una lista para copiar: el mapa sale del
producto y de lo que ya se mide.
