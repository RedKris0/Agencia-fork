"""Calcula o comprueba la huella SHA-256 de un original sin modificarlo."""

import argparse
import hashlib
import json
import re
from pathlib import Path


def huella_archivo(ruta: Path) -> dict:
    resumen = hashlib.sha256()
    cantidad = 0
    # Las bases oficiales pueden ser grandes: no se cargan completas en memoria.
    with ruta.open("rb") as archivo:
        for bloque in iter(lambda: archivo.read(1024 * 1024), b""):
            resumen.update(bloque)
            cantidad += len(bloque)
    return {"archivo": ruta.name, "bytes": cantidad, "sha256": resumen.hexdigest()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path, help="Original descargado; se lee sin modificarlo.")
    parser.add_argument("--esperado", help="SHA-256 completo registrado en la descarga original.")
    args = parser.parse_args(argv)
    if args.esperado is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.esperado):
        parser.error("La huella esperada debe contener exactamente 64 caracteres hexadecimales.")
    try:
        resultado = huella_archivo(args.archivo)
    except OSError:
        # La ruta local puede contener un nombre personal; no se imprime.
        parser.exit(2, "No se pudo leer el archivo. Revisa que exista y tengas permiso de lectura.\n")
    if args.esperado is not None and resultado["sha256"] != args.esperado.lower():
        parser.exit(1, "La huella no coincide. No uses este archivo para la carga.\n")
    print(json.dumps(resultado, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
