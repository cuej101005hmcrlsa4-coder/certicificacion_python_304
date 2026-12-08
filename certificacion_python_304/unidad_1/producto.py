def calcular_venta():
    producto=str(input("Introduce el nombre producto:"))
    precio=float(input("Introduce el precio del producto"))
    cantidad=int(input("Introduce la cantidad: "))
    total = precio * cantidad
    print("\n--- Resumen de Venta ---")
    print("producto:", producto)
    print("Precio: $", precio)
    print("Cantidad:", cantidad)
    print("Total: $", total)
calcular_venta()

