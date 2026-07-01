CREATE TABLE IF NOT EXISTS socios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_comercial TEXT NOT NULL,
    razon_social TEXT NOT NULL,
    rfc TEXT NOT NULL COLLATE NOCASE UNIQUE,
    telefono TEXT NOT NULL,
    correo TEXT NOT NULL,
    estatus TEXT NOT NULL
        CHECK (estatus IN ('Activo', 'Pago pendiente', 'Baja')),
    fecha_pago TEXT NOT NULL,
    creado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

