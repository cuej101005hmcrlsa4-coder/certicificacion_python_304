"""desmuestra como crear, verificar y eliminar un archivo de prueba."""
import os
from tempfile import TemporaryDirectory
with TemporaryDirectory() as carpeta:
    #contruye la ruta
    ruta=os.path.join(carpeta,"borrador.txt")
    with open(ruta,"x",encoding="utf-8") as archivo:
        archivo.write("prueba de eliminacion")
        #siel archivo exixte
    print("existe", os.path.exists(ruta))
    print("es archivo", os.path.isfile(ruta))
    #bloque whithos eliminar
    os.remove(ruta)
    print("aun existe",os.path.exists(ruta))
    