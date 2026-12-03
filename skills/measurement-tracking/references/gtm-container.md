# Configuración del contenedor

Qué se configura en Google Tag Manager, cómo se valida antes de publicar y qué se entrega para
que la configuración sea reproducible.

---

## Antes de tocar el contenedor

- **Confirma que es el contenedor correcto**: un contenedor web (`GTM-…`) del sitio, no una
  etiqueta de Google (`G-…`, `AW-…`, `GT-…`) ni el contenedor de otro sitio.
- **Trabaja en un espacio de trabajo propio**, con un nombre que diga qué cambio contiene. No
  edites el espacio por defecto si otra persona lo está usando.
- **Mira la versión publicada.** Si ya hay etiquetas activas, son parte del inventario: pueden
  duplicar lo que vas a agregar.

## Variables

| Variable | Tipo | Uso |
|---|---|---|
| Parámetros de cada evento (`lead_type`, `value`, `currency`, `items`…) | Variable de capa de datos | Mapear al evento de cada plataforma |
| Ruta saneada (`page_location`) | Variable de capa de datos | La que publica el sitio, no la URL cruda del navegador |
| IDs de medición | Constante | Un solo lugar para cada identificador real |

No crees variables que lean valores de campos de formulario, del DOM con datos de la persona ni
de cookies propias del sitio.

## Activadores

- **Eventos personalizados** por cada evento del dataLayer que alguna plataforma necesita.
- **Inicialización de consentimiento** para lo que deba correr antes que cualquier etiqueta.
- **Excepciones** para rutas privadas si, además de no publicar ahí, el contenedor puede verlas.
- Evita activadores genéricos —todos los clics, todas las vistas del historial— que dupliquen lo
  que el sitio ya publica como evento explícito.

## Etiquetas

| Etiqueta | Activador | Consentimiento |
|---|---|---|
| Etiqueta de Google con el ID de GA4 | Inicialización o carga | Nativo: `analytics_storage` |
| Eventos de GA4 (uno por evento del mapa) | Su evento personalizado | Nativo |
| Conversión de Google Ads (si existe la cuenta y la acción) | Evento de conversión | Nativo: estados de publicidad |
| Pixel de Meta: base (si existe el ID real) | Inicialización o carga | Adicional: categoría de marketing |
| Pixel de Meta: eventos estándar | Su evento personalizado | Adicional: categoría de marketing |

Comprueba en cada etiqueta de Google si envía su propia vista de página, y en el pixel si
cuenta cambios del historial por sí solo: es la decisión de
[vistas de página](datalayer-contract.md#vistas-de-página) aplicada al contenedor.

Las plantillas de etiquetas de terceros se toman de la galería oficial de plantillas cuando
existen; una etiqueta de HTML personalizado es la excepción y se justifica.

## Validar antes de publicar

1. **Vista previa (Tag Assistant)** contra un despliegue de prueba con el cambio de código.
2. Recorre: carga sin consentimiento → aceptar solo analítica → aceptar marketing → revocar →
   navegar entre páginas → una acción de conversión real → una página privada.
3. En cada paso, confirma qué etiquetas se dispararon y cuáles quedaron bloqueadas por
   consentimiento.
4. Confirma en **DebugView** de GA4 una vista por navegación y la conversión una sola vez, y en
   **Test Events** de Meta lo equivalente cuando existe el pixel.

## Exportar

Exporta la versión validada del contenedor (Administrador → Exportar contenedor) y guárdala en
el repositorio del proyecto, por ejemplo en `docs/measurement/`, junto con la guía de medición.
Es lo que permite reproducir, revisar en un PR y revertir la configuración. **Antes de
guardarla, revisa que no contenga datos que no deberían versionarse.**

## Publicar

Publicar una versión del contenedor es un cambio de producción. **No se publica sin coordinarlo
con quien es dueño de la cuenta**, y se alinea con el despliegue del código para que nunca
convivan dos emisores ni quede un hueco sin medición. La versión publicada lleva un nombre y una
descripción que dicen qué cambió.
