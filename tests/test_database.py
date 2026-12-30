import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

from cliente import Cliente

from database import (
    crear_tabla,
    crear_indice_correo_unico,
    insertar_cliente,
    obtener_clientes,
    buscar_cliente_por_id,
    buscar_cliente_por_correo,
    actualizar_ciudad_cliente,
    eliminar_cliente
)


class TestBaseDatos(unittest.TestCase):

    def setUp(self):

        # Crear una carpeta temporal
        self.directorio = tempfile.TemporaryDirectory()

        # Crear una base de datos exclusiva para pruebas
        self.ruta_db = Path(self.directorio.name) / "test_clientes.db"

        # Sustituir la ruta de la base de datos original
        self.parche = patch("database.DB_NAME", self.ruta_db)

        self.parche.start()

        # Preparar la tabla y la restriccion UNIQUE
        crear_tabla()

        crear_indice_correo_unico()

    def tearDown(self):

        # Restaurar la configuracion original
        self.parche.stop()

        # Eliminar los archivos temporales
        self.directorio.cleanup()

    def test_insertar_cliente(self):

        cliente = Cliente(
            "Juan Perez",
            "juan@gmail.com",
            "2281234567",
            "Xalapa"
        )

        resultado = insertar_cliente(cliente)

        self.assertTrue(resultado)

    def test_rechazar_correo_duplicado(self):

        cliente1 = Cliente(
            "Juan Perez",
            "juan@gmail.com",
            "2281234567",
            "Xalapa"
        )

        cliente2 = Cliente(
            "Juan Perez",
            "juan@gmail.com",
            "2281234568",
            "Puebla"
        )

        resultado1 = insertar_cliente(cliente1)

        resultado2 = insertar_cliente(cliente2)

        self.assertTrue(resultado1)

        self.assertFalse(resultado2)

    def test_buscar_cliente_por_correo(self):

        cliente = Cliente(
            "Pedro Lopez",
            "pedro@gmail.com",
            "2281234568",
            "Puebla"
        )

        insertar_cliente(cliente)

        resultado = buscar_cliente_por_correo("pedro@gmail.com")

        self.assertIsNotNone(resultado)

        self.assertEqual(resultado[1], "Pedro Lopez")

    def test_buscar_cliente_por_id(self):

        cliente = Cliente(
            "Ana Torres",
            "ana@gmail.com",
            "2281234569",
            "Veracruz"
        )

        insertar_cliente(cliente)

        resultado = buscar_cliente_por_correo("ana@gmail.com")

        id_cliente = resultado[0]

        cliente_encontrado = buscar_cliente_por_id(id_cliente)

        self.assertIsNotNone(cliente_encontrado)

        self.assertEqual(cliente_encontrado[1], "Ana Torres")

    
    def test_actualizar_ciudad(self):

        cliente = Cliente(
            "Carlos Ruiz",
            "carlos@gmail.com",
            "2281234570",
            "Xalapa"
        )

        insertar_cliente(cliente)

        resultado = buscar_cliente_por_correo("carlos@gmail.com")

        id_cliente = resultado[0]

        filas = actualizar_ciudad_cliente(id_cliente, "Calgary")

        self.assertEqual(filas, 1)

        cliente_actualizado = buscar_cliente_por_id(id_cliente)

        self.assertEqual(cliente_actualizado[4], "Calgary")

    def test_eliminar_cliente(self):

        cliente = Cliente(
            "Maria Lopez",
            "maria@gmail.com",
            "2281234571",
            "Xalapa"
        )

        insertar_cliente(cliente)

        resultado = buscar_cliente_por_correo("maria@gmail.com")

        id_cliente = resultado[0]

        filas = eliminar_cliente(id_cliente)

        self.assertEqual(filas, 1)

        cliente_eliminado = buscar_cliente_por_id(id_cliente)

        self.assertIsNone(cliente_eliminado)

    
    
    if __name__ == "__main__":

        unittest.main(verbosity=2)


 