@echo off
REM Instala o actualiza las skills compartidas de Forja en la herramienta indicada.
REM
REM   instalar_skills.bat estandar
REM   instalar_skills.bat codex
REM   instalar_skills.bat claude
REM   instalar_skills.bat <ruta>
REM   instalar_skills.bat <destino> --limpiar-residuales
REM
REM Puede ejecutarse las veces que haga falta: sobrescribe las skills vigentes.

setlocal DisableDelayedExpansion

set "ORIGEN=%~dp0..\compartidas"
set "METADATOS=%~dp0..\adaptadores\codex"
set "METACODEX=no"
set "LIMPIAR=no"
set "COMPROBAR=no"
set "OTRO_DESTINO="

if "%~1"=="" goto :uso_error
if /I "%~1"=="/?" goto :uso_ok
if /I "%~1"=="-h" goto :uso_ok
if /I "%~1"=="--help" goto :uso_ok
if /I "%~1"=="ayuda" goto :uso_ok

if not "%~2"=="" (
    if /I "%~2"=="--limpiar-residuales" (
        set "LIMPIAR=si"
    ) else if /I "%~2"=="--comprobar" (
        set "COMPROBAR=si"
    ) else (
        goto :uso_error
    )
)

if not "%~3"=="" goto :uso_error

if /I "%~1"=="estandar" (
    set "DESTINO=%USERPROFILE%\.agents\skills"
    set "OTRO_DESTINO=%USERPROFILE%\.codex\skills"
) else if /I "%~1"=="claude" (
    set "DESTINO=%USERPROFILE%\.claude\skills"
) else if /I "%~1"=="codex" (
    set "DESTINO=%USERPROFILE%\.codex\skills"
    set "METACODEX=si"
    set "OTRO_DESTINO=%USERPROFILE%\.agents\skills"
) else (
    set "DESTINO=%~1"
)

echo Origen:  "%ORIGEN%"
echo Destino: "%DESTINO%"
echo Revision Git de origen ^(puede incluir cambios locales^):
git -C "%~dp0..\.." describe --always --dirty 2>nul
if errorlevel 1 echo No disponible; se comparan los archivos actuales.
echo.

if not exist "%ORIGEN%" (
    echo Error: no se encuentra la carpeta de skills compartidas.
    exit /b 1
)

if defined OTRO_DESTINO if exist "%OTRO_DESTINO%" (
    for /D %%S in ("%ORIGEN%\*") do (
        if exist "%OTRO_DESTINO%\%%~nxS\SKILL.md" echo Aviso: posible copia duplicada de %%~nxS en "%OTRO_DESTINO%"
    )
    echo.
)

if "%LIMPIAR%"=="si" echo Aviso: --limpiar-residuales ya no borra carpetas; requiere revision manual.
if "%COMPROBAR%"=="no" (
    call :rechazar_enlace "%DESTINO%"
    if errorlevel 1 goto :fallo
    if not exist "%DESTINO%" (
        mkdir "%DESTINO%"
        if errorlevel 1 goto :fallo
    )
)

set /a INSTALADAS=0
for /D %%S in ("%ORIGEN%\*") do (
    if exist "%%S\SKILL.md" (
        echo Comprobando %%~nxS ...
        if "%COMPROBAR%"=="no" (
            call :rechazar_enlace "%DESTINO%\%%~nxS"
            if errorlevel 1 goto :fallo
            if not exist "%DESTINO%\%%~nxS" (
                mkdir "%DESTINO%\%%~nxS"
                if errorlevel 1 goto :fallo
            )
            call :rechazar_enlace "%DESTINO%\%%~nxS\SKILL.md"
            if errorlevel 1 goto :fallo
            if exist "%DESTINO%\%%~nxS\SKILL.md\" goto :fallo
            copy /Y "%%S\SKILL.md" "%DESTINO%\%%~nxS\SKILL.md" >nul
            if errorlevel 1 goto :fallo
        )
        fc /B "%%S\SKILL.md" "%DESTINO%\%%~nxS\SKILL.md" >nul 2>&1
        if errorlevel 1 goto :fallo
        if "%METACODEX%"=="si" (
            if "%COMPROBAR%"=="no" (
                call :rechazar_enlace "%DESTINO%\%%~nxS\agents"
                if errorlevel 1 goto :fallo
                if exist "%DESTINO%\%%~nxS\agents" if not exist "%DESTINO%\%%~nxS\agents\" goto :fallo
                if not exist "%DESTINO%\%%~nxS\agents\" (
                    mkdir "%DESTINO%\%%~nxS\agents"
                    if errorlevel 1 goto :fallo
                )
                call :rechazar_enlace "%DESTINO%\%%~nxS\agents\openai.yaml"
                if errorlevel 1 goto :fallo
                if exist "%DESTINO%\%%~nxS\agents\openai.yaml\" goto :fallo
                copy /Y "%METADATOS%\%%~nxS\agents\openai.yaml" "%DESTINO%\%%~nxS\agents\openai.yaml" >nul
                if errorlevel 1 goto :fallo
            )
            fc /B "%METADATOS%\%%~nxS\agents\openai.yaml" "%DESTINO%\%%~nxS\agents\openai.yaml" >nul 2>&1
            if errorlevel 1 goto :fallo
        )
        set /a INSTALADAS+=1
    )
)

if %INSTALADAS%==0 (
    echo Error: no se ha encontrado ninguna skill con SKILL.md en el origen.
    exit /b 1
)

set /a RESIDUALES=0
for /D %%S in ("%DESTINO%\forja-*") do (
    if not exist "%ORIGEN%\%%~nxS\SKILL.md" (
        set /a RESIDUALES+=1
        echo Aviso: posible skill residual o propia, conservada: %%~nxS
    )
)

echo.
echo Listo: %INSTALADAS% skills verificadas contra la fuente canonica.
if %RESIDUALES% GTR 0 echo Revisar manualmente %RESIDUALES% carpetas desconocidas; no se ha eliminado ninguna.
echo Las skills se recargan al abrir una nueva sesion de la herramienta.
exit /b 0

:fallo
echo Error: copia fallida, archivo ausente o diferente en el destino. No se confirma la instalacion. 1>&2
echo Puede haber copias parciales. Corrige el fallo y repite; usa --comprobar para verificar sin escribir. 1>&2
exit /b 1

:rechazar_enlace
if not exist "%~1" exit /b 0
set "_ATRIB="
for %%A in ("%~1") do set "_ATRIB=%%~aA"
if not defined _ATRIB exit /b 0
echo %_ATRIB% | findstr /I "l" >nul
if not errorlevel 1 (
    echo Error: ruta enlazada no permitida en destino: "%~1" 1>&2
    exit /b 1
)
exit /b 0

:uso_ok
call :mostrar_uso
exit /b 0

:uso_error
call :mostrar_uso
exit /b 1

:mostrar_uso
echo Uso: instalar_skills.bat ^<destino^> [--comprobar ^| --limpiar-residuales]
echo.
echo Destinos con nombre:
echo   estandar  %%USERPROFILE%%\.agents\skills
echo   codex     %%USERPROFILE%%\.codex\skills   (anade el adaptador de Codex)
echo   claude    %%USERPROFILE%%\.claude\skills
echo.
echo Cualquier otro valor se toma como una ruta, para herramientas que lean
echo las skills desde otro sitio.
echo.
echo El instalador avisa si encuentra carpetas forja-* que ya no existen en
echo la fuente. Las conserva incluso con --limpiar-residuales ^(opcion heredada^).
echo --comprobar compara las copias y metadatos sin escribir. Devuelve 1 si faltan o difieren.
echo.
echo Si tu herramienta no tiene un concepto de skills, no necesitas este script.
echo Carga AGENTS.md con el mecanismo de instrucciones de la herramienta o pide
echo al agente que lo lea antes de trabajar.
exit /b 0
