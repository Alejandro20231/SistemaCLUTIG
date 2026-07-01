"""Entidades de datos del módulo de socios."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Socio:
    nombre_comercial: str
    razon_social: str
    rfc: str
    telefono: str
    correo: str
    estatus: str
    fecha_pago: str
    id: int | None = None
    creado_en: str | None = None
    actualizado_en: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)

