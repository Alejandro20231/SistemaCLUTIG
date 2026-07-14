import tempfile
import unittest
from pathlib import Path

from app.socios.consulta_service import ConsultaSociosService
from app.socios.errors import ValidationError
from app.socios.repository import SocioRepository
from app.socios.service import SocioService


class ConsultaSociosServiceTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        repository = SocioRepository(Path(self.temp_dir.name) / "test.db")
        repository.initialize()
        self.gestion_service = SocioService(repository)
        self.consulta_service = ConsultaSociosService(repository)

        self.activo = self.gestion_service.registrar(
            {
                "nombre_comercial": "Empresa Activa",
                "razon_social": "Empresa Activa SA de CV",
                "rfc": "EAC240101AA1",
                "telefono": "4771234567",
                "correo": "activa@demo.mx",
                "estatus": "Activo",
                "fecha_pago": "2026-06-29",
            }
        )
        self.pendiente = self.gestion_service.registrar(
            {
                "nombre_comercial": "Comercial Pendiente",
                "razon_social": "Comercial Pendiente SA de CV",
                "rfc": "CPE240101BB2",
                "telefono": "4777654321",
                "correo": "pendiente@demo.mx",
                "estatus": "Pago pendiente",
                "fecha_pago": "2026-07-10",
            }
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_lista_todos_los_socios(self):
        socios = self.consulta_service.listar_todos()
        self.assertEqual(len(socios), 2)

    def test_busca_socios_por_texto(self):
        socios = self.consulta_service.buscar_por_texto("Activa")
        self.assertEqual(len(socios), 1)
        self.assertEqual(socios[0].id, self.activo.id)

    def test_filtra_socios_por_estatus(self):
        socios = self.consulta_service.filtrar_por_estatus("Pago pendiente")
        self.assertEqual(len(socios), 1)
        self.assertEqual(socios[0].id, self.pendiente.id)

    def test_combina_busqueda_y_filtro(self):
        socios = self.consulta_service.consultar_con_filtros(
            texto="Comercial",
            estatus="Pago pendiente",
        )
        self.assertEqual(len(socios), 1)
        self.assertEqual(socios[0].id, self.pendiente.id)

    def test_rechaza_estatus_invalido(self):
        with self.assertRaises(ValidationError):
            self.consulta_service.filtrar_por_estatus("Suspendido")

    def test_busqueda_sin_resultados_devuelve_lista_vacia(self):
        socios = self.consulta_service.buscar_por_texto("No existe")
        self.assertEqual(socios, [])


if __name__ == "__main__":
    unittest.main()
