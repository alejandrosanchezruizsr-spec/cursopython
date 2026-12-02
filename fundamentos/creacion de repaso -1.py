
# 🏰 Crear las dos salas
sala = 1

def crear_tablero():
    return [["⬜" for _ in range(11)] for _ in range(11)]

# 👤 Jugador
jugador = (5, 5)

# 🧰 Objetos
cofre = (0, 10)
llave = (0, 10)

while True:

    tablero = crear_tablero()

    if sala == 1:
        tablero[cofre[0]][cofre[1]] = "🧰"
    else:
        tablero[llave[0]][llave[1]] = "🔑"

    tablero[jugador[0]][jugador[1]] = "😀"

    print("\n🏰 SALA", sala)
    print("")

    for fila in tablero:
        print(" ".join(fila))

    # 🧰 Encontrar el cofre
    if sala == 1 and jugador == cofre:
        print("\n🎉 ¡Encontraste el cofre!")
        print("🚪 Pasando a la segunda sala...")
        sala = 2
        jugador = (5, 5)
        continue

    # 🔑 Encontrar la llave
    if sala == 2 and jugador == llave:
        print("\n🔑 ¡Encontraste la llave!")
        print("🔑 LLAVE PARA EL SIGUIENTE NIVEL")
        break

    movimiento = input("\nMueve (w/a/s/d): ").lower()

    fila, columna = jugador

    if movimiento == "w":
        fila -= 1
    elif movimiento == "s":
        fila += 1
    elif movimiento == "a":
        columna -= 1
    elif movimiento == "d":
        columna += 1
    else:
        print("❌ Movimiento inválido")
        continue

    if 0 <= fila < 11 and 0 <= columna < 11:
        jugador = (fila, columna)
    else:
        print("🚫 No puedes salir del tablero")
