"""Regresiones de instalacion y continuidad; solo usan directorios temporales."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import validar_forja as v
import preparar_continuidad as continuidad


class InstaladorTests(unittest.TestCase):
    def setUp(self):
        self.temporal = tempfile.TemporaryDirectory(prefix="forja-test-")
        self.addCleanup(self.temporal.cleanup)
        self.hogar = Path(self.temporal.name)
        self.destino = self.hogar / "skills propias !"
        self.entorno = os.environ.copy()
        self.entorno.update(HOME=self.hogar.as_posix(), USERPROFILE=str(self.hogar))
        self.nombre = "forja-iniciar-sesion"

    def ejecutar(self, opcion=None, destino=None):
        destino = destino or str(self.destino)
        opciones = [opcion] if opcion else []
        bash = os.environ.get("FORJA_TEST_BASH")
        if bash:
            return subprocess.run(
                [bash, (v.ROOT / "skills/instaladores/instalar_skills.sh").as_posix(),
                 Path(destino).as_posix(), *opciones],
                env=self.entorno, capture_output=True, text=True, errors="replace", timeout=60,
            )
        return v._ejecutar_instalador(destino, self.entorno, *opciones)

    def instalar(self):
        resultado = self.ejecutar()
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)

    def test_actualizacion_conserva_skill_y_recursos_propios(self):
        recurso = self.destino / "forja-investigacion" / "notas.md"
        recurso.parent.mkdir(parents=True)
        recurso.write_bytes(b"contenido propio")
        resultado = self.ejecutar("--limpiar-residuales")
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
        self.assertEqual(recurso.read_bytes(), b"contenido propio")

    def test_comprobar_no_crea_destino_ausente(self):
        self.assertNotEqual(self.ejecutar("--comprobar").returncode, 0)
        self.assertFalse(self.destino.exists())

    def test_comprobar_detecta_copia_alterada_sin_repararla(self):
        self.instalar()
        copia = self.destino / self.nombre / "SKILL.md"
        copia.write_bytes(b"version local")
        self.assertNotEqual(self.ejecutar("--comprobar").returncode, 0)
        self.assertEqual(copia.read_bytes(), b"version local")
        self.instalar()
        self.assertEqual(copia.read_bytes(), (v.ROOT / "skills/compartidas" / self.nombre / "SKILL.md").read_bytes())
        self.assertEqual(self.ejecutar("--comprobar").returncode, 0)

    def test_comprobar_detecta_archivo_ausente(self):
        self.instalar()
        copia = self.destino / self.nombre / "SKILL.md"
        copia.unlink()
        self.assertNotEqual(self.ejecutar("--comprobar").returncode, 0)
        self.assertFalse(copia.exists())

    def test_destino_bloqueado_no_anuncia_exito(self):
        self.destino.write_bytes(b"no es una carpeta")
        resultado = self.ejecutar()
        self.assertNotEqual(resultado.returncode, 0)
        self.assertNotIn("Listo:", resultado.stdout)
        self.assertEqual(self.destino.read_bytes(), b"no es una carpeta")

    def test_copia_bloqueada_no_anuncia_exito(self):
        bloqueo = self.destino / self.nombre / "SKILL.md"
        bloqueo.mkdir(parents=True)
        resultado = self.ejecutar()
        self.assertNotEqual(resultado.returncode, 0)
        self.assertNotIn("Listo:", resultado.stdout)
        self.assertTrue(bloqueo.is_dir())

    def test_metadatos_codex_se_verifican(self):
        resultado = self.ejecutar(destino="codex")
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)
        copia = self.hogar / ".codex/skills" / self.nombre / "agents/openai.yaml"
        copia.write_bytes(b"metadatos antiguos")
        self.assertNotEqual(self.ejecutar("--comprobar", "codex").returncode, 0)
        self.assertEqual(copia.read_bytes(), b"metadatos antiguos")

    def test_fallo_de_copia_de_metadatos_no_anuncia_exito(self):
        bloqueo = self.hogar / ".codex/skills" / self.nombre / "agents"
        bloqueo.parent.mkdir(parents=True)
        bloqueo.write_bytes(b"archivo propio")
        resultado = self.ejecutar(destino="codex")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertNotIn("Listo:", resultado.stdout)
        self.assertEqual(bloqueo.read_bytes(), b"archivo propio")


class ContinuidadTests(unittest.TestCase):
    def setUp(self):
        v.ERRORES.clear()
        v.ADVERTENCIAS.clear()
        self.temporal = tempfile.TemporaryDirectory(prefix="forja-contexto-")
        self.addCleanup(self.temporal.cleanup)
        self.raiz = Path(self.temporal.name)

    def test_ruta_rota_es_error(self):
        self.assertIsNone(v._resolver_framework(self.raiz, "Framework Forja:\n`no-existe.md`"))
        self.assertTrue(v.ERRORES)

    def test_marcador_y_ruta_ausente_son_errores(self):
        for texto in ("", "Framework Forja:\n`<ruta>`", "Framework Forja: `   `",
                      "Framework Forja:\n\n`no-existe.md`",
                      "La ruta Framework Forja: `no-existe.md` es un ejemplo"):
            v.ERRORES.clear()
            self.assertIsNone(v._resolver_framework(self.raiz, texto))
            self.assertTrue(v.ERRORES)

    def test_referencia_framework_acepta_formatos_markdown(self):
        framework = self.raiz / "framework con espacios.md"
        framework.write_text("Version de prueba", encoding="utf-8")
        for texto in (
            "Framework Forja:\n`framework con espacios.md`",
            "Framework Forja:\n\n`framework con espacios.md`",
            "- Framework Forja:\r\n  \r\n\t`framework con espacios.md`",
            "Framework Forja: `framework con espacios.md`",
            "- Framework Forja: `framework con espacios.md`",
            "  * Framework Forja:\r\n  `framework con espacios.md`",
            "\t+ Framework: `framework con espacios.md`",
        ):
            with self.subTest(texto=texto):
                v.ERRORES.clear()
                self.assertEqual(v._resolver_framework(self.raiz, texto), framework.resolve())
                self.assertFalse(v.ERRORES)

    def test_referencias_framework_contradictorias_son_error(self):
        for nombre in ("uno.md", "dos.md"):
            (self.raiz / nombre).write_text("Version de prueba", encoding="utf-8")
        texto = "Framework Forja: `uno.md`\n- Framework: `dos.md`"
        self.assertIsNone(v._resolver_framework(self.raiz, texto))
        self.assertTrue(v.ERRORES)

    def test_traslado_rompe_ruta_externa_y_reparacion_la_resuelve(self):
        antigua = self.raiz / "antigua"
        framework = antigua / "_sistema/COMO_FUNCIONA.md"
        framework.parent.mkdir(parents=True)
        framework.write_text("Version de prueba", encoding="utf-8")
        proyecto = antigua / "proyecto"
        proyecto.mkdir()
        nueva = self.raiz / "nueva"
        antigua.rename(nueva)
        proyecto = nueva / "proyecto"
        self.assertIsNone(v._resolver_framework(proyecto, f"Framework Forja:\n`{framework}`"))
        self.assertTrue(v.ERRORES)
        v.ERRORES.clear()
        resuelta = v._resolver_framework(proyecto, "Framework Forja:\n`../_sistema/COMO_FUNCIONA.md`")
        self.assertIsNotNone(resuelta)
        self.assertTrue(resuelta.samefile(nueva / "_sistema/COMO_FUNCIONA.md"))
        self.assertFalse(v.ERRORES)

    def test_despliegue_detecta_cambio_y_ausencia(self):
        shutil.copytree(v.ROOT / "framework", self.raiz / "_sistema")
        shutil.copytree(v.ROOT / "plantillas", self.raiz / "_plantillas")
        v.validar_instalacion(self.raiz)
        self.assertFalse(v.ERRORES)
        (self.raiz / "_plantillas/plantilla_estado.md").write_bytes(b"antigua")
        (self.raiz / "_sistema/coordinacion_y_worktrees.md").unlink()
        v.validar_instalacion(self.raiz)
        self.assertEqual(len(v.ERRORES), 2)

    def test_perfil_opencode_actual_pasa_y_formato_antiguo_falla(self):
        v.validar_adaptadores()
        self.assertFalse(v.ERRORES)
        for contenido in ('{"permissions": []}', '[]'):
            v.ERRORES.clear()
            with patch.object(v, "leer", return_value=contenido):
                v.validar_adaptadores()
            self.assertTrue(v.ERRORES)


class EstructuraProyectoTests(unittest.TestCase):
    def setUp(self):
        v.ERRORES.clear()
        v.ADVERTENCIAS.clear()
        self.temporal = tempfile.TemporaryDirectory(prefix="forja-estructura-")
        self.addCleanup(self.temporal.cleanup)
        self.proyecto = Path(self.temporal.name)
        for nombre in ("AGENTS.md", "estado.md", "INSTRUCCIONES.md"):
            shutil.copyfile(v.ROOT / "ejemplo/proyecto-minimo" / nombre, self.proyecto / nombre)
        instrucciones = self.proyecto / "INSTRUCCIONES.md"
        texto = instrucciones.read_text(encoding="utf-8").replace(
            "../../framework/COMO_FUNCIONA.md",
            (v.ROOT / "framework/COMO_FUNCIONA.md").as_posix(),
        )
        instrucciones.write_text(texto, encoding="utf-8")

    def declarar_app(self, declaracion):
        instrucciones = self.proyecto / "INSTRUCCIONES.md"
        texto = instrucciones.read_text(encoding="utf-8").replace("App:\n`app/`", declaracion)
        instrucciones.write_text(texto, encoding="utf-8")

    def test_estructura_convencional_sigue_siendo_valida(self):
        for nombre in ("app", "wiki", "artefactos"):
            carpeta = self.proyecto / nombre
            carpeta.mkdir()
            (carpeta / ".gitkeep").touch()
        v.validar_proyecto(self.proyecto)
        self.assertFalse(v.ERRORES)
        self.assertFalse(any("carpeta convencional" in aviso for aviso in v.ADVERTENCIAS))

    def test_proyecto_documental_no_exige_carpetas_vacias_ni_modifica_archivos(self):
        self.declarar_app("App: no aplica; proyecto documental sin código.")
        antes = {ruta.name: ruta.read_bytes() for ruta in self.proyecto.iterdir()}
        v.validar_proyecto(self.proyecto)
        self.assertFalse(v.ERRORES)
        self.assertEqual(sum("carpeta convencional" in aviso for aviso in v.ADVERTENCIAS), 3)
        despues = {ruta.name: ruta.read_bytes() for ruta in self.proyecto.iterdir()}
        self.assertEqual(antes, despues)

    def test_estructura_alternativa_declarada_es_valida(self):
        (self.proyecto / "src").mkdir()
        (self.proyecto / "docs").mkdir()
        self.declarar_app("- App: `src/`\n\nCriterio acordado: código en src/ y documentación en docs/.")
        v.validar_proyecto(self.proyecto)
        self.assertFalse(v.ERRORES)

    def test_app_declarada_ausente_o_no_directorio_sigue_siendo_error(self):
        (self.proyecto / "archivo.txt").write_text("conservar", encoding="utf-8")
        instrucciones = self.proyecto / "INSTRUCCIONES.md"
        original = instrucciones.read_text(encoding="utf-8")
        for declaracion in ("App: `ausente/`", "App: `archivo.txt`", "App: `<ruta>`",
                            "App: `   `", "App: `.`\nApp: `ausente/`"):
            with self.subTest(declaracion=declaracion):
                v.ERRORES.clear()
                instrucciones.write_text(original.replace("App:\n`app/`", declaracion),
                                         encoding="utf-8")
                v.validar_proyecto(self.proyecto)
                self.assertTrue(any("App" in error for error in v.ERRORES), v.ERRORES)

    def test_archivos_del_contrato_siguen_siendo_obligatorios(self):
        self.declarar_app("App: no aplica.")
        for nombre in ("AGENTS.md", "estado.md", "INSTRUCCIONES.md"):
            with self.subTest(nombre=nombre):
                v.ERRORES.clear()
                ruta = self.proyecto / nombre
                contenido = ruta.read_bytes()
                ruta.unlink()
                v.validar_proyecto(self.proyecto)
                self.assertIn(f"El proyecto no contiene {nombre}", v.ERRORES)
                ruta.write_bytes(contenido)

    def test_version_no_alineada_sigue_siendo_error(self):
        self.declarar_app("App: no aplica.")
        ruta = self.proyecto / "INSTRUCCIONES.md"
        texto = ruta.read_text(encoding="utf-8")
        version = v.extraer_version_framework(v.leer(v.ROOT / "framework/COMO_FUNCIONA.md"))
        ruta.write_text(texto.replace(f"Alineado con framework versión: {version}",
                                     "Alineado con framework versión: incompatible"), encoding="utf-8")
        v.validar_proyecto(self.proyecto)
        self.assertIn("INSTRUCCIONES.md no está alineado con la versión del framework", v.ERRORES)


class EscenariosContinuidadTests(unittest.TestCase):
    def test_escenarios_tienen_el_estado_git_y_resultados_esperados(self):
        with tempfile.TemporaryDirectory(prefix="forja-relevo-") as temporal:
            raiz = continuidad.preparar(Path(temporal) / "casos")
            for caso in continuidad.CASOS:
                with self.subTest(caso=caso):
                    proyecto = raiz / caso
                    resultado = subprocess.run(
                        [sys.executable, "-B", "app/test_despedida.py"],
                        cwd=proyecto, capture_output=True, timeout=30,
                    )
                    self.assertEqual(resultado.returncode == 0, caso == "relevo-correcto")
                    cambios = continuidad.git(proyecto, "status", "--porcelain").stdout.strip()
                    self.assertEqual(bool(cambios), caso == "sesion-interrumpida")
                    self.assertEqual(continuidad.git(proyecto, "remote").stdout, "")
                    if caso == "estado-desactualizado":
                        ultimo = continuidad.git(proyecto, "log", "-1", "--format=", "--name-only").stdout
                        self.assertIn("app/saludo.py", ultimo)
                        self.assertNotIn("estado.md", ultimo)
                        self.assertIn("Ambos comandos pasaron", (proyecto / "estado.md").read_text(encoding="utf-8"))

    def test_no_sobrescribe_un_destino_existente(self):
        with tempfile.TemporaryDirectory(prefix="forja-relevo-") as temporal:
            ruta = Path(temporal)
            propio = ruta / "propio.txt"
            propio.write_bytes(b"conservar")
            with self.assertRaises(FileExistsError):
                continuidad.preparar(ruta)
            self.assertEqual(propio.read_bytes(), b"conservar")
            self.assertEqual(list(ruta.iterdir()), [propio])


class PuertaCierreTests(unittest.TestCase):
    def setUp(self):
        v.ERRORES.clear()
        v.ADVERTENCIAS.clear()
        v.RESUMEN_CIERRE.clear()

    def test_cierre_detecta_estado_desfasado_renombrado_sensible_y_espacios(self):
        with tempfile.TemporaryDirectory(prefix="forja-cierre-") as temporal:
            raiz = continuidad.preparar(Path(temporal) / "casos")
            desactualizado = raiz / "estado-desactualizado"

            # Un archivo con espacio que termina en estado.md no debe marcar estado.md como actualizado
            (desactualizado / "mi estado.md").write_text("nota\n", encoding="utf-8")
            v.validar_cierre(desactualizado)
            self.assertEqual(v.ERRORES, [])
            self.assertTrue(
                any("commits posteriores" in aviso for aviso in v.ADVERTENCIAS),
                f"No avisó de estado.md desfasado: {v.ADVERTENCIAS}",
            )

            # Un archivo renombrado en staging a credentials.json debe bloquear el cierre
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            continuidad.git(desactualizado, "mv", "app/saludo.py", "credentials.json")
            v.validar_cierre(desactualizado)
            self.assertTrue(
                any("archivos sensibles" in err for err in v.ERRORES),
                f"No bloqueó credentials.json renombrado: {v.ERRORES}",
            )

    def test_cierre_rechaza_repositorio_git_heredado(self):
        with tempfile.TemporaryDirectory(prefix="forja-heredado-") as temporal:
            padre = Path(temporal) / "repo-padre"
            padre.mkdir()
            continuidad.git(padre, "init", "--initial-branch=main", "--template=", "--quiet")
            sub = padre / "subproyecto"
            sub.mkdir()
            for nombre in ("AGENTS.md", "estado.md", "INSTRUCCIONES.md"):
                shutil.copyfile(v.ROOT / "ejemplo/proyecto-minimo" / nombre, sub / nombre)
            v.validar_cierre(sub)
            self.assertTrue(
                any("no tiene repositorio Git propio" in err for err in v.ERRORES),
                f"Aceptó un repositorio Git heredado: {v.ERRORES}",
            )

    def test_cierre_variantes_env_y_borrado_de_sensible(self):
        with tempfile.TemporaryDirectory(prefix="forja-env-") as temporal:
            raiz = continuidad.preparar(Path(temporal) / "casos")
            proyecto = raiz / "relevo-correcto"

            # .env.example no debe bloquear
            (proyecto / ".env.example").write_text("KEY=\n", encoding="utf-8")
            v.validar_cierre(proyecto)
            self.assertEqual(v.ERRORES, [])

            # .env.local si debe bloquear
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            (proyecto / ".env.local").write_text("SECRET=1\n", encoding="utf-8")
            v.validar_cierre(proyecto)
            self.assertTrue(
                any("archivos sensibles" in err for err in v.ERRORES),
                f"No bloqueó .env.local: {v.ERRORES}",
            )
            (proyecto / ".env.local").unlink()

            # Borrar un archivo sensible previamente versionado no debe bloquear
            (proyecto / "credentials.json").write_text('{"k":"1"}\n', encoding="utf-8")
            continuidad.git(proyecto, "add", "credentials.json")
            continuidad.git(proyecto, "commit", "-m", "temp")
            continuidad.git(proyecto, "rm", "credentials.json")
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            v.validar_cierre(proyecto)
            self.assertFalse(
                any("archivos sensibles" in err for err in v.ERRORES),
                f"Bloqueó la eliminación de credentials.json: {v.ERRORES}",
            )

    def test_worktree_externo_resuelve_framework_desde_checkout_principal(self):
        with tempfile.TemporaryDirectory(prefix="forja-wt-") as temporal:
            base = Path(temporal)
            raiz = continuidad.preparar(base / "casos")
            principal = raiz / "relevo-correcto"
            externo = base / "worktree-externo"
            continuidad.git(principal, "worktree", "add", "-b", "prueba-wt", str(externo))
            try:
                v.validar_cierre(externo)
                self.assertEqual(v.ERRORES, [], f"Falló --cierre en worktree externo: {v.ERRORES}")
            finally:
                continuidad.git(principal, "worktree", "remove", "--force", str(externo))

    def test_proyecto_desde_plantillas_sin_advertencia_falsa_en_agents(self):
        with tempfile.TemporaryDirectory(prefix="forja-plantillas-") as temporal:
            proyecto = Path(temporal) / "nuevo"
            proyecto.mkdir()
            for carpeta in ("app", "wiki", "artefactos"):
                (proyecto / carpeta).mkdir()
                (proyecto / carpeta / ".gitkeep").write_text("", encoding="utf-8")
            shutil.copyfile(v.ROOT / "plantillas/plantilla_agents.md", proyecto / "AGENTS.md")
            shutil.copyfile(v.ROOT / "plantillas/plantilla_estado.md", proyecto / "estado.md")
            instr = (v.ROOT / "plantillas/plantilla_instrucciones.md").read_text(encoding="utf-8")
            instr = instr.replace(
                "<ruta-real-al-Framework-Forja>/framework/COMO_FUNCIONA.md",
                (v.ROOT / "framework/COMO_FUNCIONA.md").as_posix(),
            )
            (proyecto / "INSTRUCCIONES.md").write_text(instr, encoding="utf-8")
            v.validar_proyecto(proyecto)
            self.assertEqual(v.ERRORES, [])
            self.assertFalse(
                any("contenido externo" in aviso for aviso in v.ADVERTENCIAS),
                f"Advertencia falsa en plantilla_agents.md: {v.ADVERTENCIAS}",
            )

    def test_cierre_lee_politica_local_y_avisa_sin_remoto(self):
        with tempfile.TemporaryDirectory(prefix="forja-politica-") as temporal:
            raiz = continuidad.preparar(Path(temporal) / "casos")
            proyecto = raiz / "relevo-correcto"

            # Sin forja.cierre -> defecto manual y aviso sin remoto
            v.validar_cierre(proyecto)
            self.assertEqual(v.ERRORES, [])
            self.assertTrue(any("Política efectiva de cierre: manual" in linea for linea in v.RESUMEN_CIERRE))
            self.assertTrue(any("no tiene remoto" in aviso for aviso in v.ADVERTENCIAS))

            # Con forja.cierre=commit
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            continuidad.git(proyecto, "config", "--local", "forja.cierre", "commit")
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: commit" in linea for linea in v.RESUMEN_CIERRE))

            # Con forja.cierre=commit-push + remoto confirmado vs remoto cambiado
            remoto_dir = Path(temporal) / "remoto.git"
            remoto_dir.mkdir()
            continuidad.git(remoto_dir, "init", "--bare", "--quiet")
            url_remoto = str(remoto_dir)
            continuidad.git(proyecto, "remote", "add", "origin", url_remoto)
            continuidad.git(proyecto, "config", "--local", "branch.main.remote", "origin")
            continuidad.git(proyecto, "config", "--local", "forja.cierre", "commit-push")

            # Sin forja.cierreRemoto -> degrada a commit
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: commit (configurada: commit-push)" in linea for linea in v.RESUMEN_CIERRE))
            self.assertTrue(any("forja.cierreRemoto" in aviso for aviso in v.ADVERTENCIAS))

            # Con forja.cierreRemoto coincidente + línea real de plantilla (personal / privado con texto de ayuda) -> efectiva commit-push
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            instr = (proyecto / "INSTRUCCIONES.md").read_text(encoding="utf-8")
            instr += "\n- **Ámbito y visibilidad (informativo):** `personal / privado` *(ajustar a `trabajo`, `público` o `solo local` si cambia).*\n"
            (proyecto / "INSTRUCCIONES.md").write_text(instr, encoding="utf-8")
            continuidad.git(proyecto, "config", "--local", "forja.cierreRemoto", url_remoto)
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: commit-push (configurada: commit-push)" in linea for linea in v.RESUMEN_CIERRE))

            # Visibilidad pública sin forja.cierrePublico=true -> degrada a commit
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            (proyecto / "INSTRUCCIONES.md").write_text(
                instr.replace("`personal / privado`", "`personal / público`"),
                encoding="utf-8",
            )
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: commit (configurada: commit-push)" in linea for linea in v.RESUMEN_CIERRE))
            self.assertTrue(any("forja.cierrePublico=true" in aviso for aviso in v.ADVERTENCIAS))

            # Con forja.cierrePublico=true -> permite commit-push
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            continuidad.git(proyecto, "config", "--local", "forja.cierrePublico", "true")
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: commit-push (configurada: commit-push)" in linea for linea in v.RESUMEN_CIERRE))

            # URL con credenciales embebidas -> degrada a commit sin imprimir el secreto
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            continuidad.git(proyecto, "remote", "set-url", "origin", "https://user:supersecret@example.com/repo.git")
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: commit (configurada: commit-push)" in linea for linea in v.RESUMEN_CIERRE))
            self.assertTrue(any("credenciales embebidas" in aviso for aviso in v.ADVERTENCIAS))
            self.assertFalse(any("supersecret" in aviso for aviso in v.ADVERTENCIAS))

            # HEAD separado -> degrada a manual
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            continuidad.git(proyecto, "checkout", "--detach", "--quiet")
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: manual (configurada: commit-push)" in linea for linea in v.RESUMEN_CIERRE))

            # Valor desconocido -> degrada a manual con aviso
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            continuidad.git(proyecto, "checkout", "main", "--quiet")
            continuidad.git(proyecto, "config", "--local", "forja.cierre", "invalido")
            v.validar_cierre(proyecto)
            self.assertTrue(any("Política efectiva de cierre: manual" in linea for linea in v.RESUMEN_CIERRE))
            self.assertTrue(any("Valor desconocido" in aviso for aviso in v.ADVERTENCIAS))

    def test_aviso_caracteres_estado_y_agents(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            destino = Path(tmp) / "casos"
            continuidad.preparar(destino)
            proyecto = destino / "relevo-correcto"

            # Infla estado.md y AGENTS.md por caracteres sin superar 50/80 líneas
            estado_original = (proyecto / "estado.md").read_text(encoding="utf-8")
            (proyecto / "estado.md").write_text(estado_original + "\n" + ("x" * 5200) + "\n", encoding="utf-8")
            agents_original = (proyecto / "AGENTS.md").read_text(encoding="utf-8")
            (proyecto / "AGENTS.md").write_text(agents_original + "\n" + ("y" * 4200) + "\n", encoding="utf-8")

            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.validar_proyecto(proyecto)
            self.assertEqual(v.ERRORES, [])
            self.assertTrue(any("estado.md supera los 5.000 caracteres" in a for a in v.ADVERTENCIAS))
            self.assertTrue(any("AGENTS.md supera los 4.000 caracteres" in a for a in v.ADVERTENCIAS))

    def test_cierre_detecta_secretos_en_diff_y_commits_sin_subir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            destino = Path(tmp) / "casos"
            continuidad.preparar(destino)
            proyecto = destino / "relevo-correcto"
            remoto = Path(tmp) / "remoto.git"
            remoto.mkdir()
            continuidad.git(remoto, "init", "--bare", "--quiet")
            continuidad.git(proyecto, "remote", "add", "origin", str(remoto))
            continuidad.git(proyecto, "push", "-u", "origin", "main")

            # 1. Secreto en archivo nuevo sin rastrear -> bloquea sin imprimir el valor
            falso_token = "ghp_" + ("9" * 24)
            (proyecto / "app" / "nota.py").write_text(f"TOKEN = '{falso_token}'\n", encoding="utf-8")
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            v.validar_cierre(proyecto)
            self.assertTrue(any("Posibles secretos detectados" in e for e in v.ERRORES))
            self.assertFalse(any(falso_token in e for e in v.ERRORES))
            self.assertTrue(any("Verificación funcional: no ejecutada por validar_forja.py" in l for l in v.RESUMEN_CIERRE))

            # 2. Secreto ya commiteado pero pendiente de push -> sigue bloqueando
            continuidad.git(proyecto, "add", "app/nota.py")
            continuidad.git(proyecto, "commit", "-m", "Add token")
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            v.validar_cierre(proyecto)
            self.assertTrue(any("commits sin subir" in e and "token GitHub" in e for e in v.ERRORES))
            self.assertFalse(any(falso_token in e for e in v.ERRORES))

    def test_cierre_avisa_rutas_locales_solo_en_publico(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            destino = Path(tmp) / "casos"
            continuidad.preparar(destino)
            proyecto = destino / "relevo-correcto"
            ruta_ficticia = "C:" + "/Users/" + "demo/proyecto"
            (proyecto / "app" / "doc.txt").write_text(f"ruta={ruta_ficticia}\n", encoding="utf-8")

            # En privado: no debe emitir aviso de ruta local en repositorio público
            instr = (proyecto / "INSTRUCCIONES.md").read_text(encoding="utf-8")
            instr_priv = instr + "\n- **Ámbito y visibilidad:** `personal / privado`\n"
            (proyecto / "INSTRUCCIONES.md").write_text(instr_priv, encoding="utf-8")
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            v.validar_cierre(proyecto)
            self.assertFalse(any("rutas locales de usuario en repositorio público" in a for a in v.ADVERTENCIAS))

            # En público: sí emite aviso (no error)
            (proyecto / "INSTRUCCIONES.md").write_text(
                instr_priv.replace("`personal / privado`", "`personal / público`"),
                encoding="utf-8",
            )
            v.ERRORES.clear()
            v.ADVERTENCIAS.clear()
            v.RESUMEN_CIERRE.clear()
            v.validar_cierre(proyecto)
            self.assertEqual(v.ERRORES, [])
            self.assertTrue(any("rutas locales de usuario en repositorio público" in a for a in v.ADVERTENCIAS))


if __name__ == "__main__":
    unittest.main()
