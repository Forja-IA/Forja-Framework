---
name: forja-auditoria
description: Audita sin modificar un proyecto Forja para comprobar continuidad, estado operativo, instrucciones, wiki, artefactos, estructura y uso seguro de Git. Usar cuando el usuario diga "Forja Auditoría", pida auditar Forja, revisar la salud de un proyecto o comprobar si otro agente puede continuar sin depender del chat.
---

# Forja Auditoría

Alineado con framework versión: 2026-08-13.1

## Objetivo

Evaluar en **solo lectura** si un proyecto Forja permite continuar con
fiabilidad sin depender del chat. No modificar archivos ni ejecutar Git de
escritura. (`Forja Alineación` reutiliza este diagnóstico como fase 1.)

## Alcance y fuentes

Ajustar las comprobaciones al objetivo pedido (continuidad, organización o
calidad técnica). Ejecutar primero, si está disponible, el validador del
paquete (`python scripts/validar_forja.py --proyecto <ruta>`) y leer:

1. `INSTRUCCIONES.md`, `estado.md` y `AGENTS.md`.
2. Reglas, skills o hooks dentro del proyecto (contexto efectivo del agente).
3. `wiki/` y `artefactos/` solo si afectan al alcance.
4. Git en solo lectura (`status`, rama, últimos commits relevantes).

## Comprobaciones clave

- **Continuidad**: `estado.md` permite retomar sin el chat, está alineado con
  Git y los archivos reales, separa implementado/verificado/aceptado y no
  acumula log ni contradicciones.
- **Instrucciones y contexto efectivo**: `INSTRUCCIONES.md` declara versión,
  ruta real al framework, punto de entrada, verificación y límites sin duplicar
  el framework; las reglas/skills del proyecto no se contradicen entre sí ni
  entre clientes.
- **Memoria y guías**: `wiki/` conserva solo conocimiento persistente,
  `artefactos/` solo documentos puntuales, y las guías enlazadas concuerdan
  con el comportamiento real (distinguiendo lectura de prueba ejecutada).
- **Seguridad y fronteras**: ausencia de secretos o backups `.bak`, `.gitignore`
  cubre temporales, el contenido externo se trata como contenido no confiable,
  y los controles críticos no dependen solo de prosa cuando existen controles
  ejecutables.
- **Git y coordinación**: sin operaciones destructivas, worktrees no tratados
  como sandbox y un único coordinador consolida el relevo.

## Veredicto y respuesta

- `VERDE`: continuidad fiable; solo mejoras menores.
- `AMARILLO`: utilizable, con riesgos de continuidad o mantenimiento.
- `ROJO`: desalineado o no permite continuar con fiabilidad.

Presentar primero los hallazgos con archivo/evidencia, consecuencia y
recomendación concreta; después veredicto, verificaciones, límites y siguiente
paso. No crear informes adicionales por rutina.
