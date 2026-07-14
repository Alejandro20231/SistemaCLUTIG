"""Acceso SQLite del módulo; no contiene reglas de negocio."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from .errors import DuplicateRFCError, PersistenceError
from .models import Socio


class SocioRepository:
    def __init__(self, database_path: str | Path):
        self.database_path = str(database_path)

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def initialize(self) -> None:
        schema_path = Path(__file__).with_name("schema.sql")
        try:
            with self._connect() as connection:
                connection.executescript(schema_path.read_text(encoding="utf-8"))
        except (OSError, sqlite3.Error) as exc:
            raise PersistenceError("No fue posible inicializar la base de datos") from exc

    def create(self, datos: dict) -> Socio:
        sql = """
            INSERT INTO socios
                (nombre_comercial, razon_social, rfc, telefono, correo,
                 estatus, fecha_pago)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        values = tuple(datos[campo] for campo in (
            "nombre_comercial", "razon_social", "rfc", "telefono",
            "correo", "estatus", "fecha_pago"
        ))
        try:
            with self._connect() as connection:
                cursor = connection.execute(sql, values)
                socio_id = cursor.lastrowid
            return self.get_by_id(socio_id)
        except sqlite3.IntegrityError as exc:
            if "socios.rfc" in str(exc):
                raise DuplicateRFCError(datos["rfc"]) from exc
            raise PersistenceError("No fue posible guardar el socio") from exc
        except sqlite3.Error as exc:
            raise PersistenceError("No fue posible guardar el socio") from exc

    def get_by_id(self, socio_id: int) -> Socio | None:
        try:
            with self._connect() as connection:
                row = connection.execute(
                    "SELECT * FROM socios WHERE id = ?", (socio_id,)
                ).fetchone()
            return self._to_model(row) if row else None
        except sqlite3.Error as exc:
            raise PersistenceError("No fue posible consultar el socio") from exc

    def search(self, texto: str | None = None, estatus: str | None = None) -> list[Socio]:
        sql = "SELECT * FROM socios"
        conditions: list[str] = []
        parameters: list[str] = []

        if texto:
            conditions.append(
                """
                (
                    nombre_comercial LIKE ?
                    OR razon_social LIKE ?
                    OR rfc LIKE ?
                    OR correo LIKE ?
                )
                """
            )
            texto_busqueda = f"%{texto}%"
            parameters.extend([texto_busqueda] * 4)

        if estatus:
            conditions.append("estatus = ?")
            parameters.append(estatus)

        if conditions:
            sql += " WHERE " + " AND ".join(conditions)

        sql += " ORDER BY nombre_comercial ASC"

        try:
            with self._connect() as connection:
                rows = connection.execute(sql, tuple(parameters)).fetchall()
            return [self._to_model(row) for row in rows]
        except sqlite3.Error as exc:
            raise PersistenceError("No fue posible consultar los socios") from exc

    def exists_rfc(self, rfc: str, exclude_id: int | None = None) -> bool:
        sql = "SELECT 1 FROM socios WHERE rfc = ?"
        parameters: tuple = (rfc,)
        if exclude_id is not None:
            sql += " AND id <> ?"
            parameters = (rfc, exclude_id)
        try:
            with self._connect() as connection:
                return connection.execute(sql, parameters).fetchone() is not None
        except sqlite3.Error as exc:
            raise PersistenceError("No fue posible verificar el RFC") from exc

    def update(self, socio_id: int, datos: dict) -> Socio | None:
        sql = """
            UPDATE socios
               SET nombre_comercial = ?, razon_social = ?, rfc = ?,
                   telefono = ?, correo = ?, estatus = ?, fecha_pago = ?,
                   actualizado_en = CURRENT_TIMESTAMP
             WHERE id = ?
        """
        values = tuple(datos[campo] for campo in (
            "nombre_comercial", "razon_social", "rfc", "telefono",
            "correo", "estatus", "fecha_pago"
        )) + (socio_id,)
        try:
            with self._connect() as connection:
                cursor = connection.execute(sql, values)
            return self.get_by_id(socio_id) if cursor.rowcount else None
        except sqlite3.IntegrityError as exc:
            if "socios.rfc" in str(exc):
                raise DuplicateRFCError(datos["rfc"]) from exc
            raise PersistenceError("No fue posible actualizar el socio") from exc
        except sqlite3.Error as exc:
            raise PersistenceError("No fue posible actualizar el socio") from exc

    def update_status(self, socio_id: int, estatus: str) -> Socio | None:
        try:
            with self._connect() as connection:
                cursor = connection.execute(
                    """
                    UPDATE socios
                       SET estatus = ?, actualizado_en = CURRENT_TIMESTAMP
                     WHERE id = ?
                    """,
                    (estatus, socio_id),
                )
            return self.get_by_id(socio_id) if cursor.rowcount else None
        except sqlite3.Error as exc:
            raise PersistenceError("No fue posible cambiar el estatus del socio") from exc

    @staticmethod
    def _to_model(row: sqlite3.Row) -> Socio:
        return Socio(**dict(row))
