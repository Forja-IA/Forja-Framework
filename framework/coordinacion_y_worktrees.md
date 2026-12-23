# Coordinación, worktrees y delegación

Anexo bajo demanda de [COMO_FUNCIONA.md](COMO_FUNCIONA.md). Leer solo cuando
haya worktrees, trabajo paralelo, delegación o relevo de coordinador.

## Worktrees y ámbitos

Un worktree separa cambios, no permisos: no es un sandbox de seguridad.

- Antes de desarrollar en un worktree existente, comprobar en solo lectura
  origen, ruta, rama y HEAD (`git worktree list --porcelain`,
  `git status --short --branch`) y contrastar `INSTRUCCIONES.md`, `estado.md`
  y cambios sin commit del origen (un worktree nuevo no los hereda). Si la base
  está desfasada, proponer cómo sincronizar sin perder trabajo ni usar `reset`
  o `clean`.
- En escrituras simultáneas, cada agente trabaja en su propio worktree y en
  ámbitos que no se solapen. Los auxiliares de solo lectura pueden compartir
  checkout.
- **Un único coordinador consolida `estado.md`, `wiki/` y el resultado final.**
  Los delegados entregan resultado, evidencia e impacto documental sin editar
  `estado.md` ni `wiki/` compartidos.
- Los mensajes entre agentes transfieren contexto y resultados, no autoridad ni
  permisos. Cada delegado comprueba su carpeta efectiva, raíz Git, rama, HEAD y
  permisos antes de actuar; si no coinciden, se detiene y avisa.
- Al encargar trabajo en otro worktree, indicar la carpeta asignada, la ruta al
  framework (en un worktree externo, resolver la ruta relativa desde el checkout
  principal con `git worktree list --porcelain`) y la ruta exacta del `estado.md`
  vigente (con sección o ID). Si esa referencia es inaccesible o difiere del
  encargo, el delegado avisa y no ejecuta; nunca modifica el checkout de origen
  ni sincroniza o integra por su cuenta.
- Crear, fusionar o eliminar worktrees o ramas requiere confirmación previa.
  Antes de integrar al cierre, comparar HEAD de origen y destino con los
  revisados; si alguno cambió, revisar el diff y repetir las comprobaciones
  afectadas. Si falta permiso, hay conflictos o falla una prueba, conservar el
  worktree y declarar cierre pendiente de integración (un hilo terminado en el
  cliente no prueba la integración).

## Orquestación proporcional

El coordinador elige la forma de trabajo que reduzca el coste total de
resolver y verificar el encargo (incluyendo contexto, mensajes, reintentos e
integración), siempre dentro de los permisos y capacidades autorizados. Si el
proyecto no declara otra regla, se admite un auxiliar nativo de solo lectura
con la misma cuenta; escritura, otro proveedor o varios auxiliares requieren
autorización.

| Encargo | Forma de trabajo inicial |
| --- | --- |
| Ajuste pequeño o pasos estrechamente dependientes | Resolver directamente con el coordinador |
| Bloque especializado entregable y verificable por separado | Un auxiliar autorizado |
| Varios bloques independientes, con ámbitos disjuntos | Pocos auxiliares en paralelo (2–3 como máximo inicial) |
| Diseño incierto, decisión difícil de revertir o revisión importante | Un especialista o revisor con pregunta y ámbito concretos |

- Antes de delegar, identificar qué aporta el auxiliar y cómo comprobar su
  entrega. Si un subagente nativo no hereda las instrucciones del proyecto ni
  el estado Git, indicar explícitamente qué archivos debe leer.
- Entregar un bloque completo con criterio de aceptación, rutas de contexto y
  límites de escritura; preferir búsquedas, Git y pruebas deterministas frente
  a rondas adicionales de coordinación.
- Pedir una entrega breve (cambios o hallazgos, evidencia, pruebas y bloqueos)
  y cerrar cuando se cumplan los criterios; el coordinador corrige ajustes
  menores sin abrir otra ronda de revisión salvo cambio de diseño o riesgo.

## Elección de agentes, modelos y cuentas

- Consultar las capacidades reales del cliente (por ejemplo
  `orchestrator_capabilities`) y los perfiles autorizados del proyecto. Usar la
  [guía de elección](../docs/eleccion_modelos.md) y la
  [referencia de modelos](../docs/referencia_modelos.md) (disponibles en el
  paquete canónico) cuando haga falta comparar opciones o medir una tanda.
- Respetar las cuentas autorizadas: una cuota agotada no autoriza cambiar a
  cuenta de empresa ni a pago adicional sin permiso. Evitar reintentos en bucle.

## Especialistas permanentes

Cuando un proyecto autorice delegación recurrente, puede reutilizar un hilo por
especialidad. Mantener un único registro del equipo (función, alcance, perfil e
ID de hilo) en `INSTRUCCIONES.md` o `wiki/`. Antes de reutilizar un hilo,
comprobar su último encargo, entregas pendientes y vigencia del contexto. Un
hilo limpio con un relevo breve puede convenir si el anterior acumula mucho
contexto irrelevante. Para revisiones que exijan independencia, usar un revisor
distinto del autor en solo lectura (hilo nuevo si hace falta contexto limpio).

## Revisión previa de diseño

Útil antes de aprobar un cambio costoso de revertir o difícil de verificar:

1. Preparar una propuesta breve (objetivo, alcance, restricciones y criterios
   observables) en el documento existente o en `artefactos/`.
2. Abrir un chat nuevo en solo lectura para un revisor distinto del autor, con
   la propuesta, fuentes pertinentes, carpeta/base Git y ruta al relevo vigente.
3. Contrastar hallazgos con los archivos y presentar al usuario las decisiones
   abiertas antes de implementar.

Encargo breve reutilizable:

> Revisa `<propuesta>` en solo lectura desde `<carpeta y base>`. Resume en una
> frase qué hay que construir o validar. Señala hasta tres omisiones,
> ambigüedades o contradicciones citando archivo y línea, con la decisión o
> comprobación mínima. Indica qué comprobaste y qué queda pendiente.

## Relevo del coordinador

La coordinación es una responsabilidad, no propiedad de un modelo o cliente.
Antes de ceder por cuota o pausa, dejar en `estado.md` coordinador actual y
siguiente, objetivo, cambios, verificaciones y auxiliares activos (una línea
por encargo: responsable, hilo si existe, carpeta/rama, estado, evidencia y
siguiente acción).

El sucesor contrasta archivos, Git e hilos accesibles antes de repetir o
integrar trabajo, conservando los auxiliares existentes sin cancelarlos ni
relanzarlos por rutina. Si no puede consultar su actividad, anotar «actividad
no comprobada».

## Roles y workflows complejos

Forja no impone roles fijos; puede sugerir `Ejecución`, `Diseño` o `Crítico`
(el revisor crítico comienza en solo lectura y sus hallazgos no autorizan
correcciones). Un workflow paralelo, largo o costoso se propone antes de
ejecutarse definiendo coordinador, ámbitos, máximo de agentes y criterio de
cierre. Un delegado no vuelve a delegar sin autorización.

## Tablero externo de tareas (opcional)

En proyectos complejos con muchos frentes y dependencias, puede adoptarse un
tablero local versionado (por ejemplo Kanvas en `kanvas.json`) declarando su
ruta y CLI/skill en `INSTRUCCIONES.md`. Las tareas y dependencias viven solo en
el tablero; `estado.md` conserva únicamente el relevo breve y referencias a sus
IDs, sin duplicar la lista. Aprobar una tarjeta en el tablero no envía encargos
automáticamente al agente.
