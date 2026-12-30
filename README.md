# Trinity 4.1.0 HDD para Xbox 360 RGH

**Trinity · Creado por [W1lm3rf](https://github.com/W1lm3rf)**

Elige cómo abrir Aurora desde el disco interno, sin cambiar el INI a mano en cada arranque.

| Al encender | Resultado |
|---|---|
| Sin pulsar botones | Aurora con las cinco entradas de plugins de DashLaunch vacías |
| Manteniendo **A** durante la animación de inicio | Carga xbdm, xbGuard, JRPC2 y RPC, comprueba que estén presentes y abre Aurora |

[**Descargar Trinity 4.1.0 HDD (.zip)**](https://github.com/W1lm3rf/Trinity-360-RGH/releases/download/v4.1.0/Trinity-4.1.0-HDD.zip) · **[Manual de instalación y rutas](MANUAL.md)** · [Compilación](COMPILAR.md)

**Descarga el ZIP de la versión** para obtener los dos ejecutables de arranque, los dos INI, los cuatro plugins y la carpeta `xbGuard` con `Configuration.bin`. El ZIP automático de código fuente de GitHub no contiene los plugins.

## Requisitos

Necesitas una Xbox 360 RGH con disco interno, DashLaunch operativo y Aurora en `Hdd:\Trinity37`. Aurora y DashLaunch se instalan por separado. Guarda una copia de tu configuración de xbGuard antes de sustituirla.

El paquete no requiere modificar la NAND. La firma se probó en ambos modos desde USB en una Xbox 360 RGH. En esta edición para disco interno, el perfil A lee su configuración y escribe el registro en `Hdd:\Trinity37`.

## Cómo funciona

DashLaunch lee `launch.ini` con los campos de plugins vacíos. En el inicio normal, `Inicio.xex` muestra el crédito y abre Aurora. El atajo A ejecuta `PerfilA.xex`, que verifica el archivo `A.ini` y carga los módulos en un orden fijo. El perfil es una referencia cerrada. No se interpreta como un segundo INI completo.

Los dos ejecutables solicitan una notificación de autoría antes de abrir Aurora y esperan dos segundos. La visibilidad del aviso depende de las notificaciones de la consola.

El modo normal mantiene `liveblock` activo. El modo A solicita desactivarlo tras comprobar los módulos. Usa los plugins de depuración solo en una red de confianza. El selector no controla los complementos internos de Aurora ni garantiza acceso a servicios en línea.

## Si algo falla

Consulta `Hdd:\Trinity37\PerfilA.log` tras arrancar con A.

| Registro | Qué revisar |
|---|---|
| No existe | Comprueba que el INI activo sea el del HDD, que el mando esté conectado al encender y que la carpeta permita escritura. |
| ERROR A.ini | Vuelve a copiar A.ini del paquete sin editar. |
| ERROR DashLaunch | Comprueba la versión de DashLaunch y sus funciones disponibles. |
| ERROR Aurora o enlace tr40 | Revisa la ubicación de Aurora y apaga completamente. |
| Ruta o nombre de un módulo | Comprueba ese archivo y sus dependencias. Pudo fallar la carga o la comprobación posterior. |
| ERROR modulo ya presente | Apaga completamente y revisa que ningún otro cargador lo inicie. |
| ERROR liveblock | Los módulos pueden estar en memoria. Apaga y verifica la configuración antes de conectar la red. |

La herramienta usa componentes de [Xenon Forge](https://github.com/landaire/xenon-forge) con su [aviso de licencia MIT](XENON-FORGE-LICENSE.txt). La interfaz de módulos se documenta en [DashLaunch](https://github.com/cOzInABox/dashLaunch/blob/bf02a7effbdeaf301c32280265d604fab2f72032/ReadMe/launch_sysdll_exports.c). Proyecto independiente.
