from app.socios.consulta_service import ConsultaSociosService
from app.socios.errors import ValidationError
from app.socios.repository import SocioRepository
from app.socios.service import SocioService


SOCIOS_DEMO = [
    {
        "nombre_comercial": "Socio Integracion Activo",
        "razon_social": "Socio Integracion Activo SA de CV",
        "rfc": "SIA240101AA1",
        "telefono": "4771234567",
        "correo": "activo@integracion.mx",
        "estatus": "Activo",
        "fecha_pago": "2026-07-01",
    },
    {
        "nombre_comercial": "Socio Integracion Pendiente",
        "razon_social": "Socio Integracion Pendiente SA de CV",
        "rfc": "SIP240101BB2",
        "telefono": "4777654321",
        "correo": "pendiente@integracion.mx",
        "estatus": "Pago pendiente",
        "fecha_pago": "2026-07-10",
    },
    {
        "nombre_comercial": "Socio Integracion Baja",
        "razon_social": "Socio Integracion Baja SA de CV",
        "rfc": "SIB240101CC3",
        "telefono": "4771112233",
        "correo": "baja@integracion.mx",
        "estatus": "Baja",
        "fecha_pago": "2026-06-15",
    },
]


def mostrar_socios(titulo, socios):
    print("\n" + titulo)
    print("-" * 50)

    if not socios:
        print("No se encontraron socios.")
        return

    for socio in socios:
        print(f"ID: {socio.id}")
        print(f"Nombre: {socio.nombre_comercial}")
        print(f"RFC: {socio.rfc}")
        print(f"Telefono: {socio.telefono}")
        print(f"Correo: {socio.correo}")
        print(f"Estatus: {socio.estatus}")
        print("-" * 50)


def buscar_por_rfc(consulta_service, rfc):
    resultados = consulta_service.buscar_por_texto(rfc)
    for socio in resultados:
        if socio.rfc == rfc:
            return socio
    return None


def guardar_o_actualizar_demo(gestion_service, consulta_service, datos):
    socio_existente = buscar_por_rfc(consulta_service, datos["rfc"])
    if socio_existente:
        return gestion_service.editar(socio_existente.id, datos)
    return gestion_service.registrar(datos)


def preparar_datos_demo(gestion_service, consulta_service):
    socios = []
    for datos in SOCIOS_DEMO:
        socios.append(
            guardar_o_actualizar_demo(gestion_service, consulta_service, datos)
        )
    return socios


def pedir_texto(mensaje, valor_por_defecto):
    valor = input(mensaje).strip()
    return valor or valor_por_defecto


def main():
    repo = SocioRepository("socios_manual.db")
    repo.initialize()

    gestion_service = SocioService(repo)
    consulta_service = ConsultaSociosService(repo)

    socios_demo = preparar_datos_demo(gestion_service, consulta_service)
    socio_activo = socios_demo[0]

    print("\nPRUEBA MANUAL DE INTEGRACION")
    print("Modulo 1: Gestion de Socios")
    print("Modulo 2: Consulta, busqueda y filtro de socios")

    mostrar_socios(
        "1. Socios registrados o actualizados desde Gestion de Socios",
        socios_demo,
    )

    mostrar_socios(
        "2. Lista completa obtenida desde Consulta de Socios",
        consulta_service.listar_todos(),
    )

    texto = pedir_texto(
        "\nEscribe texto para buscar por nombre, RFC o correo "
        "(Enter usa 'Integracion'): ",
        "Integracion",
    )
    mostrar_socios(
        "3. Resultado de busqueda desde Consulta de Socios",
        consulta_service.buscar_por_texto(texto),
    )

    estatus = pedir_texto(
        "\nEscribe estatus para filtrar: Activo, Pago pendiente o Baja "
        "(Enter usa 'Activo'): ",
        "Activo",
    )
    try:
        mostrar_socios(
            "4. Resultado del filtro por estatus",
            consulta_service.filtrar_por_estatus(estatus),
        )
    except ValidationError as error:
        print("\nError de validacion al filtrar:")
        print(error.errors)

    socio_editado = gestion_service.editar(
        socio_activo.id,
        {
            "nombre_comercial": "Socio Integracion Activo Editado",
            "razon_social": "Socio Integracion Activo SA de CV",
            "rfc": "SIA240101AA1",
            "telefono": "4770000000",
            "correo": "editado@integracion.mx",
            "estatus": "Activo",
            "fecha_pago": "2026-07-20",
        },
    )
    mostrar_socios(
        "5. Socio editado desde Gestion y localizado desde Consulta",
        consulta_service.buscar_por_texto(socio_editado.rfc),
    )

    socio_baja = gestion_service.aplicar_baja_logica(socio_editado.id, "Baja")
    print(
        "\n6. Baja logica aplicada desde Gestion: "
        f"{socio_baja.nombre_comercial} ahora tiene estatus {socio_baja.estatus}"
    )
    mostrar_socios(
        "7. Verificacion desde Consulta filtrando por Baja",
        consulta_service.filtrar_por_estatus("Baja"),
    )

    try:
        consulta_service.filtrar_por_estatus("Suspendido")
    except ValidationError as error:
        print("\n8. Error controlado con estatus invalido:")
        print(error.errors)


if __name__ == "__main__":
    main()
