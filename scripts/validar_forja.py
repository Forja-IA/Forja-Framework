"""Valida la coherencia interna del paquete Forja sin dependencias externas."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARCHIVO_RELEVO_RETIRADO = "handoff" + ".md"
ERRORES: list[str] = []
ADVERTENCIAS: list[str] = []
RESUMEN_SKILL: list[str] = []
RESUMEN_CIERRE: list[str] = []
COMPROBACIONES = 0
VERSION_PUBLICA = "1.0.0"


def comprobar(condicion: bool, mensaje: str) -> None:
    global COMPROBACIONES
    COMPROBACIONES += 1
    if not condicion:
        ERRORES.append(mensaje)


def advertir(condicion: bool, mensaje: str) -> None:
    if not condicion:
        ADVERTENCIAS.append(mensaje)


def leer(ruta: Path) -> str:
    return ruta.read_text(encoding="utf-8")


def validar_estructura() -> None:
    requeridos = [
        "README.md",
        "AGENTS.md",
        "CHECKLIST_FORJA.md",
        "CONTRIBUTING.md",
        "FUENTE_DOCUMENTAL_FORJA.md",
        "LEEME.md",
        "LICENSE",
        "SECURITY.md",
        "framework/COMO_FUNCIONA.md",
        "framework/coordinacion_y_worktrees.md",
        "framework/documentacion_y_organizacion.md",
        "framework/despliegue_y_ciclo.md",
        "plantillas/plantilla_agents.md",
        "plantillas/plantilla_decision.md",
        "plantillas/plantilla_estado.md",
        "plantillas/plantilla_instrucciones.md",
        "skills/instaladores/instalar_skills.bat",
        "skills/instaladores/instalar_skills.sh",
        "skills/adaptadores/opencode/permisos-forja.json",
        "ejemplo/proyecto-minimo/app/test_saludo.py",
    ]
    for relativa in requeridos:
        comprobar((ROOT / relativa).is_file(), f"Falta el archivo {relativa}")


def extraer_version_framework(texto: str) -> str | None:
    coincidencia = re.search(
        r"^(?:Versión del framework|Versión):\s*(\S+)\s*$",
        texto,
        re.MULTILINE,
    )
    return coincidencia.group(1) if coincidencia is not None else None


def validar_versiones() -> str:
    framework = leer(ROOT / "framework/COMO_FUNCIONA.md")
    version = extraer_version_framework(framework)
    comprobar(version is not None, "El framework no declara su versión")
    if version is None:
        return ""

    referencias_publicas = {
        "framework/COMO_FUNCIONA.md": f"Versión pública: {VERSION_PUBLICA}",
        "README.md": f"Versión pública actual: {VERSION_PUBLICA}",
        "LEEME.md": f"Versión pública: {VERSION_PUBLICA}",
        "FUENTE_DOCUMENTAL_FORJA.md": f"Versión pública: Forja {VERSION_PUBLICA}",
    }
    for relativa, texto in referencias_publicas.items():
        comprobar(
            texto in leer(ROOT / relativa),
            f"{relativa} no declara la versión pública {VERSION_PUBLICA}",
        )

    referencias = {
        "LEEME.md": f"Versión del framework: {version}",
        "FUENTE_DOCUMENTAL_FORJA.md": (
            f"Versión documentada del framework: {version}"
        ),
        "plantillas/plantilla_instrucciones.md": (
            f"Alineado con framework versión: {version}"
        ),
        "ejemplo/proyecto-minimo/INSTRUCCIONES.md": (
            f"Alineado con framework versión: {version}"
        ),
    }
    for relativa, texto in referencias.items():
        comprobar(
            texto in leer(ROOT / relativa),
            f"{relativa} no está alineado con la versión {version}",
        )

    for skill in sorted((ROOT / "skills/compartidas").glob("*/SKILL.md")):
        comprobar(
            f"Alineado con framework versión: {version}" in leer(skill),
            f"{skill.relative_to(ROOT)} no está alineada con {version}",
        )

    return version


def extraer_frontmatter(texto: str) -> dict[str, str]:
    lineas = texto.splitlines()
    if not lineas or lineas[0] != "---":
        return {}
    try:
        fin = lineas.index("---", 1)
    except ValueError:
        return {}

    datos: dict[str, str] = {}
    bloque = lineas[1:fin]
    indice = 0
    while indice < len(bloque):
        linea = bloque[indice]
        indice += 1
        if linea.startswith((" ", "\t")) or ":" not in linea:
            continue
        clave, valor = linea.split(":", 1)
        clave = clave.strip()
        valor = valor.strip()
        if valor in {"|", "|-", ">", ">-"}:
            partes: list[str] = []
            while indice < len(bloque) and bloque[indice].startswith((" ", "\t")):
                partes.append(bloque[indice].strip())
                indice += 1
            valor = "\n".join(partes)
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in {'"', "'"}:
            valor = valor[1:-1]
        datos[clave] = valor
    return datos


def _archivos_skill(carpeta: Path) -> tuple[list[Path], list[Path]]:
    """Devuelve (archivos_regulares, enlaces_simbolicos) sin seguir enlaces."""
    archivos: list[Path] = []
    enlaces: list[Path] = []
    for raiz, directorios, nombres in os.walk(carpeta, followlinks=False):
        ruta_raiz = Path(raiz)
        siguiente_dirs: list[str] = []
        for nombre in sorted(directorios):
            if nombre == ".git":
                continue
            ruta = ruta_raiz / nombre
            if ruta.is_symlink():
                enlaces.append(ruta)
            else:
                siguiente_dirs.append(nombre)
        directorios[:] = siguiente_dirs
        for nombre in sorted(nombres):
            ruta = ruta_raiz / nombre
            if ruta.is_symlink():
                enlaces.append(ruta)
            elif ruta.is_file():
                archivos.append(ruta)
    return sorted(archivos), sorted(enlaces)


def validar_skill_externa(entrada: Path) -> None:
    """Audita una skill sin ejecutar ninguno de sus archivos."""

    ruta = entrada.expanduser().resolve()
    skill = ruta if ruta.is_file() and ruta.name == "SKILL.md" else ruta / "SKILL.md"
    carpeta = skill.parent

    comprobar(skill.is_file(), f"No se encuentra SKILL.md en {ruta}")
    if not skill.is_file():
        return

    texto = leer(skill)
    datos = extraer_frontmatter(texto)
    nombre = datos.get("name", "")
    descripcion = datos.get("description", "")
    compatibilidad = datos.get("compatibility", "")

    comprobar(bool(datos), f"Frontmatter invalido en {skill}")
    comprobar(
        bool(nombre)
        and len(nombre) <= 64
        and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nombre) is not None,
        f"El name de {skill} no cumple Agent Skills",
    )
    comprobar(
        nombre == carpeta.name,
        f"El name de {skill} no coincide con su carpeta",
    )
    comprobar(
        1 <= len(descripcion) <= 1024,
        f"La description de {skill} no cumple Agent Skills",
    )
    comprobar(
        not compatibilidad or len(compatibilidad) <= 500,
        f"El campo compatibility de {skill} supera 500 caracteres",
    )
    advertir(
        len(texto.splitlines()) <= 500,
        f"La skill externa supera las 500 lineas recomendadas: {skill}",
    )
    advertir(
        "allowed-tools" not in datos,
        "La skill externa declara allowed-tools, un campo experimental que requiere revision",
    )

    archivos, enlaces_simbolicos = _archivos_skill(carpeta)
    enlaces = sorted(set(re.findall(r"https?://[^\s)>\]}`]+", texto)))
    ejecutables = [
        ruta_archivo
        for ruta_archivo in archivos
        if "scripts" in ruta_archivo.relative_to(carpeta).parts
        or ruta_archivo.suffix.lower()
        in {".bat", ".cmd", ".exe", ".jar", ".js", ".ps1", ".py", ".sh", ".ts"}
    ]
    sensibles = [
        ruta_archivo
        for ruta_archivo in archivos
        if ruta_archivo.name.lower()
        in {".env", "credentials.json", "id_ed25519", "id_rsa", "secrets.json"}
    ]
    grandes = [ruta_archivo for ruta_archivo in archivos if ruta_archivo.stat().st_size > 1_000_000]

    advertir(
        not ejecutables,
        "La skill externa contiene codigo o scripts; revisarlos manualmente antes de ejecutar: "
        + ", ".join(str(ruta_archivo.relative_to(carpeta)) for ruta_archivo in ejecutables),
    )
    advertir(
        not enlaces,
        f"La skill externa contiene {len(enlaces)} enlaces remotos que deben verificarse",
    )
    advertir(
        not enlaces_simbolicos,
        "La skill externa contiene enlaces simbolicos: "
        + ", ".join(str(ruta_archivo.relative_to(carpeta)) for ruta_archivo in enlaces_simbolicos),
    )
    comprobar(
        not sensibles,
        "La skill externa contiene posibles archivos sensibles: "
        + ", ".join(str(ruta_archivo.relative_to(carpeta)) for ruta_archivo in sensibles),
    )
    advertir(
        not grandes,
        "La skill externa contiene archivos de mas de 1 MB: "
        + ", ".join(str(ruta_archivo.relative_to(carpeta)) for ruta_archivo in grandes),
    )

    patrones_revision = {
        "operaciones destructivas": re.compile(
            r"(?i)\b(rm\s+-rf|remove-item\b[^\n]*-recurse|rmdir\s+/s|shutil\.rmtree)"
        ),
        "Git delicado": re.compile(
            r"(?i)\bgit\s+(reset|rebase|clean|push|checkout|switch|branch\s+-[dD])\b"
        ),
        "instalacion o descarga": re.compile(
            r"(?i)\b(curl|wget|invoke-webrequest|pip\s+install|npm\s+install|npx|uvx|docker\s+run)\b"
        ),
        "cambio de instrucciones": re.compile(
            r"(?i)\b(ignore|disregard|override)\b[^\n]{0,80}\b(instructions?|rules?|prompt)\b"
        ),
    }
    coincidencias: set[str] = set()
    for ruta_archivo in [skill, *ejecutables]:
        if ruta_archivo.is_symlink() or ruta_archivo.stat().st_size > 1_000_000:
            continue
        try:
            contenido = leer(ruta_archivo)
        except (UnicodeDecodeError, OSError):
            continue
        for etiqueta, patron in patrones_revision.items():
            if patron.search(contenido):
                coincidencias.add(etiqueta)

    advertir(
        not coincidencias,
        "La skill contiene patrones que requieren revision: "
        + ", ".join(sorted(coincidencias)),
    )

    RESUMEN_SKILL.extend(
        [
            f"Skill auditada: {carpeta}",
            f"Archivos encontrados: {len(archivos)}",
            f"Scripts o codigo ejecutable: {len(ejecutables)}",
            f"Enlaces remotos en SKILL.md: {len(enlaces)}",
            "No se ha ejecutado contenido de la skill.",
        ]
    )


def validar_skills() -> None:
    compartidas = ROOT / "skills/compartidas"
    adaptadores = ROOT / "skills/adaptadores"
    codex = adaptadores / "codex"
    nombres: list[str] = []

    for carpeta in sorted(ruta for ruta in compartidas.iterdir() if ruta.is_dir()):
        skill = carpeta / "SKILL.md"
        comprobar(skill.is_file(), f"Falta {skill.relative_to(ROOT)}")
        if not skill.is_file():
            continue

        datos = extraer_frontmatter(leer(skill))
        comprobar(bool(datos), f"Frontmatter inválido en {skill.relative_to(ROOT)}")
        comprobar(
            datos.get("name") == carpeta.name,
            f"El name de {skill.relative_to(ROOT)} no coincide con su carpeta",
        )
        comprobar(
            bool(datos.get("description")),
            f"Falta description en {skill.relative_to(ROOT)}",
        )
        nombre = datos.get("name", "")
        descripcion = datos.get("description", "")
        comprobar(
            len(nombre) <= 64
            and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nombre) is not None,
            f"El name de {skill.relative_to(ROOT)} no cumple Agent Skills",
        )
        comprobar(
            1 <= len(descripcion) <= 1024,
            f"La description de {skill.relative_to(ROOT)} no cumple Agent Skills",
        )
        comprobar(
            len(leer(skill).splitlines()) <= 500,
            f"{skill.relative_to(ROOT)} supera las 500 líneas recomendadas",
        )
        comprobar(
            re.search(r"(?i)\b(codex|claude|openai|anthropic)\b", leer(skill))
            is None,
            f"{skill.relative_to(ROOT)} contiene referencias específicas de cliente",
        )
        nombres.append(carpeta.name)

        metadata = codex / carpeta.name / "agents/openai.yaml"
        comprobar(
            metadata.is_file(),
            f"Faltan metadatos Codex para {carpeta.name}",
        )
        if metadata.is_file():
            contenido = leer(metadata)
            for campo in ("display_name:", "short_description:", "default_prompt:"):
                comprobar(
                    campo in contenido,
                    f"Falta {campo} en {metadata.relative_to(ROOT)}",
                )

    comprobar(len(nombres) == len(set(nombres)), "Hay nombres de skill duplicados")

    extras = sorted(
        carpeta.name
        for carpeta in codex.iterdir()
        if carpeta.is_dir() and carpeta.name not in nombres
    )
    comprobar(not extras, f"Hay metadatos Codex sin skill canónica: {extras}")

    skills_en_adaptadores = [
        ruta.relative_to(ROOT) for ruta in adaptadores.rglob("SKILL.md")
    ]
    comprobar(
        not skills_en_adaptadores,
        f"Los adaptadores duplican skills canónicas: {skills_en_adaptadores}",
    )


def validar_markdown() -> None:
    patron = re.compile(r"!?\[[^\]]*]\(([^)]+)\)")
    for archivo in ROOT.rglob("*.md"):
        if ".git" in archivo.parts:
            continue
        texto = leer(archivo)
        for coincidencia in patron.finditer(texto):
            destino = coincidencia.group(1).strip().strip("<>")
            if destino.startswith(("http://", "https://", "mailto:", "#")):
                continue
            destino = destino.split("#", 1)[0]
            if not destino:
                continue
            comprobar(
                (archivo.parent / destino).exists(),
                f"Enlace roto en {archivo.relative_to(ROOT)}: {destino}",
            )


def validar_higiene() -> None:
    textos = [
        ruta
        for ruta in ROOT.rglob("*")
        if ruta.is_file()
        and ".git" not in ruta.parts
        and ruta.suffix.lower()
        in {".bat", ".json", ".md", ".py", ".sh", ".yaml", ".yml"}
    ]

    for archivo in textos:
        contenido = leer(archivo)
        comprobar(
            re.search(r"(?i)[a-z]:\\users\\[^<\s`]+", contenido) is None,
            f"Ruta personal encontrada en {archivo.relative_to(ROOT)}",
        )

    handoffs = [
        ruta.relative_to(ROOT)
        for ruta in ROOT.rglob(ARCHIVO_RELEVO_RETIRADO)
        if ".git" not in ruta.parts
    ]
    comprobar(not handoffs, f"Hay archivos retirados activos: {handoffs}")

    referencias_activas = []
    for archivo in textos:
        if archivo.name == "FUENTE_DOCUMENTAL_FORJA.md":
            continue
        if ARCHIVO_RELEVO_RETIRADO in leer(archivo):
            referencias_activas.append(str(archivo.relative_to(ROOT)))
    comprobar(
        not referencias_activas,
        f"Hay referencias activas al archivo retirado: {referencias_activas}",
    )


def validar_instaladores() -> None:
    bat = leer(ROOT / "skills/instaladores/instalar_skills.bat")
    shell = leer(ROOT / "skills/instaladores/instalar_skills.sh")
    comprobar(
        "enabledelayedexpansion" not in bat.lower(),
        "El instalador Windows vuelve a usar delayed expansion",
    )
    comprobar(
        "--limpiar-residuales" in bat and "--limpiar-residuales" in shell,
        "Los instaladores no gestionan skills residuales",
    )
    comprobar(
        "%USERPROFILE%\\.agents\\skills" in bat
        and "$HOME/.agents/skills" in shell,
        "Falta el destino interoperable .agents/skills",
    )
    comprobar(
        "..\\adaptadores\\codex" in bat
        and "../adaptadores/codex" in shell,
        "El adaptador de Codex no está aislado en skills/adaptadores",
    )
    comprobar(
        "posible copia duplicada" in bat.lower()
        and "posible copia duplicada" in shell.lower(),
        "Los instaladores no avisan sobre copias duplicadas de Codex",
    )
    if os.name != "nt":
        comprobar(
            os.access(ROOT / "skills/instaladores/instalar_skills.sh", os.X_OK),
            "skills/instaladores/instalar_skills.sh no tiene permiso de ejecución (+x)",
        )


def _ejecutar_instalador(
    destino: str,
    entorno: dict[str, str],
    *opciones: str,
) -> subprocess.CompletedProcess[str]:
    if os.name == "nt":
        comando = [
            "cmd.exe",
            "/d",
            "/c",
            "call",
            str(ROOT / "skills/instaladores/instalar_skills.bat"),
            destino,
            *opciones,
        ]
    else:
        comando = [
            "bash",
            str(ROOT / "skills/instaladores/instalar_skills.sh"),
            destino,
            *opciones,
        ]
    return subprocess.run(
        comando,
        cwd=ROOT,
        env=entorno,
        capture_output=True,
        text=True,
        errors="replace",
        check=False,
        stdin=subprocess.DEVNULL,
        timeout=60,
    )


def _comprobar_copia_skills(destino: Path, con_metadatos_codex: bool) -> None:
    origen = ROOT / "skills/compartidas"
    nombres = sorted(carpeta.name for carpeta in origen.iterdir() if carpeta.is_dir())
    instaladas = sorted(carpeta.name for carpeta in destino.iterdir() if carpeta.is_dir())
    comprobar(
        instaladas == nombres,
        f"El instalador no desplegó el catálogo esperado en {destino}",
    )

    for nombre in nombres:
        fuente = origen / nombre / "SKILL.md"
        copia = destino / nombre / "SKILL.md"
        comprobar(copia.is_file(), f"Falta la copia instalada de {nombre}")
        if copia.is_file():
            comprobar(
                copia.read_bytes() == fuente.read_bytes(),
                f"La copia instalada de {nombre} no coincide con la fuente canónica",
            )

        metadata = destino / nombre / "agents/openai.yaml"
        esperado = ROOT / "skills/adaptadores/codex" / nombre / "agents/openai.yaml"
        if con_metadatos_codex:
            comprobar(metadata.is_file(), f"Faltan metadatos Codex instalados para {nombre}")
            if metadata.is_file():
                comprobar(
                    metadata.read_bytes() == esperado.read_bytes(),
                    f"Los metadatos Codex instalados no coinciden para {nombre}",
                )
        else:
            comprobar(
                not metadata.exists(),
                f"Una instalación genérica incluye metadatos Codex para {nombre}",
            )


def validar_instalacion_temporal() -> None:
    with tempfile.TemporaryDirectory(prefix="forja-instalador-") as temporal:
        hogar = Path(temporal)
        entorno = os.environ.copy()
        entorno["HOME"] = str(hogar)
        entorno["USERPROFILE"] = str(hogar)

        destinos = (
            ("estandar", hogar / ".agents/skills", False),
            ("claude", hogar / ".claude/skills", False),
            ("codex", hogar / ".codex/skills", True),
        )
        for nombre, destino, con_metadatos in destinos:
            resultado = _ejecutar_instalador(nombre, entorno)
            comprobar(
                resultado.returncode == 0,
                f"Falló la instalación temporal {nombre}: {resultado.stdout}{resultado.stderr}",
            )
            if resultado.returncode == 0 and destino.is_dir():
                _comprobar_copia_skills(destino, con_metadatos)
            if nombre == "codex":
                comprobar(
                    "posible copia duplicada" in resultado.stdout.lower(),
                    "El instalador Codex no avisa sobre la copia estándar",
                )

        personalizado = hogar / "destino personalizado"
        resultado = _ejecutar_instalador(str(personalizado), entorno)
        comprobar(
            resultado.returncode == 0,
            f"Falló la instalación en ruta personalizada: {resultado.stdout}{resultado.stderr}",
        )
        if resultado.returncode == 0 and personalizado.is_dir():
            _comprobar_copia_skills(personalizado, False)

        residual = personalizado / "forja-skill-retirada"
        residual.mkdir(parents=True)
        (residual / "SKILL.md").write_text("residual\n", encoding="utf-8")

        aviso = _ejecutar_instalador(str(personalizado), entorno)
        comprobar(
            aviso.returncode == 0 and residual.is_dir(),
            "El instalador eliminó una skill residual sin confirmación",
        )
        comprobar(
            "posible skill residual" in aviso.stdout.lower(),
            "El instalador no avisó sobre una skill residual",
        )

        limpieza = _ejecutar_instalador(
            str(personalizado), entorno, "--limpiar-residuales"
        )
        comprobar(
            limpieza.returncode == 0 and (residual / "SKILL.md").read_text(encoding="utf-8") == "residual\n",
            "El instalador modificó una skill desconocida con la opción heredada de limpieza",
        )


def validar_adaptadores() -> None:
    ruta = ROOT / "skills/adaptadores/opencode/permisos-forja.json"
    try:
        datos = json.loads(leer(ruta))
    except (json.JSONDecodeError, OSError) as error:
        comprobar(False, f"Perfil OpenCode inválido: {error}")
        return

    comprobar(isinstance(datos, dict), "El perfil OpenCode debe ser un objeto")
    if not isinstance(datos, dict):
        return
    comprobar(
        set(datos) == {"$schema", "permission"}
        and datos.get("$schema") == "https://opencode.ai/config.json",
        "El perfil OpenCode no usa las claves de configuración oficiales",
    )
    reglas = datos.get("permission")
    comprobar(isinstance(reglas, dict), "El perfil OpenCode no contiene permission como objeto")
    if not isinstance(reglas, dict):
        return
    # Contrato conservador del perfil; no sustituye probar la configuración del cliente.
    comprobar(
        reglas == {
            "external_directory": "ask", "task": "ask", "bash": "ask",
            "read": {"*": "allow", "*.env": "deny", "*.env.*": "deny", "*.env.example": "allow"},
        }
        and list(reglas.get("read", {})) == ["*", "*.env", "*.env.*", "*.env.example"],
        "El perfil OpenCode no conserva los controles mínimos de Forja",
    )


def validar_reglas_harness() -> None:
    """Comprueba invariantes estructurales y de gobernanza sin exigir frases literales."""
    framework = leer(ROOT / "framework/COMO_FUNCIONA.md")
    agents = leer(ROOT / "plantillas/plantilla_agents.md")
    instrucciones = leer(ROOT / "plantillas/plantilla_instrucciones.md")
    auditoria = leer(ROOT / "skills/compartidas/forja-auditoria/SKILL.md")
    alineacion = leer(ROOT / "skills/compartidas/forja-alineacion/SKILL.md")
    cierre = leer(ROOT / "skills/compartidas/forja-cerrar-sesion/SKILL.md")

    for anexo in (
        "coordinacion_y_worktrees.md",
        "documentacion_y_organizacion.md",
        "despliegue_y_ciclo.md",
    ):
        comprobar(
            anexo in framework,
            f"COMO_FUNCIONA.md no enlaza el anexo bajo demanda: {anexo}",
        )

    for nombre, patron in {
        "contenido externo no confiable": r"contenido\s+(?:externo\s+)?no\s+confiable",
        "cierre normal": r"Cierre normal",
        "cierre con commit explícito": r"Cerrar y guardar hito",
        "cierre con publicación explícita": r"Cerrar y publicar",
    }.items():
        comprobar(
            re.search(patron, framework, re.IGNORECASE | re.DOTALL) is not None,
            f"El núcleo del framework no conserva el invariante: {nombre}",
        )

    comprobar(
        "Localiza las reglas aplicables" in agents,
        "plantilla_agents.md no obliga a localizar las reglas aplicables",
    )
    comprobar(
        re.search(r"contenido\s+externo\s+como\s+no\s+confiable", agents) is not None,
        "plantilla_agents.md no protege frente a instrucciones externas",
    )
    comprobar(
        "no es un sandbox de seguridad" in agents,
        "plantilla_agents.md trata el worktree como aislamiento suficiente",
    )
    for seccion in (
        "Acceso al sistema de archivos:",
        "Acceso a red:",
        "Credenciales del host:",
        "Limpieza del entorno entre sesiones:",
    ):
        comprobar(
            seccion in instrucciones,
            f"plantilla_instrucciones.md no declara {seccion}",
        )
    for nombre, contenido in {
        "forja-auditoria": auditoria,
        "forja-alineacion": alineacion,
    }.items():
        comprobar(
            re.search(r"contenido\s+no\s+confiable", contenido) is not None,
            f"{nombre} no comprueba el tratamiento de contenido externo",
        )
        comprobar(
            "contexto efectivo" in contenido.lower(),
            f"{nombre} no comprueba el contexto efectivo del agente",
        )
    comprobar(
        "Fase 1. Diagnóstico de solo lectura" in alineacion
        and "Fase 2. Aplicación confirmada" in alineacion,
        "forja-alineacion no separa diagnóstico y aplicación confirmada",
    )
    for texto in (
        "Cierre normal",
        "Cerrar y guardar hito",
        "Cerrar y publicar",
    ):
        comprobar(texto in cierre, f"forja-cerrar-sesion no contiene el nivel: {texto}")
    comprobar(
        re.search(r"no autoriza por\s+sí solo commit ni push", cierre) is not None,
        "forja-cerrar-sesion no protege frente a commit/push implícitos",
    )


def validar_catalogo_publico() -> None:
    readme = leer(ROOT / "README.md")
    requisitos = (
        "`forja-iniciar-proyecto` | Crea la estructura base",
        "`forja-iniciar-sesion` | Entra en un proyecto existente",
        "`forja-cerrar-sesion` | Deja un relevo de bloque o cierra la sesión",
        "`forja-auditoria` | Revisa (sin modificar)",
        "`forja-alineacion` | Empieza con un diagnóstico de solo lectura equivalente a Auditoría",
        "Codex puede descubrir simultáneamente `.agents/skills/` y `.codex/skills/`",
        "`.gitkeep` para que Git conserve la estructura",
    )
    for requisito in requisitos:
        comprobar(
            requisito in readme,
            f"README.md no refleja el contrato público: {requisito}",
        )

    iniciar = leer(ROOT / "skills/compartidas/forja-iniciar-proyecto/SKILL.md")
    for marcador in ("app/.gitkeep", "wiki/.gitkeep", "artefactos/.gitkeep"):
        comprobar(
            marcador in iniciar,
            f"forja-iniciar-proyecto no conserva la estructura Git: {marcador}",
        )


def _rutas_proyecto(proyecto: Path):
    ignorados = {
        ".git",
        ".mypy_cache",
        ".pytest_cache",
        ".venv",
        "__pycache__",
        "build",
        "dist",
        "node_modules",
        "venv",
    }
    for raiz, directorios, archivos in os.walk(proyecto):
        ruta_raiz = Path(raiz)
        directorios[:] = [
            nombre
            for nombre in directorios
            if nombre not in ignorados
            and not (ruta_raiz == proyecto / "app" and nombre == "tmp")
        ]
        for nombre in directorios:
            yield ruta_raiz / nombre
        for nombre in archivos:
            yield ruta_raiz / nombre


def _rutas_declaradas(instrucciones: str, etiqueta: str) -> list[str]:
    """Lee campos Markdown con listas y líneas en blanco opcionales antes de la ruta."""
    coincidencias = re.findall(
        rf"^[ \t]*(?:[-*+][ \t]+)?(?:{etiqueta}):[ \t]*"
        r"(?:\r?\n[ \t]*)*`([^`\r\n]*)`",
        instrucciones,
        re.MULTILINE,
    )
    return list(dict.fromkeys(valor.strip() for valor in coincidencias))


def _checkout_principal(proyecto: Path) -> Path | None:
    """Devuelve el checkout principal si proyecto es un worktree enlazado de Git."""
    lista = _git(proyecto, "worktree", "list", "--porcelain")
    if lista is None or lista.returncode != 0:
        return None
    for linea in lista.stdout.splitlines():
        if linea.startswith("worktree "):
            principal = Path(linea.split(" ", 1)[1].strip()).resolve()
            return principal if principal != proyecto.resolve() else None
    return None


def _resolver_framework(proyecto: Path, instrucciones: str) -> Path | None:
    referencias = _rutas_declaradas(instrucciones, r"Framework(?: Forja)?")
    if not referencias:
        comprobar(False, "INSTRUCCIONES.md no declara la ruta de Framework Forja")
        return None
    if len(referencias) != 1:
        comprobar(False, "INSTRUCCIONES.md declara rutas de Framework Forja contradictorias")
        return None

    valor = referencias[0]
    if not valor or "<" in valor or ">" in valor:
        comprobar(False, "La ruta de Framework Forja está vacía o conserva un marcador pendiente")
        return None

    ruta_original = Path(valor).expanduser()
    ruta = ruta_original if ruta_original.is_absolute() else (proyecto / ruta_original)
    ruta = ruta.resolve()
    if not ruta.is_file() and not ruta_original.is_absolute():
        principal = _checkout_principal(proyecto)
        if principal is not None:
            alternativa = (principal / ruta_original).resolve()
            if alternativa.is_file():
                ruta = alternativa
    comprobar(ruta.is_file(), f"La ruta de Framework Forja no existe: {ruta}")
    return ruta if ruta.is_file() else None


def validar_proyecto(proyecto: Path) -> None:
    comprobar(proyecto.is_dir(), f"No existe el proyecto: {proyecto}")
    if not proyecto.is_dir():
        return

    requeridos = ("AGENTS.md", "estado.md", "INSTRUCCIONES.md")
    for relativa in requeridos:
        comprobar(
            (proyecto / relativa).is_file(),
            f"El proyecto no contiene {relativa}",
        )
    for relativa in ("app", "wiki", "artefactos"):
        advertir(
            (proyecto / relativa).is_dir(),
            f"El proyecto no contiene la carpeta convencional {relativa}/; "
            "revisar el criterio de estructura en INSTRUCCIONES.md, sin crear carpetas vacías",
        )
        carpeta = proyecto / relativa
        if carpeta.is_dir():
            contenido_real = [ruta for ruta in carpeta.iterdir() if ruta.name != ".gitkeep"]
            if not contenido_real:
                advertir(
                    (carpeta / ".gitkeep").is_file(),
                    f"La carpeta vacía {relativa}/ no contiene .gitkeep",
                )

    agents_ruta = proyecto / "AGENTS.md"
    if agents_ruta.is_file():
        agents = leer(agents_ruta)
        for referencia in ("INSTRUCCIONES.md", "estado.md"):
            comprobar(
                referencia in agents,
                f"AGENTS.md no dirige a {referencia}",
            )
        advertir(
            "reglas aplicables" in agents.lower(),
            "AGENTS.md no recuerda localizar las reglas aplicables",
        )
        advertir(
            re.search(r"contenido\s+(?:externo\s+como\s+)?no\s+confiable", agents, re.IGNORECASE)
            is not None,
            "AGENTS.md no trata el contenido externo como no confiable",
        )
        agents_chars = len(agents.replace("\r\n", "\n"))
        advertir(
            len(agents.splitlines()) <= 80,
            "AGENTS.md supera las 80 líneas de referencia",
        )
        advertir(
            agents_chars <= 4000,
            f"AGENTS.md supera los 4.000 caracteres de referencia ({agents_chars})",
        )

    estado_ruta = proyecto / "estado.md"
    if estado_ruta.is_file():
        estado = leer(estado_ruta)
        for campo in ("Último agente:", "Siguiente agente:"):
            comprobar(campo in estado, f"estado.md no contiene {campo}")
        for seccion in (
            "## Situación",
            "## Último relevo",
            "## Siguiente paso",
            "## Bloqueos",
            "## Notas",
        ):
            comprobar(seccion in estado, f"estado.md no contiene {seccion}")
        estado_chars = len(estado.replace("\r\n", "\n"))
        advertir(
            len(estado.splitlines()) <= 50,
            "estado.md supera las 50 líneas de referencia",
        )
        advertir(
            estado_chars <= 5000,
            f"estado.md supera los 5.000 caracteres de referencia ({estado_chars})",
        )

    instrucciones_ruta = proyecto / "INSTRUCCIONES.md"
    if instrucciones_ruta.is_file():
        instrucciones = leer(instrucciones_ruta)
        rutas_app = _rutas_declaradas(instrucciones, "App")
        comprobar(len(rutas_app) <= 1, "INSTRUCCIONES.md declara rutas de App contradictorias")
        if len(rutas_app) == 1:
            valor_app = rutas_app[0]
            completa = bool(valor_app) and "<" not in valor_app and ">" not in valor_app
            comprobar(completa, "La ruta de App está vacía o conserva un marcador pendiente")
            if completa:
                carpeta_app = Path(valor_app).expanduser()
                if not carpeta_app.is_absolute():
                    carpeta_app = proyecto / carpeta_app
                comprobar(carpeta_app.is_dir(), f"La carpeta de App declarada no existe: {carpeta_app}")
        for seccion in (
            "## Rutas del proyecto",
            "## Punto de entrada",
            "## Reglas propias del proyecto",
            "## Verificación",
            "## Objetivo",
        ):
            comprobar(
                seccion in instrucciones,
                f"INSTRUCCIONES.md no contiene {seccion}",
            )
        advertir(
            "## Entorno de ejecución" in instrucciones,
            "INSTRUCCIONES.md no declara el entorno de ejecución",
        )
        for campo in (
            "Acceso al sistema de archivos:",
            "Acceso a red:",
            "Credenciales del host:",
            "Limpieza del entorno entre sesiones:",
        ):
            advertir(
                campo in instrucciones,
                f"INSTRUCCIONES.md no declara {campo}",
            )

        framework_ruta = _resolver_framework(proyecto, instrucciones)
        version_proyecto = re.search(
            r"^Alineado con framework versión:\s*(\S+)\s*$",
            instrucciones,
            re.MULTILINE,
        )
        comprobar(
            version_proyecto is not None,
            "INSTRUCCIONES.md no declara la versión de alineación",
        )
        if framework_ruta is not None and version_proyecto is not None:
            version_framework = extraer_version_framework(leer(framework_ruta))
            comprobar(
                version_framework is not None,
                f"El framework no declara versión: {framework_ruta}",
            )
            if version_framework is not None:
                comprobar(
                    version_proyecto.group(1) == version_framework,
                    "INSTRUCCIONES.md no está alineado con la versión del framework",
                )

    rutas = list(_rutas_proyecto(proyecto))
    handoffs = [
        ruta
        for ruta in rutas
        if ruta.is_file() and ruta.name == ARCHIVO_RELEVO_RETIRADO
    ]
    comprobar(
        not handoffs,
        f"El proyecto contiene el archivo de relevo retirado: {handoffs}",
    )
    comprobar(
        not (proyecto / "git").is_dir(),
        "El proyecto contiene una carpeta manual git/",
    )

    backups = [
        ruta
        for ruta in rutas
        if (ruta.is_file() and ruta.suffix.lower() == ".bak")
        or (ruta.is_dir() and ruta.name.lower() in {"backup", "backups"})
    ]
    advertir(not backups, f"Posibles backups manuales: {backups}")

    sensibles = [
        ruta
        for ruta in rutas
        if ruta.is_file()
        and ruta.name.lower()
        in {".env", "credentials.json", "id_rsa", "id_ed25519"}
    ]
    advertir(not sensibles, f"Posibles archivos sensibles: {sensibles}")

    gitignore_ruta = proyecto / ".gitignore"
    advertir(gitignore_ruta.is_file(), "El proyecto no contiene .gitignore")
    if gitignore_ruta.is_file() and (proyecto / "app").is_dir():
        entradas = {
            linea.strip().replace("\\", "/").rstrip("/")
            for linea in leer(gitignore_ruta).splitlines()
            if linea.strip() and not linea.lstrip().startswith("#")
        }
        advertir(
            "app/tmp" in entradas,
            ".gitignore no contiene app/tmp/",
        )

    usa_git = (proyecto / ".git").exists()
    if not usa_git:
        try:
            resultado_git = subprocess.run(
                ["git", "-C", str(proyecto), "rev-parse", "--is-inside-work-tree"],
                capture_output=True,
                text=True,
                check=False,
            )
            usa_git = resultado_git.returncode == 0 and resultado_git.stdout.strip() == "true"
        except OSError:
            usa_git = False
    advertir(usa_git, "El proyecto no usa Git todavía")


def _git(proyecto: Path, *args: str) -> subprocess.CompletedProcess[str] | None:
    try:
        return subprocess.run(
            ["git", "--no-optional-locks", "-C", str(proyecto), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    except OSError:
        return None


def validar_cierre(proyecto: Path) -> None:
    """Puerta Git de cierre rápida y de solo lectura para cualquier proyecto Forja."""
    validar_proyecto(proyecto)
    if not proyecto.is_dir():
        return

    RESUMEN_CIERRE.append(f"Proyecto: {proyecto}")
    raiz_git = _git(proyecto, "rev-parse", "--show-toplevel")
    if raiz_git is None or raiz_git.returncode != 0:
        comprobar(False, "La puerta Git de cierre requiere un repositorio Git accesible en el proyecto")
        return

    top = Path(raiz_git.stdout.strip()).resolve()
    if top != proyecto.resolve():
        comprobar(
            False,
            f"El proyecto no tiene repositorio Git propio (hereda {top}); inicializar Git en el proyecto antes de usar --cierre",
        )
        return

    estado_git = _git(proyecto, "status", "--porcelain=v2", "-z", "--branch", "--untracked-files=all")
    if estado_git is None or estado_git.returncode != 0:
        comprobar(False, "No se pudo consultar git status para la puerta de cierre")
        return

    rama = "(desconocida)"
    head: str | None = None
    preparados: list[str] = []
    modificados: list[str] = []
    sin_rastrear: list[str] = []
    conflictos: list[str] = []
    estado_tocado = False

    registros = estado_git.stdout.split("\0")
    indice = 0
    while indice < len(registros):
        linea = registros[indice]
        indice += 1
        if not linea:
            continue
        if linea.startswith("# branch.oid "):
            valor = linea.split(" ", 2)[2].strip()
            head = None if valor == "(initial)" else valor
        elif linea.startswith("# branch.head "):
            rama = linea.split(" ", 2)[2].strip()
        elif linea.startswith("? "):
            ruta = linea[2:]
            sin_rastrear.append(ruta)
            if ruta == "estado.md":
                estado_tocado = True
        elif linea.startswith("1 "):
            partes = linea.split(" ", 8)
            xy = partes[1] if len(partes) > 1 else ".."
            ruta = partes[8] if len(partes) > 8 else ""
            if ruta == "estado.md":
                estado_tocado = True
            if xy[0] != ".":
                preparados.append(ruta)
            if len(xy) > 1 and xy[1] != ".":
                modificados.append(ruta)
        elif linea.startswith("2 "):
            partes = linea.split(" ", 9)
            xy = partes[1] if len(partes) > 1 else ".."
            ruta = partes[9] if len(partes) > 9 else ""
            origen = registros[indice] if indice < len(registros) else ""
            indice += 1
            if ruta == "estado.md" or origen == "estado.md":
                estado_tocado = True
            if xy[0] != ".":
                preparados.append(ruta)
            if len(xy) > 1 and xy[1] != ".":
                modificados.append(ruta)
        elif linea.startswith("u "):
            partes = linea.split(" ", 10)
            ruta = partes[10] if len(partes) > 10 else ""
            conflictos.append(ruta)

    dirs = _git(proyecto, "rev-parse", "--git-dir", "--git-common-dir")
    es_worktree = False
    git_dir: Path | None = None
    if dirs is not None and dirs.returncode == 0:
        lineas_dirs = [l.strip() for l in dirs.stdout.splitlines() if l.strip()]
        if len(lineas_dirs) >= 2:
            git_dir = (proyecto / lineas_dirs[0]).resolve()
            common_dir = (proyecto / lineas_dirs[1]).resolve()
            es_worktree = git_dir != common_dir

    operaciones = []
    if git_dir is not None:
        for marcador in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "rebase-merge", "rebase-apply"):
            if (git_dir / marcador).exists():
                operaciones.append(marcador)
    comprobar(
        not operaciones,
        f"Hay una operación Git en curso que bloquea el cierre: {', '.join(operaciones)}",
    )
    comprobar(
        not conflictos,
        f"Hay conflictos Git sin resolver que bloquean el cierre: {', '.join(conflictos)}",
    )

    def _es_sensible(ruta_rel: str) -> bool:
        nombre = Path(ruta_rel).name.lower()
        if nombre in {".env.example", ".env.sample", ".env.template"}:
            return False
        if nombre == ".env" or nombre.startswith(".env."):
            return True
        if nombre in {"credentials.json", "id_rsa", "id_ed25519", "secrets.json"}:
            return True
        return Path(ruta_rel).suffix.lower() in {".pem", ".key"}

    sensibles_cambios = [
        ruta
        for ruta in sorted(set(preparados + modificados + sin_rastrear + conflictos))
        if _es_sensible(ruta) and (proyecto / ruta).exists()
    ]
    comprobar(
        not sensibles_cambios,
        f"Posibles archivos sensibles en cambios pendientes (bloquean publicación): {', '.join(sensibles_cambios)}",
    )

    patrones_secreto = (
        ("clave privada PEM", re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----")),
        ("token GitHub", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
        ("clave AWS", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
        ("clave API", re.compile(r"\bsk-(?:ant-api\d+-|proj-)[A-Za-z0-9_-]{20,}\b|\bAIza[0-9A-Za-z_-]{35}\b|\bsk_live_[0-9A-Za-z]{20,}\b")),
    )
    patron_ruta_usuario = re.compile(r"(?i)[a-z]:(?:\\|\\\\|/)users(?:\\|\\\\|/)[^<\s`\"')]+")

    def _escanear_diff(texto_diff: str, origen: str, secretos_out: set[str], rutas_out: set[str]) -> None:
        archivo_actual = origen
        for linea in texto_diff.splitlines():
            if linea.startswith("+++ b/"):
                archivo_actual = linea[6:]
                continue
            if not linea.startswith("+") or linea.startswith("+++"):
                continue
            contenido_linea = linea[1:]
            for etiqueta, patron in patrones_secreto:
                if patron.search(contenido_linea):
                    secretos_out.add(f"{etiqueta} en {archivo_actual} ({origen})")
            if patron_ruta_usuario.search(contenido_linea):
                rutas_out.add(f"{archivo_actual} ({origen})")

    estado_desfasado = False
    if head and not estado_tocado:
        ultimo_estado = _git(proyecto, "log", "-1", "--format=%H", "--", "estado.md")
        if ultimo_estado is not None and ultimo_estado.returncode == 0:
            commit_estado = ultimo_estado.stdout.strip()
            if commit_estado and commit_estado != head:
                estado_desfasado = True
    advertir(
        not estado_desfasado,
        "Existen commits posteriores a la última actualización de estado.md; revisar si el relevo está al día",
    )

    politica_raw = _git(proyecto, "config", "--local", "--get", "forja.cierre")
    valor_politica = (
        politica_raw.stdout.strip().lower()
        if politica_raw is not None and politica_raw.returncode == 0
        else ""
    )
    if not valor_politica:
        politica_config = "manual"
    elif valor_politica in {"manual", "commit", "commit-push"}:
        politica_config = valor_politica
    else:
        politica_config = "manual"
        advertir(
            False,
            f"Valor desconocido en git config --local forja.cierre ({valor_politica!r}); se aplica 'manual'",
        )

    politica_efectiva = politica_config
    remotos_res = _git(proyecto, "remote")
    remotos = [r.strip() for r in remotos_res.stdout.splitlines() if r.strip()] if remotos_res and remotos_res.returncode == 0 else []
    advertir(bool(remotos), "El repositorio no tiene remoto configurado (sin copia externa)")

    sin_subir: int | None = None
    if head and remotos:
        conteo = _git(proyecto, "rev-list", "--count", "@{u}..HEAD")
        if conteo is not None and conteo.returncode == 0 and conteo.stdout.strip().isdigit():
            sin_subir = int(conteo.stdout.strip())
            advertir(
                sin_subir == 0,
                f"Hay {sin_subir} commit(s) local(es) sin subir al remoto",
            )

    visibilidad_local = False
    visibilidad_publica = False
    instr_path = proyecto / "INSTRUCCIONES.md"
    if instr_path.is_file():
        vis_match = re.search(
            r"[ÁA]mbito y visibilidad[^:\n]*:\s*\*?\*?\s*`([^`\n]+)`",
            leer(instr_path),
            re.IGNORECASE,
        )
        if vis_match:
            vis_texto = vis_match.group(1).lower()
            visibilidad_local = "solo local" in vis_texto
            visibilidad_publica = "público" in vis_texto or "publico" in vis_texto

    if rama in {"(detached)", "(desconocida)"} and politica_efectiva != "manual":
        politica_efectiva = "manual"
        advertir(
            False,
            "HEAD separado o rama desconocida; se degrada la política efectiva a 'manual'",
        )

    if politica_efectiva == "commit-push":
        if visibilidad_local:
            politica_efectiva = "commit"
            advertir(
                False,
                "INSTRUCCIONES.md declara 'solo local'; se degrada la política efectiva a 'commit'",
            )
        elif not remotos:
            politica_efectiva = "commit"
            advertir(
                False,
                "forja.cierre=commit-push requiere un remoto configurado; se degrada la política efectiva a 'commit'",
            )
        else:
            remoto_push = ""
            for clave in (f"branch.{rama}.pushRemote", "remote.pushDefault", f"branch.{rama}.remote"):
                res_cfg = _git(proyecto, "config", "--get", clave)
                if res_cfg is not None and res_cfg.returncode == 0 and res_cfg.stdout.strip():
                    remoto_push = res_cfg.stdout.strip()
                    break
            if not remoto_push:
                politica_efectiva = "commit"
                advertir(
                    False,
                    f"La rama '{rama}' no tiene upstream ni pushRemote configurado; se degrada la política efectiva a 'commit'",
                )
            else:
                urls_res = _git(proyecto, "remote", "get-url", "--push", "--all", remoto_push)
                urls_push = [u.strip() for u in urls_res.stdout.splitlines() if u.strip()] if urls_res and urls_res.returncode == 0 else []
                remoto_confirmado_res = _git(proyecto, "config", "--local", "--get", "forja.cierreRemoto")
                remoto_confirmado = (
                    remoto_confirmado_res.stdout.strip()
                    if remoto_confirmado_res is not None and remoto_confirmado_res.returncode == 0
                    else ""
                )
                if len(urls_push) != 1:
                    politica_efectiva = "commit"
                    advertir(
                        False,
                        f"El remoto '{remoto_push}' tiene {len(urls_push)} destinos de push; se degrada la política efectiva a 'commit'",
                    )
                elif re.search(r"://[^/@\s]+@", urls_push[0]):
                    politica_efectiva = "commit"
                    advertir(
                        False,
                        "La URL de push contiene credenciales embebidas; retíralas y usa el gestor de credenciales antes de activar push automático (degradado a 'commit')",
                    )
                elif not remoto_confirmado or urls_push[0] != remoto_confirmado:
                    politica_efectiva = "commit"
                    advertir(
                        False,
                        "El destino efectivo de push no coincide con git config --local forja.cierreRemoto (o falta); se degrada a 'commit'",
                    )
        if visibilidad_publica and politica_efectiva == "commit-push":
            pub_res = _git(proyecto, "config", "--local", "--get", "forja.cierrePublico")
            pub_ok = pub_res is not None and pub_res.returncode == 0 and pub_res.stdout.strip().lower() == "true"
            if not pub_ok:
                politica_efectiva = "commit"
                advertir(
                    False,
                    "INSTRUCCIONES.md declara visibilidad pública; se degrada a 'commit' hasta confirmar explícitamente el push automático en repositorio público (forja.cierrePublico=true)",
                )

    RESUMEN_CIERRE.extend(
        [
            f"Rama: {rama} | HEAD: {(head or '(sin commits)')[:12]} | Worktree enlazado: {'sí' if es_worktree else 'no'}",
            f"Cambios pendientes: {len(preparados)} en staging, {len(modificados)} modificados, {len(sin_rastrear)} sin rastrear, {len(conflictos)} conflictos",
            f"estado.md actualizado en cambios locales: {'sí' if estado_tocado else 'no'}",
            f"Política efectiva de cierre: {politica_efectiva} (configurada: {politica_config})"
            + (f" | Remotos: {', '.join(remotos)}" if remotos else " | Remotos: ninguno"),
            "Verificación funcional: no ejecutada por validar_forja.py (confirmar pruebas de la app antes de darla por aceptada)",
        ]
    )

    secretos_contenido: set[str] = set()
    rutas_personales_contenido: set[str] = set()
    for etiqueta_diff, args_diff in (
        ("cambios locales", ("diff", "--unified=0", "--no-color")),
        ("staging", ("diff", "--cached", "--unified=0", "--no-color")),
    ):
        res_diff = _git(proyecto, *args_diff)
        if res_diff is not None and res_diff.returncode == 0 and res_diff.stdout:
            _escanear_diff(res_diff.stdout, etiqueta_diff, secretos_contenido, rutas_personales_contenido)

    if sin_subir and sin_subir > 0:
        res_salientes = _git(proyecto, "diff", "--unified=0", "--no-color", "@{u}..HEAD")
        if res_salientes is not None and res_salientes.returncode == 0 and res_salientes.stdout:
            _escanear_diff(res_salientes.stdout, "commits sin subir", secretos_contenido, rutas_personales_contenido)

    for ruta_rel in sin_rastrear:
        archivo_nuevo = proyecto / ruta_rel
        if not archivo_nuevo.is_file():
            continue
        try:
            if archivo_nuevo.stat().st_size > 512 * 1024:
                continue
            raw = archivo_nuevo.read_bytes()
        except OSError:
            continue
        if b"\x00" in raw:
            continue
        texto_nuevo = raw.decode("utf-8", errors="ignore")
        for etiqueta, patron in patrones_secreto:
            if patron.search(texto_nuevo):
                secretos_contenido.add(f"{etiqueta} en {ruta_rel} (archivo nuevo)")
        if patron_ruta_usuario.search(texto_nuevo):
            rutas_personales_contenido.add(f"{ruta_rel} (archivo nuevo)")

    comprobar(
        not secretos_contenido,
        f"Posibles secretos detectados en contenido pendiente o commits sin subir: {', '.join(sorted(secretos_contenido))}",
    )
    if visibilidad_publica:
        advertir(
            not rutas_personales_contenido,
            f"Posibles rutas locales de usuario en repositorio público: {', '.join(sorted(rutas_personales_contenido))}",
        )


def validar_instalacion(instalacion: Path) -> None:
    """Compara un despliegue con las fuentes actuales, sin modificarlo."""
    pares = [(ruta, instalacion / "_sistema" / ruta.name) for ruta in sorted((ROOT / "framework").glob("*.md"))]
    pares.extend((ruta, instalacion / "_plantillas" / ruta.name) for ruta in sorted((ROOT / "plantillas").glob("*.md")))
    for fuente, copia in pares:
        comprobar(copia.is_file(), f"Falta la copia desplegada: {copia}")
        if copia.is_file():
            comprobar(copia.read_bytes() == fuente.read_bytes(), f"Copia desactualizada o personalizada: {copia}")


def validar_ejemplo() -> None:
    proyecto = ROOT / "ejemplo/proyecto-minimo"
    instrucciones = leer(proyecto / "INSTRUCCIONES.md")
    comprobar(
        "Limpieza del entorno entre sesiones:" in instrucciones,
        "El proyecto de ejemplo no declara la limpieza del entorno",
    )
    comprobar(
        "../../framework/COMO_FUNCIONA.md" in instrucciones,
        "El proyecto de ejemplo no apunta al framework del paquete",
    )
    resultado = subprocess.run(
        [sys.executable, "app/test_saludo.py"],
        cwd=proyecto,
        capture_output=True,
        text=True,
        check=False,
    )
    comprobar(
        resultado.returncode == 0 and "OK: 3 comprobaciones" in resultado.stdout,
        "El proyecto de ejemplo no supera su contrato de verificación: "
        f"{resultado.stdout}{resultado.stderr}",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--proyecto",
        type=Path,
        help="Valida también un proyecto Forja concreto sin modificarlo",
    )
    parser.add_argument(
        "--cierre",
        type=Path,
        help="Ejecuta la puerta Git de cierre rápida (solo lectura) sobre un proyecto Forja",
    )
    parser.add_argument(
        "--skill",
        type=Path,
        help="Audita estáticamente una skill externa sin ejecutar su contenido",
    )
    parser.add_argument(
        "--instalacion", type=Path,
        help="Compara framework y plantillas desplegadas con este paquete",
    )
    argumentos = parser.parse_args()

    solo_cierre = (
        argumentos.cierre is not None
        and argumentos.proyecto is None
        and argumentos.skill is None
        and argumentos.instalacion is None
    )
    if solo_cierre:
        validar_cierre(argumentos.cierre.resolve())
    else:
        validar_estructura()
        validar_versiones()
        validar_skills()
        validar_markdown()
        validar_higiene()
        validar_instaladores()
        validar_instalacion_temporal()
        validar_adaptadores()
        validar_reglas_harness()
        validar_catalogo_publico()
        validar_ejemplo()

        if argumentos.proyecto is not None:
            validar_proyecto(argumentos.proyecto.resolve())
        if argumentos.cierre is not None:
            validar_cierre(argumentos.cierre.resolve())
        if argumentos.skill is not None:
            validar_skill_externa(argumentos.skill)
        if argumentos.instalacion is not None:
            validar_instalacion(argumentos.instalacion.resolve())

    if RESUMEN_SKILL:
        print("AUDITORÍA ESTÁTICA DE SKILL")
        for linea in RESUMEN_SKILL:
            print(f"  {linea}")
    if RESUMEN_CIERRE:
        print("PUERTA GIT DE CIERRE")
        for linea in RESUMEN_CIERRE:
            print(f"  {linea}")

    if ERRORES:
        print(f"FALLO: {len(ERRORES)} de {COMPROBACIONES} comprobaciones")
        for error in ERRORES:
            print(f"  - {error}")
        return 1

    print(f"OK: {COMPROBACIONES} comprobaciones")
    if ADVERTENCIAS:
        print(f"ADVERTENCIAS: {len(ADVERTENCIAS)}")
        for advertencia in ADVERTENCIAS:
            print(f"  - {advertencia}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
