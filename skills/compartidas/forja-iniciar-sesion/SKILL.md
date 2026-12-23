---
name: forja-iniciar-sesion
description: Usar cuando el usuario quiera iniciar una sesión de trabajo en un proyecto Forja existente. Lee INSTRUCCIONES.md, estado.md y el contexto relevante, contrasta el relevo con el proyecto real y propone el siguiente paso sin modificar archivos hasta recibir confirmación.
---

# Forja: iniciar sesión

Alineado con framework versión: 2026-08-13.1

## Objetivo

Recuperar el contexto operativo real del proyecto y preparar una continuación
segura sin depender del chat.

## Pasos

1. **Verificar contexto**: confirmar que la carpeta actual coincide con la
   asignada y, si hay Git, comprobar en solo lectura rama, HEAD y estado (si el
   proyecto aún no tiene `.git/`, señalarlo brevemente). Si hay discrepancia,
   detenerse y avisar.
2. **Leer lo mínimo necesario**:
   - `INSTRUCCIONES.md` y el núcleo del framework que referencia;
   - `estado.md`;
   - anexos del framework, `wiki/` o `artefactos/` **solo** si la tarea o el
     estado los requieren (por ejemplo, `coordinacion_y_worktrees.md` si hay
     worktrees o auxiliares activos).
3. **Contrastar el relevo**: comparar `estado.md` con Git y los archivos reales.
   Si el relevo está desfasado o tras una interrupción hay acciones de
   resultado incierto, señalar la evidencia sin sobrescribir nada todavía.
4. **Preparar el paso siguiente**: en tareas no triviales, localizar primero
   implementación, pruebas, configuración y huecos relevantes. Si es código
   externo o desconocido, proponer empezar en solo lectura.
5. **Respetar autorización**: iniciar sesión no autoriza modificar archivos.
   Si el mensaje del usuario solo pide iniciar o revisar, esperar confirmación;
   si ya incluye una tarea concreta aprobada, continuar tras el resumen.

## Respuesta

Resumen breve con: carpeta y rama reales, fiabilidad del relevo, situación
vigente, siguiente resultado comprobable y solo los bloqueos o decisiones que
requieran atención (sin apartados vacíos).
