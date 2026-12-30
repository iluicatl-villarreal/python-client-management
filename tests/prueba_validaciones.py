from cliente import Cliente

print("PRUEBAS DE VALIDACION DE CLIENTES")

cliente1 = Cliente(
    "  Juan Perez  ",
    " JUAN@GMAIL.COM ",
    "2281234567",
    " XALAPA "
)

print("\nPRUEBA 1: DATOS CORRECTOS")

cliente1.validar_cliente()

print("\nDATOS NORMALIZADOS")

print("Nombre:", cliente1.nombre)
print("Correo:", cliente1.correo)
print("Telefono:", cliente1.telefono)
print("Ciudad:", cliente1.ciudad)


print("\nPRUEBA 2: CIUDAD INCORRECTA")

cliente2 = Cliente(
    "Pedro Lopez",
    "pedro@gmail.com",
    "2281234568",
    "Xalapa123"
)

cliente2.validar_cliente()