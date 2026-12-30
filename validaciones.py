# ==========================================
# MODULO DE VALIDACIONES
# Proyecto 2 - Registro de Clientes
# ==========================================

import re

def validar_nombre(nombre):

    nombre = nombre.strip()

    patron = r"[A-Za-zÁÉÍÓÚáéíóúÜüÑñ]+(?:[ '-][A-Za-zÁÉÍÓÚáéíóúÜüÑñ]+)*"

    if nombre == "":
        print("Error: el nombre no puede estar vacio")
        return False

    elif not re.fullmatch(patron, nombre):
        print("Error: el nombre contiene caracteres no permitidos")
        return False

    else:
        print("Nombre valido")
        return True


def validar_correo(correo):

    correo = correo.strip()

    patron = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    if correo == "":
        print("Error: el correo no puede estar vacio")
        return False

    elif not re.fullmatch(patron, correo):
        print("Error: formato de correo incorrecto")
        return False

    else:
        print("Correo valido")
        return True

def validar_telefono(telefono):

    telefono = telefono.strip()

    patron = r"[0-9]{10}"

    if telefono == "":
        print("Error: el telefono no puede estar vacio")
        return False

    elif not re.fullmatch(patron, telefono):
        print("Error: el telefono debe contener exactamente 10 digitos")
        return False

    else:
        print("Telefono valido")
        return True


def validar_ciudad(ciudad):

    ciudad = ciudad.strip()

    patron = r"[A-Za-zÁÉÍÓÚáéíóúÜüÑñ]+(?:[ '-][A-Za-zÁÉÍÓÚáéíóúÜüÑñ]+)*"

    if ciudad == "":

        print("Error: la ciudad no puede estar vacia")

        return False

    elif not re.fullmatch(patron, ciudad):

        print("Error: la ciudad contiene caracteres no permitidos")

        return False

    else:

        print("Ciudad valida")

        return True