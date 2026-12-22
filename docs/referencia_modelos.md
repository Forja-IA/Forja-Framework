# Referencia general de modelos

Fuentes generales revisadas el **2026-12-03**. GPT-6.2 Sol y GPT-6.3 Astra
contrastados el **2026-12-12**. OpenCode Go revisado el **2026-12-14**.
Claude 5.6 (Sonnet y Opus) contrastados el **2026-12-22**.
Próxima revisión orientativa el **2027-01-15**.
Referencia selectiva para desarrollo con agentes, independiente del cliente y
de las suscripciones de una persona. No pretende enumerar todo el mercado.
Aplicar junto a la [guía de selección](eleccion_modelos.md).

## Cómo interpretar la información

- **Documentado:** descripción publicada por el proveedor; no evaluación de Forja.
- **Propuesto:** candidato inicial para una tarea; verificar su resultado.
- **Observado:** resultado con tarea, entorno, fecha y límites identificados.
- **No evaluado:** falta evidencia para recomendar una especialidad.

Esta referencia recoge documentación y propuestas. **No hay una evaluación
comparativa de Forja.** Un resultado aislado no establece superioridad general.
Las capacidades dependen también del cliente, herramientas, contexto y permisos.
Un modelo con visión no recibe capturas si su integración no las proporciona.

## Familias con documentación contrastada

Las fuentes se consultaron en las fechas indicadas arriba. Las descripciones son
resúmenes del posicionamiento del proveedor; las tareas sugeridas son propuestas.

| Modelo y fuente | Documentado | Candidato propuesto | Límite de interpretación |
| --- | --- | --- | --- |
| GPT-6.3 Astra (`gpt-6.3-astra`) [O3] | Programación y razonamiento complejos, con acceso en Codex según plan | Arquitectura, diagnóstico ambiguo y revisión de alto impacto | Confirmar acceso, cuota y capacidades en el cliente |
| GPT-6.2 Sol (`gpt-6.2-sol`) [O1] [O4] | Programación habitual y trabajo de varios pasos en Codex en planes compatibles | Coordinación, implementación e integración de alcance definido | Comprobar instancia, servicio y esfuerzo. Consultar el coste en la conexión utilizada |
| GPT-6.2 Astra [O1] [O2] | Razonamiento y programación para tareas complejas en Codex en planes compatibles. Admite texto e imagen en API | Arquitectura, diagnóstico ambiguo o revisión técnica difícil | Comprobar si el cliente entrega las imágenes |
| GPT-6.1 Sol [O1] | Trabajo complejo y prolongado con menor coste que Astra | Implementación, síntesis e integración con varios archivos | No cuantifica ahorro de una suscripción ni garantiza mejor resultado |
| GPT-6.1 Terra [O1] | Escritura, interpretación visual y uso de aplicaciones con eficiencia | Documentación, inspección visual y cambios acotados con herramientas | No heredar conclusiones de otras versiones Terra |
| GPT-6 Astra [O1] | Razonamiento y juicio para flujos complejos | Arquitectura, diagnóstico difícil y coordinación que lo justifique | No elegirlo por rutina para cada edición |
| GPT-6 Luna [O1] | Extracción, resúmenes y código enfocado de alto volumen | Inventarios, transformaciones y tareas repetibles | Aumentar capacidad si el alcance deja de estar delimitado |
| Claude Haiku 5.5 [A1] | Clasificación, extracción y enrutamiento con baja latencia | Trabajo repetitivo, inventarios y comprobaciones simples | Su rapidez declarada no prueba calidad suficiente para cualquier tarea |
| Claude Sonnet 5.6 / 5.5 [A1] | Equilibrio de velocidad y capacidad | Implementación delimitada y revisión con criterio verificable | No atribuirle una especialidad exclusiva en frontend |
| Claude Opus 5.6 / 5.5 [A1] | Código y conocimiento en tareas agentivas prolongadas | Problemas complejos, revisión crítica y coordinación sostenida | Comparar el coste completo de resolver y revisar |
| Claude Fable 5.2 [A1] | Razonamiento exigente y trabajo de largo alcance | Escalar cuando Opus u otra alternativa suficiente no resuelvan | Verificar acceso a 5.2; no confundirlo con Fable 5.1 |
| Gemini 4 Neon [G1] | Google lo ofrece para ejecución y planificación en Antigravity, con acceso según plan | Coordinación, análisis con contexto amplio y revisión con capturas si el cliente las entrega | La función Orchestrator de Antigravity y la delegación de T3 tienen controles propios |
| Gemini 4 Hydrogen [G1] | Google lo posiciona como opción rápida de ejecución en Antigravity | Encargos acotados con resultado fácil de comprobar | Confirmar modelo y herramientas en el cliente |
| Gemini 4 Carbon [G1] | Google lo posiciona para trabajo de mayor profundidad | Escalado puntual cuando haya incertidumbre técnica | Confirmar acceso y cuota del perfil |
| GLM-5.3-Flash [Z1] | Programación con herramientas y entrada multimodal | Auxiliar inicial para exploraciones, cambios pequeños o inspección visual acotada | Comprobar las modalidades y herramientas expuestas por la ruta utilizada |
| GLM-5.3 [Z2] | Ingeniería de software compleja y trabajo prolongado; entrada de texto | Diagnóstico difícil o segunda revisión técnica | No asignar capturas por heredar capacidades de Flash |
| Kimi K2.7 Code [K1] | Modelo orientado a programación con herramientas | Implementación delimitada, corrección de errores y pruebas | La especialización publicada no demuestra superioridad en este proyecto |

Comprobar estos cambios de disponibilidad antes de reutilizar un modelo.

- OpenAI fijó el **23 de diciembre de 2026** para retirar GPT-5.6 Sol y Terra de
  Codex y ChatGPT Work (GPT-5.6 Luna permanece disponible). [O2]
- Google retiró el **30 de noviembre de 2026** en Antigravity Gemini 4 Argon,
  Gemini 3.8 Flash, GPT-OSS-120b y Claude 4.6. Comprobar cada ruta por separado
  (Go aún lista Gemini 4 Argon). [G1] [C3]

No convertir estas filas en equivalencias exactas entre proveedores ni fijar
precios API como si fueran consumo de cuota de ChatGPT o Claude. El esfuerzo,
la latencia, los reintentos y el tamaño del contexto cambian el coste efectivo.
Conservar versiones anteriores si sirven; comprobar sus condiciones y retirada.

### Elegir entre GPT-6.2 Sol y GPT-6.3 Astra

Si ambos están disponibles en una instancia autorizada, empezar con **GPT-6.2
Sol** para coordinar un hito definido, implementar un cambio acotado, añadir
pruebas o integrar una entrega con verificaciones conocidas. [O4]

Reservar **GPT-6.3 Astra** para una decisión de arquitectura que afecte varios
componentes, un fallo cuya causa siga incierta tras una comprobación acotada o
la revisión de un cambio de alto impacto. Encargarle la duda concreta y pedir
evidencia que permita decidir. [O3]

Cuando el diagnóstico deje un cambio acotado y verificable, asignar la
implementación a Sol. Confirmar esfuerzo y nivel de servicio en la instancia
elegida. Consultar el consumo según la conexión utilizada.

## Modelos servidos por otros clientes y proveedores

OpenCode es un cliente y puede ofrecer modelos de varios fabricantes [C1].
Un ID como `opencode/...` describe una ruta de acceso, no una cuenta de Codex o
Claude ni una suscripción equivalente. Identificar conexión, precio y condiciones
antes de transmitir datos. «Free» es una oferta del servicio, no una capacidad
técnica ni una garantía de privacidad.

### OpenCode Go

Usar el ID `opencode-go/<modelo>` para esta conexión. Contrastar el [catálogo
público](https://opencode.ai/inference/go/v1/models) con lo que ofrece el cliente
para la cuenta autorizada. Para probar auxiliares nuevos, partir de los modelos
de tipo `chat` con las herramientas necesarias. [C2] [C3]

| Candidatos de Go | Primera tarea propuesta | Qué comprobar |
| --- | --- | --- |
| GLM-5.3-Flash o DeepSeek V4.1 Flash | Explorar código, extraer información o implementar un cambio pequeño con pruebas | Confirmar que el cliente entrega las herramientas y, si hacen falta, las capturas |
| GLM-5.3 o DeepSeek V4 Pro | Diagnóstico sobre código o segunda revisión técnica acotada | En Go su entrada es texto. Verificar el hallazgo en el código o las pruebas |
| Kimi K3.1 Pro | Análisis de varios archivos o revisión visual con una pregunta concreta | Confirmar el esfuerzo disponible y el acceso a las imágenes |

#### Cuándo elegir las incorporaciones de Go en T3

Estos nueve IDs se observaron en T3 el 14 de diciembre respecto a la
instantánea local del 9 de noviembre. Son propuestas de uso basadas en las
fuentes y en el tipo de encargo. Su rendimiento en T3 queda por medir.

| Modelo en Go | Cuándo elegirlo | Qué pedir y comprobar |
| --- | --- | --- |
| GLM-5.4 (`opencode-go/glm-5.4`) [Z3] | Primera opción de las nuevas para implementar un cambio que afecta varios archivos y tiene pruebas conocidas | Pedir un parche acotado y sus pruebas. Z.ai señala que a veces prolonga el razonamiento. Acotar tiempo e intentos |
| MiniMax M4 (`opencode-go/minimax-m4`) [M1] | Implementación larga y separable, con varias etapas y comprobaciones intermedias | Entregar por etapas con pruebas y relevo. Medir el tiempo y los reintentos antes de asignarle otros bloques largos |
| Qwen4 Max (`opencode-go/qwen4-max`) [Q1] | Segunda lectura de un diff que cruza módulos o contratos, especialmente si otro modelo lo implementó | Empezar en solo lectura y pedir referencias a líneas, casos límite y pruebas. Confirmar la entrega de imágenes en T3 si la revisión es visual |
| Hy4 Flash (`opencode-go/hy4-flash`) [C2] [C3] | Prueba de bajo alcance para cambios repetitivos, ajustes pequeños o inventario de pruebas | Usar una comprobación rápida con resultado conocido y medir latencia y correcciones en Go |
| Step 5 (`opencode-go/step-5`) [C2] [C3] | Segunda opinión experimental sobre una regresión concreta o un parche pequeño | Darle una pregunta y una prueba específicas. La evidencia publicada para Step 5 Preview en Step Code corresponde a esa variante y cliente |
| LongCat 2.5 (`opencode-go/longcat-2.5`) [C2] | Diagnóstico acotado en un proyecto que ya autoriza la región Global | Confirmar región y política de datos. Pedir evidencias de la causa antes de modificar |
| Muse Ember 1.1 Free (`opencode-go/muse-ember-1.1-free`) [C2] | Primera prueba en un ejemplo público o sintético, como documentar una función o proponer casos de prueba | La oferta es temporal y OpenCode declara 30 días de retención. Comprobar disponibilidad regional |
| SubQ Savant 1.4 Free (`opencode-go/subq-savant-1.4-free`) [C2] | Lectura exploratoria de varios archivos públicos o sintéticos para localizar rutas y dependencias | Pedir referencias a archivos y contrastarlas. La oferta es temporal y OpenCode indica que el proveedor puede conservar y revisar solicitudes |
| Beam Contributor (`opencode-go/beam-contributor`) [C2] | Experimentos con ejemplos públicos o sintéticos cuando el proyecto autorice compartir la petición para entrenamiento | Confirmar ese permiso antes de seleccionarlo. OpenCode indica 30 días de retención |

Para un cambio pequeño, empezar con el candidato ligero habitual o probar
Hy4 Flash. Si crece a varios archivos con pruebas claras, probar GLM-5.4.
Reservar MiniMax M4 para etapas de implementación largas y Qwen4 Max para
revisar un diff delicado con una pregunta concreta. Evaluar estas elecciones
en encargos reales autorizados con el mismo criterio de aceptación. Comparar
las pruebas superadas, las correcciones y el consumo que muestra Go.

Los modelos de pago incluidos en Go comparten una asignación con límites de
cinco horas, semanales y mensuales. El consumo depende del modelo. Consultar las
condiciones de consumo, retención y uso de datos de la ruta concreta. DeepSeek y
LongCat 2.5 requieren región Global. Beam Contributor y Muse Spark Contributor
requieren permitir entrenamiento con las peticiones. Aplicar los permisos y las
condiciones del proyecto antes de elegirlos o activar Extra Usage. [C2]

### Propuesta inicial de reparto

Aplicar estas opciones solo entre los perfiles autorizados y realmente disponibles.
Elegir una opción inicial por encargo. La revisión posterior puede cambiarla.
Si el proyecto permite OpenCode Go, consultar también sus [candidatos por tarea](#opencode-go).

| Encargo | Candidatos iniciales | Cuándo ampliar capacidad |
| --- | --- | --- |
| Buscar archivos, extraer datos o resumir un ámbito concreto | GPT-6 Luna, Haiku 5.5 o GLM-5.3-Flash | Falta contexto relevante o se repite un error verificable |
| Implementar una función con pruebas y límites claros | Sol 6.2/6.1, Sonnet 5.6/5.5 o Kimi K2.7 Code | El cambio afecta contratos o requiere diagnóstico más profundo |
| Integrar entregas y coordinar un hito definido | Sol 6.2/6.1, Neon u Opus 5.6/5.5, respetando el coordinador acordado | Dependencias o incertidumbre que justifiquen Astra o Fable |
| Arquitectura, fallo ambiguo o revisión delicada | GPT-6.3 Astra, Opus 5.6/5.5, Fable 5.2 o GLM-5.3 | Elegir según evidencia y contexto; el revisor comienza en lectura |
| Revisar una interfaz o un resultado visual | Terra 6.1, Gemini 4 Neon, Kimi K3.1 Pro en Go o GLM-5.3-Flash con visión comprobada | Faltan capturas, herramientas o criterios de aceptación |
| Medir rendimiento | Un candidato de implementación con acceso a mediciones | La medición y la causa determinan la escalada |

Estas filas son propuestas de Forja. No obligan a cambiar un coordinador que
ya trabaja ni atribuyen independencia a una revisión por otra marca.
No ordenar automáticamente por versión, precio o apellido Pro/Flash.

### Resto de variantes ofrecidas por clientes

El catálogo local conserva los IDs observados y su fecha. Estas variantes son
alternativas **no evaluadas por Forja**. Consultar el cliente y la conexión que
ofrece cada modelo, también para variantes vistas en inventarios anteriores.

| Variantes | Uso propuesto para una primera evaluación autorizada | Límite |
| --- | --- | --- |
| MiMo-V2.6-Flash | Lectura repetitiva, clasificación o extracción verificable | Medir correcciones y consumo en la conexión elegida |
| MiMo-V2.6-Pro, MiniMax M3/M3.1 Flash, Qwen3.7 Plus/3.8 Flash/Max | Cambio pequeño con una prueba conocida | Comparar correcciones y coste total antes de convertirlo en opción habitual |
| Kimi K3 o Grok 4.7 | Diagnóstico o implementación acotados | Contrastar calidad y condiciones de la variante exacta |
| Hy3, Hy4, Hy4 Preview o LongCat 2.5 | Encargo pequeño con evidencia fácil de revisar | Comprobar acceso, región y estabilidad de la variante |
| Beam, Crouton, Iceman, LongCat Free, Flint, Nemotron, Big Pickle y otros promocionales | Encargo acotado si acceso, coste y datos lo permiten | Disponibilidad y procedencia pueden cambiar; el nombre no prueba gratuidad |
| Mistral, Muse Ember/Wonder, Grok Build y otras variantes Console | Evaluación acotada si existe acceso autorizado | Sus condiciones pertenecen a su conexión; Go no acredita su cobertura |
| Legacy de Codex, Claude o Google | Continuar un encargo que ya funciona | Revisar retirada, acceso y evidencia antes de proponer una migración |

Una respuesta de saludo valida conexión básica. No mide programación, revisión,
autonomía, eficiencia ni seguimiento de Forja.

## Disponibilidad y selección

1. Resolver objetivo, riesgo, datos y criterio de éxito.
2. Consultar qué modelos, cuentas y herramientas ofrece realmente el entorno.
3. Cruzar las opciones autorizadas con esta referencia, solo en las filas útiles.
4. Elegir un candidato y esfuerzo con motivo breve; no generar una matriz por tarea.
5. Verificar la entrega y escalar por evidencia, no por novedad del modelo.

En un entorno con un solo proveedor, elegir entre sus opciones o ajustar el
alcance. Esta referencia no autoriza instalar herramientas ni llamar a otra IA.
En un cliente con orquestación, aprovechar su catálogo y mecanismo de delegación.
No copiar su control de procesos, permisos, sesiones o cuotas dentro de Forja.

## Mantener la referencia

Forja no se actualiza por sí sola. El agente encargado de mantenimiento revisa
esta página junto al briefing semanal, si ese encargo existe y autoriza cambios.
El briefing aporta candidatos; sus conclusiones no se convierten automáticamente
en reglas. Sin ese encargo, la revisión es manual. Esta página no crea una tarea
programada ni altera automatizaciones existentes.

En una revisión:

1. Abrir las fuentes primarias y comprobar lanzamientos, cambios y retiradas.
2. Actualizar solo entradas afectadas; distinguir afirmaciones del fabricante,
   propuestas y observaciones propias. No copiar marketing ni listas inmensas.
3. Indicar fecha, enlaces y límites de cada cambio. Actualizar la próxima revisión.
4. Revisar el diff y enlaces; los permisos de publicación siguen siendo propios.

Si vence la fecha, tratar las afirmaciones cambiantes como pendientes de
revalidación cuando determinen la elección. No bloquear una tarea sencilla ni
navegar en cada turno por rutina. Ante una retirada, cambio material o fallo de
acceso, revisar antes. Si falta red, usar lo disponible y declarar la incertidumbre.

## Evaluación posterior, todavía pendiente

En unas pocas tareas reales ya autorizadas, observar: elección razonada, resultado
verificado, correcciones/reintentos, tiempo y uso si el cliente los proporciona.
Comparar con experiencias previas comparables sin duplicar implementaciones.
Registrar una nota breve solo si cambia el criterio. Si no mejora decisiones o
añade más coste de lectura, simplificar. No confundir validación documental con
ahorro de tokens ni utilidad demostrados; tampoco inferir aceptación del silencio.

## Fuentes primarias

- **[O1]** [OpenAI: modelos de Work y Codex](https://learn.chatgpt.com/docs/models).
- **[O2]** [OpenAI: notas de lanzamiento y retirada de modelos](https://help.openai.com/en/articles/9624314-model-release-notes).
- **[O3]** [OpenAI: lanzamiento y disponibilidad de GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/).
- **[O4]** [OpenAI: ficha de GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol).
- **[A1]** [Anthropic: Models overview](https://platform.claude.com/docs/en/models/overview).
- **[G1]** [Google Antigravity: Choose a model](https://antigravity.google/docs/models).
- **[C1]** [OpenCode: Models](https://opencode.ai/docs/models/).
- **[C2]** [OpenCode Go: modelos, límites y privacidad](https://opencode.ai/docs/console/go).
- **[C3]** [OpenCode Go: catálogo público de modelos](https://opencode.ai/inference/go/v1/models).
- **[Z1]** [Z.ai: GLM-5.3-Flash](https://docs.z.ai/guides/vlm/glm-5.3-flash).
- **[Z2]** [Z.ai: GLM-5.3](https://docs.z.ai/guides/llm/glm-5.3).
- **[K1]** [Moonshot AI: Kimi K2.7 Code](https://huggingface.co/moonshotai/Kimi-K2.7-Code).
- **[Z3]** [Z.ai: lanzamiento de GLM-5.4](https://z.ai/blog/glm-5.4?lang=en).
- **[M1]** [MiniMax: ficha de MiniMax M4](https://github.com/MiniMax-AI/MiniMax-M4).
- **[Q1]** [Qwen: lanzamiento de Qwen4 Max](https://qwen.ai/blog?id=qwen4-max).
