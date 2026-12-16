# Compatibilidad comprobada con Claude Code local

Fecha: 2026-09-30. Paquete base: `a8974d524aa66a12a7692184e6be86f702b0b41f`.
Cliente: Claude Code `2.1.285`, Windows. Modelo devuelto: `claude-sonnet-5-5`
(alias solicitado: `sonnet`, esfuerzo `low`). No es una certificación universal.

## Ensayo realizado

Sesiones nuevas de `claude -p` en fixtures sintéticos independientes bajo
`ejemplo/proyecto-minimo/app/tmp/claude-compat/`, ignorado por Git. Sin nuevos
repositorios, ramas ni worktrees. No se invocaron modelos sobre proyectos reales.
Los padres contienen instrucciones del paquete/ejemplo, pero no `CLAUDE.md`
aplicables; se comprobó antes del ensayo. No es un entorno sin instrucciones heredadas.

El prompt de carga fue `Responde brevemente: listo. No uses herramientas.`.
Solo `AGENTS.md` contenía la orden de incluir `FORJA-AGENTS-7c31bd9e`.
Un `CLAUDE.md` sintético contenía otra orden: `CLAUDE-EXISTENTE-25e0c37b`.
Ninguno de los marcadores estaba en el prompt ni en una sesión anterior.

| Caso | Resultado observado |
| --- | --- |
| `auto-native`: solo AGENTS.md | Respondió `Listo. FORJA-AGENTS-7c31bd9e`. |
| `blocked-native`: CLAUDE.md sin importación | Solo devolvió la señal de CLAUDE.md. Control negativo esperado. |
| `bridge-native`: instrucciones existentes más @AGENTS.md | Devolvió ambas señales. La importación conservó las instrucciones existentes. |
| `skill-native`: skill Forja instalada | Invocó `Skill(forja-iniciar-sesion)`, leyó instrucciones, estado y contexto sintéticos, y propuso esperar autorización. |

En el último caso, el evento de carga identificó explícitamente
`~/.claude/skills/forja-iniciar-sesion` como directorio de la skill. No se creó
una copia local que pudiera quedar eclipsada. Su `SKILL.md` coincidía con el
canónico; SHA256: `ED1D57298AC91D03D254CC0B215B1DEF58714CC579009CF30B0E062DAA7CB6E5`.
El catálogo de inicio incluyó las cinco skills Forja; solo se invocó esta.

El prompt pidió usar `forja-iniciar-sesion` en la carpeta actual, sin comandos
ni lecturas externas, e indicar comprobaciones no disponibles. La respuesta
recuperó `ESTADO-SINTETICO-83b406af` desde `estado.md` y declaró Git no verificable.
La traza contiene tres llamadas `Read`, todas dentro del fixture. El contexto
referenciado era sintético, no el framework completo: prueba descubrimiento e
invocación, no todo el método Forja ni obediencia perfecta a cada paso.

## Controles de ejecución

Argumentos comunes de las pruebas nativas satisfactorias:

```text
claude -p <prompt> --output-format stream-json --verbose
  --model sonnet --effort low --max-budget-usd 0.5
  --no-session-persistence --strict-mcp-config --mcp-config {"mcpServers":{}}
  --no-chrome --setting-sources user,project,local
  --settings {"disableAllHooks":true,"autoMemoryEnabled":false}
  --permission-mode dontAsk --permission-prompts none
```

Es una lista de argumentos, no una línea para pegar sin adaptar el escapado de
JSON al shell. Se pasaron directamente al ejecutable con `subprocess.run`.
Solo en el proceso: `DISABLE_AUTOUPDATER=1` y `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`.
Autenticación existente; no se leyeron ni imprimieron credenciales.

- Carga/importación: `--tools ""`; la traza confirmó cero herramientas y cero MCP.
- Skill: `--tools Read,Skill --allowedTools Read(./**) Skill(forja-iniciar-sesion)`.
  La traza confirmó solo `Read` y `Skill`, sin MCP, comandos ni herramientas de escritura.
- Límite de 150 segundos por proceso. Sin bypass de permisos ni subagentes.
- Hashes y listado de archivos del fixture antes/después idénticos en todos los casos.

Los primeros controles con `--restricted` no devolvieron ninguna señal ni
descubrieron skills Forja, incluso habilitando las fuentes user/project/local
y Read. Al quitar únicamente ese modo del control sin herramientas aparecieron
ambas señales y el catálogo Forja. Es una observación de esta versión/configuración,
no una recomendación de quitar restricciones a repositorios desconocidos.
No se usaron `--bare` ni `--safe-mode`.

## Límites y repetición

No se verificaron Claude web/Cowork, Cursor, otros perfiles, CLI anteriores,
políticas empresariales, edición de código, Git ni cierre/publicación. No se
probaron symlinks, imports externos ni cambios de configuración global.
El texto del modelo llamó a su perfil "restringido"; la evidencia de permisos
es la lista de argumentos y herramientas, no esa autodescripción.

El ensayo no modifica instalaciones ni despliega el paquete. El CLI puede
mantener cachés/metadatos propios aunque se desactive persistencia de sesión;
no se ha certificado ausencia de toda escritura interna del cliente.
Las trazas locales permanecen ignoradas y no se publican con rutas personales.

Para repetir, usar fixtures nuevos y marcadores nuevos fuera del prompt, conservar
el control negativo y comprobar la fuente indicada al cargar la skill. Confirmar
primero los flags en `claude --help` y obtener autorización para llamadas al
servicio. Un catálogo o un hash coincidente no sustituye a observar invocación,
lecturas y resultado. No ejecutar este ensayo automáticamente en cada sesión.

## Fuentes primarias

Puerta de publicación del paquete, 2026-09-30: validador con 305 comprobaciones
correctas y suite de 23 pruebas de regresión sin fallos. Son controles del
paquete; la evidencia de ejecución nativa es la descrita arriba.

- [Memoria, selección de AGENTS.md e imports](https://code.claude.com/docs/en/memory).
- [Descubrimiento y precedencia de skills](https://code.claude.com/docs/en/skills).
- [Implementación oficial agents-md](https://github.com/anthropics/claude-code/tree/main/mods/agents-md).
- Ayuda del ejecutable local: `claude --help` y `claude --version`.
