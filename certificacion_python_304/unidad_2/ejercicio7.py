def calcular(precio1, precio2, precio3):
    resultado_subtotal = precio1 + precio2 + precio3
    return resultado_subtotal

def calcular_iva(subtotal):
    resultado_iva = subtotal * 0.16
    return resultado_iva

def ventatotal(subtotal, iva):
    resultado_total = subtotal + iva
    return resultado_total


mi_subtotal = calcular(10, 20, 30)
mi_iva = calcular_iva(mi_subtotal)
mi_total = ventatotal(mi_subtotal, mi_iva)

print("Subtotal:", mi_subtotal)
print("IVA:", mi_iva)
print("Total:", mi_total)


