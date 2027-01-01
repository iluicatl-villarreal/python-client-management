import unittest
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout

from reportes import generar_reporte_clientes


class TestReportes(unittest.TestCase):

    def test_reporte_muestra_total_clientes(self):

        clientes_prueba = [
            (1, "Juan Perez", "juan@gmail.com", "2281234567", "Xalapa"),
            (2, "Maria Lopez", "maria@gmail.com", "5512345678", "Puebla"),
            (3, "Ana Garcia", "ana@gmail.com", "2281234567", "Xalapa")
        ]

        with patch("reportes.obtener_clientes", return_value=clientes_prueba):

            salida = StringIO()

            with redirect_stdout(salida):
                generar_reporte_clientes()

            resultado = salida.getvalue()

            self.assertIn("Total de clientes: 3", resultado)


if __name__ == "__main__":
    unittest.main()