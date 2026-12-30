from cliente import Cliente
from database import crear_tabla, insertar_cliente


# Crear la tabla si todavía no existe
crear_tabla()


# Crear un objeto Cliente
cliente1 = Cliente(
    "Anahi Garcia",
    "ana_gar@gmail.com",
    "2281234567",
    "Xalapa"
)

cliente2 = Cliente(
    "Monserrat Herrera",
    "monsen@gmail.com",
    "5512345678",
    "Puebla"
)

cliente3 = Cliente(
    "Alan Gillete",
    "AlanG23@gmail.com",
    "2289876543",
    "Coatepec"
)


# Validar la información
clientes = [cliente1, cliente2, cliente3]

for cliente in clientes:

    if cliente.validar_cliente():

        insertar_cliente(cliente)

    else:

        print("Cliente rechazado")