from database import eliminar_cliente

print("SISTEMA DE ELIMINACION DE CLIENTES")

try:

    id_cliente = int(input("Ingresa el ID del cliente que deseas eliminar: "))

    confirmacion = input("¿Estas seguro de eliminar este cliente? (si/no): ")

    if confirmacion.lower() == "si":

        resultado = eliminar_cliente(id_cliente)

        if resultado > 0:

            print("Cliente eliminado correctamente")

        else:

            print("No se encontro el cliente")

    else:

        print("Operacion cancelada")

except ValueError:

    print("Error: debes ingresar un ID numerico")