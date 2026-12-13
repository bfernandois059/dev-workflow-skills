# Flujo, controles e informe de MarcoZen

Referencia de consulta de `marcozen`. Contiene el desarrollo completo de secciones que el
`SKILL.md` resume en pocas líneas. **No se recorre entera**: se abre la sección que la tarea
necesita. El `SKILL.md` sigue siendo el contrato; esto es su detalle.

## FASE 2 — Remediación y Poda (Cambios seguros autorizados)

MarcoZen es prioritariamente de diagnóstico. La remediación de hallazgos solo se ejecuta bajo **autorización explícita**.

- **Si el usuario solo pidió auditoría:** Entrega el informe y concluye en la Fase 1 en modo estrictamente de solo lectura.
- **Si el usuario autorizó previamente ("audita y corrige los problemas seguros que encuentres"):**
  - Autoriza comenzar la fase de remediación sin pedir una segunda confirmación genérica para cambios seguros, no destructivos y claramente reversibles (corregir documentación, actualizar README, crear `.env.example`, limpiar basura local o archivos temporales no deseados).
  - **NO constituye autorización implícita para borrar ramas remotas específicas.** La eliminación de ramas remotas es una acción destructiva sobre el historial del repositorio y exige siempre: inventario clasificado de ramas, verificación de integración, captura de SHAs y confirmación explícita sobre esas ramas antes de eliminarlas.
- **Implementación controlada:** Toda remediación que toque archivos o ramas debe canalizarse a través de las prácticas de `engineering-workflow` (rama dedicada, validaciones y trazabilidad).

**Acciones de poda segura permitidas tras autorización:**
- Crear o completar `.env.example` con nombres de variables (sin secretos).
- Actualizar o clarificar `README.md` y documentación contextual faltante.
- Limpiar archivos temporales, basura o `.DS_Store` rastreados por Git.
- Poda de ramas remotas fusionadas: **requiere siempre inventario previo clasificado respecto de la base detectada, captura de SHAs y confirmación explícita del usuario sobre las ramas exactas a borrar** (las ramas de infraestructura o deploy se preservan mientras exista incertidumbre o dependencia operacional activa; se proponen para poda solo cuando la obsolescencia esté demostrada).

**Acciones NO permitidas en poda:**
- Modificar lógica de negocio, cálculos de precios o flujos transaccionales.
- Borrar código que pueda ser funcional sin validación previa.
- Manipular o reescribir secretos reales sin un procedimiento seguro de rotación.
- Borrar ramas remotas de forma desatendida o sin confirmación específica.

---

## 1. Controles Required / Críticos (cuando aplican)

- Un proceso de build y despliegue funcional, reproducible y suficientemente documentado según el riesgo y operación del proyecto (automatizado mediante CI/CD cuando el contexto operacional lo justifique; procedimiento manual documentado y reproducible cuando la simplicidad del proyecto lo haga válido).
- Ausencia de secretos reales expuestos en código o historial.
- Gestión segura de variables de entorno y configuración (inspección prioritaria de `.env`).
- Autenticación y autorización robustas (RLS, RBAC, tokens) cuando existan usuarios.
- Modelo de acceso declarado, y registro de cuentas coherente con ese modelo en el proveedor de identidad (no solo en el código).
- Superficie alcanzable inventariada: ninguna ruta, endpoint, tabla o bucket con datos de terceros queda sin un control identificado frente a un visitante anónimo o autenticado ajeno al recurso.
- Sin camino de escalada de privilegios: el rol, la organización y el saldo de un usuario no son modificables por él mismo, ni se deciden con datos que él controla.
- Acceso de administración enumerable: se sabe quién tiene acceso a la base de datos, al hosting y a las claves de alto privilegio.
- Validación y sanitización server-side en todas las operaciones sensibles y formularios.
- Verificación server-to-server e idempotencia en pagos y webhooks.
- Persistencia, migraciones versionadas y estrategia de respaldo y rollback.
- Indexabilidad técnica básica garantizada si el producto es un sitio público.

---

## 2. Controles Contextuales (según producto)

- Sitemap accesible y canónico para descubrimiento; archivo `robots.txt` evaluado contextualmente (su ausencia no bloquea el rastreo de buscadores; verificar que no bloquee por error rutas públicas que deban indexarse).
- Metadatos Open Graph y URLs canónicas.
- Páginas de error personalizadas (404 útil que preserva marca; 500 sin stack trace).
- Medición analítica y tracking de eventos de conversión (si el negocio lo requiere). Si la medición está instalada directa, en paralelo a GTM, sin consentimiento o duplicando vistas, se reporta como hallazgo y se deriva a `measurement-tracking`; MarcoZen no la corrige.
- Páginas legales (Términos, Privacidad) si se recopilan datos personales.
- Runbook de despliegue y healthchecks para aplicaciones operativas.

---

## 3. Controles de Optimización

- Presencia de `llms.txt` y `llms-full.txt`.
- Datos estructurados Schema.org complementarios.
- Refinamientos milimétricos de Core Web Vitals en páginas ya funcionales.
- Breadcrumbs no esenciales.

---

## Formato de salida estándar

La auditoría MarcoZen presenta una estructura clara y directa centrada en la evidencia:

```markdown
# Auditoría MarcoZen — [Nombre del Proyecto]

## 1. Resumen ejecutivo y contexto
[Contexto del proyecto, tipo de software detectado, alcance auditado y veredicto general].

## 2. Alcance y aplicabilidad modular
| Dominio | Aplicabilidad | Estado de Verificación | Resumen de Evidencia |
|---|---|---|---|
| Git y ramas | Aplicable — normal | Verificado OK / Hallazgo | ... |
| Seguridad y secretos | Aplicable — crítico | Verificado OK / Hallazgo | ... |
| Superficie alcanzable y configuración externa | Aplicable — crítico / N/A | Verificado OK / Hallazgo / No verificado | ... |
| Arquitectura y dependencias | Aplicable — normal | ... | ... |
| Deploy y operación | Aplicable — crítico / normal | ... | ... |
| Calidad y testing | Aplicable / Contextual | ... | ... |
| SEO / AEO / Identidad | Aplicable / N/A / Contextual | ... | ... |
| Documentación | Aplicable — normal | ... | ... |

## 3. Cobertura de seguridad
*(Obligatoria si aplica el piso de seguridad, en cualquier modo. Una fila por control aplicable; los que no aplican al stack no se listan).*

| Control | Estado | Método de comprobación | Evidencia |
|---|---|---|---|
| Secretos en el árbol y `.env` versionados | Verificado OK / Hallazgo / No verificado | Lectura del repo / inventario / catálogo del servidor / conector del proveedor / sonda / panel (usuario) | [archivo:línea, consulta o respuesta observada] |
| Registro de cuentas vs. modelo declarado | ... | ... | ... |
| Control de acceso en tablas y buckets | ... | ... | ... |
| Clave de servicio fuera del cliente | ... | ... | ... |
| Endpoints con control de sesión | ... | ... | ... |
| Escalada de privilegios | ... | ... | ... |
| [controles adicionales de los modos de seguridad y pre-producción] | ... | ... | ... |

**Superficie enumerada:** [N tablas · N endpoints · N buckets · N funciones privilegiadas], [con o sin] huecos. *(En los modos de seguridad y pre-producción se adjunta el inventario punto por punto frente a los tres visitantes; en los demás basta el recuento y los puntos `sin control identificado`).*

## 4. Hallazgos priorizados
### Bloqueadores P0 (Críticos)
- **[Hallazgo]:**
  - *Qué se observó:* [Descripción precisa].
  - *Evidencia:* [Archivo, línea, ruta o comando; si es secreto, solo tipo y ubicación, NUNCA el valor].
  - *Impacto real:* [Consecuencia técnica u operativa].
  - *¿Ya se usó?:* [Solo en exposiciones: evidencia de uso / sin evidencia en lo revisado, con qué se miró y qué ventana cubre / No verificado].
  - *Acción recomendada:* [Solución directa].

### P1 (Alto impacto)
- ...

### P2 (Mejoras importantes)
- ...

### P3 (Optimizaciones)
- ...

## 5. Estado de preparación / Veredicto
[Evaluación global clara: Listo / Listo con observaciones / No se puede afirmar — verificación pendiente / No listo, fundamentada en los hallazgos y en la cobertura].

## 6. Verificación externa pendiente
*(Solo los controles `No verificado` que viven fuera del repositorio; se omite la sección si no quedó ninguno).*

| Control | Dónde se comprueba | Respuesta correcta para este producto |
|---|---|---|
| ... | ... | ... |

## 7. Próximos pasos recomendados
1. [Paso prioritario 1]
2. [Paso prioritario 2]

*(Opcional: Si el usuario solicitó puntaje o para seguimiento longitudinal, incluir sección secundaria con score sobre dominios aplicables).*
```

El libro de cobertura existe para que una omisión sea visible. Un control que no aparece en la
tabla no fue auditado, y quien lee el informe puede verlo: la auditoría deja de depender de que
el agente haya recordado mirar. **No se rellena con `Verificado OK` por descarte**: cada
`Verificado OK` cita la evidencia y el método, y un método de lectura de repositorio no
acredita el estado de producción.

---

## Uso opcional del puntaje (Score /100)

El puntaje numérico es **secundario y estrictamente opcional**. No debe presentarse como el elemento central del informe a menos que el usuario lo solicite explícitamente o exista una auditoría previa para comparar evolución.

Si se solicita calcularlo:
1. Pondera únicamente los dominios **aplicables** al proyecto.
2. Redistribuye proporcionalmente el peso de cualquier dominio clasificado como `N/A`.
3. No asignes puntajes arbitrarios ni falsa precisión a controles clasificados como `No verificado`.
4. Explica la base del cálculo y nunca uses un puntaje alto para enmascarar un riesgo crítico: **un proyecto con un hallazgo P0 no puede ser calificado como apto para producción independientemente de su puntuación**.
