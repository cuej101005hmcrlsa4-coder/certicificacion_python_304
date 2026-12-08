#creando una matriz
numeros=[
    [1,2,3],#fila 0 
    [2,3,4],#fila 1
    [5,6,7]#fila s22
]
#obteniendo el numero de filas 
#filas=len(numeros)#filas=3
#columnas=len(numeros[0])
#ciclo externo para los indices de las filas (i)
for i in range(0,3):
    #ciclo interno par los indices de las columnas(j)
    for j in range(0,3):
        print(f"posicion[{i}][{j}]={numeros[i][j]}")  