"""Casos de uso y reglas de negocio de Gestión de Socios."""

from .errors import DuplicateRFCError, SocioNotFoundError, ValidationError
from .repository import SocioRepository
from .validators import validar_datos_socio, validar_estatus_baja


class SocioService:
    def __init__(self, repository: SocioRepository):
        self.repository = repository

    def registrar(self, datos: dict):
        datos_validos = validar_datos_socio(datos)
        if self.repository.exists_rfc(datos_validos["rfc"]):
            raise DuplicateRFCError(datos_validos["rfc"])
        return self.repository.create(datos_validos)

    def consultar(self, socio_id: int):
        socio_id = self._validar_id(socio_id)
        socio = self.repository.get_by_id(socio_id)
        if socio is None:
            raise SocioNotFoundError(socio_id)
        return socio

    def editar(self, socio_id: int, datos: dict):
        socio_id = self._validar_id(socio_id)
        self.consultar(socio_id)
        datos_validos = validar_datos_socio(datos)
        if self.repository.exists_rfc(datos_validos["rfc"], exclude_id=socio_id):
            raise DuplicateRFCError(datos_validos["rfc"])
        socio = self.repository.update(socio_id, datos_validos)
        if socio is None:
            raise SocioNotFoundError(socio_id)
        return socio

    def aplicar_baja_logica(self, socio_id: int, estatus: str = "Baja"):
        socio_id = self._validar_id(socio_id)
        self.consultar(socio_id)
        estatus_valido = validar_estatus_baja(estatus)
        socio = self.repository.update_status(socio_id, estatus_valido)
        if socio is None:
            raise SocioNotFoundError(socio_id)
        return socio

    @staticmethod
    def _validar_id(socio_id: int) -> int:
        if not isinstance(socio_id, int) or isinstance(socio_id, bool) or socio_id <= 0:
            raise ValidationError({"id": "El ID debe ser un número entero positivo"})
        return socio_id

