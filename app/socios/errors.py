"""Errores controlados del módulo de socios."""


class SocioError(Exception):
    """Error base del módulo."""


class ValidationError(SocioError):
    def __init__(self, errors: dict[str, str]):
        super().__init__("Los datos del socio no son válidos")
        self.errors = errors


class SocioNotFoundError(SocioError):
    def __init__(self, socio_id: int):
        super().__init__(f"No existe un socio con ID {socio_id}")


class DuplicateRFCError(SocioError):
    def __init__(self, rfc: str):
        super().__init__(f"Ya existe un socio con el RFC {rfc}")


class PersistenceError(SocioError):
    """Indica un fallo controlado al acceder a la base de datos."""

