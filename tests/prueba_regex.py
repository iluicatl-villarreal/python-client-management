
from validaciones import validar_nombre
from validaciones import validar_correo
from validaciones import validar_telefono


print("\n===== PRUEBAS DE NOMBRE =====")

validar_nombre("Maria Lopez")
validar_nombre("Jean-Pierre")
validar_nombre("O'Connor")
validar_nombre("Maria123")


print("\n===== PRUEBAS DE CORREO =====")

validar_correo("juan@gmail.com")
validar_correo("juan@gmail")
validar_correo("juan@")
validar_correo("juan gmail.com")


print("\n===== PRUEBAS DE TELEFONO =====")

validar_telefono("2281234567")
validar_telefono("0123456789")
validar_telefono("228123")
validar_telefono("22812ABCDE")