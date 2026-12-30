#!/usr/bin/env bash
# Reconstruye los dos ejecutables HDD sin reemplazar los publicados.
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
for mode in 0 1 2; do
  usb=0
  name=Inicio
  if [[ $mode == 1 ]]; then name=PerfilA; fi
  if [[ $mode == 2 ]]; then name=PerfilA_USB; usb=1; fi
  compile -DUSB_TEST=$usb -DACTIVE=$((mode != 0)) -fno-exceptions -fno-rtti obj/main.cpp -o "obj/$name.o"
  wine bin/ld.lld.exe -m elf32ppc -z norelro --no-rosegment -T obj/title.x --gc-sections -o "obj/$name.elf" "${objs[@]}" "obj/$name.o"
  wine bin/xex-link.exe "obj/$name.elf" "obj/$name.xex" --manifest obj/xex.toml
  wine bin/xex-link.exe imports "obj/$name.xex" > "obj/$name.imports"
done
for name in Inicio PerfilA; do
  cmp "obj/$name.xex" "$repo/HDD/Trinity37/$name.xex"
done
echo "Los dos XEX coinciden con los publicados."
