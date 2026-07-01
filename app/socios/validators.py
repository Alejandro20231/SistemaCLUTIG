"""Validaciones propias de una empresa socia."""

import re
from datetime import date

from .errors import ValidationError

ESTATUS_PERMITIDOS = ("Activo", "Pago pendiente", "Baja")
ESTATUS_BAJA_LOGICA = ("Pago pendiente", "Baja")

_RFC_PATTERN = re.compile(r"^[A-ZÑ&]{3,4}\d{6}[A-Z0-9]{3}$")
_EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

CAMPOS_REQUERIDOS = (
    "nombre_comercial",
    "razon_social",
    "rfc",
    "telefono",
    "correo",
    "estatus",
    "fecha_pago",
)


def validar_datos_socio(datos: dict) -> dict:
    """Valida y normaliza los datos usados al registrar o editar."""
    errors: dict[str, str] = {}
    normalizados = {
        campo: str(datos.get(campo, "")).strip() for campo in CAMPOS_REQUERIDOS
    }
    normalizados["rfc"] = normalizados["rfc"].upper()

    for campo, valor in normalizados.items():
        if not valor:
            errors[campo] = "Este campo es obligatorio"

    rfc = normalizados["rfc"]
    if rfc and not _RFC_PATTERN.fullmatch(rfc):
        errors["rfc"] = "El RFC debe tener 12 o 13 caracteres y un formato válido"

    correo = normalizados["correo"]
    if correo and not _EMAIL_PATTERN.fullmatch(correo):
        errors["correo"] = "El correo electrónico no tiene un formato válido"

    estatus = normalizados["estatus"]
    if estatus and estatus not in ESTATUS_PERMITIDOS:
        errors["estatus"] = "El estatus debe ser Activo, Pago pendiente o Baja"

    fecha_pago = normalizados["fecha_pago"]
    if fecha_pago:
        try:
            date.fromisoformat(fecha_pago)
        except ValueError:
            errors["fecha_pago"] = "La fecha de pago debe usar el formato AAAA-MM-DD"

    if errors:
        raise ValidationError(errors)
    return normalizados


def validar_estatus_baja(estatus: object) -> str:
    valor = str(estatus or "").strip()
    if valor not in ESTATUS_BAJA_LOGICA:
        raise ValidationError(
            {"estatus": "La baja lógica solo permite Pago pendiente o Baja"}
        )
    return valor

