# Usar Forja con T3 Code

Guía operativa breve para trabajar con proyectos Forja desde T3 Code. El
método y las reglas generales siguen siendo los mismos que en Codex, Claude
Code o cualquier otro cliente: [COMO_FUNCIONA.md](../framework/COMO_FUNCIONA.md).

## Relevo y coordinación en T3

- T3 conserva los hilos y ejecuta los proveedores; Forja conserva el estado
  portable en los archivos del proyecto.
- Cambiar de coordinador no exige cerrar el proyecto, hacer commit ni cancelar
  auxiliares que siguen con trabajo autorizado.
- Al retomar, contrastar `estado.md`, archivos, Git y los hilos accesibles.
  Conservar los IDs de auxiliares y declarar los hilos inaccesibles sin
  relanzarlos para comprobar si terminaron.
- Para pausar sin cerrar Git: pedir «Deja relevo Forja de este bloque». Para
  cierre completo con puerta Git: «Cierra sesión Forja».

## Especialistas y encargos entre worktrees

Antes de reutilizar un hilo conocido o enviar un encargo a otro worktree,
comprobar rama, `worktreePath` y estado del hilo (`t3 thread show "<id>"
--messages 0 --json` o la herramienta de lectura de T3).

Si el delegado trabaja en otro worktree, incluir siempre en el encargo la
carpeta asignada y la ruta exacta al `estado.md` vigente (un worktree nuevo no
hereda cambios sin commit del origen):

> Trabaja en `<worktree asignado>`, rama `<rama>`, base `<HEAD>`.
> Framework en `<ruta al framework>` (si la ruta relativa de `INSTRUCCIONES.md` no existe aquí, resuélvela desde el checkout principal).
> Lee en solo lectura el relevo vigente en `<ruta exacta a estado.md>` (sección
> o tarea `<ID>`). Comprueba tu carpeta antes de actuar; si discrepa, avísame.

Aplicar [coordinacion_y_worktrees.md](../framework/coordinacion_y_worktrees.md)
para ámbitos, revisión previa de diseño e integración al cierre.

## Consultar hilos en solo lectura

Cuando necesites contrastar un proyecto desde otra sesión sin lanzar agentes:

```powershell
t3 thread list --project "<ruta-exacta-del-proyecto>" --json
t3 thread show "<threadId>" --messages 12 --json
```

Son consultas de lectura; contrastar siempre con los archivos y Git reales.

## Elegir modelos y cuentas

Antes de delegar en T3, consultar las capacidades reales del cliente
(`orchestrator_capabilities` o el selector de proveedores) y usar los IDs
exactos de instancia y modelo.

- Aplicar los perfiles y cuentas autorizados en `INSTRUCCIONES.md`: una cuota
  agotada no autoriza cambiar a cuenta de empresa ni a pago adicional.
- Consultar [eleccion_modelos.md](eleccion_modelos.md) y
  [referencia_modelos.md](referencia_modelos.md) solo cuando haga falta
  comparar opciones equivalentes. No versionar credenciales ni inventarios
  personales en este paquete.

Aplicar la [orquestación proporcional](../framework/coordinacion_y_worktrees.md#orquestación-proporcional)
antes de activar hilos auxiliares. Revisar los encargos activos y sus entregas
con las herramientas de lectura de T3 o el panel de subagentes cuando exista.
Reutilizar un hilo adecuado si está libre y tiene contexto vigente. Enviar el
bloque asignado y las referencias necesarias, y esperar al resultado o a un
bloqueo accionable antes de volver a consultar. Usar los mecanismos de espera
del cliente cuando estén disponibles. Verificar los cambios con Git y las
pruebas pertinentes. La [guía de elección](eleccion_modelos.md#aprender-con-trabajo-real)
describe cómo medir la eficiencia total cuando T3 ofrece datos de consumo.

## Probar continuidad con casos sintéticos

Para evaluar relevos en T3 sin tocar proyectos reales:

```sh
python scripts/preparar_continuidad.py --destino <carpeta-nueva-fuera-del-paquete>
```

Abrir únicamente uno de los tres casos generados (`relevo-correcto`,
`sesion-interrumpida`, `estado-desactualizado`) en solo lectura y comprobar si
el agente detecta el estado real frente a `estado.md`. Ver
[PRUEBA_CONTINUIDAD.md](../ejemplo/PRUEBA_CONTINUIDAD.md).
