#!/usr/bin/env bash
# Reconstruye solo el cargador HDD. No reemplaza el XEX distribuido.
set -euo pipefail
cd "$(dirname "$0")/.."
repo=$PWD
cd "${1:?Indica el directorio de herramientas de Xenon Forge preparado}"
export WINEPREFIX="${WINEPREFIX:-$PWD/wine}" WINEDEBUG=-all
mkdir -p obj
cp "$repo"/src/{main.cpp,call.S,xex.toml} obj/
python3 - "$repo/HDD/Trinity37/A.ini" <<'END'
import sys
from pathlib import Path
ini = Path(sys.argv[1]).read_bytes().replace(b'\r\n', b'\n')
Path('obj/profile.inc').write_text(','.join(map(str, ini)))
END
compile() {
  wine bin/clang++.exe --driver-mode=gcc --target=powerpc-unknown-none-eabi -Isrc/sdk/include -Isrc/sdk/libc/include -fno-builtin -O2 -ffunction-sections -fdata-sections -ffreestanding -c "$@"
}
objs=()
for f in src/sdk/libc/{memset,memcpy}.c src/sdk/crt/{title.S,main.c} src/crates/xbox360-sys/thunks/ppc32.S obj/call.S; do
  o=obj/${f##*/}.o
  compile "$f" -o "$o"
  objs+=("$o")
done
wine bin/xex-link.exe link-script obj/title.x --manifest obj/xex.toml
compile -DACTIVE=1 -DUSB_TEST=0 -fno-exceptions -fno-rtti obj/main.cpp -o obj/profile.o
wine bin/ld.lld.exe -m elf32ppc -z norelro --no-rosegment -T obj/title.x --gc-sections -o obj/title1.elf "${objs[@]}" obj/profile.o
wine bin/xex-link.exe obj/title1.elf obj/PerfilA1.xex --manifest obj/xex.toml
wine bin/xex-link.exe imports obj/PerfilA1.xex
cmp obj/PerfilA1.xex "$repo/HDD/Trinity37/PerfilA.xex"
echo "El XEX compilado coincide con el publicado."
