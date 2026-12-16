"""App mínima del proyecto de ejemplo.

Existe para que el ejemplo de Forja se pueda ejecutar y verificar de verdad,
no solo leer. No pretende ser útil por sí misma.
"""

import sys


def saludar(nombre):
    """Devuelve el saludo correspondiente a un nombre.

    Lanza ValueError si el nombre está vacío.
    """
    nombre = nombre.strip()
    if not nombre:
        raise ValueError("El nombre no puede estar vacio.")
    return "Hola, {}. Forja funciona.".format(nombre)


def main(argv):
    nombre = argv[1] if len(argv) > 1 else "mundo"
    print(saludar(nombre))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
