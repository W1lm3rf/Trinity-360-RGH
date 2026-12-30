# Trinity 4.0.1 HDD para Xbox 360 RGH

Elige cómo abrir Aurora desde el disco interno, sin cambiar el INI a mano en cada arranque.

| Al encender | Resultado |
|---|---|
| Sin pulsar botones | Aurora con las cinco entradas de plugins de DashLaunch vacías |
| Manteniendo **A** | Carga xbdm, xbGuard, JRPC2 y RPC, comprueba que estén presentes y abre Aurora |

[**Descargar Trinity 4.0.1 HDD (.zip)**](https://github.com/W1lm3rf/Trinity-360-RGH/releases/download/v4.0.1/Trinity-4.0.1-HDD.zip) · **[Manual de instalación y rutas](MANUAL.md)** · [Archivos para el disco](HDD/) · [Compilación](COMPILAR.md)

## Compatibilidad

Para Xbox 360 RGH con disco interno. Requiere DashLaunch con las funciones de carga de módulos y cambio de opciones disponibles, Aurora en `Hdd:\Trinity37` y las cuatro dependencias del manual. Cada usuario aporta Aurora, los complementos y sus configuraciones. No requiere instalar nada en la NAND.

Trinity solo asigna el botón **A**. La versión 4.0.0 se probó en consola. La 4.0.1 elimina los demás atajos y se ha verificado por compilación y revisión del paquete. Falta la prueba física de esta revisión.

## Cómo funciona

DashLaunch lee `launch.ini` con los campos de plugins vacíos. El atajo A ejecuta `PerfilA.xex`, que verifica el archivo `A.ini` y carga los módulos en un orden fijo. El perfil es una referencia cerrada. No se interpreta como un segundo INI completo.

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
