def repartir(total, personas):
    try:
        n = int(personas)
        return total / n
    except ValueError as e:
        print(f"Escribe un entero ({e})")
    except ZeroDivisionError:
        print("Debe haber al menos una persona")

print(repartir(20, "5"))
print(repartir(20, "0"))
print(repartir(20, "5.5"))
