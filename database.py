# ==========================================
# MODULO DE BASE DE DATOS
# Proyecto 2 - Registro de Clientes
# ==========================================

import sqlite3
from pathlib import Path
from contextlib import closing



# Ruta de la base de datos
DB_NAME = Path(__file__).resolve().parent / "clientes.db"


def conectar():

    try:

        conexion = sqlite3.connect(DB_NAME)

        return conexion

    except sqlite3.Error as error:

        print("No fue posible conectar con la base de datos")

        print("Detalle:", error)

        raise


def crear_tabla():

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS clientes (

                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    correo TEXT NOT NULL,
                    telefono TEXT NOT NULL,
                    ciudad TEXT NOT NULL

                )
            """)

    print("Tabla clientes creada correctamente")

   
       
def insertar_cliente(cliente):

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                INSERT INTO clientes
                (nombre, correo, telefono, ciudad)
                VALUES (?, ?, ?, ?)
            """, (
                cliente.nombre,
                cliente.correo,
                cliente.telefono,
                cliente.ciudad
            ))

    return True

   
def obtener_clientes():

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                SELECT * FROM clientes
            """)

            clientes = cursor.fetchall()

            return clientes



def buscar_cliente_por_id(id_cliente):

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                SELECT * FROM clientes
                WHERE id = ?
            """, (id_cliente,))

            cliente = cursor.fetchone()

            return cliente


def buscar_cliente_por_correo(correo_cliente):

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                SELECT * FROM clientes
                WHERE correo = ?
            """, (correo_cliente,))

            cliente = cursor.fetchone()

            return cliente

 
def actualizar_ciudad_cliente(id_cliente, nueva_ciudad):

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                UPDATE clientes
                SET ciudad = ?
                WHERE id = ?
            """, (nueva_ciudad, id_cliente))

            filas_modificadas = cursor.rowcount

            return filas_modificadas

    


def eliminar_cliente(id_cliente):

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                DELETE FROM clientes
                WHERE id = ?
            """, (id_cliente,))

            filas_eliminadas = cursor.rowcount

            return filas_eliminadas

    


def crear_indice_correo_unico():

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                CREATE UNIQUE INDEX IF NOT EXISTS
                idx_clientes_correo
                ON clientes(correo)
            """)

  

def obtener_correos_duplicados():

    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                SELECT correo, COUNT(*)
                FROM clientes
                GROUP BY correo
                HAVING COUNT(*) > 1
            """)

            duplicados = cursor.fetchall()

            return duplicados




    with closing(conectar()) as conexion:

        with conexion:

            cursor = conexion.cursor()

            cursor.execute("""
                CREATE UNIQUE INDEX IF NOT EXISTS
                idx_clientes_correo
                ON clientes(correo)
            """)