import sqlite3

print("PRUEBAS DE EXCEPCIONES")

# PRUEBA 1: ValueError

try:

    numero = int(input("Ingresa un numero: "))

    print("Numero:", numero)

except ValueError:

    print("Error: debes ingresar un numero")


# PRUEBA 2: SQLite IntegrityError

try:

    conexion = sqlite3.connect("prueba_excepciones.db")

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY,
            correo TEXT UNIQUE
        )
    """)

    conexion.commit()

    cursor.execute(
        "INSERT INTO usuarios (correo) VALUES (?)",
        ("prueba@gmail.com",)
    )

    conexion.commit()

    cursor.execute(
        "INSERT INTO usuarios (correo) VALUES (?)",
        ("prueba@gmail.com",)
    )

    conexion.commit()

except sqlite3.IntegrityError:

    print("Error: correo duplicado")

finally:

    if "conexion" in locals():

        conexion.close()