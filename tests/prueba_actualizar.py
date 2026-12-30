from database import actualizar_ciudad_cliente


print("SISTEMA DE ACTUALIZACION DE CLIENTES")

id_cliente = int(input("Ingresa el ID del cliente: "))

nueva_ciudad = input("Ingresa la nueva ciudad: ")


if nueva_ciudad.strip() == "":

    print("Error: la ciudad no puede estar vacia")

else:

    resultado = actualizar_ciudad_cliente(
        id_cliente,
        nueva_ciudad.strip()
    )

    if resultado > 0:

        print("Cliente actualizado correctamente")

    else:

        print("No se encontro el cliente")