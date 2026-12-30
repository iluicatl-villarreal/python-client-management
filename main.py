# ==========================================
# SISTEMA DE GESTION DE CLIENTES
# Proyecto 2 - Capacitacion Junior Python
# ==========================================

from cliente import Cliente

import sqlite3

from database import (
    crear_tabla,
    crear_indice_correo_unico,
    insertar_cliente,
    obtener_clientes,
    buscar_cliente_por_id,
    buscar_cliente_por_correo,
    actualizar_ciudad_cliente,
    eliminar_cliente
)

def mostrar_informacion_cliente(cliente):

    print("\n================================")
    print("       INFORMACION CLIENTE")
    print("================================")

    print(f"ID: {cliente[0]}")
    print(f"Nombre: {cliente[1]}")
    print(f"Correo: {cliente[2]}")
    print(f"Telefono: {cliente[3]}")
    print(f"Ciudad: {cliente[4]}")

    print("================================")


def mostrar_menu():

    print("\n===================================")
    print("   SISTEMA DE GESTION DE CLIENTES")
    print("===================================")

    print("1. Registrar cliente")
    print("2. Mostrar todos los clientes")
    print("3. Buscar cliente por ID")
    print("4. Buscar cliente por correo")
    print("5. Actualizar ciudad")
    print("6. Eliminar cliente")
    print("0. Salir")

    print("===================================")


def registrar_cliente():

    print("\nREGISTRO DE CLIENTE")

    nombre = input("Nombre: ")

    correo = input("Correo: ")

    telefono = input("Telefono: ")

    ciudad = input("Ciudad: ")

    cliente = Cliente(nombre, correo, telefono, ciudad)

    if cliente.validar_cliente():

        insertar_cliente(cliente)

    else:

        print("No se pudo registrar el cliente")

    print("\nREGISTRO DE CLIENTE")

    nombre = input("Nombre: ")

    correo = input("Correo: ").strip().lower()

    telefono = input("Telefono: ")

    ciudad = input("Ciudad: ")

    cliente = Cliente(nombre, correo, telefono, ciudad)

    if cliente.validar_cliente():

        insertar_cliente(cliente)

    else:

        print("No se pudo registrar el cliente")



def mostrar_clientes():

    print("\nLISTADO DE CLIENTES")

    clientes = obtener_clientes()

    if not clientes:

        print("No existen clientes registrados")

    else:

        for cliente in clientes:

            mostrar_informacion_cliente(cliente)

    print("\nLISTADO DE CLIENTES")

    clientes = obtener_clientes()

    if not clientes:

        print("No existen clientes registrados")

    else:

        for cliente in clientes:

            print("--------------------------------")

            print(f"ID: {cliente[0]}")
            print(f"Nombre: {cliente[1]}")
            print(f"Correo: {cliente[2]}")
            print(f"Telefono: {cliente[3]}")
            print(f"Ciudad: {cliente[4]}")

        print("--------------------------------")



def buscar_por_id():

    print("\nBUSCAR CLIENTE POR ID")

    try:

        id_cliente = int(input("Ingresa el ID: "))

        cliente = buscar_cliente_por_id(id_cliente)

        if cliente:

            print("\nCLIENTE ENCONTRADO")

            mostrar_informacion_cliente(cliente)

        else:

            print("Cliente no encontrado")

    except ValueError:

        print("Error: debes ingresar un ID numerico")


    print("\nBUSCAR CLIENTE POR ID")

    try:

        id_cliente = int(input("Ingresa el ID: "))

        cliente = buscar_cliente_por_id(id_cliente)

        if cliente:

            print("\nCLIENTE ENCONTRADO")

            print(f"ID: {cliente[0]}")
            print(f"Nombre: {cliente[1]}")
            print(f"Correo: {cliente[2]}")
            print(f"Telefono: {cliente[3]}")
            print(f"Ciudad: {cliente[4]}")

        else:

            print("Cliente no encontrado")

    except ValueError:

        print("Error: debes ingresar un ID numerico")


def buscar_por_correo():

    print("\nBUSCAR CLIENTE POR CORREO")

    correo = input("Ingresa el correo: ").strip().lower()

    cliente = buscar_cliente_por_correo(correo)

    if cliente:

        print("\nCLIENTE ENCONTRADO")

        mostrar_informacion_cliente(cliente)

    else:

        print("Cliente no encontrado")

    print("\nBUSCAR CLIENTE POR CORREO")

    correo = input("Ingresa el correo: ").strip().lower()

    cliente = buscar_cliente_por_correo(correo)

    if cliente:

        print("\nCLIENTE ENCONTRADO")

        print(f"ID: {cliente[0]}")
        print(f"Nombre: {cliente[1]}")
        print(f"Correo: {cliente[2]}")
        print(f"Telefono: {cliente[3]}")
        print(f"Ciudad: {cliente[4]}")

    else:

        print("Cliente no encontrado")



def actualizar_ciudad():

    print("\nACTUALIZAR CIUDAD")

    try:

        id_cliente = int(input("ID del cliente: "))

        nueva_ciudad = input("Nueva ciudad: ").strip()

        if nueva_ciudad == "":

            print("La ciudad no puede estar vacia")

            return

        resultado = actualizar_ciudad_cliente(
            id_cliente,
            nueva_ciudad
        )

        if resultado > 0:

            print("Ciudad actualizada correctamente")

        else:

            print("No se encontro el cliente o no hubo cambios")

    except ValueError:

        print("Error: ID no valido")


def eliminar_cliente_menu():

    print("\nELIMINAR CLIENTE")

    try:

        id_cliente = int(input("ID del cliente: "))

        confirmacion = input(
            "¿Seguro que deseas eliminarlo? (si/no): "
        )

        if confirmacion.strip().lower() == "si":

            resultado = eliminar_cliente(id_cliente)

            if resultado > 0:

                print("Cliente eliminado correctamente")

            else:

                print("Cliente no encontrado")

        else:

            print("Operacion cancelada")

    except ValueError:

        print("Error: ID no valido")


def main():

    try:

        crear_tabla()

        crear_indice_correo_unico()

        while True:

            mostrar_menu()

            opcion = input("Selecciona una opcion: ").strip()

            if opcion == "1":

                registrar_cliente()

            elif opcion == "2":

                mostrar_clientes()

            elif opcion == "3":

                buscar_por_id()

            elif opcion == "4":

                buscar_por_correo()

            elif opcion == "5":

                actualizar_ciudad()

            elif opcion == "6":

                eliminar_cliente_menu()

            elif opcion == "0":

                print("Gracias por utilizar el sistema")

                break

            else:

                print("Opcion no valida")

    except sqlite3.Error as error:

        print("Se produjo un error en la base de datos")

        print("Detalle:", error)

    crear_tabla()

    crear_indice_correo_unico()

    while True:

        mostrar_menu()

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":

            registrar_cliente()

        elif opcion == "2":

            mostrar_clientes()

        elif opcion == "3":

            buscar_por_id()

        elif opcion == "4":

            buscar_por_correo()

        elif opcion == "5":

            actualizar_ciudad()

        elif opcion == "6":

            eliminar_cliente_menu()

        elif opcion == "0":

            print("Gracias por utilizar el sistema")

            break

        else:

            print("Opcion no valida")


if __name__ == "__main__":

    main()