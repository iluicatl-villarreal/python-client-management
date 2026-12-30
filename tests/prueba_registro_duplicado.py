from cliente import Cliente
from database import insertar_cliente

print("REGISTRO DE CLIENTES")

cliente1 = Cliente(
    "Juan Perez",
    "juan@gmail.com",
    "2281234567",
    "Xalapa"
)

if cliente1.validar_cliente():

    resultado = insertar_cliente(cliente1)

    if resultado:

        print("Operacion completada")

    else:

        print("No fue posible registrar el cliente")

else:

    print("Los datos del cliente no son validos")