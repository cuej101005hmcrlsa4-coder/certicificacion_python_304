texto = input("Ingresa los centímetros: ")

try:
    cm = float(texto)
except ValueError:
    print("Aviso: el valor ingresado no es un número válido.")
else:
    metros = cm / 100
    print(metros)
