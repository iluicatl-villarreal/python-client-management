
from cliente import Cliente

# Crear un objeto de la clase Cliente

cliente_valido = Cliente(
    "Juan Perez",
    "juan@gmail.com",
    "2281234567",
    "Xalapa"
)

cliente_invalido = Cliente(
    "Maria123",
    "maria@gmail",
    "228123",
    "Puebla"
)

print("\nPRUEBA CLIENTE VALIDO")

cliente_valido.validar_cliente()

print("\nPRUEBA CLIENTE INVALIDO")

cliente_invalido.validar_cliente()






# Mostrar informacion

# clientes = [cliente1, cliente2, cliente3]

# for cliente in clientes:
#     cliente.mostrar_informacion()


