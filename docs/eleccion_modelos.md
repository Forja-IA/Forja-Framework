# Elegir agente y modelo al delegar

Guía para quien coordina trabajo ya autorizado. No autoriza nuevos agentes,
cuentas, servicios, costes ni operaciones Git. Las instrucciones del proyecto
fijan esos permisos. No requiere Engine ni una skill adicional.

## Antes de repartir trabajo

1. Concretar el resultado, las restricciones y cómo verificarlo. Separar ideas
   exploratorias de cambios acordados; conservar las decisiones duraderas en
   las instrucciones o wiki, sin esperar al cierre.
2. Elegir ejecución directa o delegación con el criterio de
   [orquestación proporcional](../framework/coordinacion_y_worktrees.md#orquestación-proporcional).
3. Consultar el catálogo del cliente: instancia de cuenta, modelo exacto,
   herramientas, opciones y disponibilidad. Un modelo listado puede carecer de
   acceso o cuota. Si no se puede comprobar, indicarlo; no inventar IDs.
4. Descartar cuentas no autorizadas y proveedores incompatibles con los datos.
   Verificar identidad y perfil; el nombre «personal» no acredita la cuenta.
   No enviar información privada a otro proveedor solo porque sea gratuito.
5. Elegir el modelo suficiente y un esfuerzo proporcional al encargo.
   Considerar latencia, contexto, correcciones e integración además de tokens.
   Modelos del mismo proveedor pueden compartir cuota; delegar no la multiplica.
   Una suscripción intermediaria puede tener límites por modelo. Consultar la
   conexión concreta antes de asumir que todos consumen la misma bolsa.

No consultar cuotas después de cada acción. Reconsultar ante un bloqueo,
cambio de cuenta, actualización del catálogo o una nueva tanda relevante.

Cruzar las opciones disponibles con la [referencia general](referencia_modelos.md)
cuando ayude a elegir. Consultar solo las familias relevantes, no cargar todo el
catálogo en cada turno. La referencia general lleva fuentes y fecha; el inventario
del entorno lleva disponibilidad observada. Ninguno sustituye permisos o cuota.

## Criterios de elección

Estas son hipótesis iniciales de reparto, no una clasificación de marcas.
La referencia general propone candidatos con fecha y evidencia. El inventario
local conserva las instancias y versiones que se pueden contrastar en el cliente.

| Encargo | Selección inicial | Resultado exigible |
| --- | --- | --- |
| Inventario, búsqueda local, cambios repetitivos | Modelo ligero con las herramientas necesarias | Rutas, fuentes y cambios acotados |
| Investigación o texto | Modelo con acceso a fuentes y buen resultado observado | Fuentes primarias, incertidumbres y revisión factual |
| Implementación delimitada | Modelo general de programación, esfuerzo moderado | Comportamiento pedido y comprobaciones proporcionales |
| Diseño visual | Modelo con entrada visual y navegador cuando proceda | Capturas antes/después, tamaños relevantes y criterio de aceptación |
| Rendimiento | Modelo capaz de medir el sistema afectado | Medición reproducible, causa y comparación; no limpieza intuitiva |
| Arquitectura, fallo ambiguo o cambio de alto riesgo | Modelo de mayor capacidad cuando se justifique | Dependencias, alternativas y evidencia que resuelva la incertidumbre |
| Revisión delicada | Otra ejecución, inicialmente en lectura | Hallazgos concretos; otra marca no garantiza independencia ni corrección |

Mantener un modelo anterior si resuelve bien el encargo. No suponer que es más
barato, ni mejor, solo por su antigüedad. Tampoco asignar todo el frontend o toda
la documentación a un proveedor por reputación.

Identificar también la conexión cuando el mismo modelo aparezca repetido.
Un modelo directo, uno incluido en una suscripción intermediaria y uno facturado
por API pueden tener costes, privacidad y herramientas diferentes.
Conservar el ID completo y las opciones comprobadas en el encargo.
La ausencia de evaluación de una variante se declara, sin inventarle una especialidad.

Comenzar con el esfuerzo predeterminado que exponga la integración y ajustarlo
al resultado. Las etiquetas no son equivalentes entre proveedores. Modos como
Ultra o Ultracode pueden implicar delegación adicional y conservan sus permisos.

## Encargo mínimo

Campos base (siempre):

```text
Objetivo y criterio de éxito:
Contexto (rutas, secciones o decisiones que debes respetar):
Límites (solo lectura o ámbito de escritura y exclusiones):
Verificación y entrega esperadas:
```

Añadir solo cuando haya escritura en otro worktree o cambio de proveedor/modelo:
cuenta/instancia, modelo y esfuerzo comprobados, carpeta/worktree, rama/base y
ruta exacta al `estado.md` vigente.

Enviar el contexto necesario, no todo el historial. Incluir usuarios, entorno
físico y requisitos del producto cuando afecten al encargo. El auxiliar comprueba
ruta y base antes de escribir. Solo lectura puede compartir carpeta; escritores
simultáneos usan worktrees y ámbitos disjuntos según el framework.

Usar referencias a rutas, secciones y líneas para trasladar evidencia y
decisiones vigentes. Acotar las salidas de búsquedas y pruebas al resultado
necesario para decidir. Conservar los detalles en su fuente para que puedan
consultarse cuando una comprobación los requiera.

No duplicar una implementación para comparar modelos ni delegar recursivamente
sin permiso. Mantener un único turno para recursos pesados compartidos.

## Escalar o cambiar de agente

Si el resultado no supera su comprobación, identificar primero el contexto o
evidencia que falta. Dar una corrección acotada; ante el mismo fallo repetido,
escalar o devolver el bloqueo. No encadenar reintentos idénticos.

Una cuota agotada permite recurrir solo a alternativas ya autorizadas. Cambiar
a empresa, API, modelo de pago o consumo adicional necesita su autorización.
Una interrupción no demuestra que el auxiliar no haya escrito: contrastar su
actividad, archivos y entregas antes de reasignar. Conservar sus identificadores.

No esperar al último token para mantener el relevo útil: actualizar tras una
decisión importante, una entrega revisada o un bloqueo relevante. Si el agente
ya no puede escribir, reconstruir lo comprobable y declarar los huecos.

## Aprender con trabajo real

Solo al cerrar una tanda con varios auxiliares, o si hubo retrabajo relevante,
anotar una línea en la documentación existente (el estado actual sigue en
`estado.md`): forma de trabajo, resultado verificado, correcciones necesarias y
tiempo o consumo agregado del cliente si está disponible (sin sumar dos veces
subagentes ya incluidos en el total). No afirmar ahorro sin una referencia
comparable ni crear rankings, telemetría o informes por subtarea. Si dos tandas
comparables no mejoran al trabajo directo, volver a este.

El catálogo local es una instantánea, no autoridad sobre permisos o acceso.
Revisarlo cuando cambien proveedores o haya fallos repetidos. La salida final
sigue distinguiendo implementado, integrado, verificado y aceptado.

Para T3, consultar [la integración del cliente](integracion_t3.md#elegir-modelos-y-cuentas).

## Referencias de orquestación proporcional

- **OpenAI:** empezar por un agente capaz y dividir solo ante bloques
  independientes ([Guía práctica](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) · [Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent)).
- **Anthropic:** los equipos de agentes consumieron ~15× más tokens que un chat
  (~4× un agente individual, es decir ~3,75× extra al repartir) y el exceso de
  trámites ralentiza entregas ([Research system](https://www.anthropic.com/research/multi-agent-research-system) · [Scaling agents](https://www.anthropic.com/institute/scaling-agents)).
- **Google Research:** la ventaja depende de la independencia entre bloques; en
  planificación secuencial el rendimiento relativo cayó 39–70 % ([arXiv:2512.08296](https://arxiv.org/abs/2512.08296)).
