# ==========================================
# MODULO DE SERVICIOS
# Proyecto 2 - Registro de Clientes
# ==========================================

import sqlite3

from cliente import Cliente
from database import insertar_cliente


def registrar_cliente(nombre, correo, telefono, ciudad):

    cliente = Cliente(nombre, correo, telefono, ciudad)

    if not cliente.validar_cliente():

        return False, "Los datos del cliente no son validos"

    try:

        insertar_cliente(cliente)

        return True, "Cliente registrado correctamente"

    except sqlite3.IntegrityError:

        return False, "El correo ya esta registrado"