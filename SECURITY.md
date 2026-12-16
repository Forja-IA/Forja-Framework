# Seguridad

## Versiones mantenidas

La última versión publicada de Forja recibe correcciones de seguridad. Las
versiones anteriores sirven como historial, pero no se mantienen por separado.

## Comunicar una vulnerabilidad

No abras un issue público con una vulnerabilidad, credencial, ruta privada o
detalle que facilite su explotación.

Si aparece **Report a vulnerability** en la pestaña **Security**, úsalo para
enviar un aviso privado mediante GitHub Security Advisories. Si todavía no está
habilitado, contacta al mantenedor mediante un canal privado indicado en su
perfil de GitHub. No publiques los detalles en un issue.

Incluye:

- versión o commit afectado;
- impacto observado;
- pasos mínimos para reproducirlo;
- archivos o componentes implicados;
- mitigación conocida, si existe.

Se confirmará la recepción y se evaluará antes de publicar detalles. No incluyas
secretos reales en la demostración.

## Alcance

Son especialmente relevantes los problemas que puedan:

- ampliar permisos sin confirmación;
- exponer credenciales o rutas privadas;
- ejecutar contenido externo no confiable;
- eludir límites de Git, filesystem, red, procesos o herramientas;
- instalar skills, plugins, MCP o dependencias sin autorización;
- modificar silenciosamente reglas o configuración compartida.

Forja es documentación y tooling local. No sustituye los permisos, sandbox o
controles de seguridad del cliente y del sistema operativo.
