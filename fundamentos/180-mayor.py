nombres = ["Ana", "Beto", "Carla"]
edades = [15, 17, 16]

personas = list(zip(nombres, edades))

nombre_mayor = ""
edad_mayor = -1

for nombre, edad in personas:
    if edad > edad_mayor:
        edad_mayor = edad
        nombre_mayor = nombre

print(f"La persona mayor es {nombre_mayor} con {edad_mayor} años.")