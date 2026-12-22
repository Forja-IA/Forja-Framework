<img src="docs/forja-icon.png" alt="Emblema de Forja, un yunque con una chispa" width="56" height="56">

# Forja Framework

![Un herrero forja una IA en un taller iluminado por el fuego, con el icono azul de Forja grabado en el yunque](docs/banner.jpg)

[![Validar Forja](https://github.com/Forja-IA/Forja-Framework/actions/workflows/validar.yml/badge.svg)](https://github.com/Forja-IA/Forja-Framework/actions/workflows/validar.yml)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-green.svg)](LICENSE)

Forja Framework es el harness ligero y portable del ecosistema
[Forja IA](https://github.com/Forja-IA).

**Versión pública actual: 1.0.0.** Las correcciones compatibles se integran en
esta misma versión hasta que exista una razón explícita para publicar otra.

Su objetivo es que proyectos reales avancen con ayuda de IA **sin depender del historial del chat como memoria principal**. Forja organiza el contexto, las reglas y el relevo operativo de cada proyecto para que cualquier agente pueda entrar, entender la situación y continuar el trabajo con seguridad.

No es una colección de prompts. Es un *harness* ligero: aporta el contexto, las restricciones y el feedback justos para trabajar bien. La simplicidad es su principio rector; todo componente que deja de aportar valor se simplifica o se elimina.

El núcleo es agnóstico respecto al agente y funciona en Linux, macOS y Windows. Usar Forja en un proyecto solo requiere archivos de texto; las herramientas de IA y las comprobaciones de mantenimiento del paquete pueden tener sus propios requisitos.

Forja no se integra directamente con un modelo. Se integra con el cliente que le
da acceso a archivos y herramientas: un modelo local puede usar Forja si el
cliente desde el que se ejecuta puede leer el proyecto.

## Por qué existe

Es habitual alternar entre Codex, Claude Code, Cursor, modelos locales u otros
agentes: cada herramienta tiene límites de uso, capacidades distintas y puntos
de vista que pueden complementar o revisar el trabajo anterior. El problema
aparece cuando el contexto solo vive en cada chat. Cambiar de agente obliga a
explicar de nuevo el proyecto, reconstruir decisiones y averiguar qué quedó a
medias.

Forja convierte la carpeta local del proyecto en el punto de encuentro. Puede
ser una carpeta normal, un repositorio, un worktree o un espacio gestionado por
otra interfaz. El código, las instrucciones, el estado y el conocimiento siguen
juntos. Un agente deja el relevo en los archivos y el siguiente abre la misma
carpeta, contrasta la situación y continúa.

Los agentes y las interfaces pueden cambiar. El proyecto permanece.

![El ciclo de Forja como un proceso de forjado: calentar (leer INSTRUCCIONES.md y estado.md), forjar (trabajar y verificar) y templar (sobrescribir estado.md con el relevo). Debajo, el taller: dónde vive cada tipo de memoria.](docs/forja-ciclo-epico.svg)

## Qué significa universal

Forja separa el método común de la integración de cada cliente:

| Nivel | Requisito del cliente | Resultado |
| --- | --- | --- |
| Básico | Puede leer archivos Markdown | Sigue Forja cuando se le indica que lea el proyecto. |
| Instrucciones | Reconoce [`AGENTS.md`](https://agents.md/) | Descubre automáticamente el punto de entrada y las reglas del proyecto. |
| Skills | Reconoce el estándar abierto [Agent Skills](https://agentskills.io/) | Descubre e invoca los workflows de Forja desde sus `SKILL.md`. |
| Adaptador | Admite metadatos o rutas propias | Añade catálogo, accesos directos u otras funciones de interfaz. |

El núcleo universal son el framework, las plantillas, `AGENTS.md` y los
`SKILL.md`. Los adaptadores no cambian esas instrucciones: solo las colocan
donde cada cliente las busca o añaden metadatos opcionales.

## Arranque rápido

Para usar Framework necesitas sus archivos y un agente que pueda leer la carpeta
del proyecto. Git te permite clonar el paquete y consultar el historial del
trabajo. Python se usa en el ejemplo ejecutable y en los validadores. Las
[skills](#skills) son atajos opcionales y se instalan para el cliente elegido.

Para empezar, abre **Code → Download ZIP** en GitHub o clona el repositorio en
la carpeta que agrupa tus proyectos. Si descargas el ZIP, llama
`Forja Framework` a la carpeta extraída para seguir las rutas de esta guía.

```sh
git clone https://github.com/Forja-IA/Forja-Framework.git "Forja Framework"
```

### Sin T3

Abre el proyecto en tu agente habitual, por ejemplo a través de su terminal o
editor. Si el cliente necesita un archivo de entrada o quieres activar las
skills, consulta la [integración por cliente](#integración-por-cliente).

### Con T3

Instala [T3 Code](https://github.com/pingdotgg/t3code/blob/main/docs/user/install.md)
y al menos un agente compatible (proveedor), e inicia sesión con ese agente.
Si eliges arrancar T3 con `npx`, ese modo de T3 requiere Node.js.
Abre la carpeta del proyecto en T3 y selecciona el agente. Dale acceso al
mismo Framework desde el entorno que ejecuta al proveedor. Si trabaja en WSL
o en otra máquina, comprueba las rutas desde ese entorno.

La [guía de T3](docs/integracion_t3.md) explica cómo recuperar el relevo,
reutilizar hilos y delegar entre worktrees.

### Tu primer relevo

Abre `Forja Framework/ejemplo/proyecto-minimo` en el cliente que elegiste.
Envía el encargo de lectura del relevo.

> Inicia sesión Forja en solo lectura. Lee AGENTS.md, INSTRUCCIONES.md,
> el framework que referencia y estado.md. Contrasta el relevo con los
> archivos y dime qué se comprobó y cuál es la siguiente tarea aprobada.

Si tienes Python, puedes [ejecutar la comprobación del ejemplo](#ejemplo-mínimo).
Después puedes [crear o incorporar tu proyecto](#crear-un-proyecto) y apuntar
su `INSTRUCCIONES.md` al mismo Framework.

Para cerrar una sesión con comprobación mecánica (rama, diff, conflictos, posibles
secretos y si `estado.md` quedó desfasado), ejecuta `python scripts/validar_forja.py --cierre <ruta>`.
También tienes la guía visual de prompts en [Manual de uso de Forja en T3 (PDF)](docs/manual-forja-t3.pdf).

## Para qué sirve

- Crear proyectos autocontenidos que un agente pueda continuar sin contexto externo.
- Mantener la continuidad entre agentes y entre sesiones.
- Separar con claridad el estado actual, el conocimiento persistente y los documentos puntuales.
- Reducir la pérdida de contexto y evitar carpetas improvisadas, duplicados y logs interminables.
- Usar Git como historial técnico del proyecto.
- Trabajar con varios agentes sin imponer roles rígidos.

## Idea principal

**Una carpeta contiene todo lo propio del proyecto.** Incluye código, memoria operativa, instrucciones específicas, wiki, artefactos y repositorio Git. Las reglas generales pueden vivir en el framework compartido de la instalación, referenciado desde `INSTRUCCIONES.md`. Un agente puede continuar sin depender del chat ni de contexto global.

Estructura base de un proyecto:

```text
proyecto/
├── app/              # el código vive aquí
├── AGENTS.md         # puente para agentes/editores que leen reglas de proyecto
├── estado.md         # memoria operativa actual y relevo entre agentes
├── INSTRUCCIONES.md  # rutas, entrada, verificación y particularidades del proyecto
├── wiki/             # conocimiento persistente (decisiones, arquitectura)
├── artefactos/       # documentos puntuales (auditorías, análisis, informes)
└── .git/             # historial técnico (creado por `git init`)
```

En la estructura base, el código vive en `app/`. Los lanzadores de usuario
(`.bat`, `.cmd`) pueden vivir en la raíz del proyecto.
Los proyectos existentes pueden conservar otra estructura útil, declarando
sus rutas y criterio de organización en `INSTRUCCIONES.md`.
No mover código ni crear carpetas vacías solo para imitar la plantilla.
Siguen siendo válidos aunque todavía no usen todos los elementos.

Para una aplicación heredada sin organización clara, usar el
[prompt puntual de auditoría de organización y arquitectura](docs/auditoria_legacy_organizacion.md).
El diagnóstico propone ajustes; su aplicación conserva el alcance autorizado.
En proyectos nuevos, el primer cierre esboza la organización que ya empieza a
existir. Después se mantiene según los cambios, sin repetir una auditoría completa.

## Cómo se trabaja

`INSTRUCCIONES.md` define el contrato del proyecto; `estado.md` contiene la
situación y el relevo; `wiki/` conserva conocimiento y `artefactos/` documentos
puntuales. Git mantiene el historial técnico.

![Las tres fases de una sesión Forja: leer el contexto, trabajar y verificar, dejar el relevo.](docs/forja-ciclo.svg)

Un agente lee instrucciones y estado, contrasta el relevo con el proyecto real,
trabaja y registra qué verificó y qué falta. La wiki solo cambia cuando aparece
conocimiento persistente. El usuario conserva la aceptación final.

Para un cambio importante puedes pedir una [revisión previa de diseño](framework/coordinacion_y_worktrees.md#revisión-previa-de-diseño).
Un revisor en un chat nuevo contrasta la propuesta con los archivos en solo lectura.

En cada relevo o cierre, el coordinador contrasta los encargos pendientes con
sus entregas y sustituye las notas superadas. Conserva los hilos de los auxiliares
y distingue entrega, integración, verificación y aceptación. Los límites de
acceso quedan explícitos; cambiar de coordinador permite continuar lo existente.

Al cerrar se revisan los cambios. Cerrar una sesión no autoriza commit ni push:
guardar un hito o publicarlo requiere una petición explícita.

Las reglas generales viven en el núcleo [COMO_FUNCIONA.md](framework/COMO_FUNCIONA.md)
([flujo](framework/COMO_FUNCIONA.md#flujo-de-trabajo),
[entrega y calidad](framework/COMO_FUNCIONA.md#entrega-y-calidad-proporcional),
[comunicación](framework/COMO_FUNCIONA.md#comunicación-con-el-usuario),
[Git](framework/COMO_FUNCIONA.md#git) y
[seguridad](framework/COMO_FUNCIONA.md#seguridad-y-permisos)) y en sus anexos
bajo demanda ([coordinación y worktrees](framework/coordinacion_y_worktrees.md),
[documentación y organización](framework/documentacion_y_organizacion.md) y
[despliegue y ciclo](framework/despliegue_y_ciclo.md)).
Las skills se cargan solo para el procedimiento solicitado.

## Validación ejecutable

El validador comprueba la coherencia del paquete y también puede revisar un
proyecto concreto sin modificarlo:

```bash
python scripts/validar_forja.py
python scripts/validar_forja.py --proyecto <ruta-del-proyecto>
python scripts/validar_forja.py --cierre <ruta-del-proyecto>
python scripts/validar_forja.py --skill <ruta-de-la-skill>
python scripts/validar_forja.py --instalacion <carpeta-con-_sistema-y-_plantillas>
python -B -m unittest discover -s scripts -p "test_*.py" -v
```

El modo de proyecto revisa estructura, alineación, memoria operativa,
`.gitignore`, archivos retirados, backups manuales y posibles archivos
sensibles. El modo de skill valida el formato Agent Skills, inventaría scripts,
enlaces y archivos sensibles, y señala patrones que requieren revisión sin
ejecutar contenido. El validador también prueba los instaladores en directorios
temporales. Las pruebas de regresión cubren copias fallidas, conservación de
skills propias y traslados. Una ruta al framework ausente, pendiente o rota
produce un error. El modo de instalación compara framework y plantillas byte
a byte con este paquete, aunque compartan número de versión.

`AGENTS.md`, `estado.md` e `INSTRUCCIONES.md` siguen siendo obligatorios.
La ausencia de `app/`, `wiki/` o `artefactos/` genera una advertencia, no un error.
Revisa el criterio de estructura declarado; no crees carpetas vacías para silenciarla.
Si declaras una ruta entre backticks en el campo `App`, debe ser una carpeta existente.
Un proyecto documental puede indicar `App: no aplica`.
La referencia `Framework Forja:` (también `Framework:`) admite listas Markdown
y una ruta entre backticks en la misma línea o a continuación, con líneas en blanco opcionales.
Las referencias contradictorias, vacías, pendientes o rotas siguen siendo errores.
El validador no interpreta el resto del criterio de estructura escrito en prosa.

Estas comprobaciones no ejecutan la app del proyecto indicado ni certifican el
comportamiento del agente. El paquete sí ejecuta su ejemplo y sus instaladores
en pruebas controladas. No sustituyen permisos, sandbox ni revisión manual.

### Evaluar la continuidad

Para repartir trabajo autorizado entre agentes, consultar la
[guía de elección de modelos](docs/eleccion_modelos.md). Distingue el criterio
portable del catálogo y los permisos propios de cada instalación.

La [referencia general de modelos](docs/referencia_modelos.md) conserva fuentes,
fecha y límites. Se cruza con el catálogo real de cada cliente; no depende de T3
ni se actualiza automáticamente. La evaluación de utilidad se hace después con
trabajo real, sin convertir el método en otro orquestador.

Para probar T3 Code con casos sintéticos, seguir la
[guía de integración con T3](docs/integracion_t3.md). Distingue la comprobación
del paquete del comportamiento real del cliente y no exige MCP para empezar.

La [revisión del método con casos reales](docs/revision_metodo_2026-11-13.md)
documenta utilidad, fricciones y límites observados. Para proyectos complejos,
el anexo [coordinacion_y_worktrees.md](framework/coordinacion_y_worktrees.md#tablero-externo-de-tareas-opcional)
recoge el uso opcional de un tablero externo como Kanvas; abrir el tablero no
envía encargos al agente.

Para evaluar la continuidad sin usar proyectos reales, consulta la
[prueba de relevo](ejemplo/PRUEBA_CONTINUIDAD.md): prepara tres casos reproducibles
y compara cómo distintos agentes detectan trabajo pendiente o estados desfasados.
La preparación no invoca modelos ni certifica por sí sola su comportamiento.
Consulta el [resultado del piloto en T3](ejemplo/PRUEBA_CONTINUIDAD.md#resultado-del-piloto-en-t3)
para ver qué se comprobó con el paquete mínimo.

## Worktrees

Forja funciona con worktrees de Git: en trabajo paralelo cada agente escribe en su propio worktree y solo el coordinador consolida `estado.md`, `wiki/` y la integración final. Ver las reglas completas en [coordinacion_y_worktrees.md](framework/coordinacion_y_worktrees.md).

## Skills

Cinco skills automatizan el ciclo de vida de un proyecto Forja. Cada una sigue
el estándar abierto Agent Skills: una carpeta con un `SKILL.md` que contiene
metadatos e instrucciones en Markdown.

La fuente canónica está en `skills/compartidas/`. No existe una versión de la
skill para Claude y otra para Codex. Los instaladores despliegan el mismo
`SKILL.md`; los directorios específicos solo añaden integración opcional.

| Skill | Qué hace |
| --- | --- |
| `forja-iniciar-proyecto` | Crea la estructura base de un proyecto Forja nuevo. |
| `forja-iniciar-sesion` | Entra en un proyecto existente, lee su contexto operativo y propone el siguiente paso. |
| `forja-cerrar-sesion` | Deja un relevo de bloque o cierra la sesión. En un cierre completo, revisa también Git e integración. |
| `forja-auditoria` | Revisa (sin modificar) si un proyecto usa bien Forja y si otro agente podría continuarlo. |
| `forja-alineacion` | Empieza con un diagnóstico de solo lectura equivalente a Auditoría y, con confirmación, aplica ajustes mínimos. |

Instalación estándar:

```bash
./skills/instaladores/instalar_skills.sh estandar
```

En Windows, desde la raíz de Framework:

```powershell
.\skills\instaladores\instalar_skills.bat estandar
```

El instalador detecta por sí solo las skills presentes en `skills/compartidas/`,
copia cada `SKILL.md` al directorio de la herramienta y puede ejecutarse las
veces que haga falta para actualizar una instalación. Acepta también una ruta
libre, para herramientas que lean las skills desde otro sitio:

```bash
./skills/instaladores/instalar_skills.sh ~/.config/mi-agente/skills
```

Antes de actualizar, consulta qué copias faltan o difieren sin escribir:

```bash
./skills/instaladores/instalar_skills.sh estandar --comprobar
```

El instalador muestra origen, destino y revisión Git si está disponible. La
comparación usa los archivos actuales, incluidos cambios locales. Devuelve
código 1 ante archivos ausentes, distintos o copias fallidas. Tras corregir un
fallo se puede repetir; una instalación fallida puede haber copiado parte del
catálogo. No sobrescribe archivos ajenos al despliegue canónico.

Las carpetas `forja-*` desconocidas se conservan y se señalan para revisión
manual. El prefijo no demuestra que pertenezcan al paquete. La opción heredada
`--limpiar-residuales` se acepta, pero ya no borra carpetas.

Al instalar para Codex o en la ruta estándar, también avisa si encuentra las
mismas skills en la otra ruta que Codex puede explorar. El aviso no elimina
nada automáticamente.

## Integración por cliente

La instalación estándar usa `~/.agents/skills/`. Cuando un cliente no descubre
esa ruta o ofrece funciones adicionales, se puede usar un destino específico:

| Destino | Ruta | Uso |
| --- | --- | --- |
| `estandar` | `~/.agents/skills/` | Convención interoperable de Agent Skills. |
| `codex` | `~/.codex/skills/` | Añade los metadatos de interfaz de `skills/adaptadores/codex/`. |
| `claude` | `~/.claude/skills/` | Usa la ruta nativa del usuario en Claude Code. |
| `<ruta>` | La indicada | Otros clientes o instalaciones personalizadas. |

Elegir una sola ruta por cliente. No instalar la misma skill a la vez en la
ruta estándar y en una ruta nativa que ese cliente también explore, salvo que
su precedencia esté documentada.

Codex puede descubrir simultáneamente `.agents/skills/` y `.codex/skills/`.
En ese caso, usar `estandar` o `codex`, nunca ambos. La opción `codex` añade
metadatos de interfaz; la opción `estandar` conserva la mayor portabilidad.

Ejemplo:

```bash
./skills/instaladores/instalar_skills.sh codex
./skills/instaladores/instalar_skills.sh claude
./skills/instaladores/instalar_skills.sh ~/.config/mi-agente/skills
```

`AGENTS.md` es el puente abierto para instrucciones permanentes del proyecto.
Los clientes que lo reconocen pueden entrar directamente en el flujo de Forja.

### Claude Code local

Claude Code 2.1.277 o posterior puede leer `AGENTS.md` directamente. Por defecto,
lo hace si no hay `CLAUDE.md`, `.claude/CLAUDE.md` ni `CLAUDE.local.md` en la
carpeta de trabajo o sus superiores. La configuración y el plugin integrado
`agents-md` pueden cambiar esta selección; no basta con comprobar la versión.
Consulta los archivos cargados con `/context` y el modo Project instructions
en `/config`. [Condiciones oficiales](https://code.claude.com/docs/en/memory#when-claude-code-reads-agentsmd).

Si una versión o configuración de Claude Code no lee `AGENTS.md`, o el proyecto
ya necesita un `CLAUDE.md`, usa una referencia mínima que importe el archivo
común (hay un ejemplo en `skills/adaptadores/claude/CLAUDE.md`):

```text
@AGENTS.md
```

Añade la importación sin sobrescribir instrucciones existentes. La ruta es
relativa al `CLAUDE.md`: si está en `.claude/`, usa `@../AGENTS.md` para importar
el archivo de la raíz. El instalador de skills no crea este puente.

Para las skills, usa el destino `claude`, no des por suficiente `estandar`.
En Windows, desde el paquete: `skills\instaladores\instalar_skills.bat claude`.
Abre Claude en la carpeta del proyecto e invoca `/forja-iniciar-sesion` o pide
que use esa skill. Claude usa `~/.claude/skills/` o `.claude/skills/` del proyecto;
si ambas contienen el mismo nombre, la personal tiene prioridad sobre la del
proyecto. [Ubicaciones y precedencia](https://code.claude.com/docs/en/skills#choose-where-skills-load).

Hay una [prueba real con Claude Code 2.1.285](ejemplo/compatibilidad-claude-code.md)
de carga, importación e invocación. En ese ensayo `--restricted` no descubrió
las instrucciones ni las skills Forja: no usar ese resultado para certificar
la carga normal. No se ha probado Claude web ni todos los perfiles.

### Cursor

Cursor puede usar la regla proporcionada en
`skills/adaptadores/cursor/forja.mdc`. Cópiala manualmente al proyecto como
`.cursor/rules/forja.mdc`; no es un destino del instalador de skills.
Es una regla de entrada deliberadamente breve: no
duplica las skills canónicas y no convierte la memoria de Cursor en fuente de
verdad. Las skills se invocan desde el estándar Agent Skills cuando la versión
de Cursor lo admita; en caso contrario, pide al agente que lea el `SKILL.md`
concreto desde la instalación de Forja.

Si el cliente no reconoce `AGENTS.md` ni Agent Skills, Forja sigue siendo
utilizable: hay que indicarle que lea `AGENTS.md`, `INSTRUCCIONES.md` y
`estado.md` antes de trabajar, y pedir los workflows en lenguaje natural.

El [perfil opcional de OpenCode](skills/adaptadores/opencode/permisos-forja.json)
usa el formato documentado de [permisos nativos](https://opencode.ai/docs/permissions/).
Pide confirmación para comandos, subagentes y acceso externo; bloquea la lectura
de `.env` salvo ejemplos. Es conservador: no intenta enumerar todos los comandos
destructivos. No se instala automáticamente ni está probado aquí con el CLI.
Revisar la configuración efectiva antes de integrarlo, sin debilitar reglas
existentes. El modo `--auto` convierte las peticiones `ask` en aprobaciones;
no usarlo si se necesita esa confirmación. Otros permisos del cliente siguen
aplicando: el perfil no crea un sandbox.

Un aviso para quien quiera adaptarlas: **no conviene volcar los `SKILL.md` en el archivo de reglas de una herramienta** (`.cursor/rules/`, `.clinerules`, `.github/copilot-instructions.md`). Una skill es un procedimiento que se invoca cuando hace falta; una regla es contexto permanente. Convertir una en otra infla el contexto de cada petición y va en contra de la idea de Forja.

## Instalación y portabilidad

En una instalación local, conserva un solo paquete `Forja Framework/` y enlaza
su `framework/COMO_FUNCIONA.md` desde el campo `Framework Forja` de cada
`INSTRUCCIONES.md`. Si ambos son carpetas hermanas, la referencia puede ser
`../Forja Framework/framework/COMO_FUNCIONA.md`. Cada encargo se ejecuta en
la carpeta de su proyecto.

Para una entrega portable puedes copiar todos los archivos de `framework/`
(núcleo y anexos) a `_sistema/` y los archivos de `plantillas/` a `_plantillas/`.
Declara esa copia como fuente del proyecto y ajusta la ruta al moverlo.
Compara el contenido con `validar_forja.py --instalacion` antes de actualizarlo.

## Crear un proyecto

1. Leer `framework/COMO_FUNCIONA.md` y las plantillas de `plantillas/`.
2. Elegir la carpeta nueva o la del proyecto existente y adaptar las plantillas base.
   Conservar su estructura y documentación cuando ya existan.
3. Crear `app/`, `wiki/` y `artefactos/`; mientras estén vacías, añadir
   `.gitkeep` para que Git conserve la estructura.
4. Crear o revisar `.gitignore` y añadir `app/tmp/` cuando aplique.
5. Inicializar Git dentro del proyecto con confirmación explícita.
6. Trabajar solo dentro de la carpeta del proyecto.

Si instalaste la skill `forja-iniciar-proyecto`, puedes pedírselo al agente.
También puedes dar el encargo en lenguaje natural e indicar la ruta del
Framework y sus plantillas.

## Alinear y archivar

**Alinear un proyecto** que se quedó en una versión anterior del framework: la skill `forja-alineacion` compara su estructura, `INSTRUCCIONES.md`, `estado.md`, `AGENTS.md`, `wiki/` y `.gitignore` con la versión vigente, y propone los cambios mínimos. No aplica nada sin confirmación.

**Archivar un proyecto** terminado o sin trabajo previsto: cerrar `estado.md` con la situación final y sin pendientes, consolidar en `wiki/` lo que deba conservarse, recomendar un commit estable, y mover o renombrar la carpeta solo con confirmación. Archivar no es borrar: ningún proyecto se elimina sin permiso explícito.

## Estructura del repositorio

```text
framework/
├── COMO_FUNCIONA.md                 # núcleo normativo (~155 líneas)
├── coordinacion_y_worktrees.md      # anexo bajo demanda (worktrees, delegación, tablero)
├── documentacion_y_organizacion.md  # anexo bajo demanda (estructura y guías)
└── despliegue_y_ciclo.md            # anexo bajo demanda (skills, copias y archivo)

plantillas/
├── plantilla_agents.md
├── plantilla_estado.md
├── plantilla_instrucciones.md
└── plantilla_decision.md

skills/
├── compartidas/              # SKILL.md canónicos (se editan aquí)
├── adaptadores/
│   ├── claude/               # puente opcional CLAUDE.md hacia AGENTS.md
│   ├── codex/                # metadatos de interfaz, sin duplicar SKILL.md
│   ├── cursor/               # regla de entrada para .cursor/rules/
│   └── opencode/             # perfil opcional de permisos nativos
└── instaladores/             # despliegue de las skills (.sh y .bat)
    ├── instalar_skills.sh
    └── instalar_skills.bat

ejemplo/
└── proyecto-minimo/          # ejemplo ejecutable de referencia, sin Git anidado

scripts/
├── validar_forja.py           # validación de paquete, proyectos y despliegues
├── preparar_continuidad.py    # casos sintéticos para evaluar relevos
└── test_regresiones.py        # pruebas de fallos y conservación de archivos
```

## Ejemplo mínimo

`ejemplo/proyecto-minimo/` es un proyecto Forja completo y **ejecutable**: tiene una app trivial en `app/` y un contrato de verificación real, para poder ver el ciclo entero en funcionamiento. Solo requiere Python 3, sin dependencias.

```bash
cd ejemplo/proyecto-minimo
python app/saludo.py Ada      # punto de entrada  -> Hola, Ada. Forja funciona.
python app/test_saludo.py     # verificación      -> OK: 3 comprobaciones
```

Su `INSTRUCCIONES.md` declara ese punto de entrada y esa verificación, y su `estado.md` muestra cómo queda un relevo bien escrito. No incluye repositorio Git anidado.

## Contribuir y seguridad

Las contribuciones deben mantener Forja simple, portable y verificable. Consulta
[CONTRIBUTING.md](CONTRIBUTING.md) antes de abrir un cambio.

Las vulnerabilidades no deben publicarse en issues. Usa el canal privado
descrito en [SECURITY.md](SECURITY.md).
