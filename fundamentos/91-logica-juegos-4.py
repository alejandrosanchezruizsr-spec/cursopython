# Menú de inicio centrado usando :^
print(f"{' MENÚ DE INICIO ':=^40}")

# Lectura de datos del jugador
nombre = input("Ingresa tu nombre: ")
dificultad = int(input("Ingresa la dificultad (1, 2 o 3): "))

# Cálculos
vidas = 6 - dificultad
multiplicador = dificultad * 1.5

# Mensaje de bienvenida utilizando f-string
print(f"Bienvenida, {nombre}. Dificultad {dificultad}: Empiezas con {vidas} vidas y ganas x{multiplicador:.1f} puntos")