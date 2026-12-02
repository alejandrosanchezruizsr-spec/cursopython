nombre_jugador = "Lowe"
vidas = 3
puntaje = 0
velocidad = 1.5
tiene_llave = False
posicion_x = 0
posicion_y = 0

print("================================")
print("          SHINTING FORCE")
print("================================")
print("Nombre:", nombre_jugador)
print("Vidas:", vidas)
print("Puntaje:", puntaje)
print("Tiene llave:", tiene_llave)
print("Posición en X:", posicion_x)
print("Posición en Y:", posicion_y)
print("Velocidad:", velocidad)
print("================================")

# Estado antes del turno
print("\n--- ANTES DEL TURNO ---")
print("Puntaje:", puntaje)
print("Vidas:", vidas)
print("Posición X:", posicion_x)
print("Tiene llave:", tiene_llave)

# El jugador recoge una gema
puntaje += 10

# El jugador avanza
posicion_x += 1

# El jugador obtiene una llave
tiene_llave = True

# El jugador es golpeado por un enemigo
vidas -= 1

# Estado después del turno
print("\n--- DESPUÉS DEL TURNO ---")
print("Puntaje:", puntaje)
print("Vidas:", vidas)
print("Posición X:", posicion_x)
print("Tiene llave:", tiene_llave)
print("================================")