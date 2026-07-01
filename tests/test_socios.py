import tempfile
import unittest
from pathlib import Path

from app.socios.errors import DuplicateRFCError, SocioNotFoundError, ValidationError
from app.socios.repository import SocioRepository
from app.socios.service import SocioService


class SocioServiceTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        repository = SocioRepository(Path(self.temp_dir.name) / "test.db")
        repository.initialize()
        self.service = SocioService(repository)
        self.datos = {
            "nombre_comercial": "Empresa Demo",
            "razon_social": "Empresa Demo SA de CV",
            "rfc": "EDE240101AB1",
            "telefono": "4771234567",
            "correo": "contacto@demo.mx",
            "estatus": "Activo",
            "fecha_pago": "2026-06-29",
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_registra_y_consulta_socio(self):
        creado = self.service.registrar(self.datos)
        consultado = self.service.consultar(creado.id)
        self.assertEqual(consultado.rfc, "EDE240101AB1")
        self.assertEqual(consultado.estatus, "Activo")

    def test_rechaza_rfc_duplicado(self):
        self.service.registrar(self.datos)
        with self.assertRaises(DuplicateRFCError):
            self.service.registrar({**self.datos, "nombre_comercial": "Otra"})

    def test_rechaza_campos_invalidos(self):
        with self.assertRaises(ValidationError) as context:
            self.service.registrar({})
        self.assertIn("rfc", context.exception.errors)

    def test_edita_socio(self):
        creado = self.service.registrar(self.datos)
        editado = self.service.editar(
            creado.id, {**self.datos, "telefono": "4779999999"}
        )
        self.assertEqual(editado.telefono, "4779999999")

    def test_aplica_baja_logica_sin_eliminar(self):
        creado = self.service.registrar(self.datos)
        actualizado = self.service.aplicar_baja_logica(creado.id, "Baja")
        self.assertEqual(actualizado.estatus, "Baja")
        self.assertEqual(self.service.consultar(creado.id).id, creado.id)

    def test_baja_logica_rechaza_estatus_no_permitido(self):
        creado = self.service.registrar(self.datos)
        with self.assertRaises(ValidationError):
            self.service.aplicar_baja_logica(creado.id, "Activo")

    def test_reporta_socio_inexistente(self):
        with self.assertRaises(SocioNotFoundError):
            self.service.consultar(999)


if __name__ == "__main__":
    unittest.main()

