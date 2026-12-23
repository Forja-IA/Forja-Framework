---
name: forja-cerrar-sesion
description: Usar cuando el usuario pida dejar relevo de un bloque o cerrar una sesión Forja. Si pide "deja relevo", "guarda el estado" o una pausa, actualizar el relevo breve. Si pide "cierra sesión Forja" o "cierro por hoy", revisar además la puerta Git de cierre.
---

# Forja: cerrar sesión

Alineado con framework versión: 2026-08-13.1

## Objetivo

Dejar en `estado.md` un relevo veraz y suficiente para continuar en cualquier
cliente sin depender del chat. No iniciar tareas ni cambios funcionales nuevos.

## Relevo de bloque (pausa sin cierre completo)

Si el usuario pide «deja relevo» o pausar un bloque:
1. Contrastar archivos y evidencias del bloque.
2. Actualizar `estado.md` (hecho, verificado, pendientes, bloqueos y siguiente
   tarea aprobada) sin cerrar el chat ni cancelar auxiliares activos.

## Cierre completo de sesión

1. **Detener el trabajo**: dejar cualquier tarea a medias descrita claramente
   como incompleta. Si eres un trabajador delegado (no coordinador), entrega tu
   resultado al coordinador sin editar `estado.md` ni `wiki/` compartidos.
2. **Revisar cambios e inventario**: comprobar archivos modificados, nuevos y
   posibles temporales/provisionales. No borrar archivos dudosos ni reorganizar
   código automáticamente. Si hubo cambio relevante de comportamiento o
   estructura, actualizar solo la documentación afectada.
3. **Sobrescribir `estado.md`**: seguir la estructura de `plantilla_estado.md`
   (referencia: < 50 líneas). Sustituir afirmaciones superadas, distinguir
   **implementado**, **verificado** y **aceptado**, y resumir encargos o
   auxiliares activos con su estado real (sin cancelarlos ni relanzarlos).
4. **Actualizar `wiki/` o `artefactos/` solo si procede**: `wiki/` únicamente
   para conocimiento persistente (`decision_AAAA-MM-DD_tema.md`), nunca como
   log diario; `artefactos/` solo si nació un informe o análisis puntual.
5. **Ejecutar la puerta Git de cierre** (de forma no destructiva; puede
   ejecutarse `python "<ruta-al-paquete>/scripts/validar_forja.py" --cierre "<ruta-del-proyecto>"`):
   comprobar rama, diff, archivos nuevos, verificaciones, alcance y ausencia de
   secretos o rutas personales.
6. **Aplicar la política efectiva de cierre**:
   - Obedecer la **política efectiva** que devuelve `validar_forja.py --cierre`
     (sin modificar `.git/config` por cuenta propia).
   - `Cierre normal` (`manual`): actualizar el relevo y recomendar siguiente
     paso (sin commit ni push).
   - `Cerrar y guardar hito` (`commit`): crear commit si el usuario lo pide
     expresamente o la política efectiva es `commit`, y pasan las pruebas y
     `--cierre`.
   - `Cerrar y publicar` (`commit-push`): hacer commit y push a la rama actual
     del remoto verificado (nunca `--force`) si el usuario pide ambos o la
     política efectiva es `commit-push`, y todo pasa.

Sin `forja.cierre` configurado en `.git/config` local, decir «cierra sesión»,
«guarda el estado» o «actualiza todo» **no autoriza por sí solo commit ni push**.
Si falta `forja.cierre` o `--cierre` degradó la política (falta upstream,
falta/cambió `forja.cierreRemoto` o cambió a público), preguntar al usuario en
lenguaje sencillo —mostrando la URL sin credenciales, rama y si es público o
privado— si quiere activar o reconfirmar el cierre automático:
- si dice que **sí**, el agente configura `git config --local forja.cierre` (y
  `forja.cierreRemoto` / `forja.cierrePublico` si aplica, o `git push -u` en el
  primer push; nunca guardar URLs con credenciales embebidas);
- si dice que **no**, guardar `git config --local forja.cierre manual` para no
  repetir la pregunta en cada cierre.
Una verificación fallida, un alcance dudoso, falta o cambio de remoto, o datos
sensibles bloquean publicar. Si el proyecto aún no tiene `.git/`, avisarlo
visiblemente; si cambia de privado a público, revisar `forja.cierre`. Si queda
integración de worktree pendiente, conservar el worktree y declararlo.

## Resumen final

Entregar en breve: qué cambió, qué se verificó (y límites), qué aceptación
queda pendiente, nivel Git ejecutado y siguiente paso concreto.
