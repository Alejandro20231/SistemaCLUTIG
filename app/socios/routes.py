"""Rutas Flask limitadas a los casos de uso de Gestión de Socios."""

from flask import Blueprint, jsonify, request

from .errors import (
    DuplicateRFCError,
    PersistenceError,
    SocioNotFoundError,
    ValidationError,
)
from .service import SocioService


def create_blueprint(service: SocioService) -> Blueprint:
    blueprint = Blueprint("socios", __name__, url_prefix="/socios")

    @blueprint.post("")
    def registrar():
        socio = service.registrar(request.get_json(silent=True) or {})
        return jsonify(socio.to_dict()), 201

    @blueprint.get("/<int:socio_id>")
    def consultar(socio_id: int):
        return jsonify(service.consultar(socio_id).to_dict())

    @blueprint.put("/<int:socio_id>")
    def editar(socio_id: int):
        socio = service.editar(socio_id, request.get_json(silent=True) or {})
        return jsonify(socio.to_dict())

    @blueprint.patch("/<int:socio_id>/estatus")
    def aplicar_baja_logica(socio_id: int):
        datos = request.get_json(silent=True) or {}
        socio = service.aplicar_baja_logica(socio_id, datos.get("estatus", "Baja"))
        return jsonify(socio.to_dict())

    @blueprint.errorhandler(ValidationError)
    def validation_error(error):
        return jsonify(error=str(error), detalles=error.errors), 400

    @blueprint.errorhandler(SocioNotFoundError)
    def not_found(error):
        return jsonify(error=str(error)), 404

    @blueprint.errorhandler(DuplicateRFCError)
    def duplicate_rfc(error):
        return jsonify(error=str(error)), 409

    @blueprint.errorhandler(PersistenceError)
    def persistence_error(error):
        return jsonify(error=str(error)), 500

    return blueprint

