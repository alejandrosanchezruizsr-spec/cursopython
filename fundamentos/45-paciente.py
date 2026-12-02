nombre = "Rosa Chávez"
dpi = "2598463210101"
telefono = "+502 4555-8899"
edad = 34
peso_kg = 62.5
estatura_m = 1.58
asegurado = True

imc = peso_kg / (estatura_m * estatura_m)

print("=" * 34)
print("FICHA DEL PACIENTE")
print("=" * 34)
print("Nombre:", nombre)
print("DPI:", dpi)
print("Teléfono:", telefono)
print("Estatura:", estatura_m, "m")
print("Edad:", edad, "años")
print("Peso:", peso_kg, "kg")
print("IMC:", round(imc, 2))
print("Asegurado:", asegurado)