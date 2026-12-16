# Revisión del método Forja con casos reales

Fecha: 2026-11-13. Diagnóstico: **AMARILLO**. Forja aporta continuidad y límites
útiles, pero la acumulación documental y los tableros no adoptados reducen su
eficacia. Esta revisión no justifica otro orquestador ni hacer obligatorio Engine.

## Alcance y evidencia

Lectura de seis chats de Codex y cuatro de T3, junto con instrucciones, relevos,
productos documentales, tableros y código pertinente de Engine. En T3 se usaron
`thread list` y `thread show` del CLI oficial 0.1.9, sin consultar bases de datos,
extraer credenciales, enviar mensajes ni iniciar agentes. Las muestras recientes
de dos coordinadores abarcaron 160 mensajes cada una; no toda su historia.

Casos: desarrollo web con Engine, videojuego con múltiples entregas y worktrees,
preparación documental, informes empresariales y dos ensayos de Kanvas. Los chats
son evidencia de lo comunicado; los archivos acreditan lo conservado. No se
reprodujeron pruebas de producto ni se evaluó la calidad completa de esas apps.
No se incluyen conversaciones privadas, identificadores personales ni sus rutas.

## Hallazgos y tratamiento

### 1. Las instrucciones acumulan decisiones que se contradicen

En el videojuego, AGENTS.md tiene 219 líneas y unas 13.400 letras y signos.
Conviven decisiones actuales, permisos antiguos y el método de un cliente retirado.
La guía general de T3 también conservaba políticas particulares del 21 de octubre
que ya no describen el permiso actual del proyecto. La fecha de una excepción no
hace desaparecer los párrafos anteriores que el agente sigue leyendo.

Aplicado: retirar esas políticas particulares de la guía compartida. El framework
indica sustituir cláusulas superadas, conservando la justificación en la decisión
o historial existente. Pendiente: consolidar las instrucciones del proyecto dentro
de un encargo propio; no reescribir permisos de aplicaciones desde esta revisión.

### 2. Contar líneas no mide la facilidad de retomar

El relevo de la web ocupa 79 líneas y unas 28.300 letras y signos; el de informes
alcanza unas 9.500 en solo 50 líneas. Ambos conservan evidencia útil, pero un agente
debe separar muchos frentes para encontrar la siguiente acción. En preparación
documental se acumulan entradas por tema dentro de Siguiente paso.

Aplicado: explicitar objetivo activo y resultado comprobable; resumir por frentes
con enlaces, sin comprimir un historial en líneas enormes. No se añade un límite
automático de caracteres ni otro archivo obligatorio. Los relevos de aplicaciones
se conservan; su condensación debe mantener aprobaciones, bloqueos y evidencias.

### 3. Kanvas visible no equivale a agente conectado

En el ensayo del mod, la tarjeta iniciada por la persona siguió en doing mientras
el chat desarrollaba e instalaba revisiones posteriores. La conversación de
investigación confirmó que el botón de encargo copiaba texto: no lo enviaba a T3.
El usuario tuvo que preguntar por qué el agente no entendía la acción.

Aplicado: la guía distingue abrir, aprobar, encargar y revisar. La adopción debe
declarar ruta, alcance y skill local; el agente consulta la tarea antes de trabajar.
Un tablero exploratorio no se presenta como control de ejecución. No se desarrolla
un puente automático ni se cambia el tablero del mod.

### 4. La aceptación también puede quedar desfasada en el relevo

En el piloto documental, T64-01 figura en done y las otras tareas permanecen en
todo con dependencias; estado.md todavía la describe en review. Existe el producto
de la revisión. Esto acredita divergencia entre archivos, no comprensión del usuario
ni validación académica. La entrega sí demuestra que el piloto avanzó más allá de
su preparación inicial; el cierre y la reanudación completos siguen sin acreditar.

Aplicado: contrastar tablero, productos y relevo al retomar. No convertir el último
archivo modificado en autoridad ni simular una aceptación. La lista de tareas vive
en un único lugar; estado.md conserva objetivo y referencias a tareas pertinentes.

### 5. La comprobación puede cubrir un acceso distinto al del usuario

En el videojuego hubo que corregir el acceso del escritorio después de modificar
un launcher diferente. El chat terminó informando la prueba del acceso real.
La primera entrega no bastaba para la experiencia que el usuario había pedido.

Aplicado: incluir el punto de entrada utilizado por el usuario en la comprobación
de entregas visibles. No imponer navegador ni una batería completa a cada cambio.

### 6. Engine aporta una comprobación real, con coste y alcance limitados

Instalación 0.3.0: CURRENT y coincidente con el checkout. En la web había 221 recibos
de sesión, unos 206 MiB en total. El último enumeraba 5.533 archivos y aproximadamente
1,3 GB de contenidos identificados por tamaño; el recibo guarda metadatos y hashes,
no esos contenidos. El código de fingerprint recorre los archivos versionables.

Dos entradas de solo lectura tardaron aproximadamente 45,56 y 3,07 segundos.
No son una mediana ni un benchmark aislado; no se atribuye toda la diferencia
causalmente a una caché. La segunda devolvió receipt.status=match y status=attention
por relevo largo y cambios Git. Un aviso no equivale a un recibo roto.

Aplicado en la guía de Engine: uso por bloques significativos, lectura separada
de ambos estados y recogida de informes finales antes de guardar. No borrar
recibos, construir cachés, cambiar el algoritmo ni prometer recuperación de chats.
La utilidad comprobada es detectar cambios de archivos; no juzga objetivos,
calidad funcional, identidad de cuentas ni aceptación humana.

### 7. Coordinación útil, pero sin evidencia de ahorro general de tokens

Hay encargos delimitados, entregas revisadas, relevo tras límite de Claude y
separación entre pruebas técnicas y aceptación. También existen worktrees retirados
tras conservar evidencia y grandes conjuntos de cambios locales. Estos hechos
desaconsejan crear auxiliares o worktrees por rutina.

Se conserva la guía de elección existente: pocos encargos separables, modelo
suficiente, revisión proporcional y un único responsable de consolidación. No hay
datos comparables para afirmar que una marca o Forja ahorren un porcentaje de tokens.
El estado del proveedor no demuestra que todos los auxiliares históricos estén
detenidos. No se detuvieron ni relanzaron procesos durante esta revisión.

### 8. La interfaz no requiere otra plataforma de memoria

Kanvas 0.5.0 y Paso declaran MIT actualmente. La ausencia de licencia señalada
en una revisión anterior de Paso está superada. Se pueden valorar adaptaciones
conservando avisos y comprobando las dependencias utilizadas. Paso aporta
explicaciones por escenas; Kanvas, tareas y dependencias.

Aplicado: documentar ese reparto y aclarar que un tablero externo puede funcionar
con Framework sin Engine. Se mantiene T3 como cliente, sin modificar su instalación.
Una futura MCP App para enviar encargos necesitaría desarrollo, permisos y prueba
propios; no se confunde con insertar HTML o abrir una pestaña de navegador.

## Cambios realizados y pendientes

En Framework: guía T3, criterio de relevo, comprobación del acceso del usuario,
consolidación de instrucciones, plantilla de estado y checklist. En Engine:
guía de sesión y aclaración de dependencia del posible Studio. Las mejoras previas
de referencia de modelos se preservaron, sin atribuirlas a esta revisión.

No se cambiaron código de Engine, cuentas, configuración de T3, skills instaladas,
proyectos de aplicación, materiales, tableros ni automatizaciones. No hubo commit,
push, actualización de CLIs ni cambios en copias desplegadas. Las referencias a la
fuente canónica reciben las aclaraciones cuando el agente vuelve a leerla; las
plantillas nuevas no modifican proyectos existentes por sí solas.

Pendientes, en orden:

1. El responsable del ensayo visual debe adoptar un único tablero en el proyecto
   elegido y demostrar una tarea completa con revisión y reanudación. No hace falta
   otro piloto ni otro servidor para resolverlo.
2. Consolidar las instrucciones contradictorias del videojuego y resumir el relevo
   de la web cuando sus responsables puedan hacerlo sin escrituras simultáneas.
3. Medir utilidad: correcciones de contexto que pide el usuario, tareas duplicadas,
   tiempo hasta retomar y claridad real de objetivo/pendiente/decisión. No crear
   telemetría ni asumir aceptación por cumplir una plantilla.
4. Evaluar retención de recibos solo si el tamaño o el tiempo perjudican el uso.
   Definir recuperación y conservación antes de retirar evidencia.

## Verificación y límites

Framework: 326 comprobaciones y 23 regresiones correctas. Engine: validación
documental de proyecto con 353 comprobaciones. No se repitió su suite funcional
porque solo cambiaron guías; no se invocaron proveedores para pruebas.
Los resultados estáticos no acreditan que un agente ya aplique estas aclaraciones.
La claridad percibida del flujo visual debe comprobarse con el usuario.

## Referencias

- [Integración T3](integracion_t3.md).
- [Kanvas 0.5.0 y su licencia](https://github.com/XMihura/Kanvas/tree/v0.5.0).
- [Licencia actual de Paso](https://github.com/nahuelcostac/paso/blob/main/LICENSE).
- [CLI y acceso externo de T3 0.1.9](https://github.com/pingdotgg/t3code/blob/v0.1.9/docs/user/outside-agents.md).
- [HTML y MCP Apps en T3 0.1.9](https://github.com/pingdotgg/t3code/blob/v0.1.9/docs/user/html-renders.md).
