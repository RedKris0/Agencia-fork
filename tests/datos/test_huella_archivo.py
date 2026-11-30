"""Integridad de originales: identidad, alteraci�n y fallos del comando."""

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "datos"))
from huella_archivo import huella_archivo, main  # noqa: E402


class PruebasHuellaArchivo(unittest.TestCase):
    def setUp(self):
        self.temporal = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporal.cleanup)
        self.ruta = Path(self.temporal.name) / "original.bin"
        self.ruta.write_bytes(b"abc")

    def ejecutar(self, *argumentos):
        salida, error = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(error):
            try:
                codigo = main(list(argumentos))
            except SystemExit as excepcion:
                codigo = excepcion.code
        return codigo, salida.getvalue(), error.getvalue()

    def test_vector_conocido_y_original_intacto(self):
        antes = self.ruta.stat().st_mtime_ns
        self.assertEqual(huella_archivo(self.ruta), {
            "archivo": "original.bin", "bytes": 3,
            "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        })
        self.assertEqual(self.ruta.read_bytes(), b"abc")
        self.assertEqual(self.ruta.stat().st_mtime_ns, antes)

    def test_archivo_vacio(self):
        self.ruta.write_bytes(b"")
        self.assertEqual(huella_archivo(self.ruta)["sha256"], hashlib.sha256(b"").hexdigest())
        self.assertEqual(huella_archivo(self.ruta)["bytes"], 0)

    def test_binario_de_varios_bloques(self):
        contenido = bytes(range(256)) * 8193
        self.ruta.write_bytes(contenido)
        self.assertEqual(huella_archivo(self.ruta)["sha256"], hashlib.sha256(contenido).hexdigest())
        self.assertEqual(huella_archivo(self.ruta)["bytes"], len(contenido))

    def test_comando_acepta_mayusculas_y_no_expone_la_ruta(self):
        esperado = huella_archivo(self.ruta)["sha256"].upper()
        codigo, salida, error = self.ejecutar(str(self.ruta), "--esperado", esperado)
        self.assertEqual(codigo, 0)
        self.assertEqual(json.loads(salida)["archivo"], "original.bin")
        self.assertNotIn(str(self.ruta.parent), salida)
        self.assertEqual(error, "")

    def test_un_byte_alterado_rechaza_la_carga_sin_salida_de_exito(self):
        esperado = huella_archivo(self.ruta)["sha256"]
        self.ruta.write_bytes(b"abd")
        codigo, salida, error = self.ejecutar(str(self.ruta), "--esperado", esperado)
        self.assertEqual(codigo, 1)
        self.assertEqual(salida, "")
        self.assertIn("No uses este archivo", error)

    def test_rechaza_huellas_abreviadas_y_no_hexadecimales(self):
        for huella in ("cb272c0b.f42d4b355", "g" * 64, "", "a" * 63):
            with self.subTest(huella=huella):
                codigo, salida, _ = self.ejecutar(str(self.ruta), "--esperado", huella)
                self.assertEqual(codigo, 2)
                self.assertEqual(salida, "")

    def test_archivo_ausente_o_directorio_no_expone_rutas(self):
        for ruta in (self.ruta.parent / "ausente", self.ruta.parent):
            with self.subTest(ruta=ruta):
                codigo, salida, error = self.ejecutar(str(ruta))
                self.assertEqual(codigo, 2)
                self.assertEqual(salida, "")
                self.assertNotIn(str(ruta), error)


if __name__ == "__main__":
    unittest.main()
