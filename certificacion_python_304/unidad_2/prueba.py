tabla = [
    ["nombre", "edad", "calificacion"],
    ["ximena", 16, 8.0],
    ["melisa", 16, 5.0],
    ["jorge", 16, 9.0],
    ["sherlyn", 15, 9.0],
    ["mariel", 16, 8.0],
    ["oscar", 16, 8.0],
    ["ulises", 16, 8.0],
    ["dulse", 16, 9.0],
    ["karla", 16, 9.0],
    ["cintya", 16, 8.0]
]
buscar_nombre = input("Ingresa el nombre del alumno a buscar: ").strip().lower()
encontrado = False
for i in range(1, len(tabla)):
    if tabla[i][0] == buscar_nombre:
        encontrado = True
        break
if encontrado:
    print("encontrado")
else:
    print("No se encontró el alumno")

