whith open("asistentes.txt","r", encoding="uft-8") as archivo:
#lee solomprimera linea
primera = archivo.readline()
print("primera linea:", repr(primera))
#