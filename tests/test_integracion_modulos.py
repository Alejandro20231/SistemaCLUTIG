import tempfile
import unittest
from pathlib import Path

from app.socios.consulta_service import ConsultaSociosService
from app.socios.repository import SocioRepository
from app.socios.service import SocioService


class IntegracionModulosTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        repository = SocioRepository(Path(self.temp_dir.name) / "test.db")
        repository.initialize()
        self.gestion_service = SocioService(repository)
        self.consulta_service = ConsultaSociosService(repository)
        self.datos = {
            "nombre_comercial": "Socio Integracion",
            "razon_social": "Socio Integracion SA de CV",
            "rfc": "SIN240101AA1",
            "telefono": "4771234567",
            "correo": "contacto@integracion.mx",
            "estatus": "Activo",
            "fecha_pago": "2026-07-01",
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_flujo_minimo_entre_gestion_y_consulta(self):
        creado = self.gestion_service.registrar(self.datos)

        listados = self.consulta_service.listar_todos()
        self.assertIn(creado.id, [socio.id for socio in listados])

        encontrados = self.consulta_service.buscar_por_texto("SIN240101AA1")
        self.assertEqual(encontrados[0].id, creado.id)

        activos = self.consulta_service.filtrar_por_estatus("Activo")
        self.assertIn(creado.id, [socio.id for socio in activos])

        editado = self.gestion_service.editar(
            creado.id,
            {
                **self.datos,
                "telefono": "4770000000",
                "correo": "editado@integracion.mx",
            },
        )
        encontrados = self.consulta_service.buscar_por_texto("editado")
        self.assertEqual(encontrados[0].telefono, editado.telefono)

        baja = self.gestion_service.aplicar_baja_logica(creado.id, "Baja")
        bajas = self.consulta_service.filtrar_por_estatus("Baja")
        self.assertEqual(baja.estatus, "Baja")
        self.assertIn(creado.id, [socio.id for socio in bajas])


if __name__ == "__main__":
    unittest.main()
