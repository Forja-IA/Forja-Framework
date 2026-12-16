# Despliegue, skills y ciclo del proyecto

Anexo bajo demanda de [COMO_FUNCIONA.md](COMO_FUNCIONA.md). Leer solo al
instalar o auditar skills, mantener copias portables o crear/archivar un
proyecto.

## Skills y extensiones

Las skills siguen el estándar Agent Skills (`SKILL.md` canónico agnóstico al
cliente; los adaptadores solo resuelven descubrimiento y metadatos).

- Antes de instalar una skill externa, auditar estáticamente sus instrucciones,
  scripts, recursos y requisitos (`python scripts/validar_forja.py --skill <ruta>`).
- Registrar fuente, revisión instalada, ámbito y scripts/hooks/MCP revisados en
  el manifiesto de instalación existente, sin incluir secretos.

## Instalaciones compartidas y copias portables

- En una instalación local con varios proyectos, referenciar la fuente canónica
  compartida (`../Forja Framework/framework/COMO_FUNCIONA.md`). No guardar
  rutas personales en archivos compartidos.
- En entregas portables con `_sistema/` y `_plantillas/`, copiar `framework/`
  completo (núcleo y anexos) a `_sistema/` y `plantillas/` a `_plantillas/`.
  Comparar antes de actualizar con
  `python scripts/validar_forja.py --instalacion <ruta>`, sin sobrescribir
  reglas propias ni interrumpir agentes activos.

## Crear y archivar proyectos

- **Crear**: partir de `plantillas/` del paquete canónico (o `_plantillas/` en
  copia portable). Inicializar Git dentro del proyecto solo con confirmación.
- **Archivar**: cerrar `estado.md` sin pendientes, consolidar en `wiki/` lo que
  deba sobrevivir y recomendar un hito estable. Mover, renombrar o eliminar
  requiere confirmación; archivar no significa borrar.
