from app.socios.repository import SocioRepository
from app.socios.service import SocioService

repo = SocioRepository("socios_manual.db")
repo.initialize()
service = SocioService(repo)

datos = {
    "nombre_comercial": "Empresa Demo6",
    "razon_social": "Empresa Demo SA de CV",
    "rfc": "EDE240101AB7",
    "telefono": "4771234567",
    "correo": "contacto@demo.mx",
    "estatus": "Activo",
    "fecha_pago": "2026-06-29",
}
service.consultar(99999)