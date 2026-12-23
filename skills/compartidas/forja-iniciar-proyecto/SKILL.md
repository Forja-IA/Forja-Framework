---
name: forja-iniciar-proyecto
description: Usar cuando el usuario quiera iniciar o crear un proyecto nuevo dentro de Forja. Crea la estructura base vigente app/, AGENTS.md, wiki/, artefactos/, estado.md e INSTRUCCIONES.md a partir de las plantillas del sistema. No desarrolla la app, no sobrescribe nada y no inicializa Git sin confirmación explícita.
---

# Forja: iniciar proyecto

Alineado con framework versión: 2026-08-13.1

## Objetivo

Crear la estructura base de un proyecto Forja autocontenido a partir de las
plantillas canónicas, sin desarrollar código funcional ni inicializar Git sin
confirmación explícita.

## Pasos

1. **Confirmar ruta y nombre**: usar la ubicación y el nombre indicados por el
   usuario. Si faltan o la carpeta ya existe, detenerse y preguntar; no
   sobrescribir nada.
2. **Localizar fuentes base**: usar `Forja Framework/framework/COMO_FUNCIONA.md`
   y `Forja Framework/plantillas/` (o `_sistema/` y `_plantillas/` en una
   instalación portable declarada). Si no se resuelven, pedir la ruta.
3. **Crear la estructura mínima**:
   - `app/` con `app/.gitkeep`
   - `wiki/` con `wiki/.gitkeep`
   - `artefactos/` con `artefactos/.gitkeep`
   - `AGENTS.md`, `estado.md` e `INSTRUCCIONES.md` adaptados desde sus
     plantillas.
   No crear carpetas adicionales, documentos en `wiki/` ni `artefactos/` salvo
   que el usuario aporte contenido real que conservar. Eliminar cada `.gitkeep`
   cuando su carpeta reciba contenido.
4. **Adaptar `INSTRUCCIONES.md` y `estado.md`**:
   - Tomar `Alineado con framework versión` del campo `Versión del framework` de
     `COMO_FUNCIONA.md` (no la versión pública).
   - Escribir la ruta real al framework (relativa si son carpetas hermanas),
     `.` para el proyecto y `app/` para la app. No copiar reglas generales del
     framework.
   - Si el usuario ya dio objetivo, verificación o criterio de organización,
     anotarlos; si no, dejarlos pendientes sin inventar arquitectura.
   - Dejar `estado.md` breve (< 50 líneas) listo para el primer bloque.
5. **Git, ámbito y política local (una pregunta con valores por defecto)**:
   antes de cerrar la creación, confirmar en una sola pregunta:
   - ámbito y visibilidad (`personal / privado` por defecto, o `trabajo` /
     `público` / `solo local`) para dejarlo en `INSTRUCCIONES.md`;
   - si inicializar Git ahora (`git init` + `.gitignore` con `app/tmp/`);
   - política local en `.git/config` (`forja.cierre`: `manual` o `commit` sin
     remoto; `commit-push` junto con `forja.cierreRemoto <url-push>` solo
     cuando ya exista un remoto privado confirmado).
   No ejecutar `git init` ni commits sin esa confirmación.

## Respuesta

Resumen breve con: ruta del proyecto creado, archivos generados, estado de Git
(pendiente de confirmación), siguiente paso recomendado y qué confirmación se
necesita del usuario.
