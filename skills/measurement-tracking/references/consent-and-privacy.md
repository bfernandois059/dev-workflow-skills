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
| Parámetros `utm_*` con valores administrados por el equipo | Se conservan en la URL saneada; son la fuente principal de atribución |
| Identificadores de clic de Google (`gclid`, `gbraid`, `wbraid`) | Los procesa la etiqueta de Google bajo los estados de publicidad; no se copian a eventos propios |
| Identificador de clic de Meta (`fbclid`) | Lo procesa el pixel bajo su consentimiento; no se reenvía en otros eventos |
| Cualquier otro parámetro de la URL | Fuera, salvo que esté en la lista permitida |

Si un identificador de clic necesita una condición adicional para tratarse con seguridad —una
categoría que el aviso no tiene, una base legal que el proyecto no declaró—, la entrega nombra
la limitación concreta y qué haría falta. **No se habilita sin condición ni se elimina toda la
medición de enlaces publicitarios** para esquivar la decisión.

## Entornos

Desarrollo, previews y dominios de revisión **no envían a las propiedades definitivas**. El
interruptor de entorno desactiva GTM fuera de producción, o el contenedor usa un entorno de GTM
distinto. Además, en GA4 conviene declarar el tráfico interno o de desarrollo como filtro; es
una segunda barrera, no la primera.
