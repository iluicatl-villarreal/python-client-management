from database import obtener_correos_duplicados
from database import crear_indice_correo_unico

duplicados = obtener_correos_duplicados()

if duplicados:

    print("Se encontraron correos duplicados:")

    for correo in duplicados:

        print(correo)

else:

    print("No existen correos duplicados")

    crear_indice_correo_unico()

    print("Restriccion UNIQUE creada correctamente")