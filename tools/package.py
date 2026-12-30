"""Comprueba la distribución HDD y empaqueta solo los archivos públicos."""
import argparse
import configparser
import hashlib
import zipfile
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--plugins", type=Path, help="Carpeta con los cuatro XEX y xbGuard/Configuration.bin")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
out = root / "dist"
out.mkdir(exist_ok=True)
archive = out / "Trinity-4.1.0-beta.1-HDD.zip"
files = ["HDD/launch.ini", "HDD/Trinity37/A.ini", "HDD/Trinity37/PerfilA.xex",
         "HDD/Trinity37/Inicio.xex", "CREDITOS.txt", "MANUAL.md", "XENON-FORGE-LICENSE.txt"]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def parse(name):
    cfg = configparser.ConfigParser(interpolation=None)
    cfg.read(root / name, encoding="ascii")
    return cfg


normal, profile = map(parse, files[:2])
check(set(normal["Paths"]) == {"default", "but_a"}, "Solo se admite el atajo A")
check("Paths" not in profile, "A.ini no debe incluir atajos")
check(normal["Paths"]["Default"] == r"Hdd:\Trinity37\Inicio.xex", "Ruta de inicio")
check(normal["Paths"]["BUT_A"] == r"Hdd:\Trinity37\PerfilA.xex", "Botón A")
check(normal.getboolean("Settings", "liveblock"), "liveblock normal")
check(not profile.getboolean("Settings", "liveblock"), "liveblock A")
plugin_hashes = {
    "xbdm.xex": "94a9b2ac546e77d81227bf91d69d386e8018e50a9ae49b390b044cccf0f083b1",
    "xbGuard.xex": "2aa9d1957e8d93ebc1ee94e587c3f12375b9ed244e047225f52a20e246e71080",
    "JRPC2.xex": "b8e28591711e946966b5f7ff5d5a242bf50746c0e60466d8a2e55ce671651959",
    "RPC.xex": "84bc49f05262a28fc195ae77b3bf6476dd87202cbcd2cc6266b3e32e03155a21",
}
plugins = [*plugin_hashes, ""]
for i, name in enumerate(plugins, 1):
    key = f"plugin{i}"
    check(normal["Plugins"][key] == "", key)
    check(profile["Plugins"][key] == ("Hdd:\\" + name if name else ""), key)
check(digest(root / files[1]) == "1165d26ce599d7632f2bad5b41f025743e68ea798191e73f596c23592b8ae7fd",
      "A.ini difiere del perfil integrado")
check(digest(root / files[2]) == "709d0346bfc89d1937b18da7bc51fd23690d7f8abade9739e9e1a755aee258a3",
      "PerfilA.xex no coincide con el de esta versión")
check((root / files[1]).read_bytes() in (root / files[2]).read_bytes(), "Perfil integrado incorrecto")
check(digest(root / files[3]) == "797a896d42da5ac32d6bd6383953e00dc21fe694ca0bfff25143446de2304758",
      "Inicio.xex no coincide con el de esta versión")
credit = "Trinity · Creado por W1lm3rf".encode("utf-16-be") + bytes(2)
for name in files[2:4]:
    binary = (root / name).read_bytes()
    check(credit in binary and b"tr40:\\Aurora.xex" in binary, name)
    for plugin in plugins[:-1]:
        check((plugin.encode() in binary) == name.endswith("PerfilA.xex"), plugin)
# Incluir solo los archivos identificados por su contenido.
payload = {name: (root / name).read_bytes() for name in files}
for name, expected in plugin_hashes.items():
    path = (args.plugins or root / "HDD") / name
    check(path.is_file(), f"Falta {name}. Indica su carpeta con --plugins.")
    data = path.read_bytes()
    check(data.startswith(b"XEX2") and hashlib.sha256(data).hexdigest() == expected,
          f"El archivo {name} no coincide con la versión de referencia")
    payload[f"HDD/{name}"] = data

config_name = "xbGuard/Configuration.bin"
config_path = (args.plugins or root / "HDD") / config_name
check(config_path.is_file(), f"Falta {config_name}")
config_data = config_path.read_bytes()
check(hashlib.sha256(config_data).hexdigest() ==
      "d2ecb5f4744d5f9b783b680e5c936c06a406063724a01d3269af0c9a5d338092",
      "Configuration.bin no coincide con la configuración de distribución")
payload[f"HDD/{config_name}"] = config_data

with zipfile.ZipFile(archive, "w") as z:
    for name in payload:
        info = zipfile.ZipInfo(name)
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        z.writestr(info, payload[name], compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(archive) as z:
    check(z.namelist() == list(payload) and z.testzip() is None, "ZIP incorrecto")
    for name in payload:
        check(z.read(name) == payload[name], name)
checksum = digest(archive) + "  " + archive.name + "\n"
(out / "SHA256SUMS.txt").write_bytes(checksum.encode("ascii"))
print(checksum, end="")
