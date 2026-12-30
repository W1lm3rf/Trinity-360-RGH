# Trinity 4.0.1 HDD · Instalación rápida

Para Xbox 360 RGH con DashLaunch operativo, disco duro interno y Aurora. La carpeta `HDD` del paquete representa la raíz del disco interno, que algunos exploradores muestran como `Hdd1:`. **No crees una carpeta llamada HDD dentro del disco.**

**Si actualizas desde 4.0.0**, reemplaza juntos `Trinity37/PerfilA.xex` y `Trinity37/A.ini`. Después sustituye `launch.ini` en la raíz. No mezcles versiones. El perfil nuevo está integrado en el ejecutable y solo el botón A tiene un atajo.

## 1. Antes de copiar

Guarda fuera de la consola tu `launch.ini` original y cualquier archivo del mismo nombre que vayas a reemplazar. Ten a mano una memoria USB con una configuración de recuperación que ya hayas probado. Trabaja sin conexión a la red.

## 2. Dónde va cada archivo

| Archivo de origen | Destino en la consola |
|---|---|
| Tu instalación completa de Aurora | `Hdd:\Trinity37\Aurora.xex` junto a sus carpetas |
| Tu copia de xbdm.xex | `Hdd:\xbdm.xex` |
| Tu copia de xbGuard.xex | `Hdd:\xbGuard.xex` |
| Tu copia de JRPC2.xex | `Hdd:\JRPC2.xex` |
| Tu copia de RPC.xex | `Hdd:\RPC.xex` |
| `HDD/Trinity37/PerfilA.xex` | `Hdd:\Trinity37\PerfilA.xex` |
| `HDD/Trinity37/A.ini` | `Hdd:\Trinity37\A.ini` |
| `HDD/launch.ini` | `Hdd:\launch.ini` **al final** |

Usa el explorador de archivos de la consola o una herramienta compatible con FATX. Si Aurora ya está en Trinity37, añade solo los dos archivos nuevos. Conserva las carpetas y los ajustes de tus plugins. **No edites A.ini** ni guardes las rutas de los plugins en el INI de la raíz.

## 3. Prueba los dos arranques

1. Retira las memorias USB y enciende sin pulsar botones. Debe abrirse Aurora sin los cuatro plugins de DashLaunch.
2. Apaga por completo. Enciende manteniendo **A** desde el principio. El cargador debe abrir Aurora después de cargar los cuatro módulos. Este modo solicita desactivar `liveblock`. Mantén la red desconectada durante las pruebas.
3. Comprueba `Hdd:\Trinity37\PerfilA.log`. El mensaje esperado es `ACTIVO OK: 4 modulos presentes antes de Aurora`. El arranque normal no borra el registro anterior.

**Para volver al modo normal**, apaga completamente y enciende sin A. Si falla la carga, apaga antes de reintentar. Para desinstalar, restaura tu `launch.ini` original en la raíz usando el explorador o la USB de recuperación. Después retira únicamente los archivos de Trinity que añadiste.
