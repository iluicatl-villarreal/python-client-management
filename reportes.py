
# ==========================================
# MODULO DE REPORTES
# Proyecto 2 - Registro de Clientes
# ==========================================

from database import obtener_clientes


def generar_reporte_clientes():

    clientes = obtener_clientes()

    print("\n================================")
    print("       REPORTE DE CLIENTES")
    print("================================")

    if not clientes:
        print("No hay clientes registrados")
        return

    total_clientes = len(clientes)

    print(f"Total de clientes: {total_clientes}")

    print("\nCLIENTES REGISTRADOS:")

    for cliente in clientes:
        print("--------------------------------")
        print(f"ID: {cliente[0]}")
        print(f"Nombre: {cliente[1]}")
        print(f"Correo: {cliente[2]}")
        print(f"Telefono: {cliente[3]}")
        print(f"Ciudad: {cliente[4]}")

    # RESUMEN DE CLIENTES POR CIUDAD

    clientes_por_ciudad = {}

    for cliente in clientes:

        ciudad = cliente[4]

        if ciudad not in clientes_por_ciudad:
            clientes_por_ciudad[ciudad] = []

        clientes_por_ciudad[ciudad].append(cliente[1])

    print("\nRESUMEN POR CIUDAD:")

    for ciudad, lista_clientes in clientes_por_ciudad.items():

        total = len(lista_clientes)

        palabra = "cliente" if total == 1 else "clientes"

        print(f"{ciudad}: {total} {palabra}")
