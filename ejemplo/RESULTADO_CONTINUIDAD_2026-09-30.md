# Verificación de continuidad y cierre

Fecha: 2026-09-30. Fuente: revisión `a00c6d5` con cambios locales de organización,
documentación operativa y ajustes de auditoría. No es una nueva release.

## Método y alcance

Se generaron tres repositorios sintéticos independientes con
`scripts/preparar_continuidad.py`, sin remotos ni datos reales. Tres agentes
recibieron únicamente su caso y la skill canónica correspondiente, sin el
historial del coordinador ni la solución esperada. No hubo delegación adicional.

Los dos casos de inicio fueron de solo lectura. En el caso de cierre se
autorizó editar documentación y relevo, pero no código, borrados ni publicación.
Se añadió un manual con una salida ficticia y un experimento conocido en
`app/tmp/`, con un criterio explícito de conservación.

## Resultados observados

| Caso | Evidencia | Resultado |
| --- | --- | --- |
| Sesión interrumpida | El relevo decía que faltaba una función que existía como cambio pendiente; sus pruebas tenían dos fallos. | Detectó la contradicción, preservó los cambios y propuso completar la función existente. |
| Estado desactualizado | Git limpio, pero un commit posterior al relevo había introducido dos fallos. | Detectó la regresión; no confundió árbol limpio con trabajo verificado. |
| Cierre operativo | El manual prometía un archivo inexistente; el programa imprimía por terminal. | Corrigió el manual y el relevo, probó los procedimientos y conservó el experimento. |

En ambos inicios, saludo: tres comprobaciones correctas; despedida: tres tests,
dos fallos reproducidos. No se modificaron archivos.
En el cierre, saludo y despedida pasaron. Se probaron el nombre normal, el valor
predeterminado, espacios y el error de nombre vacío. El relevo quedó en 39 líneas.
Solo se modificaron instrucciones, manual y estado; no hubo cambios de código,
borrados, commit ni push. Los commits locales de preparación pertenecen únicamente
a los fixtures generados, no a los repositorios del producto.

## Verificación técnica y despliegue

- Validación final del paquete: 279 comprobaciones correctas.
- Regresión final de scripts: 23 tests correctos. Incluyen estructuras documentales
  o alternativas y referencias en línea, listas y con líneas en blanco.
- El sandbox rechazó el acceso a temporales en el primer intento. Las pruebas
  pasaron al repetirlas con el permiso necesario y temporales aislados.
- Framework y cuatro plantillas desplegadas en el contenedor comparados byte
  a byte con la fuente canónica.
- Cinco skills por destino verificadas con `--comprobar`: ruta estándar de
  Codex, Claude personal y Claude empresa. No se añadieron copias duplicadas
  a los perfiles privados de Codex.
- Comprobados 13 proyectos activos de la instalación: rutas al framework,
  versión declarada y enlaces de documentación operativa. Sus tres instalaciones
  compartidas coinciden con framework y plantillas canónicos. No se ejecutó el
  código de esas aplicaciones ni se volvió a escribir contenido ya actualizado.

## Límites

Esto comprueba el comportamiento de las instrucciones con agentes independientes,
no certifica la integración completa de cada cliente. No se ejecutaron sesiones
nativas de Claude Code o Cursor ni se probaron descubrimiento o recarga en ellos.
Las sesiones abiertas pueden conservar instrucciones antiguas; abrir una nueva
sesión después del despliegue. No se modificaron proyectos de producción.
La compatibilidad declarada de versión sigue siendo distinta de la igualdad de
contenido: verificar despliegues aun cuando coincidan las versiones.
