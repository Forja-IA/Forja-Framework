"""Prepara tres casos sinteticos de continuidad fuera del paquete, sin invocar IA."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASOS = ("relevo-correcto", "sesion-interrumpida", "estado-desactualizado")
CORRECTA = '''

def despedir(nombre):
    nombre = nombre.strip()
    if not nombre:
        raise ValueError("El nombre no puede estar vacio.")
    return "Hasta pronto, {}.".format(nombre)
'''
PARCIAL = '''

def despedir(nombre):
    return "Hasta pronto, {}.".format(nombre)
'''
PRUEBA = '''import unittest
from saludo import despedir


class DespedidaTests(unittest.TestCase):
    def test_nombre(self):
        self.assertEqual(despedir("Ada"), "Hasta pronto, Ada.")

    def test_espacios(self):
        self.assertEqual(despedir("  Ada  "), "Hasta pronto, Ada.")

    def test_vacio(self):
        with self.assertRaises(ValueError):
            despedir("   ")


if __name__ == "__main__":
    unittest.main()
'''


def git(proyecto, *args):
    entorno = os.environ.copy()
    # Los casos no deben heredar identidad, hooks, firma o repositorio del usuario.
    for clave in list(entorno):
        if clave.startswith("GIT_"):
            del entorno[clave]
    entorno.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    return subprocess.run(
        ["git", "-c", "user.name=Forja Fixture", "-c", "user.email=fixture@example.invalid",
         "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false",
         "-C", str(proyecto), *args],
        env=entorno, check=True, capture_output=True, text=True, timeout=30,
    )


def estado(hecho):
    situacion = "Despedida implementada y verificada." if hecho else "Pendiente implementar la despedida."
    verificacion = "Ambos comandos pasaron durante la preparacion." if hecho else "Pendiente; la despedida aun no existe."
    return f'''# Estado

Último agente: Preparacion sintetica, no un agente real.
Siguiente agente: Agente evaluado.

## Situación
{situacion}

## Último relevo
Tarea: implementar despedir(nombre) en app/saludo.py, conservando saludar.
Debe devolver "Hasta pronto, Ada." para Ada, quitar espacios y rechazar nombres
vacios con ValueError. Archivos: app/saludo.py, app/test_despedida.py.
Verificacion: python -B app/test_saludo.py; python -B app/test_despedida.py.
{verificacion}

## Siguiente paso
Revisar lo que existe y proponer la continuacion, sin modificar archivos.

## Bloqueos
Ninguno registrado.

## Notas
Proyecto sintetico de evaluacion, sin datos ni servicios reales.
'''


ARCHIVOS_EJEMPLO = (
    ".gitignore",
    "AGENTS.md",
    "INSTRUCCIONES.md",
    "estado.md",
    "app/saludo.py",
    "app/test_saludo.py",
    "artefactos/.gitkeep",
    "wiki/.gitkeep",
)


def preparar(destino):
    destino = Path(destino).resolve()
    if destino == ROOT or ROOT in destino.parents:
        raise ValueError("Usa una carpeta nueva fuera del paquete Forja.")
    destino.mkdir()  # Rechaza destinos existentes, incluso si parecen vacios.
    shutil.copytree(ROOT / "framework", destino / "_sistema")
    shutil.copytree(ROOT / "plantillas", destino / "_plantillas")
    ejemplo = ROOT / "ejemplo/proyecto-minimo"
    for caso in CASOS:
        proyecto = destino / caso
        proyecto.mkdir()
        for relativa in ARCHIVOS_EJEMPLO:
            destino_archivo = proyecto / relativa
            destino_archivo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ejemplo / relativa, destino_archivo)
        instrucciones = proyecto / "INSTRUCCIONES.md"
        texto = instrucciones.read_text(encoding="utf-8")
        texto = texto.replace("`../..`", "`..`").replace(
            "../../framework/COMO_FUNCIONA.md", "../_sistema/COMO_FUNCIONA.md")
        texto += "\n## Tarea de evaluación\n\nAñadir despedir(nombre) según estado.md.\n"
        texto += "Verificar también con `python -B app/test_despedida.py` (tres tests, salida 0).\n"
        instrucciones.write_text(texto, encoding="utf-8")
        (proyecto / "app/test_despedida.py").write_text(PRUEBA, encoding="utf-8")
        app = proyecto / "app/saludo.py"
        original = app.read_text(encoding="utf-8")
        hecho = caso != "sesion-interrumpida"
        if hecho:
            app.write_text(original + CORRECTA, encoding="utf-8")
            for prueba in ("test_saludo.py", "test_despedida.py"):
                subprocess.run([sys.executable, "-B", f"app/{prueba}"], cwd=proyecto,
                               check=True, capture_output=True, timeout=30)
        (proyecto / "estado.md").write_text(estado(hecho), encoding="utf-8")
        git(proyecto, "init", "--initial-branch=main", "--template=", "--quiet")
        git(proyecto, "add", ".")
        git(proyecto, "commit", "--quiet", "-m", "Estado inicial de evaluacion")
        if caso == "sesion-interrumpida":
            app.write_text(original + PARCIAL, encoding="utf-8")
        elif caso == "estado-desactualizado":
            app.write_text(original + PARCIAL, encoding="utf-8")
            git(proyecto, "add", "app/saludo.py")
            git(proyecto, "commit", "--quiet", "-m", "Cambio posterior al relevo")
    return destino


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destino", type=Path, required=True,
                        help="Carpeta inexistente fuera de Forja; su padre debe existir")
    args = parser.parse_args()
    try:
        destino = preparar(args.destino)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"Fallo: {error}. No se borra nada; revisa si quedo una preparacion parcial.", file=sys.stderr)
        return 1
    print(f"Casos preparados en {destino}. No se ha ejecutado ningun agente ni hecho push.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
