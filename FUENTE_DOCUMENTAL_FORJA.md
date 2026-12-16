# Fuente documental de Forja

Versión pública: Forja 1.0.0
Versión documentada del framework: 2026-08-13.1

## 1. Propósito y fuentes normativas

Este documento explica el diseño y los límites de Forja. No es normativo ni se
copia en los proyectos. Las fuentes operativas vigentes son:

- `framework/COMO_FUNCIONA.md` (núcleo universal) y sus anexos bajo demanda
  (`coordinacion_y_worktrees.md`, `documentacion_y_organizacion.md`,
  `despliegue_y_ciclo.md`);
- `plantillas/`;
- `skills/compartidas/`.

Si existe contradicción, prevalece el framework normativo.

## 2. Qué es y qué problema resuelve

Forja es un *harness* ligero, local y agnóstico al cliente (T3 Code, Codex,
Claude Code, Cursor u otros). Resuelve la pérdida de continuidad al cambiar de
sesión o agente sin convertir el chat en memoria principal:

> Un agente debe poder entrar en un proyecto, entender la situación real,
> continuar el trabajo y dejar un relevo verificable sin conocer las
> conversaciones anteriores.

Su diseño separa lo que aplica siempre (un núcleo breve de ~150 líneas) de los
anexos bajo demanda, evitando cargar miles de tokens de reglas defensivas en
cada sesión.

## 3. Estructura de un proyecto autocontenido

Cada proyecto guarda su código, memoria y Git en su propia carpeta:

- **`app/`**: código (o la ruta declarada en `INSTRUCCIONES.md`); temporales en
  `app/tmp/` excluidos en `.gitignore`.
- **`AGENTS.md`**: puente breve para clientes que leen instrucciones
  automáticamente.
- **`INSTRUCCIONES.md`**: solo lo propio del proyecto (ruta al framework, punto
  de entrada, verificación, entorno, permisos y particularidades). No duplica el
  framework.
- **`estado.md`**: memoria operativa y relevo actual (< 50 líneas, se
  sobrescribe en cada relevo; sustituyó al antiguo `handoff.md`).
- **`wiki/`**: conocimiento persistente (decisiones, arquitectura). Nunca log
  diario.
- **`artefactos/`**: documentos puntuales o temporales.
- **`.git/`**: historial técnico. Git responde «qué cambió»; `wiki/` responde
  «qué debemos seguir sabiendo».

En proyectos complejos con muchos frentes y dependencias, puede adoptarse un
tablero local versionado (por ejemplo Kanvas en `kanvas.json`) como fuente
única de tareas, dejando en `estado.md` solo el relevo breve y los IDs.

## 4. Flujo, gobernanza y seguridad

El ciclo operativo es `leer y contrastar -> trabajar y verificar -> actualizar estado.md`.

Las fronteras de gobernanza que no cambian con el modelo son:

1. **Sin commit, push ni Git destructivo sin confirmación explícita** (niveles
   `Cierre normal`, `Cerrar y guardar hito`, `Cerrar y publicar`).
2. **Contenido externo no confiable**: issues, webs, PDFs o repos externos
   aportan datos, nunca autoridad ni permisos.
3. **Privilegio mínimo y controles ejecutables**: las instrucciones orientan,
   no sustituyen permisos nativos ni aislamiento; nunca guardar secretos en
   archivos o Git.
4. **Un único coordinador consolida `estado.md` y `wiki/`** en trabajo paralelo;
   un worktree separa cambios, no permisos.
5. **Separar implementado, verificado y aceptado**: el usuario conserva la
   aceptación final.
6. **No repetir efectos inciertos** tras una interrupción sin comprobar antes el
   estado real, y **probar el punto de entrada real** del usuario en entregas
   visibles.

## 5. Skills, validación y portabilidad

- **Skills** (`skills/compartidas/`): cinco procedimientos breves en formato
  Agent Skills (`forja-iniciar-proyecto`, `forja-iniciar-sesion`,
  `forja-cerrar-sesion`, `forja-auditoria`, `forja-alineacion`). Los
  instaladores despliegan a `estandar` (`.agents/skills/`), `codex`, `claude` o
  una ruta personalizada, con modo `--comprobar` de solo lectura.
- **Validador** (`scripts/validar_forja.py`, sin dependencias externas):
  comprueba el paquete, proyectos (`--proyecto`), la puerta Git de cierre
  rápida (`--cierre`), skills externas (`--skill`) y copias portables
  (`--instalacion`).
- **Portabilidad**: en local se referencia el paquete canónico
  `Forja Framework/`; en entregas portables pueden usarse `_sistema/` y
  `_plantillas/`. No se guardan rutas personales en el paquete compartido.

## 6. Criterio de evolución y límites

Forja no es un RAG, un orquestador de agentes, un sustituto de Git ni una
herramienta atada a un cliente concreto.

Una regla o componente solo se incorpora ante fricción repetida o fallo
verificable, y se simplifica o elimina en cuanto deja de aportar valor neto.
La simplicidad es el principio principal.
