"""Casos de uso de consulta, busqueda y filtros de socios."""

from .errors import ValidationError
from .repository import SocioRepository
from .validators import ESTATUS_PERMITIDOS


class ConsultaSociosService:
    """Permite consultar socios sin modificar la informacion guardada."""

    def __init__(self, repository: SocioRepository):
        self.repository = repository

    def listar_todos(self):
        return self.repository.search()

    def buscar_por_texto(self, texto: str):
        texto = self._validar_texto(texto)
        return self.repository.search(texto=texto)

    def filtrar_por_estatus(self, estatus: str):
        estatus = self._validar_estatus(estatus)
        return self.repository.search(estatus=estatus)

    def consultar_con_filtros(
        self,
        texto: str | None = None,
        estatus: str | None = None,
    ):
        texto_valido = self._validar_texto_opcional(texto)
        estatus_valido = self._validar_estatus_opcional(estatus)
        return self.repository.search(texto=texto_valido, estatus=estatus_valido)

    @staticmethod
    def _validar_texto(texto: str) -> str:
        valor = ConsultaSociosService._validar_texto_opcional(texto)
        if not valor:
            raise ValidationError({"texto": "El texto de busqueda es obligatorio"})
        return valor

    @staticmethod
    def _validar_texto_opcional(texto: str | None) -> str | None:
        if texto is None:
            return None
        if not isinstance(texto, str):
            raise ValidationError({"texto": "El texto de busqueda debe ser texto"})
        valor = texto.strip()
        return valor or None

    @staticmethod
    def _validar_estatus(estatus: str) -> str:
        valor = ConsultaSociosService._validar_estatus_opcional(estatus)
        if not valor:
            raise ValidationError({"estatus": "El estatus es obligatorio"})
        return valor

    @staticmethod
    def _validar_estatus_opcional(estatus: str | None) -> str | None:
        if estatus is None:
            return None
        if not isinstance(estatus, str):
            raise ValidationError({"estatus": "El estatus debe ser texto"})
        valor = estatus.strip()
        if not valor:
            return None
        if valor not in ESTATUS_PERMITIDOS:
            raise ValidationError(
                {"estatus": "El estatus debe ser Activo, Pago pendiente o Baja"}
            )
        return valor
