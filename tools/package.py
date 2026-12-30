"""Comprueba la distribución HDD y empaqueta solo los archivos públicos."""
import configparser
import hashlib
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
out = root / "dist"
out.mkdir(exist_ok=True)
archive = out / "Trinity-4.0.2-HDD.zip"
files = ["HDD/launch.ini", "HDD/Trinity37/A.ini", "HDD/Trinity37/PerfilA.xex",
         "MANUAL.md", "XENON-FORGE-LICENSE.txt"]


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
check(normal["Paths"]["Default"] == r"Hdd:\Trinity37\Aurora.xex", "Ruta de Aurora")
check(normal["Paths"]["BUT_A"] == r"Hdd:\Trinity37\PerfilA.xex", "Botón A")
check(normal.getboolean("Settings", "liveblock"), "liveblock normal")
check(not profile.getboolean("Settings", "liveblock"), "liveblock A")
plugins = ["xbdm.xex", "xbGuard.xex", "JRPC2.xex", "RPC.xex", ""]
for i, name in enumerate(plugins, 1):
    key = f"plugin{i}"
    check(normal["Plugins"][key] == "", key)
    check(profile["Plugins"][key] == ("Hdd:\\" + name if name else ""), key)
check(digest(root / files[1]) == "1165d26ce599d7632f2bad5b41f025743e68ea798191e73f596c23592b8ae7fd",
      "A.ini difiere del perfil integrado")
check(digest(root / files[2]) == "f88bf2e013859cf9126f26826187892dab582a90f19861bbd50472e393aaf820",
      "El XEX difiere de la compilación 4.0.1")
check((root / files[1]).read_bytes() in (root / files[2]).read_bytes(), "Perfil integrado incorrecto")
with zipfile.ZipFile(archive, "w") as z:
    for name in files:
        info = zipfile.ZipInfo(name)
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        z.writestr(info, (root / name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(archive) as z:
    check(z.namelist() == files and z.testzip() is None, "ZIP incorrecto")
    for name in files:
        check(z.read(name) == (root / name).read_bytes(), name)
checksum = digest(archive) + "  " + archive.name + "\n"
(out / "SHA256SUMS.txt").write_bytes(checksum.encode("ascii"))
print(checksum, end="")
