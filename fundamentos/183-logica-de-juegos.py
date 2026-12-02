tablero = [["." for _ in range(8)] for _ in range(5)]

jugador = (2, 3)
tesoro = (0, 7)

tablero[jugador[0]][jugador[1]] = "J"
tablero[tesoro[0]][tesoro[1]] = "T"

while True:
    for fila in tablero:
        print(" ".join(fila))

    if jugador == tesoro:
        print("¡Encontraste el tesoro!")
        break

    movimiento = input("Mueve (w/a/s/d): ").lower()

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
        print("Movimiento inválido")
        continue

    if 0 <= fila < 5 and 0 <= columna < 8:
        tablero[jugador[0]][jugador[1]] = "."
        jugador = (fila, columna)
        tablero[jugador[0]][jugador[1]] = "J"
    else:
        print("No puedes salir del tablero")