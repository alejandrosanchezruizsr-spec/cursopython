nombre = input("Ingrese el nombre del estudiante: ")

unidad1 = float(input("Ingrese la nota de la unidad 1: "))
unidad2 = float(input("Ingrese la nota de la unidad 2: "))
unidad3 = float(input("Ingrese la nota de la unidad 3: "))

promedio = (unidad1 + unidad2 + unidad3) / 3

print("Estudiante:", nombre)
print("Promedio:", round(promedio, 1))

if promedio >= 60:
    print("Aprobó")
else:
    print("Reprobó")