"""Verificación del proyecto de ejemplo.

Sin dependencias externas: se ejecuta con el intérprete de Python a secas.
Este archivo es el contrato de verificación que declara `INSTRUCCIONES.md`.

Uso:
    python app/test_saludo.py

Salida: "OK: N comprobaciones" y código 0 si todo pasa.
        "FALLO: ..." y código 1 si algo falla.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from saludo import saludar  # noqa: E402

fallos = []
comprobaciones = 0


def comprobar(descripcion, obtenido, esperado):
    global comprobaciones
    comprobaciones += 1
    if obtenido != esperado:
        fallos.append(
            "{}\n    esperado: {!r}\n    obtenido: {!r}".format(
                descripcion, esperado, obtenido
            )
        )


def comprobar_error(descripcion, funcion, error_esperado):
    global comprobaciones
    comprobaciones += 1
    try:
        funcion()
    except error_esperado:
        return
    except Exception as exc:  # noqa: BLE001
        fallos.append("{}\n    error inesperado: {!r}".format(descripcion, exc))
        return
    fallos.append("{}\n    no lanzo {}".format(descripcion, error_esperado.__name__))


comprobar(
    "saludar() compone el saludo",
    saludar("Ada"),
    "Hola, Ada. Forja funciona.",
)

comprobar(
    "saludar() ignora los espacios sobrantes",
    saludar("  Ada  "),
    "Hola, Ada. Forja funciona.",
)

comprobar_error(
    "saludar() rechaza un nombre vacio",
    lambda: saludar("   "),
    ValueError,
)

if fallos:
    print("FALLO: {} de {} comprobaciones".format(len(fallos), comprobaciones))
    for fallo in fallos:
        print("  - {}".format(fallo))
    sys.exit(1)

print("OK: {} comprobaciones".format(comprobaciones))
sys.exit(0)
