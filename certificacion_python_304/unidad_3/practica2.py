with open("datos.txt","r", encoding="uft-8") as archivo:
     datos = archivo.read()
     print("texto restante:", repr(resto))
     print("lesctura al final:", repr(archivo.readline()))
     archivo.seek(0)
     for linea in archivo:
        print(linea.rstrip("\n"))
nombre = input("ingresa tu nombre:")
grupo =  input("ingresa tu grupo:")
promedio = input("ingresa tu promedio")
with open("datos.txt","x", encoding="uft-8") as archivo:
    archivo.write("nombre:"+ nombre + "\n")
    archivo.write("nombre:"+ grupo + "\n")
    archivo.write("nombre:"+ promedio + "\n")p
print("archivo creado")

