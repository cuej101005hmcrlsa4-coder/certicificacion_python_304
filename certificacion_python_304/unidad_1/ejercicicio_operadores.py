#LA COMPRA TOTAL SILA COMPRA TOLATLBS
#mayor a 2000 aja un descuento
#de 10%
#datos de entrada
precio1=float(input("introduce el precio del producto1"))
precio2=float(input("introduce el precio del producto2"))
precio3=float(input("introduce el precio del producto3"))
precio4=float(input("introduce el precio del producto4"))
#proceso
total=precio1+precio2+precio3+precio4
if total>2000:
total=(total-(tola*.10))
#totl
print(total)
else:
    print("no tienes descuento")