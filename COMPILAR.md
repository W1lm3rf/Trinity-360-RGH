# Compilación de la versión HDD

Para instalar el paquete no necesitas compilar. Para reproducir los ejecutables se usaron Ubuntu, Wine 10, Python 3, Bash, Clang 23.1.5 y las herramientas de [Xenon Forge](https://github.com/landaire/xenon-forge), con xbox360-sys 0.3.0. No se incluye el entorno de compilación.

Prepara un directorio de trabajo independiente con la siguiente estructura, a partir de las herramientas de Xenon Forge para Windows x86-64.

- `src/` con los fuentes del SDK y `crates/xbox360-sys/thunks`
- `bin/clang++.exe`, `bin/ld.lld.exe` y `bin/xex-link.exe`
- `lib/clang/23/include/` con los encabezados de Clang

Desde la raíz del repositorio ejecuta

```bash
bash tools/build.sh /ruta/al/entorno
python3 tools/package.py --plugins /ruta/al/ZIP-extraido/HDD
```

El primer comando escribe en el subdirectorio obj del entorno. Genera el perfil integrado a partir de A.ini, compila para PowerPC, enlaza el ELF, genera los dos XEX y los compara con los binarios publicados. También genera PerfilA_USB.xex para pruebas desde una memoria USB. El segundo lee los cuatro plugins y `xbGuard/Configuration.bin` del ZIP de la versión, comprueba sus sumas SHA-256 y crea el paquete en dist. Se excluyen los demás archivos de la carpeta. No modifica la consola.

Las rutas y el orden de carga están definidos en src/main.cpp. Cambiar la ubicación de Aurora requiere ajustar tanto el código como launch.ini. Si cambias las dependencias, actualiza también A.ini, las comprobaciones y el manual. Una compilación distinta requiere nuevas pruebas en consola.
