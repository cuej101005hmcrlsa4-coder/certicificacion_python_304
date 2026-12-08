nombre = input("ingresa tu nombre:")
grupo =  input("ingresa tu grupo:")
promedio = input("ingresa tu promedio")
with open("datos.txt","x", encoding="uft-8") as archivo:
    archivo.write("nombre:"+ nombre + "\n")
    archivo.write("nombre:"+ grupo + "\n")
    archivo.write("nombre:"+ promedio + "\n")p
print("archivo creado")


