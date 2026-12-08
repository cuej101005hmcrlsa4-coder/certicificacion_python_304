persona={
    "nombre":"jesus",
    "edad":16,
    "profesion":"ingeniero",
    "estudiante":True
}
print(persona)
#accediendoa un valor
print(persona["nombre"])
#se puede usar el metodo get
print(persona.get("profesion"))
#modificar un valor
persona["edad"]=16
print(persona["edad"])