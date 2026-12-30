
from database import buscar_cliente_por_id
from database import buscar_cliente_por_correo


id_cliente = int(input("Ingresa el ID del cliente: "))

cliente = buscar_cliente_por_id(id_cliente)


if cliente is None:

    print("No se encontro el cliente")

else:

    print("\nCLIENTE ENCONTRADO")

    print(f"ID: {cliente[0]}")
    print(f"Nombre: {cliente[1]}")
    print(f"Correo: {cliente[2]}")
    print(f"Telefono: {cliente[3]}")
    print(f"Ciudad: {cliente[4]}")


# correo_cliente = (input("Ingresa el Correo del cliente: "))
# cliente = buscar_cliente_por_correo(correo_cliente)


# if cliente is None:

#     print("No se encontro el cliente")

# else:

#     print("\nCLIENTE ENCONTRADO")

#     print(f"ID: {cliente[0]}")
#     print(f"Nombre: {cliente[1]}")
#     print(f"Correo: {cliente[2]}")
#     print(f"Telefono: {cliente[3]}")
#     print(f"Ciudad: {cliente[4]}")