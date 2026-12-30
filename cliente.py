
# ==========================================
# SISTEMA DE REGISTRO DE CLIENTES
# Practica 2 - Junior Python
# ==========================================

from validaciones import (
    validar_nombre,
    validar_correo,
    validar_telefono,
    validar_ciudad
)

class Cliente:

    def __init__(self, nombre, correo, telefono, ciudad):

        self.nombre = nombre.strip()

        self.correo = correo.strip().lower()

        self.telefono = telefono.strip()

        self.ciudad = ciudad.strip()
        

    def mostrar_informacion(self):

        print("================================")
        print("       INFORMACION CLIENTE")
        print("================================")

        print(f"Nombre: {self.nombre}")
        print(f"Correo: {self.correo}")
        print(f"Telefono: {self.telefono}")
        print(f"Ciudad: {self.ciudad}")

        print("================================")

    
    def cambiar_ciudad(self, nueva_ciudad):

        if nueva_ciudad.strip() == "":
            print("Error: la ciudad no puede estar vacia")

        else:
            self.ciudad = nueva_ciudad
            print("Ciudad actualizada correctamente")

    
    def validar_cliente(self):

        nombre_valido = validar_nombre(self.nombre)

        correo_valido = validar_correo(self.correo)

        telefono_valido = validar_telefono(self.telefono)

        ciudad_valida = validar_ciudad(self.ciudad)

        if (
            nombre_valido
            and correo_valido
            and telefono_valido
            and ciudad_valida
        ):

            print("Cliente validado correctamente")

            return True

        else:

            print("Error: el cliente contiene datos incorrectos")

            return False

            nombre_valido = validar_nombre(self.nombre)

            correo_valido = validar_correo(self.correo)

            telefono_valido = validar_telefono(self.telefono)

            if nombre_valido and correo_valido and telefono_valido:

                print("Cliente validado correctamente")
                return True

            else:

                print("Error: el cliente contiene datos incorrectos")
                return False


        
    