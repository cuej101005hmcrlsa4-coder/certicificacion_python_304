#ejemplocnx
# YA EXISTE SE GENERA UN ERROR
try:
    with open("asistentes.txt","x",encoding="uft-8") as archivo:
        archivo.write("hola queridos alumnos del 304\n")
        archivo.write("es un placer programar con ustedes")
        print("archivo creado")
except FileExistsError:
    print("el archivo ya exixte")

