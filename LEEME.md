# Mantener Forja IA

Versión pública: 1.0.0
Versión del framework: 2026-08-13.1

## Fuentes

- `framework/COMO_FUNCIONA.md` — núcleo normativo (y anexos bajo demanda en `framework/`);
- `plantillas/` — plantillas base;
- `skills/compartidas/` — fuente canónica de las skills;
- `skills/adaptadores/` — integración específica sin duplicar skills;
- `skills/instaladores/` — despliegue a cada herramienta.

`FUENTE_DOCUMENTAL_FORJA.md` conserva contexto y decisiones de diseño. No es normativo.

## Actualización

1. Cambia primero `framework/`, `plantillas/` o `skills/compartidas/`. Cambia
   la versión del framework solo si cambia el contrato que declaran los
   proyectos. Las mejoras compatibles siguen en la versión pública `1.0.0`.
2. Si mantienes copias portables en `_sistema/` y `_plantillas/`, compáralas
   con `python scripts/validar_forja.py --instalacion <ruta>` antes de actualizar.
3. Despliega las skills eligiendo una sola ruta por cliente (`estandar` para
   `.agents/skills/`, `codex`, `claude` o ruta libre). Comprueba antes sin
   escribir con `instalar_skills.bat <destino> --comprobar` (o `.sh`).
4. Valida el paquete completo:
   - `python scripts/validar_forja.py`
   - `python -B -m unittest discover -s scripts -p "test_*.py" -v`
5. Para revisar un proyecto o ejecutar su puerta Git de cierre:
   - `python scripts/validar_forja.py --proyecto <ruta>`
   - `python scripts/validar_forja.py --cierre <ruta>`
6. Antes de instalar una skill externa, audítala sin ejecutarla con
   `python scripts/validar_forja.py --skill <ruta-de-la-skill>`.
7. Comprueba que el tag/release `v1.0.0` apunte al commit público vigente antes
   de distribuir.

Para comparar el comportamiento real entre agentes en sesiones nuevas, usa la
[prueba de continuidad](ejemplo/PRUEBA_CONTINUIDAD.md).
