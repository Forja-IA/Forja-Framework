# Documentación operativa y organización del proyecto

Anexo bajo demanda de [COMO_FUNCIONA.md](COMO_FUNCIONA.md). Leer solo al
definir estructura de un proyecto nuevo, auditar uno heredado o actualizar
guías operativas.

## Criterio de organización

Registrar en `Particularidades de estructura` de `INSTRUCCIONES.md` qué se
guarda dónde y cómo se verifica lo que se conserva. Antes de crear archivos o
carpetas, reutilizar lo existente; pedir aprobación antes de mover código,
cambiar puntos de entrada o retirar archivos.

- **Proyectos nuevos**: en el primer cierre con código real, esbozar en
  `INSTRUCCIONES.md` (o enlazar) componentes, responsabilidades y puntos de
  entrada, distinguiendo lo implementado de lo provisional. Después actualizar
  solo lo afectado.
- **Proyectos heredados**: usar el prompt puntual
  [docs/auditoria_legacy_organizacion.md](../docs/auditoria_legacy_organizacion.md)
  antes de proponer ajustes. Conservar la estructura útil.

## Documentación operativa

Enlazar desde `INSTRUCCIONES.md` los procedimientos canónicos (instalar, usar,
mantener) reutilizando `README`, `wiki/` o `docs/` existentes. Un `README`
puede bastar para una app pequeña; no duplicar procedimientos ni crear manuales
vacíos.

En cambios significativos, actualizar solo la documentación impactada:

- instalación, configuración, arranque o recuperación → guía de despliegue;
- uso habitual, entradas, salidas o errores → manual de operador;
- comandos, parámetros o formatos → referencia;
- cambios estructurales relevantes → arquitectura o decisión en `wiki/`.

Escribir desde evidencia real (objetivo, requisitos, pasos reales, resultado
observable y qué hacer si falla). No prometer rollback no probado ni escribir
valores de secretos. Al cerrar o auditar, contrastar las guías afectadas con el
comportamiento real y distinguir revisión de texto de prueba ejecutada; validar
una guía no autoriza despliegues ni cambios de datos.
