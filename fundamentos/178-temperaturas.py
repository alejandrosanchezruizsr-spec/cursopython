temperaturas = [22, 25, 19, 30, 28, 17, 24]

dias_superados = 0

print("Días y posiciones que superaron los 23°C:")

for posicion, temp in enumerate(temperaturas):
    if temp > 23:
        dias_superados += 1
        print(f"- Posición {posicion}: {temp}°C")

print(f"\nTotal de días que superaron los 23°C: {dias_superados}")