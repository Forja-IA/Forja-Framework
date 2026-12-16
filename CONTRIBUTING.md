# Contribuir a Forja IA

Forja prioriza cambios pequeños, verificables y compatibles con distintos
agentes. Antes de proponer una modificación, comprueba que resuelve un problema
real sin añadir infraestructura innecesaria.

## Antes de cambiar

1. Revisa `README.md` y `framework/COMO_FUNCIONA.md`.
2. Busca issues o cambios existentes relacionados.
3. Para cambios no triviales, abre primero un issue y explica el problema.
4. No incluyas rutas personales, credenciales, conversaciones ni datos privados.

## Preparar el cambio

- Modifica la fuente canónica; no dupliques skills o reglas por cliente.
- Mantén los `SKILL.md` agnósticos respecto al modelo y la herramienta.
- Actualiza documentación y plantillas cuando el contrato cambie. Cambia la
  versión del framework solo si cambia la compatibilidad exigida a los
  proyectos; no crees una release pública nueva para una corrección compatible.
- Añade o ajusta comprobaciones cuando introduzcas una regla verificable.
- No incluyas archivos generados, backups ni temporales.

## Verificación

Ejecuta desde la raíz:

```bash
python scripts/validar_forja.py
python -B -m unittest discover -s scripts -p "test_*.py" -v
```

El cambio debe dejar la validación completa en verde. Describe en el pull
request qué verificaste y cualquier límite que no pudiste comprobar.

## Pull requests

- Un objetivo por pull request.
- Explica el problema, la solución y su impacto en compatibilidad.
- Mantén el diff revisable y evita refactors no relacionados.
- No hagas cambios destructivos de historial ni publiques releases desde un PR.

Al contribuir aceptas que tu aportación se distribuya bajo la licencia MIT del
repositorio.
