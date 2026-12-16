# Instrucciones de trabajo

Alineado con framework versión: 2026-08-13.1

## Regla principal

Las reglas generales de trabajo están en el archivo indicado como `Framework Forja`. Léelo antes de trabajar.

## Rutas del proyecto

Sistema Forja:
`../..`

Framework Forja:
`../../framework/COMO_FUNCIONA.md`

Proyecto:
`.`

App:
`app/`

## Punto de entrada

Archivo o comando principal:
`python app/saludo.py [nombre]`

Ejecutado sin argumento saluda a `mundo`.

## Particularidades de estructura

- Ninguna.

## Reglas propias del proyecto

- Al copiar este ejemplo fuera del repositorio, actualizar las rutas de Forja.
- Ejecutar los comandos desde la raíz del proyecto, no desde `app/`.

## Verificación

Comandos o procedimientos:
- `python app/test_saludo.py`

Resultado esperado:
- Imprime `OK: 3 comprobaciones` y termina con código de salida `0`.
- Si algo falla, imprime `FALLO: ...` con el detalle y termina con código `1`.

Controles obligatorios según el riesgo:
- Ejecutar la verificación antes de cerrar la sesión, siempre que se haya
  tocado `app/`.

Aceptación humana:
- No necesaria: el proyecto es un ejemplo y no tiene efectos externos.

## Entorno de ejecución

Tipo:
- Local.

Aislamiento requerido:
- No.

Limpieza del entorno entre sesiones:
- Eliminar `app/tmp/` y cachés de Python si se generan.

Acceso al sistema de archivos:
- Proyecto actual y framework referenciado. Otras rutas requieren autorización explícita.

Acceso a red:
- No necesario.

Credenciales del host:
- No necesarias.

## Dependencias o servicios

- Python 3 en el PATH. Sin dependencias externas ni instalación previa.

## Objetivo

Mostrar la estructura mínima de un proyecto Forja portable y ejecutable: una
app trivial en `app/` y un contrato de verificación real que puede pasar o
fallar.
