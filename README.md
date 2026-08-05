# SistemaCLUTIG

SistemaCLUTIG es una utileria desarrollada con una estructura modular para gestionar socios de CLUTIG. El proyecto utiliza persistencia con SQLite para conservar la informacion de las empresas socias y permitir 
operaciones de registro, consulta, busqueda, filtro, edicion y baja logica.

## Configuración y Entorno Virtual

Para aislar las dependencias del proyecto y evitar subir archivos innecesarios al repositorio, es **necesario utilizar un entorno virtual**.

**Crear el entorno virtual** (desde la raíz del proyecto):
   ```powershell
   python -m venv env

### 1. Gestion de Socios

Este modulo permite administrar la informacion principal de los socios.

Funcionalidades:

- Registrar socios.
- Consultar un socio por ID.
- Editar informacion de un socio.
- Aplicar baja logica sin eliminar el registro.
- Validar RFC, correo, fecha, estatus y campos obligatorios.
- Manejar errores como RFC duplicado, socio inexistente y datos invalidos.

Archivos principales:

- `app/socios/service.py`
- `app/socios/validators.py`
- `app/socios/errors.py`
- `app/socios/models.py`
- `app/socios/repository.py`

### 2. Consulta, busqueda y filtro de socios

Este modulo permite recuperar la informacion previamente guardada en la base de datos.

Funcionalidades:

- Listar todos los socios.
- Buscar socios por nombre comercial, razon social, RFC o correo.
- Filtrar socios por estatus.
- Combinar busqueda por texto con filtro por estatus.

Archivos principales:

- `app/socios/consulta_service.py`
- `app/socios/repository.py`

## Persistencia

El proyecto utiliza SQLite como base de datos local.

La estructura de la tabla se encuentra en:

```text
app/socios/schema.sql
```

Tabla principal:

```text
socios
```

Campos principales:

- `id`
- `nombre_comercial`
- `razon_social`
- `rfc`
- `telefono`
- `correo`
- `estatus`
- `fecha_pago`
- `creado_en`
- `actualizado_en`

Para pruebas manuales se utiliza el archivo:

```text
socios_manual.db
```

## Estructura principal del proyecto

```text
SistemaCLUTIG/
+-- app/
|   +-- __init__.py
|   +-- socios/
|       +-- __init__.py
|       +-- consulta_service.py
|       +-- errors.py
|       +-- models.py
|       +-- repository.py
|       +-- routes.py
|       +-- schema.sql
|       +-- service.py
|       +-- validators.py
+-- tests/
|   +-- __init__.py
|   +-- test_consulta_socios.py
|   +-- test_integracion_modulos.py
|   +-- test_socios.py
+-- pruebas.py
+-- requirements.txt
+-- socios_manual.db
+-- README.md
```

## Requerimientos cubiertos

El avance actual cubre los siguientes requerimientos:

| Requerimiento | Estado |
| --- | --- |
| RF-02 Registrar empresas socias | Implementado |
| RF-03 Visualizar datos de socios | Implementado a nivel de consulta/listado |
| RF-04 Modificar informacion de socios | Implementado |
| RF-05 Buscar socios por nombre o RFC | Implementado |
| RF-06 Filtrar socios por estatus | Implementado |
| RF-07 Baja logica de socios | Implementado |
| RF-08 Evitar RFC duplicado | Implementado |
| RF-09 Mostrar estatus del socio | Parcial, disponible como dato pero sin interfaz visual |

## Como ejecutar las pruebas automatizadas

Desde la raiz del proyecto:

```powershell
.\env\Scripts\python.exe -m unittest discover -v
```

Resultado esperado:

```text
Ran 14 tests
OK
```

## Como ejecutar la prueba manual de integracion

Desde la raiz del proyecto:

```powershell
.\env\Scripts\python.exe pruebas.py
```

Esta prueba demuestra el flujo integrado entre los dos modulos implementados:

1. Registrar o actualizar socios demo.
2. Listar socios registrados.
3. Buscar socios por texto.
4. Filtrar socios por estatus.
5. Editar un socio.
6. Verificar la edicion desde consulta.
7. Aplicar baja logica.
8. Verificar la baja filtrando por estatus.
9. Mostrar un error controlado con estatus invalido.

Entradas sugeridas durante la prueba:

```text
Integracion
Activo
```

## Integracion de modulos

Los modulos no se mezclan en un solo archivo. La integracion consiste en que ambos trabajan sobre el mismo repositorio y la misma base SQLite.

```text
Gestion de Socios
        |
        v
SocioRepository + SQLite
        |
        v
Consulta, busqueda y filtro de socios
```

Esto permite que un socio registrado, editado o dado de baja desde Gestion de Socios pueda consultarse, buscarse o filtrarse desde el modulo de Consulta.

## Pendientes declarados

- Implementar autenticacion de usuarios.
- Crear una interfaz web completa.
- Agregar rutas Flask para listar, buscar y filtrar socios.
- Probar endpoints HTTP.
- Implementar auditoria de acciones.
- Implementar exportacion CSV.
- Agregar estatus visual con colores en interfaz.
- Implementar manejo de logotipo.
- Mejorar validaciones para entradas no esperadas, como `None` o tipos incorrectos.
- Definir si `socios_manual.db` se conservara solo como evidencia o se excluira del repositorio.

## Dependencias

Las dependencias del proyecto se encuentran en:

```text
requirements.txt
```

Actualmente se utiliza:

```text
Flask>=3.0,<4.0
```
