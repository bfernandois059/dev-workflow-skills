# Configuración del contenedor

Qué se configura en Google Tag Manager, cómo se valida antes de publicar y qué se entrega para
que la configuración sea reproducible.

---

## Antes de tocar el contenedor

- **Confirma que es el contenedor correcto**: un contenedor web (`GTM-…`) del sitio, no una
  etiqueta de Google (`G-…`, `AW-…`, `GT-…`) ni el contenedor de otro sitio.
- **Trabaja en el espacio de trabajo por defecto**, salvo que otra persona lo esté usando. No
  crees contenedores ni propiedades de prueba.
- **Si no hay contenedor**, crea uno web en la cuenta existente de la organización.
- **Mira la versión publicada.** Si ya hay etiquetas activas, son parte del inventario: pueden
  duplicar lo que vas a agregar.

## Variables

| Variable | Tipo | Uso |
|---|---|---|
| Parámetros de cada evento (`lead_type`, `value`, `currency`, `items`…) | Variable de capa de datos | Mapear al evento de cada plataforma |
| IDs de medición | Constante | Un solo lugar para cada identificador real |

No crees variables que lean valores de campos de formulario, del DOM con datos de la persona ni
de cookies propias del sitio.

## Activadores

- **Eventos personalizados** por cada evento del dataLayer que alguna plataforma necesita.
- **Inicialización de consentimiento** para lo que deba correr antes que cualquier etiqueta.
- Evita activadores genéricos —todos los clics, todas las vistas del historial— que dupliquen lo
  que el sitio ya publica como evento explícito.

## Etiquetas

| Etiqueta | Activador | Consentimiento |
|---|---|---|
| Etiqueta de Google con el ID de GA4 | Inicialización o carga | Nativo: `analytics_storage` |
| Eventos de GA4 (uno por evento del mapa) | Su evento personalizado | Nativo |
| Vinculador de conversiones (si hay Google Ads) | Todas las páginas | Nativo: estados de publicidad |
| Conversión de Google Ads (si existe la cuenta y la acción) | Evento de conversión | Nativo: estados de publicidad |
| Pixel de Meta: base (si existe el ID real) | Inicialización o carga | Adicional: categoría de marketing |
| Pixel de Meta: eventos estándar | Su evento personalizado | Adicional: categoría de marketing |

Comprueba en cada etiqueta de Google si envía su propia vista de página, y en el pixel si
cuenta cambios del historial por sí solo: es la decisión de
[vistas de página](datalayer-contract.md#vistas-de-página) aplicada al contenedor.

Las plantillas de etiquetas de terceros se toman de la galería oficial de plantillas cuando
existen; una etiqueta de HTML personalizado es la excepción y se justifica.

## Validar antes de publicar

1. **Vista previa (Tag Assistant)** contra el sitio en local (`localhost`) con la variable de GTM
   puesta. No hace falta un despliegue de prueba.
2. Recorre: sin aceptar → aceptar solo analítica → aceptar marketing → navegar entre páginas →
   una conversión.
3. En cada paso, confirma qué etiquetas se dispararon y cuáles quedaron bloqueadas.

Esto basta. No se construyen suites de navegador ni ensayos aislados para la medición.

## Exportar

Exporta la versión publicada (Administrador → Exportar contenedor) a `docs/measurement/` junto
con el mapa de eventos. Revisa que no contenga datos que no deban versionarse.

## Publicar

Publicar el contenedor y desplegar el código son las dos acciones de producción. Se piden en
**una sola confirmación** al final. Con el sí: despliega el código, publica la versión del
contenedor inmediatamente después (nombre y descripción que digan qué cambió) y comprueba en
Tiempo real de GA4 que llegan datos.
