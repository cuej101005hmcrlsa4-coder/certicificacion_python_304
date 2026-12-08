#jorge cruz cruz
n1=float(input("escribe el primer numero:"))
n2=float(input("escribe  el segundo numero:"))
n3=float(input("escribe el tercer numero:"))
promedio=(n1+n2+n3)/ 3
if promedio > 10:
       raise ValueError("el promedio no debe ser mayor a 10")
print(promedio)
