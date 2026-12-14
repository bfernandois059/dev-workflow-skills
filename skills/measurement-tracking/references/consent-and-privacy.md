# Consentimiento, privacidad y atribución

Cómo se conecta el aviso de consentimiento con las etiquetas, qué no puede salir del sitio y
cómo se mide el origen de las visitas sin abrir una fuga de datos.

---

## El puente de consentimiento

El aviso —propio o de una plataforma de gestión de consentimiento— decide; el sitio **traduce**
esa decisión a estados; GTM **condiciona** las etiquetas.

```text
aviso ──► estado por categoría ──► consent default / update ──► GTM ──► etiquetas
```

1. **Estado por defecto antes de todo.** Antes de que cargue el contenedor, el sitio publica el
   estado por defecto —denegado para todo lo opcional, salvo que el proyecto haya decidido otra
   cosa con base legal—. En GTM se puede hacer también con el activador de inicialización de
   consentimiento; lo importante es que ninguna etiqueta corra antes.
2. **Actualizar al decidir.** Cuando la persona acepta, rechaza o cambia una categoría, el sitio
   publica la actualización. Revocar funciona igual que aceptar, en la misma sesión.
3. **Recordar la decisión** entre visitas con el mecanismo que ya use el aviso; el estado por
   defecto en la visita siguiente refleja lo guardado.

## Categorías y estados de Google

| Categoría del aviso | Estados de Consent Mode que habilita |
|---|---|
| Analítica | `analytics_storage` |
| Publicidad de Google | `ad_storage`, `ad_user_data`, `ad_personalization` |

Cuando el aviso tiene una sola categoría de "Marketing" que cubre a Meta y a Google, la tabla se
ajusta a esa decisión. Cuando las separa, se separan aquí también: **autorizar Meta no autoriza
publicidad de Google**, ni al revés. No inventes categorías que el aviso no tiene ni fusiones las
que tiene.

**Modo básico o avanzado.** En el básico, las etiquetas de Google no cargan hasta que hay
autorización. En el avanzado cargan y envían señales sin cookies mientras está denegado. Es una
decisión del proyecto, con implicancias legales: se respeta la vigente y se declara en la
entrega; no se cambia de modo como efecto colateral.

## Etiquetas que no son de Google

Las etiquetas de otras plataformas —Meta y similares— no entienden los estados de Consent Mode
por sí solas. En GTM se condicionan con **consentimiento adicional requerido** sobre el estado
de su categoría, y, si la plataforma tiene su propia API de consentimiento (en Meta,
`fbq('consent', 'revoke' | 'grant')`), se mantiene alineada con el estado del aviso, también al
revocar.

## Privacidad

- **Lo que no se publica en el dataLayer no puede filtrarse por GTM.** El contrato del
  dataLayer es la primera barrera; ver [`datalayer-contract.md`](datalayer-contract.md).
- **El contenedor no lee el DOM de formularios ni variables con datos personales.** No se crean
  variables de GTM que extraigan valores de campos, ni activadores de envío de formulario que
  capturen su contenido.
- **Las rutas privadas quedan fuera**, también en navegación del lado del cliente.
- **La CSP se amplía solo lo necesario** para los dominios de GTM y las plataformas que el
  contenedor efectivamente usa; el cambio se declara. Ampliarla "para que funcione cualquier
  cosa" convierte el contenedor en una forma de ejecutar código arbitrario.
- **Redacción en la plataforma.** GA4 permite redactar emails y parámetros de consulta en el
  flujo de datos. Es una red de seguridad útil, no un reemplazo de no publicarlos.

## Atribución de campañas

| Origen | Cómo se trata |
|---|---|
| Parámetros `utm_*` con valores administrados por el equipo | Los lee la etiqueta de Google de la URL; son la fuente principal de atribución |
| Identificadores de clic de Google (`gclid`, `gbraid`, `wbraid`) | Los procesa la etiqueta de Google bajo los estados de publicidad; no se copian a eventos propios |
| Identificador de clic de Meta (`fbclid`) | Lo procesa el pixel bajo su consentimiento; no se reenvía en otros eventos |
| Cualquier otro parámetro de la URL | Fuera, salvo que esté en la lista permitida |

Si un identificador de clic necesita una condición adicional para tratarse con seguridad —una
categoría que el aviso no tiene, una base legal que el proyecto no declaró—, la entrega nombra
la limitación concreta y qué haría falta. **No se habilita sin condición ni se elimina toda la
medición de enlaces publicitarios** para esquivar la decisión.

## Aviso de cookies mínimo

Si el sitio no tiene aviso, se crea uno con el estilo del sitio, sin rediseñar nada:

- Banner inferior con *Aceptar todo*, *Rechazar* y *Configurar*; *Configurar* muestra dos
  interruptores: Analítica y Marketing. Rechazar es tan visible como aceptar.
- La decisión se guarda en `localStorage` y, en la visita siguiente, se publica como `consent
  update` justo después del estado por defecto, antes de que GTM dispare etiquetas.
- Un enlace "Preferencias de cookies" en el footer reabre el panel.
- Accesible por teclado; no bloquea la navegación.

Si ya existe un aviso o una plataforma de consentimiento (CMP), se conecta; no se reemplaza.

## Política de privacidad

Se actualiza la página existente —o se agrega una sección si no hay— con:

- Qué herramientas se usan: Google Tag Manager, Google Analytics 4, Google Ads, Meta Pixel (solo
  las instaladas).
- Para qué: medir el uso del sitio (Analítica) y medir y mejorar anuncios (Marketing).
- Que se activan solo con autorización, por categoría, y cómo cambiar la decisión (el enlace
  del footer).
- Que esos proveedores pueden tratar datos fuera del país, con enlace a sus políticas.

Se usan el nombre y el contacto del responsable que ya aparecen en el sitio. No se inventan
datos legales ni plazos; si faltan, quedan en Acciones pendientes.

## Entornos

GTM carga solo en producción: la variable de entorno con el ID existe solo ahí. Previews y
staging no cargan GTM, y eso basta. Para verificar, se corre el sitio en local con la variable
y se usa la vista previa de GTM sobre el contenedor real; las pocas visitas de prueba son
aceptables. **No se crean propiedades, contenedores, subdominios ni proyectos de prueba.**
