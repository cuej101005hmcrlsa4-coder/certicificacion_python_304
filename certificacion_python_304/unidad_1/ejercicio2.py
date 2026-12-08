try:
    alumnos=["jorje""melisa""ximena""sherlyn""dulce"]
    calificaciones = [6,7,8,6,5]
    print("lista de alumnos:",alumnos)
    print("listas de calificaciones", calificaciones)
    print("alumnos con indices impares:")
    print(alumnos[1])
    print(alumnos[5])

except IndexError:
    print("no exixte este rango!")    